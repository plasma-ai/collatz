"""Author controls for real h55 input membership and symbolic partition checks.

Full positives and stream faults use the retained complete self-made h55 pair.
Primitive resource/depth tests are explicitly isolated; none changes the CLI's
domain or numerical premises. No H or symbolic-producer input is used.
"""

from __future__ import annotations

import copy
import gzip
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

import check
from util import build_fixtures
from util import build_h55_fixtures as own
from util import input_v2


class H55Controls(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.assets = HERE / 'assets/h55'
        cls.meta_path = cls.assets / 'case_2e55.json'
        cls.witness_path = cls.assets / 'case_2e55.tsv.gz'
        cls.metadata_bytes = cls.meta_path.read_bytes()
        cls.metadata = json.loads(cls.metadata_bytes)
        cls.witness_bytes = cls.witness_path.read_bytes()
        cls.raw = gzip.decompress(cls.witness_bytes)
        cls.header, cls.first, cls.second, cls.rest = cls.raw.split(b'\n', 3)
        cls.partial = json.loads((cls.assets / 'valid_partial_2e55.json').read_bytes())
        cls.controlled = json.loads(
            (cls.assets / 'valid_certified_partial_2e55.json').read_bytes()
        )
        cls.constants = check.derive_constants()
        cls.expected = 3_841_302
        cls.output = HERE / 'output'
        cls.output.mkdir(exist_ok=True)

    def reject(self, action, number, needle='', code=1):
        with self.assertRaises(check.Rejection) as caught:
            action()
        failure = caught.exception
        self.assertEqual((failure.check, failure.code), (number, code), failure.line)
        self.assertIn(needle, failure.reason, failure.line)
        self.assertEqual(len(failure.line.splitlines()), 1)
        return failure

    def production(self, manifest, *, meta=None, witnesses=None):
        return check.check_bytes(
            own.encode(manifest),
            input_meta=meta or self.meta_path,
            input_witnesses=witnesses or self.witness_path,
        )

    def reject_manifest(self, manifest, number, needle='', code=1):
        # A stage <=8 fault must not reach any input file or stream replay.
        with patch.object(
            input_v2, 'InputReplay', side_effect=AssertionError('stage 9 reached')
        ):
            return self.reject(lambda: self.production(manifest), number, needle, code)

    def altered_input(self, *, metadata=None, witness_bytes=None, binding_change=None):
        """Bind the actual changed bytes, so content controls cannot pass on hash rejection."""
        with tempfile.TemporaryDirectory(
            prefix='h55_control_', dir=self.output
        ) as directory:
            directory = Path(directory)
            mp, wp = self.meta_path, self.witness_path
            if metadata is not None:
                mp = directory / 'case.json'
                mp.write_bytes(
                    metadata if type(metadata) is bytes else own.encode(metadata)
                )
            if witness_bytes is not None:
                wp = directory / 'case.tsv.gz'
                wp.write_bytes(witness_bytes)
            manifest = copy.deepcopy(self.partial)
            manifest['input_binding'] = own.binding_for(mp, wp, self.expected)
            if binding_change:
                binding_change(manifest['input_binding'])
            return self.production(manifest, meta=mp, witnesses=wp)

    def record_change(self, first, second=None):
        raw = b'\n'.join(
            (self.header, first, self.second if second is None else second, self.rest)
        )
        return gzip.compress(raw, compresslevel=1, mtime=0)

    def test_full_real_domain_positive_cli_controls(self):
        for name, expected in (
            ('valid_partial_2e55.json', 'ACCEPT PARTIAL residual=3841302'),
            ('valid_certified_partial_2e55.json', 'ACCEPT PARTIAL residual=3841300'),
            ('valid_pilot_2e55.json', 'ACCEPT PARTIAL residual=2327415'),
            ('valid_refined_2e55.json', 'ACCEPT COMPLETE'),
        ):
            with self.subTest(name=name):
                run = subprocess.run(
                    [
                        sys.executable,
                        '-B',
                        str(HERE / 'check.py'),
                        str(self.assets / name),
                        '--input-meta',
                        str(self.meta_path),
                        '--input-witnesses',
                        str(self.witness_path),
                    ],
                    capture_output=True,
                    text=True,
                    cwd=check.ROOT,
                    timeout=300,
                    check=False,
                )
                self.assertEqual(
                    (run.returncode, run.stdout, run.stderr), (0, expected + '\n', '')
                )

    def test_binding_schema_before_constants_or_input_access(self):
        mutations = [
            lambda m: m.pop('input_binding'),
            lambda m: m['input_binding'].__setitem__('extra', 'x'),
            lambda m: m['input_binding'].__setitem__('records', 3_841_302),
            lambda m: m['input_binding'].__setitem__('records', '03841302'),
            lambda m: m['input_binding'].__setitem__('records', '٣'),
            lambda m: m['input_binding'].__setitem__('metadata_bytes', True),
            lambda m: m['input_binding'].__setitem__('witnesses_bytes', -1),
            lambda m: m['input_binding'].__setitem__('metadata_sha256', 'A' * 64),
            lambda m: m['input_binding'].__setitem__('witnesses_sha256', 'f' * 63),
            lambda m: m['slice'].__setitem__('h', True),
        ]
        for mutate in mutations:
            m = copy.deepcopy(self.partial)
            mutate(m)
            with (
                self.subTest(mutation=mutate),
                patch.object(
                    check,
                    'derive_constants',
                    side_effect=AssertionError('constant derivation reached'),
                ),
            ):
                self.reject_manifest(m, 1, code=2)

    def test_version_domain_and_containment_do_not_expand_v1(self):
        for h in (50, 54, 56, 58, 60, 10**100):
            m = copy.deepcopy(self.partial)
            m['slice']['h'] = h
            self.reject_manifest(m, 2, 'requires h=55')
        old = json.loads((HERE / 'assets/valid_partial_2e50.json').read_bytes())
        old['slice']['h'] = 55
        self.reject(lambda: check.check_bytes(own.encode(old)), 2, 'only 50 and 54')
        for key, value in (
            ('lower_exclusive', self.constants.F - 1),
            ('upper_inclusive', self.constants.F + 2**55 + 1),
        ):
            m = copy.deepcopy(self.partial)
            m['residual'][0][key] = str(value)
            self.reject_manifest(m, 2, 'clipped interval')
        m = copy.deepcopy(self.partial)
        m['constants']['T220'] = str(self.constants.T220 + 1)
        self.reject_manifest(m, 2, 're-executed')
        c = check.derive_constants()
        c.dependency_sha256['corner_kernel.py'] = '0' * 64
        with patch.object(check, 'derive_constants', return_value=c):
            self.reject_manifest(self.partial, 2, 'dependency SHA256')

    def test_forcing_endpoint_depth_and_alpha_faults(self):
        m = copy.deepcopy(self.controlled)
        obj = m['budget'][0]
        c = sum(obj['word'])
        obj['m'], obj['a'] = c, str(int(obj['a']) % 2**c)
        build_fixtures.finish(m)
        self.reject_manifest(m, 3, 'forcing needs')
        m = copy.deepcopy(self.controlled)
        m['budget'][0]['word'][-1] += 1
        self.reject_manifest(m, 3, 'word[')

        # Real-domain BUDGET extreme fault: its first member passes, last fails.
        m = copy.deepcopy(self.partial)
        bad = {
            'a': str(7 * 2**45 - 1),
            'm': 48,
            'word': [1] * 44 + [3],
            'lower_exclusive': '11235001824896216512005',
            'upper_inclusive': str(self.constants.F + 2**50),
            'occupancy': '4',
        }
        m['budget'].append(bad)
        build_fixtures.finish(m)
        support = next(
            s
            for s in check.supports_from_manifest(m, self.constants)
            if s.kind == 'budget'
        )
        prefix = check.recompute_prefix(int(bad['a']), 45)
        first = check.budget_sides(support.first, prefix, self.constants.T220)
        last = check.budget_sides(support.last, prefix, self.constants.T220)
        self.assertGreater(*first)
        self.assertLessEqual(*last)
        self.reject_manifest(m, 4, 'x_max')

        m = copy.deepcopy(self.controlled)
        x = int(m['budget'][0]['a'])
        m['budget'][0] = build_fixtures.singleton(x, build_fixtures.walk(x, 3001))
        build_fixtures.finish(m)
        self.reject_manifest(m, 4, 'n<=3000 (cap)')
        m = copy.deepcopy(self.partial)
        m['residual'][0]['alpha'] = {'nu': 1, 'bands': []}
        self.reject_manifest(m, 4, 'alpha=null')
        m = copy.deepcopy(self.partial)
        m['totals']['alpha_annotated'] = '1'
        self.reject_manifest(m, 7, 'recomputed=0')

    def test_occupancy_overlap_partition_and_false_complete(self):
        m = copy.deepcopy(self.partial)
        m['residual'][0]['occupancy'] = str(int(m['residual'][0]['occupancy']) + 1)
        self.reject_manifest(m, 5, 'occupancy')
        m = copy.deepcopy(self.partial)
        leaf = next(obj for obj in m['residual'] if int(obj['occupancy']) > 2)
        overlap = dict(leaf, m=leaf['m'] + 1)
        m['residual'].append(overlap)
        build_fixtures.finish(m)
        self.reject_manifest(m, 6, 'overlaps')
        m = copy.deepcopy(self.partial)
        m['residual'].pop()
        build_fixtures.finish(m)
        self.reject_manifest(m, 7, 'occupancy sum')
        m = copy.deepcopy(self.partial)
        m['conclusion']['unconditional_exclusion'] = True
        self.reject_manifest(m, 7, 'exactly when')
        m = copy.deepcopy(self.partial)
        m['conclusion']['residual_occupancy'] = '0'
        self.reject_manifest(m, 7, 'expected 3841302')

    def reject_cli(self, manifest, stage, needle, *, witnesses=None):
        """Exercise a generated fault through the unchanged production entrypoint."""
        with tempfile.TemporaryDirectory(
            prefix='h55_cli_', dir=self.output
        ) as directory:
            path = Path(directory) / 'manifest.json'
            path.write_bytes(own.encode(manifest))
            run = subprocess.run(
                [
                    sys.executable,
                    '-B',
                    str(HERE / 'check.py'),
                    str(path),
                    '--input-meta',
                    str(self.meta_path),
                    '--input-witnesses',
                    str(self.witness_path if witnesses is None else witnesses),
                ],
                capture_output=True,
                text=True,
                cwd=check.ROOT,
                timeout=300,
                check=False,
            )
            self.assertEqual((run.returncode, run.stderr), (1, ''), run.stdout)
            self.assertEqual(len(run.stdout.splitlines()), 1, run.stdout)
            self.assertTrue(run.stdout.startswith(f'REJECT {stage} '), run.stdout)
            self.assertIn(needle, run.stdout)

    def test_valid_v1_alpha_is_still_forbidden_for_h55(self):
        # The conditional annotation itself is valid. Its failure must come
        # from the h55 prohibition, not malformed statistics or band coverage.
        old = json.loads((HERE / 'assets/valid_annotated_2e50.json').read_bytes())
        self.assertEqual(len(old['residual']), 1)
        leaf = copy.deepcopy(old['residual'][0])
        support = next(
            s
            for s in check.supports_from_manifest(old, self.constants)
            if s.kind == 'residual'
        )
        self.assertEqual(support.size, 1)
        prefix = check.recompute_prefix(int(leaf['a']), len(leaf['word']))
        check.validate_alpha(
            support,
            prefix,
            leaf['alpha'],
            K=self.constants.K,
            edges=self.constants.edges,
        )
        x, m = support.first, copy.deepcopy(self.partial)
        owners = [
            obj
            for obj in m['residual']
            if int(obj['lower_exclusive']) < x <= int(obj['upper_inclusive'])
            and (x - int(obj['a'])) % 2 ** obj['m'] == 0
        ]
        self.assertEqual(len(owners), 1)
        parent = owners[0]
        m['residual'].remove(parent)
        for lo, hi in (
            (int(parent['lower_exclusive']), x - 1),
            (x, int(parent['upper_inclusive'])),
        ):
            if own.members(int(parent['a']), parent['m'], lo, hi)[0]:
                m['residual'].append(
                    dict(parent, lower_exclusive=str(lo), upper_inclusive=str(hi))
                )
        m['residual'].append(leaf)
        build_fixtures.finish(m)
        self.assertEqual(m['totals']['residual'], str(self.expected))
        self.assertEqual(m['totals']['alpha_annotated'], '1')
        self.reject_cli(m, 4, 'h55 requires alpha=null')

    def test_empty_words_cannot_be_relabelled_as_complete_certificates(self):
        m = copy.deepcopy(self.partial)
        self.assertTrue(all(not obj['word'] for obj in m['residual']))
        m['budget'] = [
            {key: value for key, value in obj.items() if key != 'alpha'}
            for obj in m['residual']
        ]
        m['residual'] = []
        build_fixtures.finish(m)
        self.assertEqual(m['totals']['residual'], '0')
        self.assertTrue(m['conclusion']['unconditional_exclusion'])
        self.reject_cli(m, 4, 'depth n=0 violates n>=1')

    def test_zero_residual_still_requires_the_last_input_candidate(self):
        # Use a mathematically valid complete symbolic partition and a valid
        # gzip member. Correct byte binding cannot conceal this late omission.
        self.assertTrue(self.raw.endswith(b'\n'))
        last_start = self.raw.rfind(b'\n', 0, -1) + 1
        self.assertEqual(self.raw[last_start:], b'36028794863325610\tS\t3000\n')
        missing = gzip.compress(self.raw[:last_start], compresslevel=1, mtime=0)
        with tempfile.TemporaryDirectory(
            prefix='h55_last_candidate_', dir=self.output
        ) as directory:
            path = Path(directory) / 'missing_last.tsv.gz'
            path.write_bytes(missing)
            m = json.loads((self.assets / 'valid_refined_2e55.json').read_bytes())
            m['input_binding'] = own.binding_for(self.meta_path, path, self.expected)
            self.assertEqual(m['totals']['residual'], '0')
            self.reject_cli(
                m,
                9,
                'input.line[3841303] premature EOF: missing candidate',
                witnesses=path,
            )

    def test_exact_pinch_inventory_and_raised_cutoff_after_full_partition(self):
        for duplicate in (False, True):
            m = copy.deepcopy(self.partial)
            self.assertEqual(m['pinch'][-1]['occupancy'], '0')
            if duplicate:
                m['pinch'].append(copy.deepcopy(m['pinch'][-1]))
            else:
                m['pinch'].pop()
            self.reject_manifest(m, 8, 'every z')
        m = copy.deepcopy(self.partial)
        x = self.constants.F + int(self.first.split(b'\t')[0])
        z = ((x + 1) & -(x + 1)).bit_length() - 1
        pinch = next(obj for obj in m['pinch'] if obj['z'] == z)
        leaf = next(obj for obj in m['residual'] if obj['m'] == z + 1)
        pinch['cutoff'], leaf['lower_exclusive'] = str(x + 1), str(x)
        if not own.members(int(leaf['a']), leaf['m'], x, int(leaf['upper_inclusive']))[
            0
        ]:
            m['residual'].remove(leaf)
        build_fixtures.finish(m)
        self.reject_manifest(m, 8, 'cutoff stated')

    def test_actual_binding_hash_size_and_claimed_count(self):
        for key, value, needle in (
            ('metadata_sha256', '0' * 64, 'SHA256'),
            ('witnesses_sha256', '0' * 64, 'SHA256'),
            ('metadata_bytes', 0, 'byte size'),
            ('witnesses_bytes', len(self.witness_bytes) + 1, 'byte size'),
            ('records', '3841301', 'exact-z census'),
        ):
            with self.subTest(key=key):
                self.reject(
                    lambda key=key, value=value: self.altered_input(
                        binding_change=lambda b: b.__setitem__(key, value)
                    ),
                    9,
                    needle,
                )

    def test_metadata_format_types_constants_and_full_band_accounting(self):
        mutations = [
            (lambda m: m.__setitem__('extra', 1), 2),
            (lambda m: m.__setitem__('format', 'L369_BOUNDED_V1'), 1),
            (lambda m: m['input'].__setitem__('height_log2', 54), 1),
            (lambda m: m['input'].__setitem__('cap', True), 2),
            (lambda m: m['input'].__setitem__('cap', 0), 1),
            (lambda m: m['input'].__setitem__('cap', 3001), 1),
            (lambda m: m['input'].__setitem__('expected_candidates', 3_841_301), 1),
            (lambda m: m['input'].__setitem__('height', '036028797018963968'), 2),
            (lambda m: m['input']['constants'].__setitem__('log_bits', True), 2),
            (lambda m: m['input']['constants'].__setitem__('T_hi_2e400', '1'), 1),
            (lambda m: m['input']['constants']['edges'].pop(), 1),
            (lambda m: m['accounting']['bands'].pop(0), 1),
            (lambda m: m['accounting']['bands'][0].__setitem__('lo_exclusive', '1'), 1),
            (
                lambda m: m['accounting']['bands'][0].__setitem__(
                    'candidate_count', True
                ),
                2,
            ),
            (
                lambda m: m['accounting'].__setitem__(
                    'excluded_count', '18014398505640683'
                ),
                1,
            ),
            (lambda m: m['accounting'].__setitem__('survivors', -1), 1),
            (lambda m: m['accounting'].__setitem__('max_depth', 3001), 1),
        ]
        for mutate, code in mutations:
            metadata = copy.deepcopy(self.metadata)
            mutate(metadata)
            with self.subTest(mutation=mutate):
                self.reject(lambda: self.altered_input(metadata=metadata), 9, code=code)
        metadata = copy.deepcopy(self.metadata)
        metadata['accounting']['bands'][-1]['candidate_count'] += 1
        metadata['accounting']['bands'][-2]['candidate_count'] -= 1
        self.reject(
            lambda: self.altered_input(metadata=metadata), 9, 'recomputed input'
        )
        for raw in (
            b'\xff',
            b'{}',
            self.metadata_bytes + b'{}',
            b'{"format":"x","format":"y"}',
            b'{"cap":3000.0}',
            b'{"cap":NaN}',
        ):
            self.reject(lambda raw=raw: self.altered_input(metadata=raw), 9, code=2)

    def test_duplicate_omitted_and_replaced_candidates_with_matching_hashes(self):
        # Duplicate first and omit second: the total record count is unchanged.
        duplicate = self.record_change(self.first, self.first)
        self.reject(
            lambda: self.altered_input(witness_bytes=duplicate),
            9,
            'candidate offset differs',
        )
        # Omitting the first candidate is not repaired by byte binding or totals.
        omitted = gzip.compress(
            b'\n'.join((self.header, self.second, self.rest)), compresslevel=1, mtime=0
        )
        self.reject(
            lambda: self.altered_input(witness_bytes=omitted),
            9,
            'candidate offset differs',
        )
        replaced = self.record_change(b'2\tS\t3000')
        self.reject(
            lambda: self.altered_input(witness_bytes=replaced),
            9,
            'candidate offset differs',
        )

    def test_record_framing_depth_and_recomputed_witness_failures(self):
        offset = self.first.split(b'\t')[0]
        for record, needle, code in (
            (b'0' + self.first, 'canonical ASCII', 2),
            (self.first + b'\r', 'canonical ASCII', 2),
            (offset + b'\tS\t0', 'canonical ASCII', 2),
            (offset + b'\tS\t2999', 'S depth', 1),
            (offset + b'\tD\t1', 'no strict dip', 1),
            (offset + b'\tB\t1', 'strict W_n', 1),
            (offset + b'\tB\t3001', 'n<=cap=3000', 1),
            (offset + b'\tQ\t3000', 'canonical ASCII', 2),
        ):
            with self.subTest(record=record):
                data = self.record_change(record)
                self.reject(
                    lambda: self.altered_input(witness_bytes=data), 9, needle, code
                )
        wrong_header = gzip.compress(
            self.raw.replace(b'L369_CERT_V2', b'L369_CERT_V1', 1),
            compresslevel=1,
            mtime=0,
        )
        self.reject(
            lambda: self.altered_input(witness_bytes=wrong_header), 9, 'header', 2
        )
        self.reject(lambda: self.altered_input(witness_bytes=b'not gzip'), 9, 'gzip', 2)

    def test_s_records_do_not_raise_maximum_witness_depth(self):
        # This is a complete real-domain stream, not a shortened validator fixture.
        self.assertEqual(self.metadata['accounting']['max_depth'], 0)
        report = self.production(self.partial)
        self.assertEqual(report.retained['input']['maximum_witness_depth'], 0)
        self.assertEqual(report.retained['input']['replayed_orbit_blocks'], 0)
        self.assertTrue(report.retained['input']['complete_stream'])
        wrong = copy.deepcopy(self.metadata)
        wrong['accounting']['max_depth'] = wrong['input']['cap']
        self.reject(lambda: self.altered_input(metadata=wrong), 9, 'recomputed input')

    def test_recomputed_mixed_witnesses_and_reported_work(self):
        chosen = {}
        for kind in ('dip', 'budget'):
            obj = self.controlled[kind][0]
            chosen[int(obj['a']) - self.constants.F] = (kind, len(obj['word']))
        records = []
        for record in (self.first, self.second):
            offset = int(record.split(b'\t')[0])
            kind, depth = chosen[offset]
            records.append(
                f'{offset}\t{"D" if kind == "dip" else "B"}\t{depth}'.encode('ascii')
            )
        metadata = copy.deepcopy(self.metadata)
        expected_maximum = max(depth for _, depth in chosen.values())
        metadata['accounting'].update(
            DIP=1, BUDGET=1, survivors=self.expected - 2, max_depth=expected_maximum
        )
        report = self.altered_input(
            metadata=metadata, witness_bytes=self.record_change(*records)
        )
        self.assertEqual(report.line, 'ACCEPT PARTIAL residual=3841302')
        result = report.retained['input']
        self.assertEqual(
            result['witness_kinds'], {'DIP': 1, 'BUDGET': 1, 'S': self.expected - 2}
        )
        self.assertEqual(
            result['replayed_orbit_blocks'], sum(depth for _, depth in chosen.values())
        )
        self.assertEqual(result['maximum_witness_depth'], expected_maximum)
        self.assertLess(expected_maximum, metadata['input']['cap'])
        self.assertTrue(result['complete_stream'])
        self.assertEqual(report.retained['by_support_kind']['residual'], self.expected)

    def test_complete_exhaustion_trailers_and_kind_totals(self):
        trailing = gzip.compress(self.raw + b'2\tS\t3000\n', compresslevel=1, mtime=0)
        self.reject(
            lambda: self.altered_input(witness_bytes=trailing), 9, 'trailing candidate'
        )
        missing = gzip.compress(
            self.raw[: self.raw.rfind(b'\n', 0, -1) + 1], compresslevel=1, mtime=0
        )
        self.reject(
            lambda: self.altered_input(witness_bytes=missing), 9, 'premature EOF'
        )
        self.reject(
            lambda: self.altered_input(witness_bytes=self.witness_bytes[:-7]),
            9,
            'gzip',
            2,
        )
        crc = bytearray(self.witness_bytes)
        crc[-8] ^= 1
        self.reject(lambda: self.altered_input(witness_bytes=bytes(crc)), 9, 'gzip', 2)
        metadata = copy.deepcopy(self.metadata)
        metadata['accounting'].update(DIP=1, survivors=self.expected - 1)
        self.reject(
            lambda: self.altered_input(metadata=metadata), 9, 'recomputed input'
        )

    def test_empty_gzip_member_and_padding_preserve_exact_stream(self):
        data = self.witness_bytes + gzip.compress(b'', mtime=0) + b'\0\0\0'
        report = self.altered_input(witness_bytes=data)
        self.assertEqual(report.line, 'ACCEPT PARTIAL residual=3841302')
        self.assertEqual(report.retained['input']['candidate_count'], self.expected)

    def test_v2_mandatory_options_and_v1_one_argument_interface(self):
        self.reject(
            lambda: check.check_bytes(own.encode(self.partial)),
            1,
            'requires --input-meta',
            2,
        )
        self.reject(
            lambda: self.production(self.partial, meta=self.output / 'absent_meta'),
            9,
            'cannot read',
            2,
        )
        old = (HERE / 'assets/valid_complete_2e50.json').read_bytes()
        self.assertEqual(check.check_bytes(old).line, 'ACCEPT COMPLETE')
        self.reject(
            lambda: check.check_bytes(
                old, input_meta=self.meta_path, input_witnesses=self.witness_path
            ),
            1,
            'v1 takes one',
            2,
        )
        for tail in (
            ('--input-meta',),
            ('--input-meta', 'x', '--input-meta', 'y'),
            ('--skip-input', 'x'),
            ('--h', '56'),
        ):
            run = subprocess.run(
                [
                    sys.executable,
                    '-B',
                    str(HERE / 'check.py'),
                    str(self.assets / 'valid_partial_2e55.json'),
                    *tail,
                ],
                capture_output=True,
                text=True,
                timeout=30,
                check=False,
            )
            self.assertEqual(run.returncode, 2)
            self.assertTrue(run.stdout.startswith('REJECT 1 '))
            self.assertEqual(run.stderr, '')

    def test_primitive_resource_limits_and_real_manifest_byte_cap(self):
        # Primitive exception: the fixed h55 domain itself has fewer candidates.
        with self.assertRaises(input_v2.InputError) as caught:
            input_v2.candidate_limit(6_000_001)
        self.assertIn('no candidate walk', caught.exception.reason)
        input_v2.candidate_limit(6_000_000)
        m = copy.deepcopy(self.partial)
        m['residual'] = [m['residual'][0]] * 1_000_001
        self.reject(lambda: check.check_format(m), 1, 'orbit object limit', 2)
        # This is actual JSON padding, not a mocked byte-length guard.
        raw = own.encode(self.partial)
        padded = raw + b' ' * (input_v2.MAX_MANIFEST_BYTES + 1 - len(raw))
        self.reject(
            lambda: check.check_bytes(
                padded, input_meta=self.meta_path, input_witnesses=self.witness_path
            ),
            1,
            '128 MiB',
            2,
        )

    def test_geometries_and_pilot_do_not_hide_unprocessed_occupancy(self):
        geometry = input_v2.Geometry(self.constants.parameters)
        self.assertEqual(
            (geometry.candidate_count, geometry.pinch_count),
            (3_841_302, 18_014_398_505_640_682),
        )
        classes, rows, _, count = own.own_geometry(self.constants)
        self.assertEqual((rows, count), (geometry.bands, geometry.candidate_count))
        stopped, work = own.refine(
            self.constants, self.partial['input_binding'], classes, 0
        )
        self.assertEqual(stopped['totals'], self.partial['totals'])
        self.assertEqual(work['unrefined_supports'], len(stopped['residual']))
        self.assertFalse(stopped['conclusion']['unconditional_exclusion'])


if __name__ == '__main__':
    unittest.main(verbosity=2)
