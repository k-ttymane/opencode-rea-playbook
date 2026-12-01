#!/usr/bin/env python3
"""Extract text from an inline REA result or a retained evidence bundle."""
import argparse
import hashlib
import json
from pathlib import Path


def extract(source, cache_root=None):
    data = json.loads(Path(source).read_text(encoding='utf-8'))
    if not isinstance(data, dict):
        raise ValueError('Expected a JSON object')
    parent = None
    bundle = data.get('evidence_bundle')
    if isinstance(bundle, dict) and bundle.get('path'):
        if not cache_root:
            raise ValueError('Retained evidence requires an explicit --cache-root')
        root = Path(cache_root).resolve(strict=True)
        path = Path(bundle['path']).resolve(strict=True)
        if not root.is_dir() or not path.is_relative_to(root) or not path.is_file():
            raise ValueError('Retained file is outside the approved cache root')
        parent = data.get('summary', {}).get('normalized_result', {}).get('parent_evidence_id')
        raw = path.read_bytes()
        expected_hash = bundle.get('record_sha256')
        if expected_hash and hashlib.sha256(raw).hexdigest() != expected_hash:
            raise ValueError('Retained record hash mismatch')
        data = json.loads(raw)
    matches = []
    def visit(obj):
        if isinstance(obj, dict):
            value = obj.get('normalized_result')
            if isinstance(value, str) and value.strip():
                matches.append((obj.get('evidence_id'), value))
            for v in obj.values():
                if isinstance(v, (dict, list)):
                    visit(v)
        elif isinstance(obj, list):
            for v in obj:
                visit(v)
    visit(data)
    if parent:
        matches = [m for m in matches if m[0] == parent]
    if len(matches) != 1:
        raise ValueError(f'Expected one matching text result; found {len(matches)}. Inspect raw JSON.')
    return matches[0][1]


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('source', type=Path)
    p.add_argument('--cache-root', type=Path)
    p.add_argument('-o', '--output', type=Path, required=True)
    args = p.parse_args()
    try:
        result = extract(args.source, args.cache_root)
        # Exclusive create: do not overwrite an existing result.
        with args.output.open('x', encoding='utf-8') as f:
            f.write(result.rstrip('\n') + '\n')
    except (OSError, ValueError, TypeError, AttributeError) as e:
        p.exit(1, f'Extraction failed: {e}\n')


if __name__ == '__main__':
    main()
