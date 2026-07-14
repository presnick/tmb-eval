#!/usr/bin/env bash
#
# Regenerate PRE-REGISTRATION.pdf from PRE-REGISTRATION.md (the OSF-upload artifact).
#
# Requires:
#   - pandoc (tested with 3.9)
#   - a TeX distribution providing xelatex (e.g. MacTeX / TeX Live)
#
# Fonts (macOS system fonts; substitute equivalents on other platforms and in
# pdf-header.tex):
#   - "STIX Two Text"   body text — a scientific serif WITH real bold/italic faces
#   - "Arial Unicode MS" fallback for the few math/arrow glyphs (→ √ ∝ ≈ ≤ ≥ ≳)
#                        that STIX Two Text's *text* face lacks; mapped in pdf-header.tex
#   - "Menlo"           monospace (code spans / fenced blocks)
#
# Usage:  ./build-prereg-pdf.sh
set -euo pipefail
here="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

pandoc "$here/PRE-REGISTRATION.md" \
  -o "$here/PRE-REGISTRATION.pdf" \
  --pdf-engine=xelatex \
  --toc --toc-depth=3 \
  -V mainfont="STIX Two Text" \
  -V monofont="Menlo" \
  -V geometry:margin=1in \
  -V fontsize=11pt \
  -V colorlinks=true -V linkcolor=RoyalBlue -V urlcolor=RoyalBlue \
  --include-in-header="$here/pdf-header.tex"

echo "wrote $here/PRE-REGISTRATION.pdf"
