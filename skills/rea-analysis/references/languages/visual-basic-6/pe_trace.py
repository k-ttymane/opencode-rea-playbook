#!/usr/bin/env python3
"""Read-only PE32 x86 address mapper and heuristic classic VB API thunk scanner."""
import argparse
import json
import re
import struct
from pathlib import Path


def u32(data, offset=0):
    return struct.unpack_from('<I', data, offset)[0]


# One observed native VB6 declaration stub variant. Not a complete signature set.
THUNK = re.compile(rb'\xa1(.{4})(?:\x0b\xc0|\x85\xc0)\x74\x02\xff\xe0\x68(.{4})\xb8(.{4})\xff\xd0\xff\xe0', re.DOTALL)


def relative_branches(code, base, destinations):
    result = {v: [] for v in destinations}
    for i in range(max(0, len(code) - 4)):
        if code[i] not in (0xe8, 0xe9):
            continue
        va = base + i
        target = va + 5 + struct.unpack_from('<i', code, i + 1)[0]
        if target in result:
            result[target].append({'va': hex(va), 'kind': 'CALL' if code[i] == 0xe8 else 'JMP'})
    return result


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('target', type=Path)
    p.add_argument('--offset', action='append', type=lambda x: int(x, 0), default=[])
    p.add_argument('--api', action='append', default=[], help='Limit thunk results to these API names; repeatable')
    a = p.parse_args()
    try:
        import pefile
    except ImportError:
        p.exit(1, 'Install the optional pefile dependency in a local virtual environment first.\n')
    import hashlib
    raw = a.target.read_bytes()
    pe = pefile.PE(data=raw)
    try:
        base = pe.OPTIONAL_HEADER.ImageBase
        if pe.FILE_HEADER.Machine != 0x14c or pe.OPTIONAL_HEADER.Magic != 0x10b:
            p.error('This scanner supports PE32 x86 only')
        def read(va, size):
            if va < base:
                raise ValueError('invalid VA')
            return pe.get_data(va-base, size)
        def string(va):
            b = read(va, 256)
            if b'\0' not in b:
                raise ValueError('unterminated string')
            s = b.split(b'\0', 1)[0].decode('ascii')
            if not s or any(ord(c) < 32 or ord(c) > 126 for c in s):
                raise ValueError('invalid string')
            return s
        mapping = []
        for offset in a.offset:
            sec = pe.get_section_by_offset(offset)
            if offset < 0 or offset >= len(raw) or sec is None:
                mapping.append({'file_offset': hex(offset), 'error': 'not in a mapped section'})
                continue
            rva = pe.get_rva_from_offset(offset)
            if pe.get_offset_from_rva(rva) != offset or rva-sec.VirtualAddress >= (sec.Misc_VirtualSize or sec.SizeOfRawData):
                mapping.append({'file_offset': hex(offset), 'error': 'not verified as mapped bytes'})
                continue
            mapping.append({'file_offset': hex(offset), 'rva': hex(rva), 'va': hex(base+rva), 'section': sec.Name.rstrip(b'\0').decode('ascii', 'replace')})
        sections = [(base+s.VirtualAddress, s.get_data()[:s.Misc_VirtualSize or s.SizeOfRawData]) for s in pe.sections if s.Characteristics & 0x20000000]
        thunks = {}
        for start, code in sections:
            for m in THUNK.finditer(code):
                desc = u32(m.group(2))
                try:
                    dllptr, apiptr = struct.unpack('<II', read(desc, 8))
                    dll, api = string(dllptr), string(apiptr)
                except (ValueError, UnicodeError, struct.error, pefile.PEFormatError):
                    continue
                if a.api and api.casefold() not in {s.casefold() for s in a.api}:
                    continue
                va = start+m.start()
                thunks[va] = {'dll': dll, 'api': api, 'thunk_va': hex(va), 'descriptor_va': hex(desc), 'name_va': hex(apiptr), 'branch_candidates': []}
        for start, code in sections:
            for va, refs in relative_branches(code, start, thunks).items():
                thunks[va]['branch_candidates'].extend(refs)
        iat = {i.address: (d.dll.decode('ascii', 'replace'), i.name.decode('ascii', 'replace') if i.name else f'ordinal:{i.ordinal}') for d in getattr(pe, 'DIRECTORY_ENTRY_IMPORT', []) for i in d.imports}
        stubs = []
        for start, code in sections:
            for m in re.finditer(rb'\xff\x25(.{4})', code, re.DOTALL):
                dest = u32(m.group(1))
                if dest in iat:
                    dll, name = iat[dest]
                    stubs.append({'va': hex(start+m.start()), 'dll': dll, 'import': name})
        print(json.dumps({'target': str(a.target), 'sha256': hashlib.sha256(raw).hexdigest(), 'image_base': hex(base), 'offset_mappings': mapping, 'vb6_thunk_candidates': list(thunks.values()), 'import_jump_candidates': stubs, 'limitations': ['Heuristic raw byte scan; validate instruction boundaries and executable control flow.', 'One thunk variant only; indirect references and other patterns may be missed.', 'A missing match does not establish absence.']}, indent=2))
    finally:
        pe.close()


if __name__ == '__main__':
    main()
