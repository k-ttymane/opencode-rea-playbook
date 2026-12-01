#!/usr/bin/env bash
set -euo pipefail
if [[ $# != 1 ]]; then echo "Usage: $0 CASE_DIRECTORY" >&2; exit 2; fi
base=$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")/.." && pwd)
mkdir -p -- "$1"/{target,evidence,reports}
for f in STATUS.md INVESTIGATION-CHECKPOINT.md DEVELOPER-HANDOFF.md; do
  if [[ ! -e "$1/reports/$f" && ! -L "$1/reports/$f" ]]; then cp -- "$base/templates/$f" "$1/reports/$f"; fi
done
printf 'Case initialized: %s\nCopy authorized targets to target/; keep originals elsewhere.\n' "$1"
