#!/usr/bin/env bash
# Generate the full illustrated PDF with global navigation and calibrated ECG grids.
set -euo pipefail
root=$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")/.." && pwd)
cd "$root"
python_bin=${PYTHON:-python3}
node_bin=${NODE:-node}
output_dir=${1:-build}
mkdir -p "$output_dir"
output_dir=$(cd "$output_dir" && pwd)
export TMPDIR="$output_dir/tmp"
mkdir -p "$TMPDIR"
"$python_bin" tools/build_publication.py --output "$output_dir/textbook.odt"
"$python_bin" tools/html_publication.py "$output_dir/textbook.odt" "$output_dir/html"
"$node_bin" tools/render_chunks.mjs "$output_dir/html" "$output_dir/chunks"
"$python_bin" tools/merge_printed_pdf.py "$output_dir/html/structure.json" "$output_dir/chunks" --map "$output_dir/html/page_map.json"
"$python_bin" tools/html_publication.py "$output_dir/textbook.odt" "$output_dir/html" --only front --page-map "$output_dir/html/page_map.json"
"$node_bin" tools/render_chunks.mjs "$output_dir/html" "$output_dir/chunks" front
"$python_bin" tools/merge_printed_pdf.py "$output_dir/html/structure.json" "$output_dir/chunks" --counts "$output_dir/html/page_map.counts.json" --calibrate-ecg --output "$output_dir/Paramedic_Textbook_HE.pdf"
"$python_bin" tools/verify_pdf.py "$output_dir/Paramedic_Textbook_HE.pdf" "$output_dir/verification" --images
