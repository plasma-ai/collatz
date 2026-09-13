"""Author controls for h55 arithmetic, cap preservation and fail-closed interfaces.

The in-memory h55 rejection subjects have no real input binding and cannot be
accepted as production. Positive complete-domain acceptance requires replay of
the actual retained H pair with check.py; this suite supplies no substitute.
"""

import argparse
from copy import deepcopy
from dataclasses import replace
import gzip
import hashlib
import io
import json
from pathlib import Path
import signal
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch

from util.arithmetic import ADAPTER, budget_passes, first_member, load_context, recompute
from util.h55_construct import Capacity, Node, budget_cutoff, compact, construct_h55
from util.h55_input import HashingReader, exact_equal, geometry, read_json_bytes
from util.validate import ValidationFailure, load_manifest, schema, validate


HERE = Path(__file__).resolve().parent


class H55Controls(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.context = load_context()
        cls.domain = geometry(cls.context)
        cls.binding = {'metadata_sha256': '0' * 64, 'witnesses_sha256': '0' * 64,
                       'metadata_bytes': 0, 'witnesses_bytes': 0,
                       'records': str(cls.domain.candidates)}
        cls.partial, cls.partial_stats = construct_h55(cls.context, cls.binding, class_limit=0)

    def test_exact_domain_census_and_boundary_witness(self):
        self.assertEqual((self.domain.odd, self.domain.candidates, self.domain.pinched),
                         (18014398509481984, 3841302, 18014398505640682))
        first = min(row[0] for row in self.domain.progressions)
        self.assertEqual(first - self.context.F, 87456263410090)
        self.assertEqual(len(self.domain.progressions), 24)
        self.assertEqual(self.domain.bands[0]['lo_exclusive'], '0')
        self.assertEqual(self.domain.bands[-1]['hi_inclusive'], str(1 << 55))

    def test_primitive_budget_cutoff_real_unequal_endpoints(self):
        a, m, depth = 7 * (1 << 45) - 1, 48, 45
        data = recompute(a, depth)
        self.assertEqual(data.word, (1,) * 44 + (3,))
        cutoff = budget_cutoff(data, self.context.T220)
        self.assertEqual(cutoff, 11235002092502607021412)
        lower = 11235001824896216512005
        first = first_member(a, m, lower)
        self.assertLessEqual(first, cutoff)
        self.assertGreater(first + (1 << m), cutoff)
        self.assertTrue(budget_passes(first, depth, data.c, data.W, data.power3, self.context.T220))
        self.assertFalse(budget_passes(first + (1 << m), depth, data.c, data.W,
                                       data.power3, self.context.T220))

    def test_primitive_budget_cutoff_exact_equality_is_not_exclusion(self):
        data = recompute(1, 1)
        depth = 1
        Q = data.W * (1 << 100) + ((1 << (data.c - depth)) - 1) * ((1 << 100) - 1) * (1 << (depth + 1))
        D = 3 * data.power3 * (1 << 100)
        # Isolated arithmetic constants make the rational threshold an integer.
        scale = D << 220
        cutoff = budget_cutoff(data, scale)
        self.assertEqual(cutoff, Q + D - 1)
        self.assertTrue(budget_passes(cutoff, depth, data.c, data.W, data.power3, scale))
        self.assertFalse(budget_passes(cutoff + 1, depth, data.c, data.W, data.power3, scale))

    def test_primitive_singleton_modulus_jump_preserves_clipped_member(self):
        support = Node(7, 4, 21, 25)  # {23}
        x = first_member(support.a, support.m, support.lower)
        self.assertEqual((x, support.count()), (23, 1))
        data = recompute(x, 8)
        exponent = max(support.m, data.c + 1)
        refined = Node(x % (1 << exponent), exponent, support.lower, support.upper)
        self.assertEqual(refined.count(), 1)
        self.assertEqual(first_member(refined.a, refined.m, refined.lower), x)
        self.assertEqual(recompute(refined.a, len(data.word)).word, data.word)

    def test_h55_missing_input_is_stage9_rejection_never_partial_acceptance(self):
        with self.assertRaises(ValidationFailure) as result:
            validate(self.partial, self.context)
        self.assertEqual(result.exception.stage, 9)
        self.assertIn('requires caller-supplied', result.exception.reason)

    def test_h55_binding_schema_rejects_before_input_access(self):
        cases = [('metadata_bytes', True), ('witnesses_bytes', -1), ('records', '01'),
                 ('records', 3841302), ('metadata_sha256', 'A' * 64)]
        for key, value in cases:
            with self.subTest(key=key, value=value):
                bad = deepcopy(self.partial)
                bad['input_binding'][key] = value
                with self.assertRaises(ValidationFailure) as result:
                    validate(bad, self.context, input_meta='absent.json', input_witnesses='absent.gz')
                self.assertEqual(result.exception.stage, 1)
        bad = deepcopy(self.partial)
        bad['input_binding']['extra'] = 'untrusted path'
        with self.assertRaises(ValidationFailure) as result:
            schema(bad)
        self.assertEqual(result.exception.stage, 1)

    def test_v2_height_and_alpha_rejections_have_contract_stages(self):
        bad = deepcopy(self.partial)
        bad['slice']['h'] = 54
        with self.assertRaises(ValidationFailure) as result:
            validate(bad, self.context)
        self.assertEqual(result.exception.stage, 2)
        bad = deepcopy(self.partial)
        bad['residual'][0]['alpha'] = {'nu': 1, 'bands': []}
        with self.assertRaises(ValidationFailure) as result:
            validate(bad, self.context)
        self.assertEqual(result.exception.stage, 4)

    def test_v1_does_not_silently_accept_h55(self):
        bad = deepcopy(self.partial)
        bad['format'] = 'symbolic_prefix_certificates/1'
        del bad['input_binding']
        with self.assertRaises(ValidationFailure) as result:
            validate(bad, self.context)
        self.assertEqual(result.exception.stage, 2)
        self.assertIn('50', result.exception.reason)

    def test_failed_fresh_constants_report_stage2_after_schema(self):
        with patch('util.validate.load_context', side_effect=ValueError('unproved numerical bound')):
            with self.assertRaises(ValidationFailure) as result:
                validate(self.partial)
        self.assertEqual(result.exception.stage, 2)

    def test_v1_real_domain_damaged_inputs_still_reject_at_stage9(self):
        manifest = load_manifest(HERE.parent / 'assets/producer_2e50.json')
        inputs = (self.context.root / ADAPTER).parents[1] / 'assets'
        metadata = (inputs / 'case_2e50.json').read_bytes()
        witness_bytes = (inputs / 'case_2e50.tsv.gz').read_bytes()
        lines = gzip.decompress(witness_bytes).splitlines(keepends=True)
        variants = [
            (metadata, gzip.compress(b''.join(lines[:-1]), mtime=0)),
            (metadata, gzip.compress(b''.join(lines).replace(b'L369_CERT_V1', b'L369_CERT_V2'), mtime=0)),
            (metadata, witness_bytes[:15]),
            (metadata.replace(b'"expected_candidates": 332', b'"expected_candidates": 333'), witness_bytes),
        ]
        with tempfile.TemporaryDirectory() as temporary:
            context = replace(self.context, root=Path(temporary))
            destination = (context.root / ADAPTER).parents[1] / 'assets'
            destination.mkdir(parents=True)
            for index, (meta, witnesses) in enumerate(variants):
                with self.subTest(variant=index):
                    (destination / 'case_2e50.json').write_bytes(meta)
                    (destination / 'case_2e50.tsv.gz').write_bytes(witnesses)
                    with self.assertRaises(ValidationFailure) as result:
                        validate(manifest, context)
                    self.assertEqual(result.exception.stage, 9)

    def test_primitive_caps_preserve_full_partition_and_exact_bytes(self):
        minimum_bytes = len(compact(self.partial)) + 1
        variants = [dict(class_limit=1), dict(class_limit=2000, object_limit=24),
                    dict(class_limit=2000, byte_limit=minimum_bytes),
                    dict(class_limit=2000, byte_limit=minimum_bytes + 700),
                    dict(class_limit=2000, depth_cap=1)]
        for options in variants:
            with self.subTest(options=options):
                manifest, stats = construct_h55(self.context, self.binding, **options)
                self.assertGreater(int(manifest['totals']['residual']), 0)
                self.assertTrue(stats['cap_reached'])
                self.assertEqual(len(compact(manifest)) + 1, stats['manifest_bytes'])
                self.assertLessEqual(stats['manifest_bytes'], stats['manifest_byte_limit'])
                self.assertLessEqual(sum(len(manifest[k]) for k in ('dip', 'budget', 'residual')),
                                     stats['object_limit'])
                # The real validator must pass the geometric stages and refuse
                # at the missing real input; this is a rejection, not acceptance.
                with self.assertRaises(ValidationFailure) as result:
                    validate(manifest, self.context)
                self.assertEqual(result.exception.stage, 9)

    def test_limits_too_small_for_initial_partition_fail_incomplete(self):
        for options in (dict(object_limit=23), dict(byte_limit=1), dict(object_limit=0),
                        dict(byte_limit=0), dict(object_limit=True)):
            with self.subTest(options=options):
                with self.assertRaises(ValueError):
                    construct_h55(self.context, self.binding, **options)

    def test_primitive_failed_capacity_transaction_is_atomic(self):
        skeleton = deepcopy(self.partial)
        roots = [Node(int(o['a']), o['m'], int(o['lower_exclusive']), int(o['upper_inclusive']))
                 for o in skeleton['residual']]
        skeleton['residual'] = []
        skeleton['totals']['residual'] = '0'
        skeleton['conclusion'] = {'residual_occupancy': '0', 'unconditional_exclusion': True}
        budget = Capacity(skeleton, roots, len(roots), 128 * 1024 * 1024)
        old = roots[0]
        before = (budget.counts.copy(), budget.lengths.copy(), budget.occupancies.copy(), budget.byte_count())
        children = [Node(old.a, old.m + 1, old.lower, old.upper),
                    Node(old.a + (1 << old.m), old.m + 1, old.lower, old.upper)]
        self.assertTrue(all(child.count() for child in children))
        self.assertIn('objects', budget.replace(old, [('residual', child.residual()) for child in children]))
        self.assertEqual((budget.counts, budget.lengths, budget.occupancies, budget.byte_count()), before)

    def test_input_exact_types_and_duplicate_metadata_keys(self):
        for a, b in ((True, 1), ({'n': False}, {'n': 0}), ([1.0], [1])):
            self.assertFalse(exact_equal(a, b))
        with self.assertRaises(ValueError):
            read_json_bytes(b'{"format":"one","format":"two"}')
        with self.assertRaises(ValueError):
            read_json_bytes(b'{"n":NaN}')

    def test_primitive_gzip_hash_tracks_all_stored_members_and_padding(self):
        body = b'canonical\nrecord\n'
        encoded = gzip.compress(body, mtime=0) + gzip.compress(b'', mtime=0) + b'\0' * 13
        reader = HashingReader(io.BytesIO(encoded))
        with gzip.GzipFile(fileobj=reader, mode='rb') as stream:
            self.assertEqual(stream.readline(), b'canonical\n')
            self.assertEqual(stream.readline(), b'record\n')
            self.assertEqual(stream.readline(), b'')
        self.assertEqual(reader.size, len(encoded))
        self.assertEqual(reader.digest.hexdigest(), hashlib.sha256(encoded).hexdigest())
        reader = HashingReader(io.BytesIO(encoded[:15]))
        with self.assertRaises((EOFError, OSError)):
            with gzip.GzipFile(fileobj=reader, mode='rb') as stream:
                stream.read()

    def test_production_cli_refuses_missing_inputs_and_old_unsupported_height(self):
        with tempfile.TemporaryDirectory() as temporary:
            output = str(Path(temporary) / 'must_not_exist.json')
            for arguments in (['--h', '55'], ['--h', '51']):
                result = subprocess.run([sys.executable, '-B', str(HERE / 'produce.py'),
                                         *arguments, '--out', output], capture_output=True, text=True,
                                        timeout=10)
                self.assertNotEqual(result.returncode, 0)
                self.assertFalse(Path(output).exists())

    def test_checker_cli_preserves_v1_and_rejects_unbound_v2(self):
        legacy = subprocess.run([sys.executable, '-B', str(HERE / 'check.py'),
                                 str(HERE.parent / 'assets/producer_2e50.json')],
                                capture_output=True, text=True, timeout=10)
        self.assertEqual((legacy.returncode, legacy.stdout), (0, 'ACCEPT COMPLETE\n'))
        with tempfile.TemporaryDirectory() as temporary:
            path = Path(temporary) / 'unbound.json'
            for malformed, stage, exit_code in ((False, 9, 1), (True, 1, 2)):
                subject = deepcopy(self.partial)
                if malformed:
                    subject['input_binding']['metadata_bytes'] = True
                path.write_text(json.dumps(subject) + '\n', encoding='ascii')
                result = subprocess.run([sys.executable, '-B', str(HERE / 'check.py'), str(path)],
                                        capture_output=True, text=True, timeout=10)
                self.assertEqual(result.returncode, exit_code)
                self.assertTrue(result.stdout.startswith(f'REJECT {stage} '), result.stdout)


def run_tests():
    return unittest.TextTestRunner(verbosity=2).run(
        unittest.defaultTestLoader.loadTestsFromTestCase(H55Controls)).wasSuccessful()


def main():
    argparse.ArgumentParser(description=__doc__).parse_args()
    signal.alarm(1100)
    return 0 if run_tests() else 1


if __name__ == '__main__':
    sys.exit(main())
