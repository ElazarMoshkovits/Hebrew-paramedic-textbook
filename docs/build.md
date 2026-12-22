# Build the illustrated PDF

The publication uses the editable Markdown in `textbook/`, exact illustrations in `assets/illustrations/`, and the synthetic ECG images in `textbook/ecg_atlas/`.

## Prerequisites

The tested publication pipeline uses Linux, Python 3.12, Node.js 22 or later, Poppler (`pdftotext`, `pdfimages`), fonts Liberation Sans and DejaVu Sans, and Chromium supplied by `@sparticuz/chromium`. Install the appropriate native Chromium libraries for your Linux distribution. The renderer uses Playwright with the listed Chromium package.

From the repository root:

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r tools/requirements.txt
npm --prefix tools install
python tools/check_release.py
bash tools/build_pdf.sh
```

The pipeline prepares a print document, produces HTML print chunks, maps physical page numbers, regenerates the contents pages, merges the chunks and recalibrates the ECG images. The PDF and verification files are created under `build/`. To use another output directory, pass its path as the first argument to `tools/build_pdf.sh`.

```bash
python tools/verify_pdf.py build/Paramedic_Textbook_HE.pdf build/verification --images
```

The verifier checks named destinations, links, printed contents numbers, text character and symbol counts, page geometry and exact image pixels. Review the generated JSON and inspect high-risk medical expressions and changed page layouts before releasing an edited edition. The current verified publication is available as the release PDF. Different browser or font versions may alter pagination and the PDF byte hash.

To verify the unmodified current draft source and a downloaded PDF against the recorded release hashes:

```bash
python tools/check_release.py --pdf /path/to/Paramedic_Textbook_HE_Draft_0.03_Israeli_ALS.pdf
```

The draft manifest records an immutable release snapshot. Update it for a new accepted release, after relevant medical, editorial and publication checks. During ordinary manuscript editing the build can run without the frozen-source check.
