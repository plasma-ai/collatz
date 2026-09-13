"""Exact h55 numerical-input replay for the symbolic v2 consumer.

Only certified numerical parameters enter this module. It imports neither a
scanner nor a symbolic producer. The complete expected stream is a heap merge
of exact-z progressions, compared with separately constructed band progressions
and every delivered record. S records provide no exclusion credit.
"""

from __future__ import annotations

import gzip
import hashlib
import heapq
import io
import json
import re
import zlib
from collections import Counter
from dataclasses import dataclass
from itertools import zip_longest
from pathlib import Path

MAX_CANDIDATES = 6_000_000
MAX_ORBIT_OBJECTS = 1_000_000
MAX_MANIFEST_BYTES = 128 * 1024 * 1024
NUMERICAL_HASHES = {
    'certified.py': 'c1bfb9091bc7d023a7ee807e2d94de42097b4e694fafe2d1ed2408f1c0a3995b',
    'corner_kernel.py': '7dc9324029f71ab0f32f863878fa8bd7b96a94654104f7c067984457a8d9162b',
}
DECIMAL = re.compile(r'(?:0|[1-9][0-9]*)\Z', re.ASCII)
RECORD = re.compile(rb'([1-9][0-9]*)\t([DBS])\t([1-9][0-9]*)\n\Z')


class InputError(Exception):
    """A stage-9 format (code 2) or mathematical/accounting (code 1) failure."""

    def __init__(self, obj, reason, code=1):
        self.obj, self.reason, self.code = obj, reason, code
        super().__init__(reason)


def need(condition, obj, reason, code=1):
    if not condition:
        raise InputError(obj, reason, code)


def keys(value, names, label):
    need(type(value) is dict, label, 'expected object', 2)
    missing, extra = set(names) - value.keys(), value.keys() - set(names)
    need(
        not missing and not extra,
        label,
        f'key set: missing={sorted(missing)!r} extra={sorted(extra)!r}',
        2,
    )


def typed_equal(actual, expected, label):
    """Equality including JSON types, complete key sets and canonical decimals."""
    need(type(actual) is type(expected), label, 'JSON type differs', 2)
    if type(expected) is dict:
        keys(actual, expected, label)
        for key, value in expected.items():
            typed_equal(actual[key], value, f'{label}.{key}')
    elif type(expected) is list:
        need(len(actual) == len(expected), label, 'array length differs')
        for i, (a, b) in enumerate(zip(actual, expected)):
            typed_equal(a, b, f'{label}[{i}]')
    else:
        if type(expected) is str and DECIMAL.fullmatch(expected):
            need(
                DECIMAL.fullmatch(actual) is not None,
                label,
                'expected canonical nonnegative decimal string',
                2,
            )
        need(actual == expected, label, 'value differs from recomputed input')


def parse_metadata(data):
    def pairs(items):
        result = {}
        for key, value in items:
            need(key not in result, 'input.metadata', f'duplicate JSON key {key!r}', 2)
            result[key] = value
        return result

    def noninteger(value):
        raise InputError('input.metadata', f'non-integer JSON number {value}', 2)

    try:
        return json.loads(
            data.decode('utf-8'),
            object_pairs_hook=pairs,
            parse_float=noninteger,
            parse_constant=noninteger,
        )
    except (ValueError, UnicodeError, RecursionError) as exc:
        raise InputError('input.metadata', f'invalid UTF-8 JSON: {exc}', 2) from exc


@dataclass(frozen=True)
class Progression:
    """Members of a residue class in a closed integer interval."""

    first: int
    last_bound: int
    period: int

    @classmethod
    def clipped(cls, residue, period, lower_inclusive, upper_inclusive):
        first = lower_inclusive + (residue - lower_inclusive) % period
        return cls(first, upper_inclusive, period)

    @property
    def count(self):
        return max(0, 1 + (self.last_bound - self.first) // self.period)

    def __iter__(self):
        return iter(range(self.first, self.last_bound + 1, self.period))


def candidate_limit(number):
    need(
        number <= MAX_CANDIDATES,
        'input.geometry',
        'h55 candidate count exceeds 6000000; no candidate walk permitted',
    )


class Geometry:
    """Finite geometry; h50/h54 are available only for isolated regressions.

    Production InputReplay always constructs h55. No shared enumeration helper
    or remembered candidate census is used, including for the guard before a walk.
    """

    def __init__(self, parameters, h=55):
        need(type(h) is int and h in (50, 54, 55), 'input.geometry', 'unsupported h')
        self.h = h
        self.F = int(parameters['floor_T_prime'])
        self.upper = self.F + (1 << h)
        self.odd_count = 1 << (h - 1)
        self.L = int(parameters['T_lo_2e400'])
        scale, q = 1 << 400, 1 << 90
        self.z_progressions = []
        self.cutoffs = {}
        whole_count = 0
        z = 1
        while (1 << z) - 1 <= self.upper:
            residue, period, p3 = (1 << z) - 1, 1 << (z + 1), 3**z
            numerator = self.L * (p3 * (q + 1) + (1 << z) * q)
            denominator = scale * p3 * (q + 1)
            quotient, remainder = divmod(numerator, denominator)
            theta = quotient + (remainder != 0)
            self.cutoffs[z] = theta
            complete = Progression.clipped(residue, period, self.F + 1, self.upper)
            kept = Progression.clipped(
                residue, period, max(self.F + 1, theta), self.upper
            )
            whole_count += complete.count
            # Test the actual neighboring class members, including when the
            # next kept member is above the slice but its predecessor is inside.
            for x, expected in ((kept.first, True), (kept.first - period, False)):
                if self.F < x <= self.upper:
                    keep = p3 * (x * scale - self.L) * (q + 1) >= (1 << z) * self.L * q
                    need(
                        keep == expected,
                        f'input.geometry.z[{z}]',
                        'first/preceding kept-class endpoint failed',
                    )
            self.z_progressions.append(kept)
            z += 1
        need(
            whole_count == self.odd_count,
            'input.geometry',
            'exact-z classes miss odd slice',
        )
        self.candidate_count = sum(
            progression.count for progression in self.z_progressions
        )
        candidate_limit(self.candidate_count)
        self.pinch_count = self.odd_count - self.candidate_count

        edges = list(map(int, parameters['edges']))
        need(
            len(edges) == 200 and edges[-1] == self.F,
            'input.geometry',
            'edge domain differs',
        )
        self.bands, self.band_progressions = [], []
        previous, band_odd, band_candidates = self.F, 0, 0
        for r in range(199, 0, -1):
            lo, hi = max(self.F, edges[r]), min(self.upper, edges[r - 1])
            if lo >= hi:
                continue
            need(
                lo == previous, 'input.geometry.bands', 'clipped intervals fail to tile'
            )
            previous = hi
            period = 1 << (r + 1)
            progression = Progression.clipped(period - 1, period, lo + 1, hi)
            odd = (hi + 1) // 2 - (lo + 1) // 2
            self.bands.append(
                {
                    'r': r,
                    'lo_exclusive': str(lo - self.F),
                    'hi_inclusive': str(hi - self.F),
                    'odd_count': str(odd),
                    'candidate_count': progression.count,
                }
            )
            self.band_progressions.append(progression)
            band_odd += odd
            band_candidates += progression.count
        need(
            previous == self.upper and band_odd == self.odd_count,
            'input.geometry.bands',
            'band occupancy does not exhaust odd slice',
        )
        need(
            band_candidates == self.candidate_count,
            'input.geometry.bands',
            'band and exact-z candidate counts differ',
        )

    def exact_z_stream(self):
        heap = [
            (p.first, i, p.period, p.last_bound)
            for i, p in enumerate(self.z_progressions)
            if p.count
        ]
        heapq.heapify(heap)
        while heap:
            x, i, period, last = heapq.heappop(heap)
            yield x
            if x + period <= last:
                heapq.heappush(heap, (x + period, i, period, last))

    def band_stream(self):
        for progression in self.band_progressions:
            yield from progression

    def input_record(self, parameters, cap):
        return {
            'map': 'shortcut_T',
            'depth_unit': 'odd_to_odd_blocks',
            'height_log2': self.h,
            'height': str(1 << self.h),
            'cap': cap,
            'left_exclusive': str(self.F),
            'right_inclusive': str(self.upper),
            'whole_slice_odd_count': str(self.odd_count),
            'expected_candidates': self.candidate_count,
            'constants': parameters,
        }

    def accounting(self, cap, counts, maximum_depth):
        return {
            'height_log2': self.h,
            'cap': cap,
            'bands': self.bands,
            'candidate_count': self.candidate_count,
            'odd_count': str(self.odd_count),
            'excluded_count': str(self.pinch_count),
            'DIP': counts['DIP'],
            'BUDGET': counts['BUDGET'],
            'survivors': counts['S'],
            'max_depth': maximum_depth,
        }


def replay_witness(x, kind, depth, *, cap, K, T220, label):
    """Check the supplied depth, without requiring the first possible witness.

    S is an uncredited record at the declared cap; no absence of a possible
    certificate is inferred from it. W for BUDGET is evaluated as its defining
    backwards sum, separately from any symbolic cylinder's affine offset R.
    """
    violations = []
    if depth < 1:
        violations.append('n>=1')
    if depth > cap:
        violations.append(f'n<=cap={cap}')
    if kind == 'DIP' and depth >= K:
        violations.append(f'n<K={K}')
    if kind == 'BUDGET' and depth > K - 172:
        violations.append(f'n<=K-172={K - 172}')
    need(not violations, label, 'depth violates ' + '; '.join(violations))
    if kind == 'S':
        need(depth == cap, label, 'S depth must equal cap')
        return 0
    need(kind in ('DIP', 'BUDGET'), label, 'unknown witness kind', 2)
    y, c = x, 0
    cumulative = []
    for _ in range(depth):
        numerator = 3 * y + 1
        exponent = (numerator & -numerator).bit_length() - 1
        y = numerator >> exponent
        c += exponent
        cumulative.append(c)
    if kind == 'DIP':
        need(y < x, label, 'DIP witness has no strict dip at stated depth')
    else:
        debt, power = 0, 1
        for j in range(depth, 0, -1):
            debt += power * ((1 << cumulative[j - 1]) - (1 << j))
            power *= 3
        need(1 << 271 < 3**171, label, 'BUDGET tail guard fails')
        scale = 1 << 100
        left = (
            debt * scale + ((1 << (c - depth)) - 1) * (scale - 1) * (1 << (depth + 1))
        ) * T220
        right = 3 * power * scale * ((x << 220) - T220)
        need(left > right, label, 'BUDGET witness fails strict W_n inequality')
    return depth


class InputReplay:
    def __init__(self, parameters, binding, metadata_path, witnesses_path):
        self.parameters = parameters
        self.geometry = Geometry(parameters, 55)
        self.binding = dict(binding)
        blobs = {}
        for stem, path in (('metadata', metadata_path), ('witnesses', witnesses_path)):
            try:
                data = Path(path).read_bytes()
            except (OSError, ValueError, TypeError) as exc:
                raise InputError(
                    f'input.{stem}', f'cannot read input: {exc}', 2
                ) from exc
            need(
                len(data) == binding[f'{stem}_bytes'],
                f'input.{stem}',
                'byte size differs',
            )
            need(
                hashlib.sha256(data).hexdigest() == binding[f'{stem}_sha256'],
                f'input.{stem}',
                'SHA256 differs',
            )
            blobs[stem] = data
        need(
            int(binding['records']) == self.geometry.candidate_count,
            'input_binding.records',
            'count differs from exact-z census',
        )
        metadata = parse_metadata(blobs['metadata'])
        keys(metadata, ('format', 'input', 'accounting'), 'input.metadata')
        typed_equal(metadata['format'], 'L369_BOUNDED_V2', 'input.metadata.format')
        need(
            type(metadata['input']) is dict,
            'input.metadata.input',
            'expected object',
            2,
        )
        cap = metadata['input'].get('cap')
        need(
            type(cap) is int,
            'input.metadata.input.cap',
            'expected JSON integer, not boolean',
            2,
        )
        need(1 <= cap <= 3000, 'input.metadata.input.cap', 'cap must be in 1..3000')
        typed_equal(
            metadata['input'],
            self.geometry.input_record(parameters, cap),
            'input.metadata.input',
        )
        accounting = metadata['accounting']
        keys(
            accounting,
            (
                'height_log2',
                'cap',
                'bands',
                'candidate_count',
                'odd_count',
                'excluded_count',
                'DIP',
                'BUDGET',
                'survivors',
                'max_depth',
            ),
            'input.metadata.accounting',
        )
        for key in ('DIP', 'BUDGET', 'survivors', 'max_depth'):
            value = accounting[key]
            need(
                type(value) is int,
                f'input.metadata.accounting.{key}',
                'expected JSON integer',
                2,
            )
            need(value >= 0, f'input.metadata.accounting.{key}', 'negative count')
        reported = {
            'DIP': accounting['DIP'],
            'BUDGET': accounting['BUDGET'],
            'S': accounting['survivors'],
        }
        typed_equal(
            accounting,
            self.geometry.accounting(cap, reported, accounting['max_depth']),
            'input.metadata.accounting',
        )
        need(
            sum(reported.values()) == self.geometry.candidate_count,
            'input.metadata.accounting',
            'witness-kind counts do not total candidate census',
        )
        need(
            0 <= accounting['max_depth'] <= cap,
            'input.metadata.accounting.max_depth',
            'maximum D/B witness depth outside 0..cap',
        )
        self.metadata = metadata
        self.witness_bytes = blobs['witnesses']
        self.cap = cap
        self.summary = None
        self.started = False

    def records(self):
        need(not self.started, 'input.stream', 'replay iterator already consumed')
        self.started = True
        geometry, cap = self.geometry, self.cap
        T220, K = int(self.parameters['T_lo_2e220']), int(self.parameters['K'])
        counts, seen, maximum_depth, blocks = Counter(), 0, 0, 0
        header = f'L369_CERT_V2\t55\t{cap}\t{geometry.F}\t{T220}\n'.encode('ascii')
        try:
            with gzip.GzipFile(
                fileobj=io.BytesIO(self.witness_bytes), mode='rb'
            ) as stream:
                need(
                    stream.readline(len(header) + 1) == header,
                    'input.header',
                    'header mismatch',
                    2,
                )
                expected = zip_longest(
                    geometry.exact_z_stream(), geometry.band_stream()
                )
                for line_number, (x, band_x) in enumerate(expected, 2):
                    label = f'input.line[{line_number}]'
                    need(
                        x is not None and x == band_x,
                        'input.geometry.stream',
                        'exact-z and band streams differ or fail simultaneous exhaustion',
                    )
                    line = stream.readline(64)
                    need(line != b'', label, 'premature EOF: missing candidate')
                    matched = RECORD.fullmatch(line)
                    need(
                        matched is not None,
                        label,
                        'malformed canonical ASCII record',
                        2,
                    )
                    offset = int(matched[1])
                    kind = {b'D': 'DIP', b'B': 'BUDGET', b'S': 'S'}[matched[2]]
                    depth = int(matched[3])
                    need(
                        geometry.F + offset == x,
                        label,
                        f'candidate offset differs: expected={x - geometry.F} found={offset}',
                    )
                    blocks += replay_witness(
                        x, kind, depth, cap=cap, K=K, T220=T220, label=label
                    )
                    counts[kind] += 1
                    seen += 1
                    # Baseline accounting excludes uncredited S records.
                    if kind != 'S':
                        maximum_depth = max(maximum_depth, depth)
                    yield x, kind, label
                # This read also consumes/verifies gzip trailers, empty final
                # members and permitted zero padding. Any extra record is a fault.
                need(
                    stream.readline(64) == b'',
                    'input.stream',
                    'trailing candidate or data',
                )
        except (OSError, EOFError, zlib.error) as exc:
            raise InputError('input.stream', f'gzip decoding failed: {exc}', 2) from exc
        need(
            seen == geometry.candidate_count,
            'input.stream',
            'record count differs from exact census',
        )
        typed_equal(
            self.metadata['accounting'],
            geometry.accounting(cap, counts, maximum_depth),
            'input.metadata.accounting',
        )
        self.summary = {
            **self.binding,
            'candidate_count': seen,
            'pinch_count': geometry.pinch_count,
            'witness_kinds': {kind: counts[kind] for kind in ('DIP', 'BUDGET', 'S')},
            'maximum_witness_depth': maximum_depth,
            'replayed_orbit_blocks': blocks,
            'complete_stream': True,
        }
