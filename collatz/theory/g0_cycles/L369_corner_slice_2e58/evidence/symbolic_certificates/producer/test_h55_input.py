"""Full-domain author input controls; require the actual retained h55 pair.

Rejection subjects bind their modified bytes, so a hash mismatch cannot hide
the intended stream/witness failure. Short prefixes are rejection subjects,
never valid fixtures. A complete derived input containing S is then checked
against both the supplied partition and a full residual partition.
"""

import argparse
from copy import deepcopy
import gzip
import json
from pathlib import Path
import signal
import tempfile
import unittest

from util.arithmetic import budget_passes, load_context, recompute
from util.h55_construct import construct_h55
from util.h55_input import exact_equal, preflight
from util.validate import ValidationFailure, load_manifest, validate


class H55InputControls(unittest.TestCase):
    manifest_path = metadata_path = witnesses_path = None

    @classmethod
    def setUpClass(cls):
        cls.context = load_context()
        cls.case = preflight(cls.metadata_path, cls.witnesses_path, cls.context)
        cls.manifest = load_manifest(cls.manifest_path)
        if not exact_equal(cls.manifest.get('input_binding'), cls.case.binding):
            raise ValueError('controls require a manifest bound to the supplied original complete pair')
        with gzip.open(cls.witnesses_path, 'rb') as stream:
            cls.header = stream.readline()
            cls.first = stream.readline()
            cls.second = stream.readline()
            cls.third = stream.readline()
        cls.first_offset, cls.first_kind, cls.first_depth = cls.first.decode('ascii').strip().split('\t')
        if cls.first_kind not in ('D', 'B') or cls.case.metadata['accounting']['survivors'] != 0:
            raise ValueError('these derived-S controls require the complete all-D/B retained input')

    def setUp(self):
        self.temporary = tempfile.TemporaryDirectory()
        self.addCleanup(self.temporary.cleanup)
        self.directory = Path(self.temporary.name)

    def pair(self, encoded, metadata=None):
        metadata = self.case.metadata if metadata is None else metadata
        meta, witnesses = self.directory / 'case.json', self.directory / 'case.tsv.gz'
        meta.write_text(json.dumps(metadata, sort_keys=True, indent=2) + '\n', encoding='ascii')
        witnesses.write_bytes(encoded)
        return meta, witnesses

    def bind(self, meta, witnesses, manifest=None):
        case = preflight(meta, witnesses, self.context)
        result = dict(self.manifest if manifest is None else manifest)
        result['input_binding'] = case.binding
        return result

    def reject(self, manifest, meta, witnesses, phrase):
        with self.assertRaises(ValidationFailure) as outcome:
            validate(manifest, self.context, input_meta=meta, input_witnesses=witnesses)
        self.assertEqual(outcome.exception.stage, 9)
        self.assertIn(phrase, outcome.exception.reason)

    def test_bound_hash_mismatch_has_stage9(self):
        bad = dict(self.manifest)
        bad['input_binding'] = dict(self.case.binding, witnesses_sha256='0' * 64)
        self.reject(bad, self.metadata_path, self.witnesses_path, 'actual metadata/witness bytes')

    def test_metadata_content_is_checked_even_when_actual_bytes_are_bound(self):
        metadata = deepcopy(self.case.metadata)
        metadata['accounting']['bands'][-1]['candidate_count'] += 1
        # Preflight must itself reject the changed geometry. The manifest binds
        # those actual bytes explicitly instead of using preflight to create it.
        import hashlib
        meta, witnesses = self.pair(gzip.compress(self.header + self.first, mtime=0), metadata)
        bad = dict(self.manifest)
        bad['input_binding'] = dict(self.case.binding,
                                   metadata_sha256=hashlib.sha256(meta.read_bytes()).hexdigest(),
                                   metadata_bytes=meta.stat().st_size,
                                   witnesses_sha256=hashlib.sha256(witnesses.read_bytes()).hexdigest(),
                                   witnesses_bytes=witnesses.stat().st_size)
        self.reject(bad, meta, witnesses, 'full band/accounting fields differ')

    def test_bound_prefix_faults_fail_at_their_content_guard(self):
        bad_d = f'{self.first_offset}\tD\t1\n'.encode('ascii')
        bad_b = f'{self.first_offset}\tB\t1\n'.encode('ascii')
        x = self.context.F + int(self.first_offset)
        data = recompute(x, 1)
        self.assertGreaterEqual(data.y, x)
        self.assertFalse(budget_passes(x, 1, data.c, data.W, data.power3, self.context.T220))
        cases = [
            ('header', self.header.replace(b'CERT_V2', b'CERT_V1') + self.first, 'wrong h55 witness header'),
            ('empty', self.header, 'missing, oversized or unterminated'),
            ('unterminated', self.header + self.first[:-1], 'missing, oversized or unterminated'),
            ('duplicate', self.header + self.first + self.first, 'differs from next complete candidate'),
            ('omission', self.header + self.first + self.third, 'differs from next complete candidate'),
            ('noncanonical', self.header + b'0' + self.first, 'malformed or noncanonical'),
            ('bad_D', self.header + bad_d, 'D witness does not dip'),
            ('bad_B', self.header + bad_b, 'B witness fails the exact budget'),
            ('bad_S_depth', self.header + f'{self.first_offset}\tS\t1\n'.encode('ascii'),
             'S record depth must equal the input cap'),
        ]
        self.assertGreater(self.case.metadata['input']['cap'], 1)
        for name, body, phrase in cases:
            with self.subTest(fault=name):
                meta, witnesses = self.pair(gzip.compress(body, mtime=0))
                self.reject(self.bind(meta, witnesses), meta, witnesses, phrase)

    def test_bound_invalid_gzip_is_not_missing_input_acceptance(self):
        meta, witnesses = self.pair(gzip.compress(self.header + self.first, mtime=0)[:15])
        self.reject(self.bind(meta, witnesses), meta, witnesses, 'I/O or decoding failure')

    def test_complete_input_with_a_trailing_record_is_rejected(self):
        extra = f'0\tS\t{self.case.metadata["input"]["cap"]}\n'.encode('ascii')
        meta, witnesses = self.pair(self.witnesses_path.read_bytes() + gzip.compress(extra, mtime=0))
        binding = preflight(meta, witnesses, self.context).binding
        partial, _ = construct_h55(self.context, binding, class_limit=0)
        self.reject(partial, meta, witnesses, 'trailing records or bytes')

    def test_complete_derived_S_input_gets_only_validated_symbolic_credit(self):
        metadata = deepcopy(self.case.metadata)
        source_kind = 'DIP' if self.first_kind == 'D' else 'BUDGET'
        metadata['accounting'][source_kind] -= 1
        metadata['accounting']['survivors'] = 1
        cap = metadata['input']['cap']
        meta, witnesses = self.pair(b'', metadata)
        remaining_max_depth = 0
        with gzip.open(self.witnesses_path, 'rb') as original, witnesses.open('wb') as raw:
            with gzip.GzipFile(filename='', fileobj=raw, mode='wb', mtime=0, compresslevel=9) as output:
                self.assertEqual(original.readline(), self.header)
                self.assertEqual(original.readline(), self.first)
                output.write(self.header)
                output.write(f'{self.first_offset}\tS\t{cap}\n'.encode('ascii'))
                for line in original:
                    remaining_max_depth = max(remaining_max_depth, int(line.split(b'\t')[2]))
                    output.write(line)
        metadata['accounting']['max_depth'] = remaining_max_depth
        meta.write_text(json.dumps(metadata, sort_keys=True, indent=2) + '\n', encoding='ascii')
        changed = self.bind(meta, witnesses)
        report = validate(changed, self.context, input_meta=meta, input_witnesses=witnesses)
        self.assertEqual(sum(report['retained']['S'].values()), 1)
        x = self.context.F + int(self.first_offset)
        original_supports = [kind for kind in ('dip', 'budget', 'residual') for obj in changed[kind]
                             if int(obj['lower_exclusive']) < x <= int(obj['upper_inclusive'])
                             and x % (1 << obj['m']) == int(obj['a'])]
        self.assertEqual(len(original_supports), 1)
        self.assertEqual(report['retained']['S'][original_supports[0]], 1)
        residual = int(changed['totals']['residual'])
        expected = 'ACCEPT COMPLETE' if residual == 0 else f'ACCEPT PARTIAL residual={residual}'
        self.assertEqual(report['accept'], expected)

        partial, _ = construct_h55(self.context, changed['input_binding'], class_limit=0)
        report = validate(partial, self.context, input_meta=meta, input_witnesses=witnesses)
        self.assertEqual(report['accept'], f'ACCEPT PARTIAL residual={self.case.domain.candidates}')
        self.assertEqual(report['retained']['S'], {'dip': 0, 'budget': 0, 'residual': 1})
        self.assertEqual(sum(row['residual'] for row in report['retained'].values()),
                         self.case.domain.candidates)

    def test_complete_all_S_input_has_zero_D_B_depth_and_full_residual(self):
        metadata = deepcopy(self.case.metadata)
        cap = 2
        metadata['input']['cap'] = cap
        metadata['accounting'].update(cap=cap, DIP=0, BUDGET=0,
                                      survivors=self.case.domain.candidates, max_depth=0)
        meta, witnesses = self.pair(b'', metadata)
        with gzip.open(self.witnesses_path, 'rb') as original, witnesses.open('wb') as raw:
            with gzip.GzipFile(filename='', fileobj=raw, mode='wb', mtime=0) as output:
                self.assertEqual(original.readline(), self.header)
                fields = self.header.split(b'\t')
                fields[2] = str(cap).encode('ascii')
                output.write(b'\t'.join(fields))
                for line in original:
                    offset = line.split(b'\t')[0]
                    output.write(offset + b'\tS\t2\n')
        case = preflight(meta, witnesses, self.context)
        partial, _ = construct_h55(self.context, case.binding, class_limit=0)
        report = validate(partial, self.context, input_meta=meta, input_witnesses=witnesses)
        self.assertEqual(report['accept'], f'ACCEPT PARTIAL residual={self.case.domain.candidates}')
        self.assertEqual(report['retained']['S'],
                         {'dip': 0, 'budget': 0, 'residual': self.case.domain.candidates})
        self.assertEqual(report['input_replay']['input_counts']['max_depth'], 0)
        self.assertEqual(report['input_replay']['witness_odd_steps'], 0)
        metadata['accounting']['max_depth'] = cap
        meta.write_text(json.dumps(metadata, sort_keys=True, indent=2) + '\n', encoding='ascii')
        self.reject(partial, meta, witnesses, 'maximum D/B depth must be zero')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('manifest', type=Path)
    parser.add_argument('--input-meta', type=Path, required=True)
    parser.add_argument('--input-witnesses', type=Path, required=True)
    args = parser.parse_args()
    signal.alarm(1100)
    H55InputControls.manifest_path = args.manifest
    H55InputControls.metadata_path = args.input_meta
    H55InputControls.witnesses_path = args.input_witnesses
    suite = unittest.defaultTestLoader.loadTestsFromTestCase(H55InputControls)
    return 0 if unittest.TextTestRunner(verbosity=2).run(suite).wasSuccessful() else 1


if __name__ == '__main__':
    raise SystemExit(main())
