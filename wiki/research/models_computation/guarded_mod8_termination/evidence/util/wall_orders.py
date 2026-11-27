"""Exact orders of 2 at the reduced denominators of three expanding wall families.

Run from the repository root with uv run --no-sync python and this path, or
through the folder's main.py. It reads the retained witness
assets/wall_orders.json and factors nothing. For the words (110)^A 10,
(110)^A 1010 and (110)^A 0 with A <= 34 and 3^k > 2^m (k ones, length m) it
recomputes the reduced denominator q of the rational center -b/(3^k - 2^m)
twice (from the affine constant b and as the fixed point of the composed
branch maps), checks that each word is cyclically 111-free, checks the
retained factorization of q (the product, and every factor prime), and
certifies P = ord_q(2): P divides the Carmichael exponent of q, 2^P = 1 and
2^(P/l) != 1 modulo q for every prime l dividing P, the primes of P read from
the retained factorizations of p - 1 for each prime p dividing q. A prime
below 10^10 is proved by trial division; a larger one by its retained
Pocklington certificate (a base a and a fully factored F dividing n - 1 with
F^2 > n, a^(n-1) = 1 and gcd(a^((n-1)/l) - 1, n) = 1 for each prime l of F),
whose primes are proved the same way. It prints, per wall, k, m, the growth
allowance k log2(3)/m, q, P, log P / log q and L1235's normalized ratio
P/[sqrt(q) A(q)(1 + log q)], A(q) the sum of d^(-1/2) over divisors d of q,
then the counts the research page quotes, pinned. At each composite q it
counts the characters modulo q trivial on <2> by conductor, by Moebius
inversion of phi(f)/ord_f(2) over the divisors f of q; below 10^7 it
recomputes every conductor from its definition with exact discrete
logarithms. At every q below 10^7 it computes the exact largest
discrepancy |#(cH in I) - P|I|/q| over all cosets cH of H = <2> and all
runs I of consecutive integers in [0, q), with integer arithmetic, and
compares it with L1235's bound sqrt(q) A(q)(1 + log q) and with the
research page's conductor bound 2 + 2 max 2^omega(q/f) sqrt(f) log f, the
maximum over the conductors f > 1 of the characters trivial on <2>, which
is also printed at each composite q. Logarithms, square roots, the printed
ratios and both comparisons are floating point; the primality, order,
conductor and discrepancy statements are exact. It needs numpy and the
repository's tools package; one run takes under thirty seconds and under
1 GiB of memory, and there is no reduced mode. Finite data only: no row is
evidence for an unbounded supply of walls.
"""

from __future__ import annotations

import json
import math
from fractions import Fraction
from itertools import product
from pathlib import Path

import numpy as np

from tools import Checker

ASSET = Path(__file__).resolve().parent.parent / 'assets' / 'wall_orders.json'
TRIAL_BOUND = 10**10
ENUMERATION_BOUND = 10**7

# rows of the walls the page names, recorded from this driver
ROW_PINS = {
    ('B1', 5): (46075, 720),
    ('B1', 6): (545747, 545746),
    ('B1', 7): (5960299, 594604),
    ('B2', 7): (9492289, 296634),
    ('B0', 25): (642340123965938265351113, 55789865660943684),
}

# counts of characters trivial on <2> by conductor, recorded from this driver
CONDUCTOR_PINS = {
    5960299: {1: 1, 431: 9},
}

# exact largest coset discrepancies, recorded from this driver
DISCREPANCY_PINS = {
    46075: Fraction(292556, 9215),
    5960299: Fraction(112649340, 5960299),
    9492289: Fraction(14196089520, 9492289),
}


def sieve(limit: int) -> list[int]:
    """Return the primes up to ``limit``."""
    flags = bytearray([1]) * (limit + 1)
    flags[0:2] = b'\x00\x00'
    for n in range(2, math.isqrt(limit) + 1):
        if flags[n]:
            flags[n * n :: n] = bytearray(len(flags[n * n :: n]))
    return [n for n in range(limit + 1) if flags[n]]


def certify_primes(
    claimed: set[int], certificates: dict[str, dict], small: list[int]
) -> tuple[set[int], list[str]]:
    """Prove each claimed prime by trial division or a Pocklington certificate."""
    proved: set[int] = set()
    failures = []
    for n in sorted(claimed):
        if n < 2:
            failures.append(f'{n} is not prime')
        elif n < TRIAL_BOUND:
            # no prime up to sqrt(n) divides n
            root = math.isqrt(n)
            if all(n % p for p in small if p <= root and p != n):
                proved.add(n)
            else:
                failures.append(f'{n} fails trial division')
        else:
            # Pocklington: every prime factor of n is 1 mod F, so exceeds sqrt(n)
            cert = certificates.get(str(n))
            if cert is None:
                failures.append(f'{n} has no certificate')
                continue
            base = cert['base']
            part = math.prod(ell**e for ell, e in cert['F'])
            ok = (n - 1) % part == 0 and part * part > n
            ok = ok and all(ell in proved for ell, _ in cert['F'])
            ok = ok and pow(base, n - 1, n) == 1
            ok = ok and all(
                math.gcd(pow(base, (n - 1) // ell, n) - 1, n) == 1
                for ell, _ in cert['F']
            )
            if ok:
                proved.add(n)
            else:
                failures.append(f'{n} certificate fails')
    return proved, failures


def affine_constant(word: str) -> int:
    """The constant b with T^m(x) = (3^k x + b)/2^m along the word."""
    b = 0
    for i, bit in enumerate(word):
        if bit == '1':
            b = 3 * b + (1 << i)
    return b


def center_denominator(word: str) -> int:
    """The denominator of the fixed point of the composed branch maps."""
    slope, shift = Fraction(1), Fraction(0)
    for bit in word:
        if bit == '1':
            slope, shift = 3 * slope / 2, (3 * shift + 1) / 2
        else:
            slope, shift = slope / 2, shift / 2
    return (shift / (1 - slope)).denominator


def local_order(p: int, j: int, pm1: dict[int, int]) -> int:
    """The order of 2 modulo p^j, from the factorization of p - 1."""
    modulus = p**j
    order = (p - 1) * p ** (j - 1)
    for ell in sorted(set(pm1) | ({p} if j > 1 else set())):
        while order % ell == 0 and pow(2, order // ell, modulus) == 1:
            order //= ell
    return order


def conductor_counts(
    fac: dict[int, int], pm1s: dict[int, dict[int, int]]
) -> dict[int, int]:
    """Count the characters mod q trivial on <2> by conductor, by Moebius inversion."""
    primes = sorted(fac)
    divisor_count = {}
    for exps in product(*(range(fac[p] + 1) for p in primes)):
        phi, order = 1, 1
        for p, j in zip(primes, exps):
            if j:
                phi *= (p - 1) * p ** (j - 1)
                order = math.lcm(order, local_order(p, j, pm1s[p]))
        if phi % order:
            raise ValueError('order does not divide phi')
        divisor_count[exps] = phi // order
    counts = {}
    for exps in divisor_count:
        total = 0
        support = [i for i, j in enumerate(exps) if j]
        for size in range(len(support) + 1):
            for chosen in _subsets(support, size):
                lower = tuple(j - (i in chosen) for i, j in enumerate(exps))
                total += (-1) ** size * divisor_count[lower]
        if total:
            f = math.prod(p**j for p, j in zip(primes, exps))
            counts[f] = total
    return counts


def _subsets(items: list[int], size: int) -> list[tuple[int, ...]]:
    """All subsets of ``items`` of the given size."""
    if size == 0:
        return [()]
    out = []
    for i, first in enumerate(items):
        out.extend((first, *rest) for rest in _subsets(items[i + 1 :], size - 1))
    return out


def primitive_root(modulus: int, phi: int) -> int:
    """The least primitive root modulo an odd prime power."""
    primes = [
        ell for ell in range(2, phi + 1) if phi % ell == 0 and _is_small_prime(ell)
    ]
    for g in range(2, modulus):
        if math.gcd(g, modulus) == 1 and all(
            pow(g, phi // ell, modulus) != 1 for ell in primes
        ):
            return g
    raise ValueError('no primitive root')


def _is_small_prime(n: int) -> bool:
    """Trial-division primality for small ``n``."""
    return n > 1 and all(n % d for d in range(2, math.isqrt(n) + 1))


def conductors_by_definition(q: int, fac: dict[int, int]) -> dict[int, int]:
    """Enumerate the characters mod q trivial on <2> and find each conductor directly."""
    parts = sorted((p**a for p, a in fac.items()), key=lambda m: m - m // _base(m))
    phis = [m - m // _base(m) for m in parts]
    big = math.lcm(*phis)
    logs = []
    for m, phi in zip(parts, phis):
        g = primitive_root(m, phi)
        table = [-1] * m
        x = 1
        for e in range(phi):
            table[x] = e
            x = x * g % m
        logs.append(table)
    weights = [big // phi for phi in phis]
    two = [logs[i][2 % parts[i]] * weights[i] % big for i in range(len(parts))]

    def value(ks: tuple[int, ...], x: int) -> int:
        return (
            sum(k * logs[i][x % parts[i]] * weights[i] for i, k in enumerate(ks)) % big
        )

    # chi(2) = 1: solve k two[last] = rest (mod big) for the last coordinate
    characters = []
    last = len(parts) - 1
    common = math.gcd(two[last], big)
    step = big // common
    inverse = pow(two[last] // common, -1, step) if step > 1 else 0
    for head in product(*(range(phi) for phi in phis[:last])):
        rest = -sum(k * two[i] for i, k in enumerate(head)) % big
        if rest % common == 0:
            k0 = rest // common * inverse % step
            characters.extend((*head, k) for k in range(k0, phis[last], step))
    divisors = sorted(
        math.prod(p**j for p, j in zip(sorted(fac), exps))
        for exps in product(*(range(fac[p] + 1) for p in sorted(fac)))
    )
    counts: dict[int, int] = {}
    for ks in characters:
        for f in divisors:
            kernel = (x for x in range(1, q, f) if math.gcd(x, q) == 1)
            if all(value(ks, x) == 0 for x in kernel):
                counts[f] = counts.get(f, 0) + 1
                break
    return counts


def _base(m: int) -> int:
    """The prime of which ``m`` is a power."""
    p = 2
    while m % p:
        p += 1
    return p


def conductor_bound(q: int, fac: dict[int, int], counts: dict[int, int]) -> float:
    """2 + 2 max 2^omega(q/f) sqrt(f) log f over the conductors f > 1 present."""
    worst = 0.0
    for f in counts:
        if f > 1:
            omega = sum(1 for p in fac if (q // f) % p == 0)
            worst = max(worst, 2**omega * math.sqrt(f) * math.log(f))
    return 2 + 2 * worst


def largest_discrepancy(q: int, order: int) -> Fraction:
    """Max over cosets cH and runs I in [0, q) of |#(cH in I) - P|I|/q|, exactly."""
    subgroup = np.empty(order, dtype=np.int64)
    x = 1
    for j in range(order):
        subgroup[j] = x
        x = 2 * x % q
    uncovered = np.gcd(np.arange(q, dtype=np.int64), q) == 1
    scaled_line = order * np.arange(1, q + 1, dtype=np.int64)
    worst = 0
    while uncovered.any():
        c = int(np.argmax(uncovered))
        coset = c * subgroup % q
        uncovered[coset] = False
        hits = np.zeros(q, dtype=bool)
        hits[coset] = True
        # q times the drift of the coset count from P b / q at each endpoint b >= 1;
        # the endpoint b = 0 has drift 0
        drift = np.cumsum(hits, dtype=np.int64)
        drift *= q
        drift -= scaled_line
        worst = max(worst, max(0, int(drift.max())) - min(0, int(drift.min())))
    return Fraction(worst, q)


def main() -> int:
    """Run every check and print the table and counts."""
    checker = Checker()
    data = json.loads(ASSET.read_text())
    pm1s = {int(p): dict(fac) for p, fac in data['p_minus_1_factors'].items()}
    certificates = data['pocklington']

    # prove every prime the witness names
    claimed = set()
    for row in data['rows']:
        claimed |= {p for p, _ in row['q_factors']}
    for fac in pm1s.values():
        claimed |= set(fac)
    for cert in certificates.values():
        claimed |= {ell for ell, _ in cert['F']}
    proved, failures = certify_primes(claimed, certificates, sieve(10**5))
    checker.check(
        f'all {len(claimed)} primes of the witness proved prime',
        not failures,
        str(failures[:5]),
    )
    large = sum(1 for n in proved if n >= TRIAL_BOUND)
    print(
        f'primes proved: {len(proved)} ({len(proved) - large} by trial division below 10^10, '
        f'{large} by Pocklington certificates)'
    )
    pm1_ok = all(
        math.prod(ell**e for ell, e in fac.items()) == p - 1 for p, fac in pm1s.items()
    )
    checker.check('every retained factorization of p - 1 multiplies out', pm1_ok)

    # recompute each wall and certify its order
    families = dict(data['families'])
    expected = [
        (family, a_count)
        for family, tail in data['families']
        for a_count in range(1, data['max_A'] + 1)
        if 3 ** ('110' * a_count + tail).count('1') > 2 ** len('110' * a_count + tail)
    ]
    checker.check(
        'the witness lists exactly the expanding words with A <= 34',
        [(row['family'], row['A']) for row in data['rows']] == expected,
    )
    table = []
    bad = []
    print('family A k m growth q factors P logP/logq L1235_ratio')
    for row in data['rows']:
        word = '110' * row['A'] + families[row['family']]
        k, m = word.count('1'), len(word)
        big_d = 3**k - 2**m
        q = Fraction(-affine_constant(word), big_d).denominator
        fac = dict(row['q_factors'])
        order = row['order']
        if q != row['q'] or q != center_denominator(word):
            bad.append((row['family'], row['A'], 'q'))
        if '111' in word * 2:
            bad.append((row['family'], row['A'], '111'))
        if math.prod(p**e for p, e in fac.items()) != q or not set(fac) <= proved:
            bad.append((row['family'], row['A'], 'factors'))
        lam = 1
        lam_primes = set()
        for p, e in fac.items():
            lam = math.lcm(lam, (p - 1) * p ** (e - 1))
            lam_primes |= set(pm1s[p]) | ({p} if e > 1 else set())
        if not lam_primes <= proved or lam % order:
            bad.append((row['family'], row['A'], 'carmichael'))
        order_primes = [ell for ell in lam_primes if order % ell == 0]
        minimal = pow(2, order, q) == 1 and all(
            pow(2, order // ell, q) != 1 for ell in order_primes
        )
        if not minimal:
            bad.append((row['family'], row['A'], 'order'))
        a_q = math.prod(
            sum(p ** (-j / 2) for j in range(e + 1)) for p, e in fac.items()
        )
        exponent = math.log(order) / math.log(q)
        ratio = order / (math.sqrt(q) * a_q * (1 + math.log(q)))
        growth = k * math.log2(3) / m
        table.append((row['family'], row['A'], q, fac, order, exponent, ratio, growth))
        text = '*'.join(f'{p}^{e}' if e > 1 else str(p) for p, e in sorted(fac.items()))
        print(
            f'{row["family"]} {row["A"]} {k} {m} {growth:.4f} {q} {text} {order} '
            f'{exponent:.4f} {ratio:.4g}'
        )
    checker.check(
        'every q recomputed two ways, cyclically 111-free, factored into proved primes',
        not [b for b in bad if b[2] in ('q', '111', 'factors')],
        str(bad[:5]),
    )
    checker.check(
        'every P certified as the exact order of 2 modulo q',
        not [b for b in bad if b[2] in ('carmichael', 'order')],
        str(bad[:5]),
    )
    small_orders_ok = True
    for _, _, q, _, order, *_ in table:
        if q < ENUMERATION_BOUND:
            x, steps = 2 % q, 1
            while x != 1:
                x, steps = 2 * x % q, steps + 1
            small_orders_ok &= steps == order
    checker.check(
        'below 10^7, P equals the order found by repeated doubling', small_orders_ok
    )
    for key, (q_pin, order_pin) in ROW_PINS.items():
        found = [
            (q, order)
            for family, a_count, q, _, order, *_ in table
            if (family, a_count) == key
        ]
        checker.check(
            f'witness row {key[0]} A={key[1]}',
            found == [(q_pin, order_pin)],
            str(found),
        )

    # counts the page quotes
    distinct = {}
    for family, a_count, q, fac, order, exponent, ratio, _ in table:
        distinct.setdefault(q, (fac, order, exponent, ratio, family, a_count))
    composite = {q for q, v in distinct.items() if sum(v[0].values()) > 1}
    above = {q: v for q, v in distinct.items() if q > 10**6}
    low = min(above.items(), key=lambda item: item[1][2])
    growths = [row[7] for row in table]
    least = min(distinct.items(), key=lambda item: item[1][3])
    least_above = min(above.items(), key=lambda item: item[1][3])
    most = max(distinct.items(), key=lambda item: item[1][3])
    print(
        f'walls {len(table)}; distinct q {len(distinct)}: {len(distinct) - len(composite)} prime, '
        f'{len(composite)} composite; q from {min(distinct)} to {max(distinct)}'
    )
    print(f'growth allowance from {min(growths):.6f} to {max(growths):.6f}')
    print(
        f'smallest log P / log q over all q: {min(v[2] for v in distinct.values()):.6f}; '
        f'over the {len(above)} q above 10^6: {low[1][2]:.6f}, at q = {low[0]} '
        f'({low[1][4]} A={low[1][5]})'
    )
    print(
        f'L1235 ratio: least {least[1][3]:.6g} at q = {least[0]}; least above 10^6 '
        f'{least_above[1][3]:.6g} at q = {least_above[0]}; greatest {most[1][3]:.6g} '
        f'at q = {most[0]}'
    )
    checker.check(
        'pinned counts: 91 walls, 76 distinct q, 64 composite, 69 above 10^6',
        (len(table), len(distinct), len(composite), len(above)) == (91, 76, 64, 69),
    )
    checker.check(
        'pinned: above 10^6 the smallest exponent is at (110)^25 0',
        low[0] == ROW_PINS[('B0', 25)][0],
    )

    # conductors of the characters trivial on <2> at each composite q
    below_q = 0
    conductors = {}
    print('composite q: r, largest conductor, conductor bound, characters by conductor')
    for q in sorted(composite):
        fac, order = distinct[q][0], distinct[q][1]
        counts = conductor_counts(fac, {p: pm1s[p] for p in fac})
        conductors[q] = counts
        r = math.prod((p - 1) * p ** (e - 1) for p, e in fac.items()) // order
        checker.check(
            f'q={q}: one principal character, r = phi(q)/P characters in all',
            counts.get(1) == 1 and sum(counts.values()) == r,
            str(counts),
        )
        top = max(counts)
        below_q += top < q
        print(
            f'  {q} r={r} largest={top} log(largest)/log(q)={math.log(top) / math.log(q):.4f} '
            f'bound={conductor_bound(q, fac, counts):.1f} {dict(sorted(counts.items()))}'
        )
        if q < ENUMERATION_BOUND:
            direct = conductors_by_definition(q, fac)
            checker.check(
                f'q={q}: conductors recomputed from the definition', direct == counts
            )
        if q in CONDUCTOR_PINS:
            checker.check(f'q={q}: pinned conductors', counts == CONDUCTOR_PINS[q])
    print(
        f'composite q whose characters trivial on <2> all have conductor below q: {below_q}'
    )
    checker.check('pinned: 12 such composite q', below_q == 12)

    # exact coset discrepancies where q is small enough to enumerate
    print(
        'q < 10^7: largest coset discrepancy, sqrt(q), conductor bound, '
        'L1235 bound sqrt(q) A(q)(1 + log q)'
    )
    for q in sorted(q for q in distinct if q < ENUMERATION_BOUND):
        fac, order = distinct[q][0], distinct[q][1]
        worst = largest_discrepancy(q, order)
        counts = conductors.get(q)
        if counts is None:
            # prime q: the r - 1 nonprincipal characters all have conductor q
            index = (q - 1) // order
            counts = {1: 1, q: index - 1} if index > 1 else {1: 1}
        by_conductors = conductor_bound(q, fac, counts)
        a_q = math.prod(
            sum(p ** (-j / 2) for j in range(e + 1)) for p, e in fac.items()
        )
        bound = math.sqrt(q) * a_q * (1 + math.log(q))
        checker.check(
            f'q={q}: exact discrepancy within the conductor bound and the L1235 bound',
            worst <= by_conductors and worst <= bound,
        )
        print(
            f'  {q} P={order} discrepancy={worst} ({float(worst):.3f}) '
            f'sqrt(q)={math.sqrt(q):.1f} conductor_bound={by_conductors:.1f} '
            f'L1235_bound={bound:.1f}'
        )
        if q in DISCREPANCY_PINS:
            checker.check(f'q={q}: pinned discrepancy', worst == DISCREPANCY_PINS[q])
    checker.check(
        'q=5960299: conductor bound below 506',
        conductor_bound(5960299, distinct[5960299][0], conductors[5960299]) < 506,
    )
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
