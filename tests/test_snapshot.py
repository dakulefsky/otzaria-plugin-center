import io
import json
import tempfile
import unittest
from pathlib import Path
from urllib.error import HTTPError
from tools.snapshot import main

class SnapshotTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.path = Path(self.tmp.name) / 'downloads.json'
        self.path.write_text('{"snapshots":{}}')
    def run_catalog(self, catalog, day='2026-12-24'):
        return main(self.path, lambda *a, **kw: io.StringIO(json.dumps(catalog)), day)
    def test_valid_counts_only(self):
        self.run_catalog([{'id':'ok','downloadCount':12}, {'id':'bool','downloadCount':True}, {'id':'negative','downloadCount':-1}, None])
        data = json.loads(self.path.read_text())
        self.assertEqual(data['snapshots']['2026-12-24'], {'ok':12})
        self.assertEqual(data['firstSeen'], {'ok':'2026-12-24'})
    def test_numeric_ids(self):
        self.run_catalog([{'id':123,'downloadCount':12}, {'id':0,'downloadCount':5}, {'id':True,'downloadCount':8}])
        data = json.loads(self.path.read_text())
        self.assertEqual(data['snapshots']['2026-12-24'], {'123':12,'0':5})
    def test_saved_day_no_network(self):
        self.run_catalog([{'id':'ok','downloadCount':12}])
        def fail(*a, **kw):
            self.fail('unexpected network call')
        self.assertEqual(main(self.path, fail, '2026-12-24'), 'already saved')
    def test_closed_preserves_history(self):
        before = self.path.read_bytes()
        def closed(*a, **kw):
            raise HTTPError('https://otzaria.org',503,'closed',None,None)
        self.assertIn('skipped',main(self.path,closed,'2026-12-24'))
        self.assertEqual(self.path.read_bytes(),before)
    def test_invalid_catalog_preserves_history(self):
        before = self.path.read_bytes()
        with self.assertRaises(ValueError):
            self.run_catalog({'error':'invalid'})
        self.assertEqual(self.path.read_bytes(),before)
    def test_empty_counts_preserve_history(self):
        before = self.path.read_bytes()
        with self.assertRaises(SystemExit):
            self.run_catalog([])
        self.assertEqual(self.path.read_bytes(),before)

if __name__ == '__main__':
    unittest.main()
