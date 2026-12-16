import math
import unittest
from compare import summarize, round_stats


def synthetic_report():
    return {'schema': 1, 'config': {'synthetic': True}, 'samples': [
        {'bitrateMbps': 20, 'loss': .01, 'queueDepth': 1,
         'pendingMs': i, 'dropped': i, 'lost': 0} for i in range(60)]}


class BenchmarkTests(unittest.TestCase):
    def test_percentiles(self):
        stats = summarize(synthetic_report())
        self.assertEqual(stats['pending_p95'], 56)
        self.assertEqual(stats['distribution']['pendingMs']['p99'], 59)
        self.assertEqual(stats['distribution']['pendingMs']['median'], 29.5)
        self.assertEqual(stats['drop_delta'], 59)
        self.assertEqual(stats['loss'], 1)

    def test_invalid_values(self):
        for value in (math.nan, math.inf, -1, True, '2'):
            report = synthetic_report()
            report['samples'][0]['pendingMs'] = value
            with self.subTest(value=value), self.assertRaises(ValueError):
                summarize(report)

    def test_short_report(self):
        report = synthetic_report()
        report['samples'].pop()
        with self.assertRaises(ValueError):
            summarize(report)

    def test_counter_reset(self):
        report = synthetic_report()
        report['samples'][-1]['dropped'] = 0
        self.assertIsNone(summarize(report)['drop_delta'])

    def test_nested_rounding(self):
        self.assertEqual(round_stats({'a': {'b': 1.23456}, 'c': None}), {'a': {'b': 1.235}, 'c': None})

    def test_wrong_schema(self):
        report = synthetic_report()
        report['schema'] = 2
        with self.assertRaises(ValueError):
            summarize(report)
