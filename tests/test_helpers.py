import hashlib
import importlib.util
import json
from pathlib import Path
import struct
import tempfile
import unittest

SCRIPTS = Path(__file__).resolve().parents[1] / 'skills/rea-analysis/scripts'
def load(name):
    spec = importlib.util.spec_from_file_location(name, (SCRIPTS if name != 'pe_trace' else SCRIPTS.parent / 'references/languages/visual-basic-6') / (name+'.py'))
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod

extract = load('extract_rea').extract
pe = load('pe_trace')

class EvidenceTests(unittest.TestCase):
    def test_inline(self):
        with tempfile.TemporaryDirectory() as d:
            p = Path(d)/'a.json'
            p.write_text(json.dumps({'evidence_id':'ev_test','normalized_result':'return 60;'}))
            self.assertEqual(extract(p), 'return 60;')

    def test_retained(self):
        with tempfile.TemporaryDirectory() as d:
            root=Path(d); cache=root/'cache'; cache.mkdir()
            record=cache/'e.json'; record.write_text(json.dumps({'record':{'evidence_id':'ev_test','normalized_result':'code'}}))
            p=root/'summary.json'
            data={'summary':{'normalized_result':{'parent_evidence_id':'ev_test'}},'evidence_bundle':{'path':str(record),'record_sha256':hashlib.sha256(record.read_bytes()).hexdigest()}}
            p.write_text(json.dumps(data))
            self.assertEqual(extract(p,cache),'code')
            with self.assertRaises(ValueError): extract(p)
            with self.assertRaises(ValueError): extract(p,cache/'e.json')
            data['summary']['normalized_result']['parent_evidence_id']='wrong'; p.write_text(json.dumps(data))
            with self.assertRaises(ValueError): extract(p,cache)
            data['summary']['normalized_result']['parent_evidence_id']='ev_test'; data['evidence_bundle']['record_sha256']='wrong'; p.write_text(json.dumps(data))
            with self.assertRaises(ValueError): extract(p,cache)

    def test_ambiguous(self):
        with tempfile.TemporaryDirectory() as d:
            p=Path(d)/'a.json'; p.write_text(json.dumps({'a':{'normalized_result':'one'},'b':{'normalized_result':'two'}}))
            with self.assertRaises(ValueError): extract(p)

class PatternTests(unittest.TestCase):
    def test_relative_branches(self):
        code=b'\xe8'+struct.pack('<i', 0x20-5)+b'\xe9'+struct.pack('<i', 0x20-10)
        r=pe.relative_branches(code,0x1000,{0x1020})
        self.assertEqual([x['kind'] for x in r[0x1020]],['CALL','JMP'])

    def test_thunk(self):
        raw=bytes.fromhex('a1 00 10 40 00 85 c0 74 02 ff e0 68 00 20 40 00 b8 00 30 40 00 ff d0 ff e0')
        m=pe.THUNK.search(raw)
        self.assertIsNotNone(m)
        self.assertEqual(pe.u32(m.group(2)),0x402000)

if __name__=='__main__': unittest.main()
