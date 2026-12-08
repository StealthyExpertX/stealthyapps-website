#!/usr/bin/env bash
# Decode binary site assets that are stored as base64 text in asset-src/.
# Why: the GitHub connector used for automated pushes can only write text files,
# so images, fonts and icons are committed as base64 and decoded here at deploy time
# (called from .github/workflows/pages.yml before the Pages artifact is uploaded).
#   asset-src/<name>.tar.b64       -> tar archive of repo-relative paths, extracted at the repo root
#   asset-src/<real/path>.b64      -> single file decoded to <real/path>
set -euo pipefail
cd "$(dirname "$0")/../.."
[ -d asset-src ] || exit 0
count=0
# Bundles first, then single files, so a single-file .b64 can override a path from a bundle.
while IFS= read -r -d '' f; do
  base64 -d "$f" | tar -x --no-same-owner -f -
  count=$((count + 1))
done < <(find asset-src -type f -name '*.tar.b64' -print0 | sort -z)
while IFS= read -r -d '' f; do
  rel="${f#asset-src/}"; out="${rel%.b64}"
  mkdir -p "$(dirname "$out")"
  base64 -d "$f" > "$out"
  count=$((count + 1))
done < <(find asset-src -type f -name '*.b64' ! -name '*.tar.b64' -print0 | sort -z)
echo "Decoded $count asset files"
rm -rf asset-src
