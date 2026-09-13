"""Exact checker for symbolic_prefix_certificates/1 and the h55 v2 amendment.

The only shared mathematical code is the commissioned constant derivation.
See _index.md for the ordered acceptance contract and implemented readings.
No command-line option changes the production premises.
"""

from __future__ import annotations

import gzip
import hashlib
import importlib.util
import io
import json
import re
import sys
from bisect import bisect_right
from collections import Counter, defaultdict
from dataclasses import dataclass
from pathlib import Path

from util import input_v2

# Decimal strings have no size cap in the wire contract. Neither Python's
# decimal conversion default nor .pyc files should change this interface.
sys.set_int_max_str_digits(0)
sys.dont_write_bytecode = True

ROOT = Path(__file__).resolve().parents[7]
SCANNER = (
    ROOT / 'collatz/theory/g0_cycles/L369_corner_slice_2e58/evidence/bounded_scanner'
)
FORMAT = 'symbolic_prefix_certificates/1'
FORMAT_V2 = 'symbolic_prefix_certificates/2'
DECIMAL = re.compile(r'(?:0|[1-9][0-9]*)\Z', re.ASCII)
SHA256 = re.compile(r'[0-9a-f]{64}\Z', re.ASCII)
ORBIT_KINDS = ('dip', 'budget', 'residual')
KINDS = ('dip', 'budget', 'pinch', 'residual')
CAP = 3000
COUNTS = {50: 332, 54: 581384}
PINCH_COUNTS = {50: 562949953420980, 54: 9007199254159608}
PUBLIC_HASHES = {
    50: {
        'json': 'cd88655f05ba73cd7117e3976c8d41a7b9c621857b190f964a9dad74ae2fba9f',
        'tsv.gz': '3583b339cc91abb7037578c5707259a93245e17b7679067b7112d23534680675',
    },
    54: {
        'json': '8d51ed6a2db9b14c60ec05c4ceee9a07595b00e8dfb96e2407c2b2f3656e63d2',
        'tsv.gz': '6ed3dd8c13ccdc990b5b32e3a8947d34e8a0f9db3b10d78f150ce228ad69e3f6',
    },
}


class Rejection(Exception):
    """A deterministic first failure, also usable by isolated controls."""

    def __init__(self, check: int, obj: str, reason: str, code: int = 1):
        self.check = check
        self.obj = obj
        self.reason = reason
        self.code = code
        super().__init__(self.line)

    @property
    def line(self) -> str:
        return ' '.join(f'REJECT {self.check} {self.obj} {self.reason}'.split())


def require(condition: bool, check: int, obj: str, reason: str, code: int = 1) -> None:
    if not condition:
        raise Rejection(check, obj, reason, code)


class ObjectPairs(list):
    """Preserve duplicate JSON keys until their object path is known."""


def parse_json(data: bytes) -> dict:
    def noninteger(value: str):
        raise ValueError(f'non-integer JSON number {value}')

    def convert(value, path):
        if isinstance(value, ObjectPairs):
            result = {}
            for key, child in value:
                require(key not in result, 1, path, f'duplicate key {key!r}', 2)
                result[key] = convert(child, f'{path}[{json.dumps(key)}]')
            return result
        if type(value) is list:
            return [convert(child, f'{path}[{i}]') for i, child in enumerate(value)]
        return value

    try:
        parsed = json.loads(
            data.decode('utf-8'),
            object_pairs_hook=ObjectPairs,
            parse_float=noninteger,
            parse_constant=noninteger,
        )
        return convert(parsed, 'manifest')
    except (ValueError, UnicodeError, RecursionError) as exc:
        raise Rejection(1, 'manifest', f'invalid UTF-8 JSON: {exc}', 2) from exc


def keys(obj, expected, path):
    require(type(obj) is dict, 1, path, 'expected object', 2)
    missing = set(expected) - obj.keys()
    extra = obj.keys() - set(expected)
    require(
        not missing and not extra,
        1,
        path,
        f'key set: missing={sorted(missing)!r} extra={sorted(extra)!r}',
        2,
    )


def decimal(value, path):
    require(
        type(value) is str and DECIMAL.fullmatch(value) is not None,
        1,
        path,
        'expected canonical nonnegative decimal string',
        2,
    )
    return int(value)


def count(value, path):
    require(type(value) is int, 1, path, 'expected JSON integer, not boolean', 2)
    return value


def array(value, path):
    require(type(value) is list, 1, path, 'expected array', 2)


def check_format(manifest):
    v2 = type(manifest) is dict and manifest.get('format') == FORMAT_V2
    keys(
        manifest,
        ('format', 'slice', 'constants', *KINDS, 'totals', 'conclusion')
        + (('input_binding',) if v2 else ()),
        'manifest',
    )
    require(
        manifest['format'] in (FORMAT, FORMAT_V2),
        1,
        'format',
        'unsupported format',
        2,
    )
    if v2:
        binding = manifest['input_binding']
        keys(
            binding,
            (
                'metadata_sha256',
                'witnesses_sha256',
                'metadata_bytes',
                'witnesses_bytes',
                'records',
            ),
            'input_binding',
        )
        for key in ('metadata_sha256', 'witnesses_sha256'):
            value = binding[key]
            require(
                type(value) is str and SHA256.fullmatch(value) is not None,
                1,
                f'input_binding.{key}',
                'expected lowercase SHA256',
                2,
            )
        for key in ('metadata_bytes', 'witnesses_bytes'):
            value = count(binding[key], f'input_binding.{key}')
            require(value >= 0, 1, f'input_binding.{key}', 'negative byte count', 2)
        decimal(binding['records'], 'input_binding.records')
        for kind in ORBIT_KINDS:
            array(manifest[kind], kind)
        require(
            sum(len(manifest[kind]) for kind in ORBIT_KINDS)
            <= input_v2.MAX_ORBIT_OBJECTS,
            1,
            'manifest',
            'h55 orbit object limit is 1000000',
            2,
        )
    section = manifest['slice']
    keys(section, ('h', 'lower_exclusive', 'upper_inclusive', 'odd_integers'), 'slice')
    count(section['h'], 'slice.h')
    for key in ('lower_exclusive', 'upper_inclusive', 'odd_integers'):
        decimal(section[key], f'slice.{key}')
    section = manifest['constants']
    keys(section, ('K', 'A', 'F', 'T220', 'L400', 'derivation_sha256'), 'constants')
    for key in ('K', 'A', 'F', 'T220', 'L400'):
        decimal(section[key], f'constants.{key}')
    digest = section['derivation_sha256']
    require(
        type(digest) is str and SHA256.fullmatch(digest) is not None,
        1,
        'constants.derivation_sha256',
        'expected lowercase SHA256',
        2,
    )
    seen = {}
    orbit_keys = ('a', 'm', 'word', 'lower_exclusive', 'upper_inclusive', 'occupancy')
    for kind in ORBIT_KINDS:
        array(manifest[kind], kind)
        previous = None
        for i, obj in enumerate(manifest[kind]):
            label = f'{kind}[{i}]'
            keys(obj, orbit_keys + (('alpha',) if kind == 'residual' else ()), label)
            a = decimal(obj['a'], f'{label}.a')
            m = count(obj['m'], f'{label}.m')
            require(
                m >= 1 and a > 0 and a % 2 == 1 and a.bit_length() <= m,
                1,
                label,
                'noncanonical residue: require m>=1 and odd 0<a<2^m',
                2,
            )
            lo = decimal(obj['lower_exclusive'], f'{label}.lower_exclusive')
            hi = decimal(obj['upper_inclusive'], f'{label}.upper_inclusive')
            decimal(obj['occupancy'], f'{label}.occupancy')
            item = (m, a, lo, hi)
            require(
                previous is None or previous <= item,
                1,
                label,
                'array not numerically sorted by (m,a,lower,upper)',
                2,
            )
            require(
                item not in seen,
                1,
                label,
                f'repeated full orbit tuple, also at {seen.get(item)}',
                2,
            )
            seen[item] = label
            previous = item
            array(obj['word'], f'{label}.word')
            for j, letter in enumerate(obj['word']):
                count(letter, f'{label}.word[{j}]')
                require(
                    letter >= 1,
                    1,
                    f'{label}.word[{j}]',
                    'valuation must be positive',
                    2,
                )
            # Depth bounds belong to check 4, including the planted depth 3001.
            if kind == 'residual' and obj['alpha'] is not None:
                annotation = obj['alpha']
                keys(annotation, ('nu', 'bands'), f'{label}.alpha')
                count(annotation['nu'], f'{label}.alpha.nu')
                array(annotation['bands'], f'{label}.alpha.bands')
                previous_r = None
                for j, band in enumerate(annotation['bands']):
                    name = f'{label}.alpha.bands[{j}]'
                    keys(band, ('r', 'occupancy'), name)
                    r = count(band['r'], f'{name}.r')
                    decimal(band['occupancy'], f'{name}.occupancy')
                    require(
                        previous_r is None or previous_r <= r,
                        1,
                        name,
                        'bands not sorted by r',
                        2,
                    )
                    previous_r = r
    array(manifest['pinch'], 'pinch')
    previous_z = None
    for i, obj in enumerate(manifest['pinch']):
        label = f'pinch[{i}]'
        keys(obj, ('z', 'cutoff', 'occupancy'), label)
        z = count(obj['z'], f'{label}.z')
        require(z >= 1, 1, label, 'z must be positive', 2)
        decimal(obj['cutoff'], f'{label}.cutoff')
        decimal(obj['occupancy'], f'{label}.occupancy')
        require(
            previous_z is None or previous_z <= z,
            1,
            label,
            'PINCH array not sorted by z',
            2,
        )
        previous_z = z
    keys(manifest['totals'], (*KINDS, 'alpha_annotated'), 'totals')
    for key, value in manifest['totals'].items():
        decimal(value, f'totals.{key}')
    keys(
        manifest['conclusion'],
        ('residual_occupancy', 'unconditional_exclusion'),
        'conclusion',
    )
    decimal(
        manifest['conclusion']['residual_occupancy'], 'conclusion.residual_occupancy'
    )
    require(
        type(manifest['conclusion']['unconditional_exclusion']) is bool,
        1,
        'conclusion.unconditional_exclusion',
        'expected JSON boolean',
        2,
    )


@dataclass(frozen=True)
class Constants:
    K: int
    A: int
    F: int
    T220: int
    L400: int
    edges: tuple[int, ...]  # b_r is edges[r-1], including b_201.
    wire: dict
    parameters: dict | None = None
    dependency_sha256: dict | None = None


def derive_constants() -> Constants:
    """Execute the sole shared dependency anew; read no generated output."""
    path = SCANNER / 'util/certified.py'
    try:
        source_hash = hashlib.sha256(path.read_bytes()).hexdigest()
        kernel_path = SCANNER.parent / 'util/corner_kernel.py'
        kernel_hash = hashlib.sha256(kernel_path.read_bytes()).hexdigest()
        spec = importlib.util.spec_from_file_location('_symbolic_certified', path)
        require(
            spec is not None and spec.loader is not None,
            2,
            'constants.derivation',
            'cannot load certified derivation',
        )
        module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)
        values = module.constants()
    except (OSError, ImportError, ValueError) as exc:
        raise Rejection(2, 'constants.derivation', f'derivation failed: {exc}') from exc
    wire = {
        'K': values['K'],
        'A': values['A'],
        'F': values['floor_T_prime'],
        'T220': values['T_lo_2e220'],
        'L400': values['T_lo_2e400'],
        'derivation_sha256': source_hash,
    }
    edges = tuple(map(int, values['edges'])) + (int(wire['F']),)
    return Constants(
        *(int(wire[key]) for key in ('K', 'A', 'F', 'T220', 'L400')),
        edges,
        wire,
        values,
        {'certified.py': source_hash, 'corner_kernel.py': kernel_hash},
    )


def check_constants(manifest, constants):
    for key, expected in constants.wire.items():
        require(
            manifest['constants'][key] == expected,
            2,
            f'constants.{key}',
            'does not equal the re-executed derivation',
        )
    h = manifest['slice']['h']
    if manifest['format'] == FORMAT_V2:
        require(h == 55, 2, 'slice.h', 'wire v2 requires h=55')
        require(
            constants.dependency_sha256 == input_v2.NUMERICAL_HASHES,
            2,
            'constants.derivation',
            'h55 numerical dependency SHA256 differs',
        )
    else:
        require(h in COUNTS, 2, 'slice.h', 'only 50 and 54 are supported')
    upper = constants.F + (1 << h)
    expected = {
        'lower_exclusive': constants.F,
        'upper_inclusive': upper,
        'odd_integers': 1 << (h - 1),
    }
    for key, value in expected.items():
        require(
            int(manifest['slice'][key]) == value, 2, f'slice.{key}', f'expected {value}'
        )
    for kind in ORBIT_KINDS:
        for i, obj in enumerate(manifest[kind]):
            lo, hi = int(obj['lower_exclusive']), int(obj['upper_inclusive'])
            require(
                constants.F <= lo < hi <= upper,
                2,
                f'{kind}[{i}]',
                'clipped interval must satisfy F<=lower<upper<=slice upper',
            )


def occupancy(a: int, m: int, lo: int, hi: int) -> int:
    """Count (lo,hi] in a canonical class; never use a negative empty count."""
    if hi <= lo:
        return 0
    # This also handles enormous valid m without constructing 2^m.
    if lo >= 0 and m >= hi.bit_length():
        return int(lo < a <= hi)
    modulus = 1 << m
    return (hi - a) // modulus - (lo - a) // modulus


@dataclass(frozen=True)
class Support:
    label: str
    kind: str
    a: int
    m: int
    lo: int
    hi: int
    stated: int

    @property
    def size(self):
        return occupancy(self.a, self.m, self.lo, self.hi)

    @property
    def first(self):
        if not self.size:
            raise ValueError('empty support has no least member')
        if self.lo >= 0 and self.m >= self.hi.bit_length():
            return self.a
        modulus = 1 << self.m
        return self.a + ((self.lo - self.a) // modulus + 1) * modulus

    @property
    def last(self):
        if not self.size:
            raise ValueError('empty support has no greatest member')
        if self.lo >= 0 and self.m >= self.hi.bit_length():
            return self.a
        modulus = 1 << self.m
        return self.a + ((self.hi - self.a) // modulus) * modulus

    def contains(self, x):
        return self.lo < x <= self.hi and congruent(x, self.a, self.m)

    def clip(self, lo, hi):
        return Support(
            self.label, self.kind, self.a, self.m, max(lo, self.lo), min(hi, self.hi), 0
        )


def congruent(a: int, b: int, m: int) -> bool:
    difference = abs(a - b)
    return difference == 0 or (difference & -difference).bit_length() - 1 >= m


def intersection_size(left: Support, right: Support) -> int:
    if not congruent(left.a, right.a, min(left.m, right.m)):
        return 0
    finer = left if left.m >= right.m else right
    return occupancy(finer.a, finer.m, max(left.lo, right.lo), min(left.hi, right.hi))


def supports_from_manifest(manifest, constants):
    supports = []
    upper = constants.F + (1 << manifest['slice']['h'])
    for kind in KINDS:
        for i, obj in enumerate(manifest[kind]):
            label = f'{kind}[{i}]'
            if kind == 'pinch':
                z = obj['z']
                if z > (upper + 1).bit_length() - 1:
                    # Its least positive representative exceeds the slice.
                    # The empty set is exact; check 8 rejects the forbidden z.
                    a, m, lo, hi = 1, 1, constants.F, constants.F
                else:
                    a, m = (1 << z) - 1, z + 1
                    lo, hi = constants.F, min(upper, int(obj['cutoff']) - 1)
            else:
                a, m = int(obj['a']), obj['m']
                lo, hi = int(obj['lower_exclusive']), int(obj['upper_inclusive'])
            supports.append(Support(label, kind, a, m, lo, hi, int(obj['occupancy'])))
    return supports


@dataclass(frozen=True)
class Prefix:
    word: tuple[int, ...]
    c: int
    R: int
    W: int
    power3: int

    @property
    def n(self):
        return len(self.word)


def recompute_prefix(a: int, n: int) -> Prefix:
    y, c, R, W, power3, power2 = a, 0, 0, 0, 1, 1
    word = []
    for _ in range(n):
        numerator = 3 * y + 1
        valuation = (numerator & -numerator).bit_length() - 1
        y = numerator >> valuation
        R = 3 * R + (1 << c)
        c += valuation
        power2 *= 2
        W = 3 * W + (1 << c) - power2
        power3 *= 3
        word.append(valuation)
    return Prefix(tuple(word), c, R, W, power3)


def check_forcing(manifest):
    prefixes = {}
    for kind in ORBIT_KINDS:
        for i, obj in enumerate(manifest[kind]):
            label = f'{kind}[{i}]'
            prefix = recompute_prefix(int(obj['a']), len(obj['word']))
            require(
                obj['m'] >= prefix.c + 1,
                3,
                label,
                f'forcing needs m>=c_n+1={prefix.c + 1}; m={obj["m"]}',
            )
            if tuple(obj['word']) != prefix.word:
                j = next(
                    j
                    for j, (x, y) in enumerate(zip(obj['word'], prefix.word))
                    if x != y
                )
                raise Rejection(
                    3,
                    label,
                    f'word[{j}]={obj["word"][j]} but recomputed {prefix.word[j]}',
                )
            prefixes[label] = prefix
    return prefixes


def validate_depth(kind: str, n: int, *, K: int, cap: int, label: str) -> None:
    violations = []
    minimum = 0 if kind == 'residual' else 1
    if n < minimum:
        violations.append(f'n>={minimum}')
    if n > cap:
        violations.append(f'n<={cap} (cap)')
    if kind == 'dip' and n >= K:
        violations.append(f'n<K={K}')
    if kind == 'budget' and n > K - 172:
        violations.append(f'n<=K-172={K - 172}')
    require(not violations, 4, label, f'depth n={n} violates ' + '; '.join(violations))


def validate_dip_endpoint(support: Support, prefix: Prefix) -> None:
    require(support.size > 0, 4, support.label, 'zero-occupancy orbit object')
    B = (1 << prefix.c) - prefix.power3
    require(B > 0, 4, support.label, 'DIP requires B=2^c_n-3^n>0')
    require(
        support.first * B > prefix.R,
        4,
        support.label,
        f'DIP fails at x_min={support.first}: x_min*B must exceed R_n',
    )


def validate_dip(support: Support, prefix: Prefix, *, K: int, cap: int) -> None:
    validate_depth('dip', prefix.n, K=K, cap=cap, label=support.label)
    validate_dip_endpoint(support, prefix)


def validate_tail_guard(*, guard_bits: int, tail_blocks: int, label: str) -> None:
    require(
        (1 << (guard_bits + tail_blocks)) < 3**tail_blocks,
        4,
        label,
        'BUDGET tail guard fails: 2^guard_bits*2^tail_blocks < 3^tail_blocks',
    )


def budget_sides(x: int, prefix: Prefix, T220: int):
    n = prefix.n
    scale = 1 << 100
    left = (
        prefix.W * scale + ((1 << (prefix.c - n)) - 1) * (scale - 1) * (1 << (n + 1))
    ) * T220
    right = prefix.power3 * 3 * scale * ((x << 220) - T220)
    return left, right


def validate_budget(support: Support, prefix: Prefix, *, K: int, T220: int, cap: int):
    validate_depth('budget', prefix.n, K=K, cap=cap, label=support.label)
    require(support.size > 0, 4, support.label, 'zero-occupancy orbit object')
    validate_tail_guard(guard_bits=100, tail_blocks=171, label=support.label)
    left, right = budget_sides(support.last, prefix, T220)
    require(
        left > right,
        4,
        support.label,
        f'BUDGET fails at x_max={support.last}: strict W_n inequality',
    )


def crossings(prefix):
    return [(j, a - 1) for j, a in enumerate(prefix.word, 1) if a > 1]


def alpha_comparison(selected, r):
    """Return the integer numerator and denominator from the contract."""
    last_E = selected[-1][0] - r
    D, numerator = 0, 0
    for j, delta in selected:
        E = j - r
        numerator += (1 << D) * ((1 << delta) - 1) * (1 << E) * 3 ** (last_E - E)
        D += delta
    return numerator, 3**last_E


def validate_alpha_guard(j: int, r: int, K: int, label: str):
    require(
        6 * j + 150 <= K - r,
        4,
        label,
        f'ALPHA guard fails: 6*j_nu+150 <= K-r for j_nu={j}, r={r}',
    )


def validate_alpha(support, prefix, annotation, *, K, edges):
    label = f'{support.label}.alpha'
    nu = annotation['nu']
    require(nu >= 1, 4, label, 'ALPHA requires nu>=1')
    crossed = crossings(prefix)
    require(
        nu <= len(crossed),
        4,
        label,
        'nu exceeds recomputed crossings; j_nu unavailable',
    )
    selected = crossed[:nu]
    require(selected[-1][0] <= prefix.n, 4, label, 'j_nu must be <= n')
    occupied = []
    intersections = {}
    for r in range(1, 201):
        part = support.clip(edges[r], edges[r - 1])
        if part.size:
            occupied.append((r, part.size))
            intersections[r] = part
    require(
        sum(size for _, size in occupied) == support.size,
        4,
        label,
        'ALPHA bands leave uncovered support members',
    )
    listed = [(band['r'], int(band['occupancy'])) for band in annotation['bands']]
    require(
        listed == occupied,
        4,
        label,
        f'bands must equal occupied intersections {occupied!r}, once each',
    )
    for r, size in occupied:
        part = intersections[r]
        modulus = 1 << (r + 1)
        require(
            part.first % modulus == modulus - 1 and (size == 1 or part.m >= r + 1),
            4,
            f'{label}.band[{r}]',
            'first-order congruence fails for at least one member',
        )
        require(selected[0][0] - r >= 1, 4, f'{label}.band[{r}]', 'E_1(r) must be >=1')
        numerator, denominator = alpha_comparison(selected, r)
        require(
            numerator > denominator,
            4,
            f'{label}.band[{r}]',
            'alpha_nu(r) must be strictly greater than 1',
        )
        validate_alpha_guard(selected[-1][0], r, K, f'{label}.band[{r}]')


def check_certificates(manifest, constants, supports, prefixes):
    by_label = {support.label: support for support in supports}
    for kind in ORBIT_KINDS:
        for i, obj in enumerate(manifest[kind]):
            label = f'{kind}[{i}]'
            support, prefix = by_label[label], prefixes[label]
            if kind == 'dip':
                validate_dip(support, prefix, K=constants.K, cap=CAP)
            elif kind == 'budget':
                validate_budget(
                    support, prefix, K=constants.K, T220=constants.T220, cap=CAP
                )
            else:
                validate_depth(kind, prefix.n, K=constants.K, cap=CAP, label=label)
                require(support.size > 0, 4, label, 'zero-occupancy orbit object')
                if obj['alpha'] is not None:
                    require(
                        manifest['format'] != FORMAT_V2,
                        4,
                        f'{label}.alpha',
                        'h55 requires alpha=null',
                    )
                    validate_alpha(
                        support,
                        prefix,
                        obj['alpha'],
                        K=constants.K,
                        edges=constants.edges,
                    )


def check_occupancies(supports):
    for support in supports:
        actual = support.size
        require(
            support.stated == actual,
            5,
            support.label,
            f'occupancy stated={support.stated} recomputed={actual}',
        )


class IntervalBucket:
    def __init__(self, supports):
        self.entries = sorted((s.first, s.last, s.label, s) for s in supports)
        self.starts = [entry[0] for entry in self.entries]
        self.ends = [entry[1] for entry in self.entries]
        self.prefix_max = []
        largest = -1
        for end in self.ends:
            largest = max(largest, end)
            self.prefix_max.append(largest)

    def at(self, x):
        # Prefix maxima make this complete even for deliberately invalid
        # overlapping buckets passed directly by witness-validator controls.
        i = bisect_right(self.starts, x) - 1
        found = []
        while i >= 0 and self.prefix_max[i] >= x:
            support = self.entries[i][3]
            if support.contains(x):
                found.append(support)
            i -= 1
        return found


class SupportIndex:
    """Exact residue buckets, including singleton normalization in the slice.

    A singleton {x} is represented for indexing by x mod 2^B, where 2^B is
    larger than the slice top. This does not alter its clipped set. Every
    nonsingleton has m <= h-1. Thus only at most h+1 exponent levels occur,
    even if delivered singleton cylinders have extremely large m.
    """

    def __init__(self, supports, upper):
        self.singleton_bits = upper.bit_length()
        groups = defaultdict(list)
        for support in supports:
            if not support.size:
                continue
            if support.size == 1:
                key = (self.singleton_bits, support.first)
            else:
                key = (support.m, support.a)
            groups[key].append(support)
        self.buckets = {key: IntervalBucket(group) for key, group in groups.items()}
        self.levels = sorted({m for m, _ in self.buckets})

    def locate(self, x):
        found = []
        for m in self.levels:
            residue = x if m >= x.bit_length() else x % (1 << m)
            bucket = self.buckets.get((m, residue))
            if bucket is not None:
                found.extend(bucket.at(x))
        return found

    def check_disjointness(self):
        # Same-class intervals have aligned endpoints, so adjacent occupied
        # spans suffice. The visit order is specified in _index.md.
        ordered = sorted(self.buckets)
        for key in ordered:
            bucket = self.buckets[key]
            for previous, current in zip(bucket.entries, bucket.entries[1:]):
                require(
                    previous[1] < current[0],
                    6,
                    current[3].label,
                    f'support overlaps {previous[3].label} at x={current[0]}',
                )
        for m, a in ordered:
            finer = self.buckets[(m, a)]
            for k in self.levels:
                if k >= m:
                    break
                coarser = self.buckets.get((k, a % (1 << k)))
                if coarser is None:
                    continue
                # Both lists are disjoint internally now. Only intersecting
                # occupied spans can contain a common congruence-class member.
                i = j = 0
                while i < len(coarser.entries) and j < len(finer.entries):
                    coarse, fine = coarser.entries[i], finer.entries[j]
                    if coarse[1] < fine[0]:
                        i = bisect_right(coarser.ends, fine[0] - 1, lo=i + 1)
                        continue
                    if fine[1] < coarse[0]:
                        j = bisect_right(finer.ends, coarse[0] - 1, lo=j + 1)
                        continue
                    overlap = intersection_size(coarse[3], fine[3])
                    require(
                        overlap == 0,
                        6,
                        fine[3].label,
                        f'support overlaps {coarse[3].label}; intersection occupancy={overlap}',
                    )
                    if coarse[1] <= fine[1]:
                        i += 1
                    else:
                        j += 1


def check_partition(manifest, supports):
    totals = {kind: sum(s.size for s in supports if s.kind == kind) for kind in KINDS}
    expected = 1 << (manifest['slice']['h'] - 1)
    require(
        sum(totals.values()) == expected,
        7,
        'partition',
        f'occupancy sum={sum(totals.values())} expected={expected}',
    )
    totals['alpha_annotated'] = sum(
        support.size
        for support in supports
        if support.kind == 'residual'
        and manifest['residual'][int(support.label[9:-1])]['alpha'] is not None
    )
    for kind, actual in totals.items():
        require(
            int(manifest['totals'][kind]) == actual,
            7,
            f'totals.{kind}',
            f'stated={manifest["totals"][kind]} recomputed={actual}',
        )
    require(
        int(manifest['conclusion']['residual_occupancy']) == totals['residual'],
        7,
        'conclusion.residual_occupancy',
        f'expected {totals["residual"]}',
    )
    require(
        manifest['conclusion']['unconditional_exclusion'] == (totals['residual'] == 0),
        7,
        'conclusion.unconditional_exclusion',
        'must be true exactly when unconditional residual occupancy is zero',
    )
    return totals


def pinch_cutoff(z: int, L400: int) -> int:
    q = 1 << 90
    p3 = 3**z
    denominator = (1 << 400) * p3 * (q + 1)
    numerator = L400 * (p3 * (q + 1) + (1 << z) * q)
    return (numerator + denominator - 1) // denominator


def pinch_keep(x: int, z: int, L400: int) -> bool:
    q = 1 << 90
    return 3**z * ((x << 400) - L400) * (q + 1) >= (1 << z) * L400 * q


def validate_pinch_endpoints(z, cutoff, *, lower, upper, L400, label):
    a, modulus = (1 << z) - 1, 1 << (z + 1)
    threshold = max(cutoff, lower + 1)
    first = a + ((threshold - a + modulus - 1) // modulus) * modulus
    previous = first - modulus
    if lower < first <= upper:
        require(
            pinch_keep(first, z, L400),
            8,
            label,
            f'first kept member x={first} fails keep inequality',
        )
    if lower < previous <= upper:
        require(
            not pinch_keep(previous, z, L400),
            8,
            label,
            f'preceding member x={previous} satisfies keep inequality',
        )


def check_pinch(manifest, constants):
    upper = constants.F + (1 << manifest['slice']['h'])
    expected = list(range(1, (upper + 1).bit_length()))
    actual = [obj['z'] for obj in manifest['pinch']]
    if actual != expected:
        common = min(len(actual), len(expected))
        first = next((i for i in range(common) if actual[i] != expected[i]), common)
        wanted = f'z={expected[first]}' if first < len(expected) else 'end of inventory'
        found = f'z={actual[first]}' if first < len(actual) else 'end of inventory'
        raise Rejection(
            8,
            f'pinch[{first}]',
            'must list every z with 2^z-1<=slice upper exactly once; '
            f'expected {wanted}, found {found}',
        )
    for i, obj in enumerate(manifest['pinch']):
        label = f'pinch[{i}]'
        z = obj['z']
        cutoff = pinch_cutoff(z, constants.L400)
        require(
            int(obj['cutoff']) == cutoff,
            8,
            label,
            f'z={z} cutoff stated={obj["cutoff"]} recomputed={cutoff}',
        )
        validate_pinch_endpoints(
            z, cutoff, lower=constants.F, upper=upper, L400=constants.L400, label=label
        )


def retained_records(h: int, constants: Constants):
    """Read the exact public witness bytes, then parse the complete stream."""
    blobs = {}
    for suffix in ('json', 'tsv.gz'):
        path = SCANNER / f'assets/case_2e{h}.{suffix}'
        label = f'retained.case_2e{h}.{suffix}'
        try:
            blobs[suffix] = path.read_bytes()
        except OSError as exc:
            raise Rejection(9, label, f'cannot read public premise: {exc}', 2) from exc
        require(
            hashlib.sha256(blobs[suffix]).hexdigest() == PUBLIC_HASHES[h][suffix],
            9,
            label,
            'public witness SHA256 differs',
        )
    # Hash pinning identifies the exact retained JSON; do not import its
    # scanner/checker or treat its cached success fields as a replay.
    metadata = json.loads(blobs['json'])
    require(
        metadata['accounting']['candidate_count'] == COUNTS[h],
        9,
        'retained.metadata',
        'candidate count differs from the named public premise',
    )
    previous, seen = 0, 0
    kinds = Counter()
    try:
        with gzip.GzipFile(fileobj=io.BytesIO(blobs['tsv.gz']), mode='rb') as stream:
            header = (
                f'L369_CERT_V1\t{h}\t3000\t{constants.F}\t{constants.T220}\n'
            ).encode('ascii')
            require(
                stream.readline() == header, 9, 'retained.header', 'header mismatch', 2
            )
            for line_number, line in enumerate(stream, 2):
                label = f'retained.line[{line_number}]'
                require(
                    re.fullmatch(rb'[1-9][0-9]*\t[DB]\t[1-9][0-9]*\n', line)
                    is not None,
                    9,
                    label,
                    'malformed retained record',
                    2,
                )
                offset_bytes, kind_bytes, depth_bytes = line[:-1].split(b'\t')
                offset, depth = int(offset_bytes), int(depth_bytes)
                kind = 'DIP' if kind_bytes == b'D' else 'BUDGET'
                x = constants.F + offset
                require(
                    previous < offset <= 1 << h and x % 2 == 1,
                    9,
                    label,
                    'retained offsets must increase through odd slice members',
                )
                require(1 <= depth <= CAP, 9, label, 'retained depth out of range')
                previous = offset
                seen += 1
                kinds[kind] += 1
                yield x, kind, label
    except (OSError, EOFError) as exc:
        raise Rejection(
            9, 'retained.stream', f'gzip decoding failed: {exc}', 2
        ) from exc
    require(
        seen == COUNTS[h], 9, 'retained.stream', f'records={seen} expected={COUNTS[h]}'
    )
    for kind in ('DIP', 'BUDGET'):
        require(
            kinds[kind] == metadata['accounting'][kind],
            9,
            f'retained.{kind}',
            'per-kind count differs from the public metadata',
        )


def validate_retained(index, records, *, h, pinch_total):
    by_witness = {'DIP': Counter(), 'BUDGET': Counter()}
    located = Counter()
    seen = 0
    for x, kind, label in records:
        hits = index.locate(x)
        pinched = [s for s in hits if s.kind == 'pinch']
        other = [s for s in hits if s.kind != 'pinch']
        require(
            not pinched,
            9,
            label,
            f'{kind} x={x} lies in PINCH: {[s.label for s in pinched]}',
        )
        require(
            len(other) == 1,
            9,
            label,
            f'{kind} x={x} lies in {len(other)} DIP/BUDGET/R supports: '
            f'{[s.label for s in other]}',
        )
        by_witness[kind][other[0].kind] += 1
        located[other[0].kind] += 1
        seen += 1
    require(seen == COUNTS[h], 9, 'retained', f'located={seen} expected={COUNTS[h]}')
    require(
        pinch_total == PINCH_COUNTS[h],
        9,
        'totals.pinch',
        f'retained pinch complement must equal {PINCH_COUNTS[h]}',
    )
    return {
        'by_support_kind': {kind: located[kind] for kind in ORBIT_KINDS},
        'by_witness_kind': {
            kind: {target: by_witness[kind][target] for target in ORBIT_KINDS}
            for kind in ('DIP', 'BUDGET')
        },
    }


@dataclass(frozen=True)
class Report:
    totals: dict
    retained: dict
    metrics: dict | None = None

    @property
    def line(self):
        residual = self.totals['residual']
        return (
            'ACCEPT COMPLETE'
            if residual == 0
            else f'ACCEPT PARTIAL residual={residual}'
        )


def validate_v2_input(index, replay, *, pinch_total):
    """Require every freshly verified candidate to have one symbolic owner."""
    located = Counter()
    by_witness = {kind: Counter() for kind in ('DIP', 'BUDGET', 'S')}
    try:
        for x, kind, label in replay.records():
            hits = index.locate(x)
            pinched = [support for support in hits if support.kind == 'pinch']
            other = [support for support in hits if support.kind != 'pinch']
            require(not pinched, 9, label, f'{kind} x={x} lies in PINCH')
            require(
                len(other) == 1,
                9,
                label,
                f'{kind} x={x} lies in {len(other)} DIP/BUDGET/R supports',
            )
            # S earns no pointwise credit. Its only nonresidual owners can
            # be unconditional certificates already proved at stage 4.
            located[other[0].kind] += 1
            by_witness[kind][other[0].kind] += 1
    except input_v2.InputError as exc:
        raise Rejection(9, exc.obj, exc.reason, exc.code) from exc
    require(
        sum(located.values()) == replay.geometry.candidate_count,
        9,
        'input.membership',
        'located candidate count differs',
    )
    require(
        pinch_total == replay.geometry.pinch_count,
        9,
        'totals.pinch',
        'PINCH total differs from exact input complement',
    )
    return {
        'by_support_kind': {kind: located[kind] for kind in ORBIT_KINDS},
        'by_witness_kind': {
            kind: {target: by_witness[kind][target] for target in ORBIT_KINDS}
            for kind in by_witness
        },
        'input': replay.summary,
    }


def manifest_metrics(manifest, supports, stored_bytes):
    orbit = [support for support in supports if support.kind in ORBIT_KINDS]
    words = [obj['word'] for kind in ORBIT_KINDS for obj in manifest[kind]]
    return {
        'objects': {kind: len(manifest[kind]) for kind in KINDS},
        'orbit_objects': len(orbit),
        'singleton_objects': sum(support.size == 1 for support in orbit),
        'multiple_member_objects': sum(support.size > 1 for support in orbit),
        'maximum_prefix_depth': max(map(len, words), default=0),
        'maximum_modulus_exponent': max((support.m for support in orbit), default=0),
        'total_letters': sum(map(len, words)),
        'manifest_bytes': stored_bytes,
    }


def check_bytes(data: bytes, *, input_meta=None, input_witnesses=None) -> Report:
    """Production validation of one immutable manifest-byte snapshot."""
    manifest = parse_json(data)
    if type(manifest) is dict and manifest.get('format') == FORMAT_V2:
        require(
            len(data) <= input_v2.MAX_MANIFEST_BYTES,
            1,
            'manifest',
            'h55 manifest exceeds 128 MiB',
            2,
        )
    check_format(manifest)  # 1
    v2 = manifest['format'] == FORMAT_V2
    require(
        (input_meta is not None and input_witnesses is not None)
        if v2
        else (input_meta is None and input_witnesses is None),
        1,
        'command',
        'v2 requires --input-meta and --input-witnesses; v1 takes one manifest path',
        2,
    )
    constants = derive_constants()
    check_constants(manifest, constants)  # 2
    prefixes = check_forcing(manifest)  # 3
    supports = supports_from_manifest(manifest, constants)
    check_certificates(manifest, constants, supports, prefixes)  # 4
    check_occupancies(supports)  # 5
    upper = constants.F + (1 << manifest['slice']['h'])
    index = SupportIndex(supports, upper)
    index.check_disjointness()  # 6
    totals = check_partition(manifest, supports)  # 7
    check_pinch(manifest, constants)  # 8
    h = manifest['slice']['h']
    if v2:
        try:
            replay = input_v2.InputReplay(
                constants.parameters,
                manifest['input_binding'],
                input_meta,
                input_witnesses,
            )
        except input_v2.InputError as exc:
            raise Rejection(9, exc.obj, exc.reason, exc.code) from exc
        retained = validate_v2_input(index, replay, pinch_total=totals['pinch'])
    else:
        retained = validate_retained(
            index, retained_records(h, constants), h=h, pinch_total=totals['pinch']
        )  # 9
    return Report(totals, retained, manifest_metrics(manifest, supports, len(data)))


def main(argv=None) -> int:
    argv = sys.argv[1:] if argv is None else argv
    try:
        require(bool(argv), 1, 'command', 'expected one manifest path', 2)
        options = {}
        trailing = argv[1:]
        require(len(trailing) % 2 == 0, 1, 'command', 'expected option/value pairs', 2)
        for option, value in zip(trailing[::2], trailing[1::2]):
            require(
                option in ('--input-meta', '--input-witnesses')
                and option not in options,
                1,
                'command',
                f'unknown or repeated option {option!r}',
                2,
            )
            options[option] = value
        try:
            data = Path(argv[0]).read_bytes()
        except OSError as exc:
            raise Rejection(1, 'manifest', f'cannot read manifest: {exc}', 2) from exc
        report = check_bytes(
            data,
            input_meta=options.get('--input-meta'),
            input_witnesses=options.get('--input-witnesses'),
        )
    except Rejection as exc:
        print(exc.line)
        return exc.code
    print(report.line)
    return 0


if __name__ == '__main__':
    sys.exit(main())
