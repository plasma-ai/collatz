"""Planted producer controls, including the two labeled primitive exceptions.

These are author checks. The independent checker owns its own isolated
validator calls and test module. No constants/forcing/slice bypass is exposed
by any production command here.
"""

import argparse
from copy import deepcopy
from fractions import Fraction
from pathlib import Path
import signal
import sys
import unittest

from produce import construct, encoded
from util.arithmetic import (
    budget_passes, first_member, forced_prefix, load_context, occupancy, recompute,
    sort_objects, update_totals,
)
from util.controls import TARGETS, fixtures
from util.validate import (
    Support, ValidationFailure, load_manifest, supports_overlap, validate,
    validate_depth, validate_dip_endpoint,
)


HERE = Path(__file__).resolve().parent


class ProducerControls(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.context = load_context()
        cls.good = load_manifest(HERE.parent / 'assets/producer_2e50.json')
        cls.generated = fixtures(cls.context, cls.good)

    def test_valid_production_fixture(self):
        self.assertEqual(validate(self.good, self.context)['accept'], 'ACCEPT COMPLETE')
        for name in ('valid', 'valid_clipped_split'):
            stored = load_manifest(HERE / 'assets' / f'{name}.json')
            self.assertEqual(stored, self.generated[name])
            self.assertEqual(validate(stored, self.context)['accept'], 'ACCEPT COMPLETE')

    def test_planted_production_faults_reject_first_at_target(self):
        for name, target in TARGETS.items():
            with self.subTest(control=name):
                stored = load_manifest(HERE / 'assets' / f'{name}.json')
                self.assertEqual(stored, self.generated[name])
                with self.assertRaises(ValidationFailure) as result:
                    validate(stored, self.context)
                self.assertEqual(result.exception.stage, target)
                self.assertEqual(result.exception.exit_code, 1)
                if name == 'budget_depth_3001':
                    self.assertIn('n <= 3000 (cap)', result.exception.reason)
                print(f'CONTROL {name}: {result.exception}')

    def test_underforced_prefix_is_exactly_one_bit_short(self):
        stored = load_manifest(HERE / 'assets/underforced_prefix.json')
        deficient = []
        for obj in stored['budget']:
            data = recompute(int(obj['a']), len(obj['word']))
            self.assertEqual(data.word, tuple(obj['word']))
            if obj['m'] < data.c + 1:
                deficient.append((obj, data))
        self.assertEqual(len(deficient), 1)
        obj, data = deficient[0]
        self.assertEqual(obj['m'], data.c)
        original = next(good for good in self.good['budget']
                        if good['word'] == obj['word']
                        and good['lower_exclusive'] == obj['lower_exclusive']
                        and good['upper_inclusive'] == obj['upper_inclusive']
                        and int(good['a']) % (1 << obj['m']) == int(obj['a']))
        self.assertEqual(original['m'], obj['m'] + 1)
        support = Support(int(obj['a']), obj['m'], int(obj['lower_exclusive']),
                          int(obj['upper_inclusive']), 'exact one-bit gap')
        self.assertEqual(int(obj['occupancy']), support.occupancy())
        self.assertGreaterEqual(support.occupancy(), 2)
        first, second = support.first(), support.first() + (1 << support.m)
        self.assertLessEqual(second, support.upper)
        self.assertEqual(recompute(first, len(data.word)).word, data.word)
        self.assertNotEqual(recompute(second, len(data.word)).word, data.word)
        with self.assertRaises(ValidationFailure) as result:
            validate(stored, self.context)
        self.assertEqual(result.exception.stage, 3)
        self.assertEqual(result.exception.reason, 'm < c_n + 1')

    def test_primitive_exception_dip_endpoint_direction(self):
        support = Support(1, 3, 0, 9, 'primitive exception DIP')
        data = recompute(1, 1)
        self.assertEqual(data.word, (2,))
        self.assertEqual((data.R, data.W), (1, 2))
        self.assertEqual(support.occupancy(), 2)
        self.assertEqual((support.first(), support.last()), (1, 9))
        self.assertGreater(support.last() * ((1 << data.c) - data.power3), data.R)
        with self.assertRaises(ValidationFailure) as result:
            validate_dip_endpoint(support, data)
        self.assertEqual(result.exception.stage, 4)
        self.assertIn('smallest member', result.exception.reason)

    def test_primitive_exception_budget_depth_names_both_bounds(self):
        # A tiny K makes K-171 cross the unchanged production cap. A second
        # isolated call also checks the exact production-size K-171.
        for K, cap in ((3200, 3000), (self.context.K, 3000)):
            with self.subTest(K=K):
                with self.assertRaises(ValidationFailure) as result:
                    validate_depth('budget', K - 171, K, 'primitive exception depth', cap=cap)
                self.assertEqual(result.exception.stage, 4)
                self.assertIn(f'n <= {cap} (cap)', result.exception.reason)
                self.assertIn('n <= K - 172', result.exception.reason)

    def test_forced_words_replayed_at_both_supported_endpoints(self):
        for obj in self.good['budget']:
            a, m = int(obj['a']), obj['m']
            left, right = int(obj['lower_exclusive']), int(obj['upper_inclusive'])
            prefix = forced_prefix(a, m)
            self.assertGreaterEqual(len(prefix.word), len(obj['word']))
            first = first_member(a, m, left)
            last = a + ((right - a) // (1 << m)) * (1 << m)
            for x in (first, last):
                self.assertEqual(recompute(x, len(obj['word'])).word, tuple(obj['word']))

    def test_endpoint_counting_and_compatible_disjoint_supports(self):
        for obj in self.good['budget']:
            a, m = int(obj['a']), obj['m']
            left, right = int(obj['lower_exclusive']), int(obj['upper_inclusive'])
            first = first_member(a, m, left)
            members = list(range(first, right + 1, 1 << m))
            self.assertEqual(occupancy(a, m, left, right), len(members))
            self.assertEqual(occupancy(a, m, right, left), 0)
            self.assertEqual(occupancy(a, m, first - 1, first), 1)
            self.assertEqual(occupancy(a, m, first, first), 0)
            self.assertFalse(supports_overlap(Support(a, m, left, first, 'left'),
                                              Support(a, m, first, right, 'right')))

    def test_budget_debt_cannot_be_replaced_by_affine_offset(self):
        distinguished = 0
        for obj in self.generated['budget_largest_endpoint']['budget']:
            data = recompute(int(obj['a']), len(obj['word']))
            support = Support(int(obj['a']), obj['m'], int(obj['lower_exclusive']),
                              int(obj['upper_inclusive']), 'budget')
            if not budget_passes(support.last(), len(data.word), data.c, data.W,
                                  data.power3, self.context.T220):
                self.assertTrue(budget_passes(support.last(), len(data.word), data.c, data.R,
                                             data.power3, self.context.T220))
                distinguished += 1
        self.assertGreater(distinguished, 0)

    def test_class_and_depth_caps_leave_valid_partial_partitions(self):
        for cap in (0, 1, 20):
            with self.subTest(class_limit=cap):
                partial, report = construct(self.context, 50, class_limit=cap)
                residual = int(partial['totals']['residual'])
                self.assertGreater(residual, 0)
                self.assertLessEqual(report['examined_nonempty_classes'], cap)
                self.assertEqual(validate(partial, self.context)['accept'],
                                 f'ACCEPT PARTIAL residual={residual}')
        partial, _ = construct(self.context, 50, depth_cap=1)
        self.assertEqual(partial['totals']['residual'], '332')
        self.assertEqual(validate(partial, self.context)['accept'], 'ACCEPT PARTIAL residual=332')

    def test_alpha_annotation_preserves_residual_and_exact_band_coverage(self):
        partial = deepcopy(self.good)
        obj = partial['budget'].pop(0)
        obj['alpha'] = {'nu': 1, 'bands': [{'r': 39, 'occupancy': '13'}]}
        partial['residual'] = [obj]
        sort_objects(partial)
        update_totals(partial)
        data = recompute(int(obj['a']), len(obj['word']))
        crossings = [(j, letter - 1) for j, letter in enumerate(data.word, 1) if letter > 1]
        j, delta = crossings[0]
        alpha = ((1 << delta) - 1) * Fraction(2, 3)**(j - 39)
        self.assertGreater(alpha, 1)
        self.assertEqual(partial['totals']['alpha_annotated'], '13')
        self.assertEqual(partial['totals']['residual'], '13')
        self.assertFalse(partial['conclusion']['unconditional_exclusion'])
        self.assertEqual(validate(partial, self.context)['accept'], 'ACCEPT PARTIAL residual=13')
        alternatives = ([], [{'r': 39, 'occupancy': '14'}],
                        [{'r': 39, 'occupancy': '13'}, {'r': 39, 'occupancy': '13'}],
                        [{'r': 39, 'occupancy': '13'}, {'r': 200, 'occupancy': '0'}])
        for bands in alternatives:
            with self.subTest(bands=bands):
                bad = deepcopy(partial)
                bad['residual'][0]['alpha']['bands'] = bands
                with self.assertRaises(ValidationFailure) as result:
                    validate(bad, self.context)
                self.assertEqual(result.exception.stage, 4)

    def test_format_constants_and_empty_support_fail_closed(self):
        bad = deepcopy(self.good)
        bad['budget'][0]['m'] = True
        with self.assertRaises(ValidationFailure) as result:
            validate(bad, self.context)
        self.assertEqual((result.exception.stage, result.exception.exit_code), (1, 2))
        bad = deepcopy(self.good)
        bad['constants']['T220'] = str(int(bad['constants']['T220']) + 1)
        with self.assertRaises(ValidationFailure) as result:
            validate(bad, self.context)
        self.assertEqual(result.exception.stage, 2)
        bad = deepcopy(self.good)
        obj = bad['budget'][0]
        x = first_member(int(obj['a']), obj['m'], int(obj['lower_exclusive']))
        obj['lower_exclusive'], obj['upper_inclusive'] = str(x), str(x + 1)
        obj['occupancy'] = '0'
        with self.assertRaises(ValidationFailure) as result:
            validate(bad, self.context)
        self.assertEqual(result.exception.stage, 4)


def run_tests():
    suite = unittest.defaultTestLoader.loadTestsFromTestCase(ProducerControls)
    return unittest.TextTestRunner(verbosity=2).run(suite).wasSuccessful()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--write-fixtures', action='store_true',
                        help='regenerate complete controls under producer/assets before testing')
    args = parser.parse_args()
    signal.alarm(1100)
    if args.write_fixtures:
        context = load_context()
        good = load_manifest(HERE.parent / 'assets/producer_2e50.json')
        validate(good, context)
        destination = HERE / 'assets'
        destination.mkdir(parents=True, exist_ok=True)
        for name, manifest in fixtures(context, good).items():
            (destination / f'{name}.json').write_bytes(encoded(manifest))
    return 0 if run_tests() else 1


if __name__ == '__main__':
    sys.exit(main())
