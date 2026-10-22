"""Exact author controls for centered pairs and their two failed suppliers.

No floating Fourier values are used. Group-ring counters check identities;
rational interval bounds check the positive-peak witness. Infinite claims
rest on the accompanying proofs, not on the finite domains checked here.
"""

from __future__ import annotations

from collections import Counter, defaultdict
from fractions import Fraction
from itertools import product
from math import gcd


def carry(word: tuple[int, ...]) -> int:
    value = 0
    for i, bit in enumerate(word):
        value = 3**bit * value + bit * 2**i
    return value


def pair_data(
    profile: tuple[int, ...], last: int | None = None,
) -> tuple[int, list[int], int, int]:
    """Return original base, mixed increments, centered base and conductor."""
    tail = 0 if last is None else last
    ds = [4**i * 3 ** (sum(profile[i + 1:]) + tail)
          for i in range(len(profile))]
    increments = [d for k, d in zip(profile, ds) if k == 1]
    base = sum((0, 1, 5)[k] * d for k, d in zip(profile, ds))
    center = sum((-9, 0, 25)[k] * d for k, d in zip(profile, ds))
    delta = sum((4 - 3**k) * d for k, d in zip(profile, ds))
    if last is not None:
        base += 4**len(profile) * last
        center += 4**len(profile) * (-3, 5)[last]
        delta += 4**len(profile) * (2 - 3**last)
    return base, increments, center, delta


def expand(base: int, increments: list[int], signed: bool = False) -> Counter[int]:
    result = Counter({base: 1})
    choices = (-1, 1) if signed else (0, 1)
    for d in increments:
        next_result: Counter[int] = Counter()
        for value, count in result.items():
            for coefficient in choices:
                next_result[value + coefficient * d] += count
        result = next_result
    return result


def modulo(values: Counter[int], d: int) -> Counter[int]:
    result: Counter[int] = Counter()
    for value, count in values.items():
        result[value % d] += count
    return result


def pair_identity_checks() -> dict[str, bool]:
    """All 8190 words and 1820 pair profiles of lengths 1 through 12."""
    laws_ok = centers_ok = merges_ok = repetitions_ok = True
    mutation_caught = local_phase_caught = False
    words = profiles = repetitions = 0
    for length in range(1, 13):
        groups: dict[tuple[tuple[int, ...], int | None], Counter[int]] = defaultdict(Counter)
        for word in product((0, 1), repeat=length):
            k, s = sum(word), carry(word)
            p = tuple(word[i] + word[i + 1] for i in range(0, length - 1, 2))
            last = word[-1] if length % 2 else None
            groups[p, last][s] += 1
            words += 1
            a = length // 2
            u, v = word[:a], word[a:]
            j = sum(u)
            alpha, beta = 3**(k - j), 2**a
            du, dv = 2**a - 3**j, 2**len(v) - 3**sum(v)
            delta = 2**length - 3**k
            tu, tv = 2 * carry(u) - 3 * du, 2 * carry(v) - 3 * dv
            merges_ok &= alpha * du + beta * dv == delta
            merges_ok &= alpha * tu + beta * tv == 2 * s - 3 * delta
            local_phase_caught |= (3 * alpha * du) % abs(delta) != 0
            if length <= 10:
                q, b = 2**length, 3**k
                for r in (2, 3, 4):
                    scale = sum(q**i * b**(r - 1 - i) for i in range(r))
                    repetitions_ok &= carry(word * r) == s * scale
                    repetitions_ok &= (q - b) * scale == q**r - b**r
                    if s % abs(q - b) == 0:
                        repetitions_ok &= carry(word * r) % abs(q**r - b**r) == 0
                    repetitions += 1
        for (p, last), actual in groups.items():
            base, ds, e, delta = pair_data(p, last)
            k = sum(p) + (0 if last is None else last)
            laws_ok &= actual == expand(base, ds)
            laws_ok &= sum(actual.values()) == 2**len(ds)
            centers_ok &= delta == 2**length - 3**k
            centers_ok &= 2 * base + sum(ds) - 3 * delta == e
            d = abs(delta)
            gamma = pow(2, -1, d)
            centered = expand(gamma * e, [gamma * v for v in ds], signed=True)
            centers_ok &= modulo(centered, d) == modulo(actual, d)
            mutation_caught |= modulo(expand(0, ds), d) != modulo(actual, d)
            profiles += 1
    return {
        'pair laws and coverage': laws_ok and words == 8190 and profiles == 1820,
        'global centered phases and both conductor signs': centers_ok,
        'balanced center and conductor identities': merges_ok,
        'repetition identities and divisibility': repetitions_ok and repetitions == 6138,
        'deleting the actual offset is detected': mutation_caught,
        'deleting one local-conductor phase is detected': local_phase_caught,
    }


def recurrence_check() -> bool:
    """Equation (16), as integer group rings for L<=8 at four global moduli."""
    laws: dict[tuple[int, int], Counter[int]] = {}
    for length in range(9):
        for k in range(length + 1):
            laws[length, k] = Counter()
        for word in product((0, 1), repeat=length):
            k = sum(word)
            t = 2 * carry(word) - 3 * (2**length - 3**k)
            laws[length, k][t] += 1
    ok = True
    for d in (5, 13, 37, 139):
        for length in range(2, 9):
            for k in range(length + 1):
                merged: Counter[int] = Counter()
                for j, pair_offsets in enumerate(((-9,), (-1, 1), (25,))):
                    if not 0 <= k - j <= length - 2:
                        continue
                    for offset in pair_offsets:
                        for t, count in laws[length - 2, k - j].items():
                            merged[(3**(k - j) * offset + 4 * t) % d] += count
                ok &= merged == modulo(laws[length, k], d)
    return ok


def deep_multiplier_check() -> bool:
    """Formula (11), using A_star=64 on the 43 positive cells up to A=12."""
    ok = True
    count = 0
    for a in range(1, 13):
        for k in range(1, a + 1):
            q, b = 2**a, 3**k
            if q <= b:
                continue
            d = q - b
            r = 2 * max(1, (q + 2 * d - 1) // (2 * d), (64 + 2 * a - 1) // (2 * a))
            ok &= r % 2 == 0 and r * a >= 64 and r * d >= q
            ok &= 2 * b**r <= q**r
            count += 1
    return ok and count == 43


def peak_check() -> bool:
    """All 4368 orientations in (17) for n=1,2,3; no transcendental rounding."""
    ok = True
    words = 0
    for n in (1, 2, 3):
        d = 2**(24 * n) - 3**(14 * n)
        h = pow(3**(10 * n), -1, d)
        lo = 2**(14 * n + 1) - (2**(6 * n) + 1) * 3**(4 * n)
        hi = 3 * 2**(14 * n) - (2**(6 * n + 1) + 1) * 3**(4 * n)
        ok &= gcd(h, d) == 1 and 2 * d >= 2**(24 * n)
        ok &= 0 < lo <= hi < d
        ok &= 1 - 20 * Fraction(hi, d)**2 > Fraction(999, 1000)
        for orientations in product((0, 1), repeat=4 * n):
            middle = tuple(bit for orientation in orientations
                           for bit in ((1, 0) if orientation == 0 else (0, 1)))
            word = (0,) * (6 * n) + middle + (1,) * (10 * n)
            representative = 2**(6 * n) * carry(middle) + 2**(14 * n) - 3**(4 * n)
            ok &= h * carry(word) % d == representative
            ok &= lo <= representative <= hi
            words += 1
    return ok and words == 4368


def literal_profile(x: int, pairs: int) -> tuple[int, ...]:
    result = []
    for _ in range(pairs):
        weight = 0
        for _ in range(2):
            bit = x % 2
            weight += bit
            x = (3 * x + 1) // 2 if bit else x // 2
        result.append(weight)
    return tuple(result)


def interval_obstruction_check() -> bool:
    """Derive (22)-(24), their repetitions, and the three actual trajectories."""
    p = (2, 1, 1, 1)
    base, ds, e, d = pair_data(p)
    ok = (base, ds, e, d) == (283, [36, 48, 64], 675, 13)
    ok &= e - ds[-1] == 47 * d
    signed = expand(e, ds, signed=True)
    ok &= 0 not in modulo(signed, d)

    def distance(x: int) -> int:
        return min(x % d, (-x) % d)

    for h in range(d):
        ok &= distance(h * e) <= sum(distance(h * x) for x in ds)
    for r in (1, 2, 3, 14, 15):
        _, repeated_ds, repeated_e, repeated_d = pair_data(p * r)
        ok &= repeated_d == 256**r - 243**r
        ok &= repeated_e - sum(repeated_ds[2::3]) == 47 * repeated_d
    ok &= 2 * 243**14 < 256**14 and 2 * 243**13 > 256**13
    ok &= base == 283 and base + sum(ds) == 431
    candidates = [x for x in range(22, 34) if x % 4 == 3]
    ok &= candidates == [23, 27, 31]
    ok &= [literal_profile(x, 4) for x in candidates] == [
        (2, 1, 0, 1), (2, 1, 2, 2), (2, 2, 1, 1),
    ]
    ok &= all(literal_profile(x, 4) != p for x in range(22, 34))
    # A mistaken allowance of zero orientations creates the false closure.
    ok &= (e - 64) % d == 0 and all(value % d != 0 for value in signed)
    return ok


def center_sign_check() -> bool:
    early = pair_data((2,) * 7 + (0,) * 5)
    late = pair_data((0,) * 5 + (2,) * 7)
    return early[2:] == (-26449571, 11994247) and late[2:] == (9725983339, 11994247)
