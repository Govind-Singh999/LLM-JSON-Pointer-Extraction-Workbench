import json, subprocess, sys, tempfile, unittest
from pathlib import Path
from main import analyze

class ProjectTests(unittest.TestCase):
    def test_result_01(self):
        self.assertEqual(analyze({'document': {'a': [1, None]}, 'pointers': ['/a/1', '/a/2']}), {'results': [{'pointer': '/a/1', 'found': True, 'value': None}, {'pointer': '/a/2', 'found': False}]})

    def test_result_02(self):
        self.assertEqual(analyze({'document': {'a/b': {'~': 3}}, 'pointers': ['/a~1b/~0']}), {'results': [{'pointer': '/a~1b/~0', 'found': True, 'value': 3}]})

    def test_result_03(self):
        self.assertEqual(analyze({'document': [1], 'pointers': ['']}), {'results': [{'pointer': '', 'found': True, 'value': [1]}]})

    def test_result_04(self):
        self.assertEqual(analyze({'document': [1], 'pointers': ['/00', '/-']}), {'results': [{'pointer': '/00', 'found': False}, {'pointer': '/-', 'found': False}]})

    def test_result_05(self):
        self.assertEqual(analyze({'document': {'': 7}, 'pointers': ['/']}), {'results': [{'pointer': '/', 'found': True, 'value': 7}]})

    def test_result_06(self):
        self.assertEqual(analyze({'document': 5, 'pointers': ['/a']}), {'results': [{'pointer': '/a', 'found': False}]})

    def test_invalid_01(self):
        with self.assertRaises(ValueError): analyze({'document': {}, 'pointers': ['a']})

    def test_invalid_02(self):
        with self.assertRaises(ValueError): analyze({'document': {}, 'pointers': ['/missing/~2']})

    def test_invalid_03(self):
        with self.assertRaises(ValueError): analyze({'document': {}, 'pointers': [1]})

    def test_cli_demo(self):
        run=subprocess.run([sys.executable,'main.py','examples/input.json'],capture_output=True,text=True,check=True)
        self.assertEqual(json.loads(run.stdout),json.loads(Path('examples/output.json').read_text()))

    def test_cli_invalid_json(self):
        with tempfile.TemporaryDirectory() as tmp:
            path=Path(tmp)/'bad.json'; path.write_text('{')
            run=subprocess.run([sys.executable,'main.py',str(path)],capture_output=True,text=True)
            self.assertEqual(run.returncode,2)

    def test_duplicate_json_key(self):
        from main import parse_json
        with self.assertRaises(ValueError): parse_json('{"a":1,"a":2}')

    def test_repeated_root_output_bound(self):
        with self.assertRaisesRegex(ValueError,'output too large'):
            analyze({'document':'x'*50000,'pointers':['']*100})
