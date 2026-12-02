import runpy
import unittest
from pathlib import Path


STUDY = Path(__file__).resolve().parents[1] / 'studies' / 'input-boundaries' / 'reproduce.py'


class InputBoundaryTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.study = runpy.run_path(str(STUDY))

    def test_readers_agree_on_row_aligned_input(self):
        results = self.study['reproduce']()['row_aligned']
        self.assertTrue(all(result['all_records_match'] for result in results.values()))

    def test_identical_records_can_hide_eager_consumption(self):
        results = self.study['reproduce']()['multiline']
        self.assertTrue(results['standard']['all_records_match'])
        self.assertTrue(results['eager']['all_records_match'])
        self.assertEqual(results['standard']['lines_before_first_record'], 2)
        self.assertEqual(results['eager']['lines_before_first_record'], 1002)
        self.assertFalse(results['line_reset']['all_records_match'])
        self.assertTrue(results['line_reset']['parse_error'])

    def test_malformed_csv_remains_an_error(self):
        measure = self.study['measure']
        result = measure(self.study['standard'], ['oak,"unfinished\n'], [])
        self.assertFalse(result['all_records_match'])
        self.assertIsNone(result['lines_before_first_record'])
        self.assertTrue(result['parse_error'])

    def test_no_output_is_distinct_from_a_parse_error(self):
        result = self.study['measure'](lambda lines: iter(()), ['oak,ready'], [['oak', 'ready']])
        self.assertFalse(result['all_records_match'])
        self.assertIsNone(result['lines_before_first_record'])
        self.assertFalse(result['parse_error'])
