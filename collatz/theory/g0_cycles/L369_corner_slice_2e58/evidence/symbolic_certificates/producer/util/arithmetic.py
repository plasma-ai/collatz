"""Exact arithmetic for the two retained slices; no generated constants are read.

Depth counts odd-to-odd blocks of the shortcut map. R is the affine offset;
W is the BUDGET debt. These quantities intentionally have separate names.
"""

from dataclasses import dataclass
import hashlib
import importlib.util
from pathlib import Path


CAP = 3000
CLASS_LIMIT = 1 << 22
HEIGHTS = (50, 54)
EXPECTED = {50: 332, 54: 581384}
PINCHED = {50: 562949953420980, 54: 9007199254159608}
ADAPTER = Path('collatz/theory/g0_cycles/L369_corner_slice_2e58/'
               'evidence/bounded_scanner/util/certified.py')


def require(condition, reason):
    if not condition:
        raise ValueError(reason)


def repository_root():
    for path in Path(__file__).resolve().parents:
        if (path / 'pyproject.toml').is_file() and (path / ADAPTER).is_file():
            return path
    raise ValueError('cannot locate the repository constant derivation')


@dataclass(frozen=True)
class Context:
    root: Path
    K: int
    A: int
    F: int
    T220: int
    L400: int
    digest: str
    edges: tuple
    reference: dict

    def wire(self):
        return {'K': str(self.K), 'A': str(self.A), 'F': str(self.F),
                'T220': str(self.T220), 'L400': str(self.L400),
                'derivation_sha256': self.digest}

    def upper(self, h):
        require(type(h) is int and h in HEIGHTS, 'only h = 50 and h = 54 are supported')
        return self.F + (1 << h)

    def cutoff(self, z):
        q = 1 << 90
        power = 3**z
        numerator = self.L400 * (power * (q + 1) + (1 << z) * q)
        denominator = (1 << 400) * power * (q + 1)
        return -(-numerator // denominator)

    def keep(self, z, x):
        q = 1 << 90
        return (3**z * (x * (1 << 400) - self.L400) * (q + 1)
                >= (1 << z) * self.L400 * q)


def load_context():
    """A fresh adapter execution for each invocation; no disk cache is consumed."""
    root = repository_root()
    path = root / ADAPTER
    spec = importlib.util.spec_from_file_location('_symbolic_constant_adapter', path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    constants = module.constants()
    floor = int(constants['floor_T_prime'])
    lo, hi = int(constants['T_lo_2e400']), int(constants['T_hi_2e400'])
    # The adapter certifies r = 1..200; the contract also uses b_201 = F.
    numerator = 3**201 + 2**201
    denominator = (1 << 400) * 3**201
    require(lo * numerator // denominator == hi * numerator // denominator == floor,
            'band 201 is not certified at the floor')
    edges = (0, *(int(edge) for edge in constants['edges']), floor)
    return Context(root, int(constants['K']), int(constants['A']), floor,
                   int(constants['T_lo_2e220']), lo,
                   hashlib.sha256(path.read_bytes()).hexdigest(), edges, constants)


def occupancy(a, m, lower, upper):
    if upper <= lower:
        return 0
    period = 1 << m
    return (upper - a) // period - (lower - a) // period


def first_member(a, m, lower):
    period = 1 << m
    return a + period * ((lower - a) // period + 1)


def last_member(a, m, upper):
    period = 1 << m
    return a + period * ((upper - a) // period)


def valuation(value):
    require(value > 0, 'valuation requires a positive integer')
    return (value & -value).bit_length() - 1


@dataclass(frozen=True, slots=True)
class OrbitData:
    word: tuple
    c: int
    R: int
    W: int
    power3: int
    y: int


def recompute(a, depth):
    """Replay from a, then derive both sums backwards, separately from search."""
    y, cumulative = a, 0
    word, sums = [], [0]
    for _ in range(depth):
        numerator = 3 * y + 1
        letter = valuation(numerator)
        y = numerator >> letter
        cumulative += letter
        word.append(letter)
        sums.append(cumulative)
    R = W = 0
    power3 = 1
    for j in range(depth, 0, -1):
        R += power3 * (1 << sums[j - 1])
        W += power3 * ((1 << sums[j]) - (1 << j))
        power3 *= 3
    require((1 << cumulative) * y == power3 * a + R, 'affine identity failed')
    return OrbitData(tuple(word), cumulative, R, W, power3, y)


def forced_prefix(a, m, cap=CAP):
    """Return only letters fixed for the entire class modulo 2^m."""
    y, cumulative, R, W, power3 = a, 0, 0, 0, 1
    word = []
    while len(word) < cap:
        numerator = 3 * y + 1
        letter = valuation(numerator)
        if cumulative + letter + 1 > m:
            break
        R = 3 * R + (1 << cumulative)
        cumulative += letter
        word.append(letter)
        W = 3 * W + (1 << cumulative) - (1 << len(word))
        power3 *= 3
        y = numerator >> letter
    return OrbitData(tuple(word), cumulative, R, W, power3, y)


def depth_violations(kind, depth, K, cap=CAP):
    """All violated semantic depth bounds, including the primitive large-K test."""
    failures = []
    minimum = 0 if kind == 'residual' else 1
    if depth < minimum:
        failures.append(f'n >= {minimum}')
    if depth > cap:
        failures.append(f'n <= {cap} (cap)')
    if kind == 'dip' and depth >= K:
        failures.append('n < K')
    if kind == 'budget' and depth > K - 172:
        failures.append('n <= K - 172')
    return failures


def dip_passes(x_min, c, R, power3):
    difference = (1 << c) - power3
    return difference > 0 and x_min * difference > R


def budget_passes(x_max, depth, c, W, power3, T220):
    left = (W * (1 << 100)
            + ((1 << (c - depth)) - 1) * ((1 << 100) - 1) * (1 << (depth + 1)))
    right = 3 * power3 * (1 << 100) * (x_max * (1 << 220) - T220)
    return left * T220 > right


def object_key(obj):
    return (obj['m'], int(obj['a']), int(obj['lower_exclusive']),
            int(obj['upper_inclusive']))


def orbit_object(a, m, word, lower, upper, kind):
    count = occupancy(a, m, lower, upper)
    require(count > 0, 'never emit an empty orbit support')
    result = {'a': str(a), 'm': m, 'word': list(word),
              'lower_exclusive': str(lower), 'upper_inclusive': str(upper),
              'occupancy': str(count)}
    if kind == 'residual':
        result['alpha'] = None
    return result


def update_totals(manifest):
    totals = {kind: str(sum(int(obj['occupancy']) for obj in manifest[kind]))
              for kind in ('dip', 'budget', 'pinch', 'residual')}
    totals['alpha_annotated'] = str(sum(int(obj['occupancy'])
                                         for obj in manifest['residual']
                                         if obj['alpha'] is not None))
    manifest['totals'] = totals
    manifest['conclusion'] = {'residual_occupancy': totals['residual'],
                              'unconditional_exclusion': totals['residual'] == '0'}


def sort_objects(manifest):
    for kind in ('dip', 'budget', 'residual'):
        manifest[kind].sort(key=object_key)
    manifest['pinch'].sort(key=lambda obj: obj['z'])
