#!/usr/bin/env python3
"""Correct CSS/Blink unit rounding for the 30 original calibrated ECG images.

Call calibrate_ecg_pages(writer, first_page_index, page_count) immediately after
importing the Appendix D pages, before adding final-page footers.  All targets
must match the frozen source pixel bytes; every page stream is staged before
any page is modified.  Only the six numbers in each image-local PDF `cm`
operator are replaced. All other content stream bytes, resources and links are
preserved. Coordinates are centered horizontally with their top edge retained.
"""
from pathlib import Path
import hashlib
import math
import re
import sys

from PIL import Image
from pypdf.generic import ContentStream, DecodedStreamObject, NameObject

PX_PER_MM = 8
PT_PER_MM = 72 / 25.4
TOLERANCE_MM = 0.000001
NUM = rb'[-+]?(?:[0-9]+(?:\.[0-9]*)?|\.[0-9]+)(?:[Ee][-+]?[0-9]+)?'
SIX_NUMS = rb'[ \t]+'.join([NUM] * 6)
# Exact layout of Chromium's isolated raster XObject commands. Any different
# stream format must be reviewed, rather than guessing which matrix to alter.
RASTER_COMMAND = re.compile(
    rb'(?m)^(?P<matrix>' + SIX_NUMS + rb')(?P<tail>[ \t]+cm\r?\n'
    rb'[^\r\n]+ RG[^\r\n]+ rg\r?\n/[^\r\n ]+ gs\r?\n'
    rb'(?P<name>/[^\s]+)[ \t]+Do[ \t]*(?:\r?\n|$))'
)


def multiply(left, right):
    """Concatenate column-vector PDF affine matrices."""
    a, b, c, d, e, f = left
    g, h, i, j, k, l = right
    return (a * g + c * h, b * g + d * h,
            a * i + c * j, b * i + d * j,
            a * k + c * l + e, b * k + d * l + f)


def dimensions(matrix, size):
    w, h = size
    a, b, c, d, _, _ = matrix
    return math.hypot(a, b) / w * PX_PER_MM / PT_PER_MM, math.hypot(c, d) / h * PX_PER_MM / PT_PER_MM


def bounds(matrix):
    a, b, c, d, e, f = matrix
    xs = (e, e + a, e + c, e + a + c)
    ys = (f, f + b, f + d, f + b + d)
    return min(xs), min(ys), max(xs), max(ys)


def atlas_hashes(atlas_dir):
    sources = {}
    for path in sorted(atlas_dir.glob('D*.png')):
        with Image.open(path) as img:
            rgb = img.convert('RGB')
            digest = hashlib.sha256(rgb.tobytes()).hexdigest()
            if digest in sources:
                raise ValueError(f'Duplicate atlas image digest: {path}')
            sources[digest] = (path.stem, rgb.size)
    expected = {f'D{i:02}' for i in range(1, 31)}
    if {id for id, _ in sources.values()} != expected:
        raise ValueError('The exact original atlas requires D01–D30')
    return sources


def calibrate_ecg_pages(writer, first_page_index, page_count, atlas_dir=None):
    """Patch the 30 target matrices in a PdfWriter; return per-image audit rows."""
    if atlas_dir is None:
        atlas_dir = Path(__file__).resolve().parents[1] / 'textbook' / 'ecg_atlas'
    sources = atlas_hashes(Path(atlas_dir))
    staged = []
    report = []
    seen = set()
    for page_index in range(first_page_index, first_page_index + page_count):
        page = writer.pages[page_index]
        raw = page.get_contents().get_data()
        operations = ContentStream(page.get_contents(), writer).operations
        proc = (1.0, 0.0, 0.0, 1.0, 0.0, 0.0)
        stack = []
        last_cm = None
        commands = list(RASTER_COMMAND.finditer(raw))
        replacements = []
        for args, operator in operations:
            if operator == b'q':
                stack.append(proc)
                last_cm = None
            elif operator == b'Q':
                proc = stack.pop()
                last_cm = None
            elif operator == b'cm':
                matrix = tuple(map(float, args))
                last_cm = (proc, matrix)
                proc = multiply(proc, matrix)
            elif operator == b'Do':
                key = str(args[0]); image = page['/Resources']['/XObject'][key].get_object()
                if image.get('/Subtype') != '/Image':
                    continue
                digest = hashlib.sha256(image.get_data()).hexdigest()
                if digest not in sources:
                    raise ValueError(f'Unexpected raster in appendix D page {page_index+1}: {key}')
                id, size = sources[digest]
                if id in seen or tuple(map(int, (image['/Width'], image['/Height']))) != size:
                    raise ValueError(f'Unexpected duplicate or dimensions for {id}')
                seen.add(id)
                if last_cm is None:
                    raise ValueError(f'No isolated matrix for {id}')
                parent, local = last_cm
                a, b, c, d, e, f = local
                pa, pb, pc, pd, _, _ = parent
                if abs(b) > 1e-10 or abs(c) > 1e-10 or abs(pb) > 1e-10 or abs(pc) > 1e-10 or a <= 0 or d >= 0 or pa <= 0 or pd >= 0:
                    raise ValueError(f'Unrecognized ECG transform for {id}: {parent}, {local}')
                new_a = size[0] / PX_PER_MM * PT_PER_MM / abs(pa)
                new_d = -size[1] / PX_PER_MM * PT_PER_MM / abs(pd)
                new_local = (new_a, 0.0, 0.0, new_d, e + (a - new_a) / 2, f + d - new_d)
                new_global = multiply(parent, new_local)
                old_grid = dimensions(proc, size)
                new_grid = dimensions(new_global, size)
                if max(abs(x - 1.0) for x in new_grid) > TOLERANCE_MM:
                    raise ValueError(f'Grid calibration did not converge for {id}: {new_grid}')
                x0, y0, x1, y1 = bounds(new_global)
                if x0 < 0 or y0 < 0 or x1 > float(page.mediabox.width) or y1 > float(page.mediabox.height):
                    raise ValueError(f'Calibrated ECG would extend past page {page_index+1}: {id}')
                matches = [m for m in commands if m.group('name').decode() == key and tuple(map(float, m.group('matrix').split())) == local]
                if len(matches) != 1:
                    raise ValueError(f'Expected a unique byte-level matrix for {id}, got {len(matches)}')
                m = matches[0]
                replacement = ' '.join(f'{x:.10f}' for x in new_local).encode('ascii')
                replacements.append((m.start('matrix'), m.end('matrix'), replacement))
                report.append(dict(id=id, page=page_index + 1, dimensions_px=list(size), image_sha256=digest,
                                   original_grid_mm=old_grid, corrected_grid_mm=new_grid, corrected_bounds_pt=[x0, y0, x1, y1]))
                last_cm = None
        if replacements:
            result = raw
            for start, end, replacement in sorted(replacements, reverse=True):
                result = result[:start] + replacement + result[end:]
            staged.append((page, result))
    expected = {id for id, _ in sources.values()}
    if seen != expected or len(report) != 30:
        raise ValueError(f'Missing or duplicate ECGs: {expected - seen}')
    # Commit only after all 30 identities and final bounds have passed checks.
    for page, data in staged:
        stream = DecodedStreamObject()
        stream.set_data(data)
        page[NameObject('/Contents')] = writer._add_object(stream)
    return report
