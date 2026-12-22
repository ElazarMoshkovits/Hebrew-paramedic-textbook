#!/usr/bin/env python3
"""Verify the published source files and optionally the downloadable PDF."""
from pathlib import Path
import argparse
import hashlib
import json

ROOT = Path(__file__).resolve().parent.parent
VERSION = (ROOT / 'VERSION').read_text(encoding='utf-8').strip()
MANIFEST = ROOT / 'docs' / f'draft-{VERSION}-manifest.json'


def check_files(root, manifest, pdf=None):
    release = json.loads(manifest.read_text(encoding='utf-8'))
    files = release['manuscript_files'] + release['illustrations']
    for record in files:
        path = root / record['path']
        if not path.is_file() or hashlib.sha256(path.read_bytes()).hexdigest() != record['sha256']:
            raise SystemExit(f'Release hash mismatch: {record["path"]}')
    if pdf is not None:
        expected = release['pdf']
        if pdf.stat().st_size != expected['size_bytes'] or hashlib.sha256(pdf.read_bytes()).hexdigest() != expected['sha256']:
            raise SystemExit('PDF release hash mismatch')
    print(f'Verified {len(files)} manuscript and illustration files; draft {release["version"]}')
    if pdf is not None:
        print('Released PDF SHA-256 verified')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--pdf', type=Path)
    args = parser.parse_args()
    check_files(ROOT, MANIFEST, args.pdf)
