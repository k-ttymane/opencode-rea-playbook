#!/usr/bin/env bash
set -euo pipefail
src=$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)
dest=${OPENCODE_CONFIG_DIR:-${XDG_CONFIG_HOME:-$HOME/.config}/opencode}
mode=install
case "${1:-}" in
  '') ;;
  --dry-run) mode=dry ;;
  *) echo "Usage: $0 [--dry-run]" >&2; exit 2 ;;
esac
stamp=$(date -u +%Y%m%dT%H%M%SZ)-$$
backup="$dest/.playbook-backups/$stamp"
# Only manage explicitly listed files; never touch provider/MCP configuration.
mapfile -t files < <(cd "$src" && { printf '%s\n' AGENTS.md agents/reverse-engineer.md; find skills/rea-analysis skills/engineering-workflow -type f ! -path '*/__pycache__/*' ! -name '*.pyc' | sort; })
for rel in "${files[@]}"; do
  out="$dest/$rel"
  # Avoid modifying external files via symlink destinations or parent directories.
  p="$out"
  while [[ "$p" != "$dest" && "$p" != / && "$p" != . ]]; do
    if [[ -L "$p" ]]; then echo "Refusing symlink path: $p" >&2; exit 1; fi
    p=$(dirname -- "$p")
  done
  if [[ -L "$dest" ]]; then echo "Refusing symlink config root: $dest" >&2; exit 1; fi
  if [[ -e "$out" && ! -f "$out" ]]; then echo "Not a regular file: $out" >&2; exit 1; fi
  if [[ -f "$out" ]] && cmp -s "$src/$rel" "$out"; then echo "Unchanged: $out"; continue; fi
  if [[ -f "$out" ]]; then
    echo "Backup: $out -> $backup/$rel"
    if [[ "$mode" == install ]]; then mkdir -p "$(dirname -- "$backup/$rel")"; cp -p -- "$out" "$backup/$rel"; fi
  fi
  echo "Install: $out"
  if [[ "$mode" == install ]]; then mkdir -p "$(dirname -- "$out")"; cp -- "$src/$rel" "$out"; fi
done
printf '\nConfiguration: %s\nBackup (if files replaced): %s\nRestart OpenCode after installing.\n' "$dest" "$backup"
