"""Exact full coset products, root-pair moments, source transfer and controls.

Run: uv run --no-sync python -O wiki/theory/g1_tower/L3739_complete_coset_transport/evidence/main.py
Default and --quick agree. Standard library and tools only; under ten seconds
and 100 MiB. Writes nothing. Reuses the exact Q(beta) helper of L3737.
Checks complete finite Fourier convolutions, the stated rational certificate,
28 full source-and-terminal residue identities, 1488 mark filters, the specified
same-word colored moments and periodic products. No Haar quadrature, asymptotic
claim or independent verification is supplied by these finite checks.
"""

import importlib.util
import sys
from collections import Counter
from fractions import Fraction as F
from functools import lru_cache
from pathlib import Path
from tools import Checker, evidence_parser

checker = Checker(quiet=True)
evidence_parser(__doc__).parse_args()
SOURCE = (
    Path(__file__).resolve().parents[2]
    / 'L3737_relative_return_transport/evidence/main.py'
)
spec = importlib.util.spec_from_file_location('relative_certificate', SOURCE)
mod = importlib.util.module_from_spec(spec)
sys.modules[spec.name] = mod
spec.loader.exec_module(mod)
Q, beta, lam = (mod.Quadratic, mod.BETA, mod.LAMBDA)
lo = F(3819660112501051517, 10**19)
hi = F(3819660112501051518, 10**19)
checker.check('beta interval lies in (0,1)', 0 < lo < hi < 1)
checker.check('beta lower isolating endpoint', lo * lo - 3 * lo + 1 > 0)
checker.check('beta upper isolating endpoint', hi * hi - 3 * hi + 1 < 0)


def multiply(p, q):
    out = Counter()
    for (i, x), ci in p.items():
        for (j, y), cj in q.items():
            out[i + j, x + y] += ci * cj
    return {key: val for key, val in out.items() if val}


def complete_energy(h, xs):
    f = {(t, x): 1 for t, x in xs}
    product = multiply(h, f)
    return sum((v * v for v in h.values())) + sum((v * v for v in product.values()))


def check_polyphase(n, count, q, a=3, c=1):
    xs = mod.orbit(n, count + 1, a, c)
    direct = Counter({(x % q, t, x // q): 1 for t, x in enumerate(xs[:-1])})
    transferred = Counter({(n % q, 0, n // q): 1})
    for t, x in enumerate(xs[:-1]):
        r, k = (x % (2 * q), x // (2 * q))
        if r % 2:
            j = (a * r + c) // 2
            residue, exponent = (j % q, a * k + j // q)
            checker.check('0 <= j // q <= a - 1', 0 <= j // q <= a - 1)
        else:
            residue, exponent = (r // 2, k)
        transferred[residue, t + 1, exponent] += 1
    transferred[xs[-1] % q, count, xs[-1] // q] -= 1
    checker.check(
        '{k: v for k, v in transferred.items() if v} == direct',
        {k: v for k, v in transferred.items() if v} == direct,
    )
    if q > n:
        checker.check('n // q == 0 and n % q == n', n // q == 0 and n % q == n)


def colored_difference(states, split, degree):
    colored = {(0, 0, 0): 1}
    for _ in range(degree):
        new = Counter()
        for (time, space, color), multiplicity in colored.items():
            for t, x in enumerate(states):
                new[time + t, space + x, color + (t >= split)] += multiplicity
        colored = new
    uncolored = Counter()
    for (time, space, _), multiplicity in colored.items():
        uncolored[time, space] += multiplicity
    return sum((v * v for v in uncolored.values())) - sum(
        (v * v for v in colored.values())
    )


states = mod.orbit(3, 5)
checker.check('states == [3, 5, 8, 4, 2]', states == [3, 5, 8, 4, 2])
weight = mod.full_weight(states, 1)


@lru_cache(None)
def coefficient(k, ell):
    result = Q()
    for (t, x), multiplicity in weight.items():
        j = k - t
        if ell - x == 2 * j:
            result += multiplicity * (-beta) ** abs(j)
    return result * mod.INVERSE_SQRT_FIVE


def certificate(trial, details=False):

    def total(k, ell):
        return (0 if ell % 2 else 2) * coefficient(k, ell)

    linear, quadratic = (Q(), Q())
    for k, ell, value in trial:
        linear += value * (2 if ell % 2 else 0) * coefficient(k, ell)
        for j, spatial, other in trial:
            quadratic += (
                value
                * other
                * F(1, 2)
                * (total(k + j, ell + spatial) + total(k - j, ell - spatial))
            )
    saving = F(1, 4) * (2 * linear - quadratic)
    if details:
        return (linear, quadratic)
    return (saving, lam * (coefficient(0, 0) - saving))


repaired_trial = [(1, 3, F(1, 4)), (2, -1, F(1, 4)), (3, -3, F(1, 4))]
repaired_saving, repaired_upper = certificate(repaired_trial)
repaired_linear, repaired_quadratic = certificate(repaired_trial, details=True)
checker.check(
    'full old-metric energy', lam * coefficient(0, 0) == Q(F(36, 5), F(-14, 5))
)
checker.check(
    'old-metric energy exceeds six', (lam * coefficient(0, 0)).interval(lo, hi)[0] > 6
)
checker.check('exact linear return moment', repaired_linear == Q(F(3, 10), F(3, 10)))
checker.check(
    'exact quadratic return moment', repaired_quadratic == Q(F(69, 80), F(-51, 80))
)
checker.check(
    'repaired_saving == Q(F(-21, 320), F(99, 320))',
    repaired_saving == Q(F(-21, 320), F(99, 320)),
)
checker.check(
    'repaired_upper == Q(F(567, 80), F(-917, 320))',
    repaired_upper == Q(F(567, 80), F(-917, 320)),
)
checker.check(
    'repaired_upper.interval(lo, hi)[1] < F(5993, 1000) < 6',
    repaired_upper.interval(lo, hi)[1] < F(5993, 1000) < 6,
)
even = {key: value for key, value in weight.items() if key[1] % 2 == 0}
odd = {key: value for key, value in weight.items() if key[1] % 2}
minus = {key: value * (-1 if key[1] % 2 else 1) for key, value in weight.items()}
left = multiply(weight, minus)
right = Counter(multiply(even, even))
for key, value in multiply(odd, odd).items():
    right[key] -= value
right = {key: value for key, value in right.items() if value}
checker.check('left == right', left == right)
checker.check(
    'all((ell % 2 == 0 for _, ell in left))', all((ell % 2 == 0 for _, ell in left))
)
quarter_turn = {
    key: value * (1 if key[1] // 2 % 2 == 0 else -1) for key, value in left.items()
}
four_root_product = multiply(left, quarter_turn)
checker.check(
    'all((ell % 4 == 0 for _, ell in four_root_product))',
    all((ell % 4 == 0 for _, ell in four_root_product)),
)
arithmetic_four = {key: value for key, value in weight.items() if key[1] % 4 == 0}
checker.check(
    'arithmetic_four == {(0, 0): 6, (-1, 4): 1, (1, -4): 1}',
    arithmetic_four == {(0, 0): 6, (-1, 4): 1, (1, -4): 1},
)


def mul6(left, right):
    a, b = left
    c, d = right
    return (a * c - b * d, a * d + b * c + 6 * b * d)


checker.check('mul6((6, -1), (0, 1)) == (1, 0)', mul6((6, -1), (0, 1)) == (1, 0))
checker.check('mul6((6, -1), (0, 6)) == (6, 0)', mul6((6, -1), (0, 6)) == (6, 0))
source_shift_columns = [(j + 3) % 4 for j in range(4)]
checker.check(
    'len(set(source_shift_columns)) == 4', len(set(source_shift_columns)) == 4
)
h = {(0, 0): 1, (1, 3): -1, (2, 5): -1}
filtered_energy = complete_energy(h, [(0, 3), (1, 5)])
original_energy = complete_energy(h, list(enumerate(mod.orbit(3, 3))))
checker.check(
    '(filtered_energy, original_energy) == (11, 10)',
    (filtered_energy, original_energy) == (11, 10),
)
polyphase_cases = 0
for n, count, a, c in (
    (3, 5, 3, 1),
    (7, 5, 3, 1),
    (39, 5, 3, 1),
    (13719698702457, 128, 3, 1),
    (1, 7, 3, -1),
    (5, 12, 3, -1),
    (13, 28, 5, 1),
):
    for q in (2, 4, 8, 1 << n.bit_length()):
        check_polyphase(n, count, q, a, c)
        polyphase_cases += 1
relation = [5, -6, -2, 2, 1]
resonance = []
for n in (7, 39):
    xs = mod.orbit(n, 5)
    checker.check(
        '[x % 2 for x in xs[:4]] == [1, 1, 1, 0]',
        [x % 2 for x in xs[:4]] == [1, 1, 1, 0],
    )
    discrepancy = sum((r * x for r, x in zip(relation, xs)))
    checker.check('discrepancy == (7 - n) // 16', discrepancy == (7 - n) // 16)
    differences = [colored_difference(xs, 3, k) for k in range(1, 9)]
    resonance.append(
        {
            'source': n,
            'states': xs,
            'relation_discrepancy': discrepancy,
            'colored_differences_1_to_8': differences,
        }
    )
checker.check(
    "resonance[0]['colored_differences_1_to_8'] == [0] * 7 + [9408]",
    resonance[0]['colored_differences_1_to_8'] == [0] * 7 + [9408],
)
checker.check(
    "resonance[1]['colored_differences_1_to_8'] == [0] * 8",
    resonance[1]['colored_differences_1_to_8'] == [0] * 8,
)
filter_cases = 0
for a, c in ((3, 1), (3, -1), (5, 1), (5, -1), (7, 1)):
    b = a - 2
    for n in range(1, 300, 2):
        y = b * n + c
        if y == 0:
            continue
        d = (y & -y).bit_length() - 1
        m = y >> d
        xs = mod.orbit(n, d + 1, a, c)
        checker.check(
            'all((b * xs[j] + c == a ** j * 2 ** (d - j) * m for j in range(d + 1)))',
            all((b * xs[j] + c == a**j * 2 ** (d - j) * m for j in range(d + 1))),
        )
        for dp in range(1, d + 1):
            selected = [j for j, x in enumerate(xs) if (b * x + c) % 2**dp == 0]
            checker.check(
                'selected == list(range(d - dp + 1))',
                selected == list(range(d - dp + 1)),
            )
            filter_cases += 1
checker.check('all 28 source-transfer cases retained', polyphase_cases == 28)
checker.check('all 1488 mark-filter cases retained', filter_cases == 1488)
periodic = []
for n, a, c, p in ((1, 3, -1, 1), (1, 3, 1, 2), (5, 3, -1, 3), (13, 5, 1, 7)):
    energy = mod.periodic_product(n, a, c, p, 3 * p + 1)
    checker.check('energy == 2 + 2 * p', energy == 2 + 2 * p)
    periodic.append({'source': n, 'a': a, 'c': c, 'period': p, 'energy': energy})
raise SystemExit(checker.finish())
