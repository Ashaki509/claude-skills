#!/usr/bin/env bash
# Rebuild one upload-ready ZIP per skill in zips/.
# Each ZIP holds the skill folder at its top level, which is what Claude expects.
set -euo pipefail
cd "$(dirname "$0")/.."
rm -rf zips
mkdir -p zips
for dir in skills/*/; do
  name="$(basename "$dir")"
  (cd skills && zip -qrX "../zips/$name.zip" "$name")
done
ls zips
