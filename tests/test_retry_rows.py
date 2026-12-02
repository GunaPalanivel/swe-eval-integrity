import runpy
import unittest
from pathlib import Path


STUDY = Path(__file__).resolve().parents[1] / 'studies' / 'retry-rows' / 'reproduce.py'


class RetryRowTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.study = runpy.run_path(str(STUDY))

    def test_rows_and_selected_cases_have_different_denominators(self):
        result = self.study['reproduce']()
        self.assertEqual(result['raw_rows'], {'passed': 2, 'total': 7})
        self.assertEqual(result['selected_cases'], {'passed': 2, 'total': 4})

    def test_attempt_number_decides_selection(self):
        select = self.study['terminal_cases']
        self.assertEqual(select({'lark'}, [('lark', 2, False), ('lark', 1, True)]),
                         {'lark': (2, False)})

    def test_rejects_missing_unknown_and_duplicate_attempts(self):
        select = self.study['terminal_cases']
        for rows, reason in (([], 'missing'),
                             ([('finch', 1, True)], 'unknown'),
                             ([('lark', 1, True), ('lark', 1, False)], 'duplicate')):
            with self.subTest(reason=reason), self.assertRaisesRegex(ValueError, reason):
                select({'lark'}, rows)
