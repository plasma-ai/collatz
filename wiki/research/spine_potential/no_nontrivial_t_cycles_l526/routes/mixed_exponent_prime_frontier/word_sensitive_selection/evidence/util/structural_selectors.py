"""Exact checks for unequal-block, overlap, and legal-state selectors.

Called by the owning main.py. Arithmetic is exact integer or rational arithmetic;
selected orders and small retained factorizations use exact trial division.
The 177-pair family remainder and three finite legal-state graph closures are
exhaustive under their separate prose reductions. The sampled word domains
corroborate, rather than prove, the general arguments.
"""

from __future__ import annotations

from collections.abc import Sequence
from fractions import Fraction
from itertools import combinations, product
from math import gcd, isqrt, lcm, prod
from typing import Any

from tools import Checker


def need(condition: bool, message: str) -> None:
    """Fail a mathematical obligation even when Python optimization is enabled."""
    if not condition:
        raise ValueError(message)


def rho(word: Sequence[int]) -> int:
    """Compute the original numerator directly from positive word prefixes."""
    result, prefix = 0, 0
    for index, exponent in enumerate(word):
        need(exponent >= 1, 'positive word')
        result += 3 ** (len(word) - 1 - index) * 2**prefix
        prefix += exponent
    return result


def valuation(value: int, prime: int) -> int | float:
    """Return the exact valuation, assigning infinity to zero."""
    if value == 0:
        return float('inf')
    result = 0
    while value % prime == 0:
        value //= prime
        result += 1
    return result


def factors(value: int) -> dict[int, int]:
    """Factor a specified small positive integer by exact trial division."""
    need(value >= 1, 'positive factorization input')
    result: dict[int, int] = {}
    divisor = 2
    while divisor * divisor <= value:
        while value % divisor == 0:
            result[divisor] = result.get(divisor, 0) + 1
            value //= divisor
        divisor += 1 if divisor == 2 else 2
    if value > 1:
        result[value] = 1
    return result


def certify_factors(value: int, expected: Sequence[Sequence[int]]) -> None:
    """Check both primality and completeness of a retained factorization."""
    need(prod(p**e for p, e in expected) == abs(value), 'complete factorization')
    need(all(factors(p) == {p: 1} for p, _ in expected), 'prime factors')


def orders(prime: int, exponent: int, bases: Sequence[int]) -> list[int]:
    """Compute and certify minimal orders at a specified prime power."""
    modulus = prime**exponent
    result = []
    for value in bases:
        need(gcd(value, modulus) == 1, 'unit required for order')
        size = (prime - 1) * prime ** (exponent - 1)
        for divisor in factors(size):
            while size % divisor == 0 and pow(value, size // divisor, modulus) == 1:
                size //= divisor
        need(pow(value, size, modulus) == 1, 'annihilating order')
        need(
            all(pow(value, size // q, modulus) != 1 for q in factors(size)),
            'minimal order',
        )
        result.append(size)
    return result


def least_period(sequence: Sequence[int]) -> int:
    """Find the least exact cyclic period of a finite sequence."""
    size = len(sequence)
    return next(
        h
        for h in range(1, size + 1)
        if size % h == 0 and all(sequence[j] == sequence[j % h] for j in range(size))
    )


def homogeneous(sequence: Sequence[int], x: int, y: int) -> int:
    """Evaluate the channel sum with its full powers-of-three suffixes."""
    return sum(e * x**j * y ** (len(sequence) - 1 - j) for j, e in enumerate(sequence))


def two_powers(u: Sequence[int], v: Sequence[int], m: int, n: int) -> dict[str, Any]:
    """Check both identities against the directly expanded original word."""
    x, y, z, t = 2 ** sum(u), 3 ** len(u), 2 ** sum(v), 3 ** len(v)
    c, e, f, j = rho(u), rho(v), x - y, z - t
    sm, rn = (x**m - y**m) // f, (z**n - t**n) // j
    delta = x**m * z**n - y**m * t**n
    numerator = rho(tuple(u) * m + tuple(v) * n)
    mismatch, common = f * e - j * c, gcd(sm, rn)
    original = gcd(delta, numerator)
    need(numerator == t**n * c * sm + x**m * e * rn, 'literal concatenation')
    need(f * numerator == c * delta + x**m * mismatch * rn, 'first identity')
    need(j * numerator == e * delta - t**n * mismatch * sm, 'second identity')
    need(mismatch * common % original == 0, 'whole original gcd divides N G')
    determinant = sum(u) * len(v) - sum(v) * len(u)
    if determinant:
        need(mismatch != 0, 'transverse mismatch nonzero')
        need(common < 6 ** isqrt(m * n * abs(determinant)), 'lattice gcd bound')
    return {
        'delta': delta,
        'rho': numerator,
        'N': mismatch,
        'G': common,
        'g': original,
        'F': f,
        'J': j,
        'S': sm,
        'R': rn,
        'k': len(u),
        'a': sum(u),
        'ell': len(v),
        'b': sum(v),
        'm': m,
        'n': n,
    }


def unequal_local(data: dict[str, Any], prime: int) -> None:
    """Check valuation subtraction only when the strict local hypothesis holds."""
    e = valuation(data['delta'], prime)
    for multiplier, residual in (('F', 'R'), ('J', 'S')):
        s = valuation(data['N'] * data[residual], prime)
        if s < e:
            actual = valuation(data['rho'], prime)
            need(
                actual == s - valuation(data[multiplier], prime), 'multiplier valuation'
            )
            selected = prime ** (int(actual) + 1)
            need(
                data['delta'] % selected == 0 and data['rho'] % selected != 0,
                'selected original prime power',
            )


def unequal_orders(data: dict[str, Any], prime: int, exponent: int) -> list[int]:
    """Check the completed quotient relation and its actual unit orders."""
    modulus = prime**exponent
    qu = pow(2, data['a'], modulus) * pow(3, -data['k'], modulus) % modulus
    qv = pow(2, data['b'], modulus) * pow(3, -data['ell'], modulus) % modulus
    need(
        pow(qu, data['m'], modulus) * pow(qv, data['n'], modulus) % modulus == 1,
        'actual completed quotient relation',
    )
    return orders(prime, exponent, (2, 3, qu, qv))


def raised_blocks(
    base: Sequence[int], seams: Sequence[int]
) -> dict[tuple[int, int], tuple[int, ...]]:
    """Construct the four legal words by their two literal prefix raises."""
    prefixes = [0]
    for e in base:
        prefixes.append(prefixes[-1] + e)
    result = {}
    for bits in product((0, 1), repeat=2):
        changed = prefixes.copy()
        for seam, bit in zip(seams, bits, strict=True):
            changed[seam] += bit
        block = tuple(changed[i + 1] - changed[i] for i in range(len(base)))
        need(min(block) > 0, 'raised block remains positive')
        result[bits] = block
    return result


def overlap(
    blocks: dict[tuple[int, int], tuple[int, ...]],
    left: Sequence[int],
    right: Sequence[int],
) -> dict[str, Any]:
    """Check the factored identities against the original expanded block word."""
    base = blocks[0, 0]
    k, a = len(base), sum(base)
    c = rho(base)
    alpha, beta = rho(blocks[1, 0]) - c, rho(blocks[0, 1]) - c
    for (i, j), block in blocks.items():
        need(len(block) == k and sum(block) == a, 'equal actual block cells')
        need(rho(block) == c + alpha * i + beta * j, 'actual channel coefficients')
    x, y = 2**a, 3**k
    m, n = len(left), len(right)
    h, d = gcd(m, n), lcm(m, n)
    dm, dn, dh, dd = (x**s - y**s for s in (m, n, h, d))
    bm, bn = dm // dh, dn // dh
    need(dd * dh % (dm * dn) == 0, 'integer H')
    hh = dd * dh // (dm * dn)
    tm, tn = homogeneous(left, x, y), homogeneous(right, x, y)
    background = homogeneous([c + beta * bit for bit in right], x, y)
    zz = alpha * tm * bn + background * bm
    word = sum((blocks[left[j % m], right[j % n]] for j in range(d)), ())
    numerator = rho(word)
    need(numerator == hh * zz, 'original overlap numerator identity')
    need(
        abs(dd) == abs(dh) * hh * bm * bn and gcd(bm, bn) == 1, 'all conductor factors'
    )
    original = gcd(dd, numerator)
    loss = bm // gcd(bm, alpha * tm)
    need(
        original * loss <= abs(dd), 'whole gcd retains common and complementary factors'
    )
    r = least_period(left)
    amplitude = abs(alpha)
    for p in (2, 3):
        while amplitude % p == 0:
            amplitude //= p
    need(original * r <= abs(dd) * amplitude * gcd(r, h), 'period-loss whole-gcd bound')
    need((tm % bm == 0) == (h % r == 0), 'binary overlap rigidity')
    return {
        'delta': dd,
        'rho': numerator,
        'g': original,
        'H': hh,
        'B_m': bm,
        'B_n': bn,
        'D_h': dh,
        'T': tm,
        'T2': tn,
        'alpha': alpha,
        'word': word,
        'k': k,
        'a': a,
        'd': d,
    }


def overlap_local(data: dict[str, Any], prime: int) -> None:
    """Check selected valuations while retaining the common-period factor."""
    s = valuation(data['alpha'] * data['T'], prime)
    e = valuation(data['B_m'], prime)
    if s < e:
        actual = valuation(data['rho'], prime)
        need(actual == valuation(data['H'], prime) + s, 'overlap numerator valuation')
        need(
            valuation(data['delta'], prime)
            == valuation(data['H'], prime) + valuation(data['D_h'], prime) + e,
            'shared-factor conductor valuation',
        )
        selected = prime ** (int(actual) + 1)
        need(
            data['delta'] % selected == 0 and data['rho'] % selected != 0,
            'overlap selected original power',
        )


def overlap_orders(data: dict[str, Any], prime: int, exponent: int) -> list[int]:
    """Check actual base orders at an original conductor prime power."""
    modulus = prime**exponent
    q = pow(2, data['a'], modulus) * pow(3, -data['k'], modulus) % modulus
    need(pow(q, data['d'], modulus) == 1, 'actual overlap quotient relation')
    return orders(prime, exponent, (2, 3, q))


def long_run_checks(checker: Checker, control: dict[str, Any]) -> None:
    """Corroborate the arbitrary-prototype bounds using only integer comparisons."""
    count = zero = positive = long_nonzero = 0
    for uu in control['prototypes']:
        for vv in control['prototypes']:
            u, v = tuple(uu), tuple(vv)
            for m in range(1, control['max_count'] + 1):
                for n in range(1, control['max_count'] + 1):
                    data = two_powers(u, v, m, n)
                    a, k = sum(u) * m + sum(v) * n, len(u) * m + len(v) * n
                    count += 1
                    if data['N'] == 0:
                        need(least_period(u * m + v * n) < k, 'zero is imprimitive')
                        zero += 1
                    else:
                        need(
                            abs(data['N'])
                            < (len(u) + len(v))
                            * 2 ** (sum(u) + sum(v))
                            * 3 ** (len(u) + len(v)),
                            'general mismatch height',
                        )
                    if data['delta'] <= 0:
                        continue
                    positive += 1
                    need(data['G'] ** 13 < 2 ** (8 * a), 'geometric height bound')
                    if m >= 6 and n >= 6 and data['N']:
                        need(
                            data['g'] ** 39 < k**39 * 2 ** (37 * a),
                            'whole original gcd for long runs',
                        )
                        long_nonzero += 1
    need(
        [count, zero, positive, long_nonzero] == control['coverage'],
        'long-run finite coverage',
    )
    checker.check(
        'long runs: geometric and whole-gcd bounds for arbitrary prototypes', True
    )

    case = control['parallel']
    u, v, m, n = tuple(case['U']), tuple(case['V']), case['m'], case['n']
    data = two_powers(u, v, m, n)
    need(sum(u) * len(v) == sum(v) * len(u), 'proportional base cells')
    need(least_period(u * m + v * n) == len(u) * m + len(v) * n, 'primitive word')
    need(
        all(data[key] == case[key] for key in ('N', 'G', 'g')),
        'parallel nonzero mismatch witness',
    )
    case = control['zero']
    u, v, m, n = tuple(case['U']), tuple(case['V']), case['m'], case['n']
    data = two_powers(u, v, m, n)
    a, k = sum(u) * m + sum(v) * n, len(u) * m + len(v) * n
    need(data['N'] == 0 and data['g'] == data['delta'], 'attained zero mismatch')
    need(
        data['g'] ** 39 >= k**39 * 2 ** (37 * a),
        'zero mismatch cannot be included in the saving',
    )
    checker.check(
        'long runs: proportional primitive case and necessary zero exception', True
    )

    need(3**5 < 2**8, 'rational logarithm upper bound')
    need(2 * 4096 - 39 * (10 + 15 * 12) == 782, 'width comparison endpoint')
    need(2 * 4096 > 39 * 30, 'positive derivative using log(2) > 1/2')
    checker.check(
        'long runs: exact large-range endpoint and monotonicity constants', True
    )


def compositions(k: int, a: int) -> list[tuple[int, ...]]:
    """Enumerate every positive composition of a with exactly k letters."""
    result = []
    for cuts in combinations(range(1, a), k - 1):
        endpoints = (0, *cuts, a)
        result.append(tuple(endpoints[i + 1] - endpoints[i] for i in range(k)))
    return result


def block_capacity(blocks: Sequence[tuple[int, ...]]) -> dict[str, Any]:
    """Check legal boundary states against the original full rational denominator."""
    d, k, a = len(blocks), len(blocks[0]), sum(blocks[0])
    need(all(len(b) == k and sum(b) == a for b in blocks), 'one actual cell')
    x, y = 2**a, 3**k
    word = sum(blocks, ())
    delta, numerator = x**d - y**d, rho(word)
    original, dd = gcd(delta, numerator), abs(delta)
    q = dd // original
    r = next(
        h
        for h in range(1, d + 1)
        if d % h == 0 and all(blocks[i] == blocks[i % h] for i in range(d))
    )
    states = [Fraction(rho(word[i * k :] + word[: i * k]), delta) for i in range(r)]
    need(len(set(states)) == r, 'deterministic itinerary makes states distinct')
    need(
        all(z.denominator == q and z.numerator % 2 == 1 for z in states),
        'original common denominator and odd numerators',
    )
    coeffs = [rho(b) for b in blocks]
    lo, hi = (
        min(Fraction(c, x - y) for c in coeffs),
        max(Fraction(c, x - y) for c in coeffs),
    )
    need(all(lo <= z <= hi for z in states), 'boundary interval')
    need(
        all(x * states[(i + 1) % r] == y * states[i] + coeffs[i] for i in range(r)),
        'actual block equations',
    )
    span = hi - lo
    capacity = min(span // 2 + 1, len(set(blocks)) * (span // (2 * x) + 1))
    order = (
        1
        if q == 1
        else next(
            h
            for h in range(1, r + 1)
            if r % h == 0 and pow(x * pow(y, -1, q) % q, h, q) == 1
        )
    )
    classes = {z % 1 for z in states}
    need(len(classes) == order, 'exact fractional orbit order')
    for residue in classes:
        same = [i for i, z in enumerate(states) if z % 1 == residue]
        need(len(same) == r // order, 'equal occupancy of each residue class')
        for i, j in combinations(same, 2):
            difference = states[i] - states[j]
            need(difference.denominator == 1 and difference % 2 == 0, 'even spacing')
            if blocks[i] == blocks[j]:
                need(difference % (2 * x) == 0, 'same-block 2X spacing')
    need(r <= order * capacity, 'denominator-order capacity')
    need(original * r <= dd * capacity, 'whole original gcd from capacity')
    return {
        'delta': delta,
        'rho': numerator,
        'g': original,
        'q': q,
        'order': order,
        'r': r,
        'M': capacity,
        'X': x,
        'Y': y,
    }


def variable_capacity(blocks: Sequence[tuple[int, ...]]) -> dict[str, Any]:
    """Retain exact boundary values for a primitive word with varying cells."""
    word = sum(blocks, ())
    need(least_period(word) == len(word), 'primitive full exponent word required')
    xs, ys, cs = (
        [2 ** sum(b) for b in blocks],
        [3 ** len(b) for b in blocks],
        [rho(b) for b in blocks],
    )
    need(all(x > y for x, y in zip(xs, ys, strict=True)), 'every block contracts')
    delta, numerator = prod(xs) - prod(ys), rho(word)
    original = gcd(delta, numerator)
    q = delta // original
    states, cursor = [], 0
    for block in blocks:
        states.append(Fraction(rho(word[cursor:] + word[:cursor]), delta))
        cursor += len(block)
    need(len(set(states)) == len(blocks), 'distinct primitive boundary values')
    lo, hi = (
        min(Fraction(c, x - y) for c, x, y in zip(cs, xs, ys, strict=True)),
        max(Fraction(c, x - y) for c, x, y in zip(cs, xs, ys, strict=True)),
    )
    need(all(lo <= z <= hi for z in states), 'variable contracting interval')
    need(
        all(z.denominator == q and z.numerator % 2 == 1 for z in states),
        'common original denominator and oddness',
    )
    span, choices = hi - lo, set(blocks)
    capacity = min(
        span // 2 + 1,
        sum(span // (2 * 2 ** sum(b)) + 1 for b in choices),
    )
    for i, (x, y, c) in enumerate(zip(xs, ys, cs, strict=True)):
        need(x * states[(i + 1) % len(states)] == y * states[i] + c, 'variable edge')
    residues = {z % 1 for z in states}
    for residue in residues:
        same = [i for i, z in enumerate(states) if z % 1 == residue]
        need(len(same) <= capacity, 'variable residue capacity')
    need(
        len(blocks) <= len(residues) * capacity <= q * capacity,
        'whole denominator bound',
    )
    need(original * len(blocks) <= delta * capacity, 'variable whole original gcd')
    common = gcd(delta, *(x - y for x, y in zip(xs, ys, strict=True)))
    if len(blocks) > capacity:
        need(common % q != 0, 'denominator not supported on common fixed-point factor')
    return {'delta': delta, 'rho': numerator, 'g': original, 'M': capacity, 'C': common}


def variable_checks(checker: Checker, case: dict[str, Any]) -> None:
    """Check the varying-cell selector and its complete finite-state example."""
    prototypes = tuple(case['U']), tuple(case['V'])
    count = 0
    for r in range(1, 8):
        for pattern in product((0, 1), repeat=r):
            blocks = tuple(prototypes[b] for b in pattern)
            word = sum(blocks, ())
            if least_period(word) != len(word):
                continue
            variable_capacity(blocks)
            count += 1
    need(count == 232, 'variable finite primitive coverage')
    blocks = tuple(prototypes[b] for b in case['pattern'])
    word = sum(blocks, ())
    data = variable_capacity(blocks)
    need(gcd(len(word), sum(word)) == 1, 'coprime completed cell')
    need(
        all(data[key] == case[key] for key in ('delta', 'rho', 'g'))
        and data['M'] == 2
        and data['C'] == 1,
        'variable-cell retained witness',
    )
    certify_factors(data['delta'], case['factors'])
    p = case['p']
    need(
        valuation(data['delta'], p) == 1 and valuation(data['rho'], p) == 0,
        'variable selected numerator valuation',
    )
    ratios = [pow(2, sum(b), p) * pow(3, -len(b), p) % p for b in prototypes]
    need(orders(p, 1, (2, 3, *ratios)) == case['orders'], 'variable selected orders')
    checker.check(
        'capacity: varying contracting cells and coprime original conductor', True
    )

    alphabet = compositions(3, 5) + compositions(5, 8)
    fixes = [Fraction(rho(b), 2 ** sum(b) - 3 ** len(b)) for b in alphabet]
    lo, hi = min(fixes), max(fixes)
    need(
        len(alphabet) == 41 and lo == Fraction(19, 5) and hi == Fraction(1121, 13),
        'union alphabet',
    )
    lower, upper = -((-lo.numerator) // lo.denominator), hi.numerator // hi.denominator
    edges = []
    for block in alphabet:
        x, y, c = 2 ** sum(block), 3 ** len(block), rho(block)
        for start in range(lower, upper + 1):
            if (y * start + c) % (2 * x) != x:
                continue
            output = start
            for exponent in block:
                value = 3 * output + 1
                need(valuation(value, 2) == exponent, 'variable graph actual itinerary')
                output = value // 2**exponent
            edges.append([start, output])
    need(sorted(edges) == case['edges'], 'complete variable-cell graph')
    need(
        {edge[0] for edge in edges}.isdisjoint(edge[1] for edge in edges),
        'variable-cell graph is acyclic',
    )
    word = (1, 2, 2)
    states = [Fraction(rho(word[i:] + word[:i]), 2**5 - 3**3) for i in range(3)]
    need(
        states == [Fraction(23, 5), Fraction(37, 5), Fraction(29, 5)],
        'expanding-block interval counterexample',
    )
    need(all(x > 1 for x in states), 'outside the individual fixed-point interval')
    need(
        least_period((0, 1, 0)) == 3 and least_period((2, 2, 2, 2)) == 1,
        'label primitivity is not exponent primitivity',
    )
    need(
        all(
            (3**k).bit_length() + (3 ** (17 - k)).bit_length() > 27
            for k in range(1, 17)
        ),
        'no two-part contracting partition at (17,27)',
    )
    checker.check(
        'capacity: complete variable graph and interval/primitivity boundaries', True
    )


def capacity_checks(checker: Checker, controls: dict[str, Any]) -> None:
    """Check the local selector and its exact finite legal-state reduction."""
    control, wide_control = controls['capacity'], controls['overlap']['wide']
    wide = raised_blocks(wide_control['base'], wide_control['seams'])
    count = 0
    for alphabet, limit in (
        (compositions(3, 5), 4),
        (compositions(2, 3), 6),
        (list(wide.values()), 4),
    ):
        for d in range(1, limit + 1):
            for seq in product(alphabet, repeat=d):
                block_capacity(seq)
                count += 1
    need(count == 2020, 'capacity finite coverage')
    repeated = block_capacity(((1, 2, 2), (1, 2, 2)))
    need(
        repeated['g'] == 59 and repeated['q'] == 5 and repeated['r'] == 1,
        'original (6,10) omitted-factor control',
    )
    negative = block_capacity(((1, 2), (1, 2)))
    need(
        negative['delta'] < 0 and negative['g'] == abs(negative['delta']),
        'attained negative cycle is not falsely excluded',
    )
    checker.check(
        'capacity: legal state packing, full conductor, and sign controls', True
    )

    for case in control['variants']:
        labels = [(int(i == 0), int(i == case['offset'])) for i in range(12)]
        data = block_capacity(tuple(wide[b] for b in labels))
        need(
            data['delta'] == control['delta']
            and all(data[key] == case[key] for key in ('rho', 'g')),
            'capacity same-cell witness',
        )
        need(
            data['r'] == data['order'] == 12 and data['M'] == 3,
            'actual full-period channels and capacity',
        )
        x, y, p = data['X'], data['Y'], case['p']
        d3 = abs(x**3 - y**3)
        need(data['r'] > 3 * data['M'], 'capacity hypothesis')
        need(d3 % data['q'] != 0, 'original reduced denominator does not divide D3')
        e, ap, s = (
            valuation(data['delta'], p),
            valuation(d3, p),
            valuation(data['rho'], p),
        )
        need((e, ap, s) == (1, 0, 0), 'selected numerator valuation')
        need(data['rho'] % (p ** int(e - ap)) != 0, 'selected original power')
        need(
            orders(p, 1, (2, 3, x * pow(y, -1, p) % p)) == case['orders'],
            'actual selected unit orders',
        )
    need(valuation(control['variants'][1]['rho'], 5) == 1, 'second word saturates five')
    checker.check('capacity: same-period words select distinct original primes', True)

    cell = control['small_cell']
    alphabet = compositions(cell['k'], cell['a'])
    coeffs = [rho(b) for b in alphabet]
    x, y = 2 ** cell['a'], 3 ** cell['k']
    need(
        len(alphabet) == 35
        and min(coeffs) == cell['min_C']
        and max(coeffs) == cell['max_C'],
        'complete cell alphabet and envelope',
    )
    lo, hi = Fraction(min(coeffs), x - y), Fraction(max(coeffs), x - y)
    lower = -((-lo.numerator) // lo.denominator)
    upper = hi.numerator // hi.denominator
    edges = []
    for block, c in zip(alphabet, coeffs, strict=True):
        residue = (x - c) * pow(y, -1, 2 * x) % (2 * x)
        for start in range(lower, upper + 1):
            if start % (2 * x) != residue:
                continue
            output = start
            for exponent in block:
                value = 3 * output + 1
                need(valuation(value, 2) == exponent, 'actual finite-state itinerary')
                output = value // 2**exponent
            need(x * output == y * start + c, 'finite-state endpoint')
            edges.append([start, output, c])
    need(edges == cell['edges'], 'complete eligible-edge list')
    need(
        all(edge[1] not in {other[0] for other in edges} for edge in edges),
        'no directed cycle in the finite graph',
    )
    x, y = 2**18, 3**11
    cs = list(map(rho, wide.values()))
    need(
        [(x - c) * pow(y, -1, 2 * x) % (2 * x) for c in cs] == control['wide_residues'],
        'wide legal residues',
    )
    lo, hi = Fraction(min(cs), x - y), Fraction(max(cs), x - y)
    need(0 < lo <= hi < 2 * x, 'wide interval within one residue window')
    need(all(r > hi for r in control['wide_residues']), 'wide graph has no vertex')
    checker.check(
        'capacity: complete finite graphs close both entire block alphabets', True
    )

    cs = control['relaxed_coefficients']
    dd = 4 ** len(cs) - 3 ** len(cs)
    need(homogeneous(cs, 4, 3) == 7 * dd and least_period(cs) == 9, 'relaxed cycle')
    span = max(cs) - min(cs)
    cap = min(span // 2 + 1, len(set(cs)) * (span // 8 + 1))
    need(cap == 6 < 9, 'positive coefficient arrays do not imply legal packing')
    checker.check('capacity: exact counterexample without the legal itinerary', True)
    variable_checks(checker, control['variable'])


def run(checker: Checker, controls: dict[str, Any]) -> None:
    """Run every structural check, including the exact family remainder."""
    unequal = controls['unequal']
    cell = unequal['same_cell']
    certify_factors(cell['delta'], cell['factors'])
    for case in cell['variants']:
        data = two_powers(cell['U'], case['V'], cell['m'], cell['n'])
        need(data['delta'] == cell['delta'], 'same completed cell')
        need(
            all(data[key] == case[key] for key in ('N', 'rho', 'g')),
            'word-sensitive witness',
        )
        for p, _ in cell['factors']:
            unequal_local(data, p)
        need(unequal_orders(data, case['p'], 1) == case['orders'], 'selected orders')
    checker.check(
        'unequal cells: different original prime selections in one cell', True
    )

    u, v = unequal['U'], unequal['V']
    missing = unequal['omitted_factor']
    data = two_powers(u, v, missing['m'], missing['n'])
    need(data['N'] == unequal['mismatch'], 'mismatch value')
    need(
        data['g'] == missing['g'] and data['G'] == missing['G'],
        'omitted geometric factor',
    )
    need(data['N'] % data['g'] != 0, 'N alone is not a whole-gcd bound')
    checker.check('unequal cells: the geometric common factor cannot be dropped', True)

    for label in ('lift', 'nonunit'):
        case = unequal[label]
        data = two_powers(u, v, case['m'], case['n'])
        p, e = case['p'], case['e']
        unequal_local(data, p)
        need(
            valuation(data['delta'], p) == e
            and valuation(data['rho'], p) == case['v_rho'],
            'unequal local valuations',
        )
        if label == 'lift':
            need(
                unequal_orders(data, p, e) == case['full_orders'], 'full lifted orders'
            )
            need(
                unequal_orders(data, p, 2) == case['selected_orders'],
                'selected lifted orders',
            )
            modulus = p**e
            qu = pow(2, data['a'], modulus) * pow(3, -data['k'], modulus) % modulus
            need(
                pow(qu, case['m'], modulus) != 1,
                'old individual torsion is not inherited',
            )
        else:
            need(
                valuation(data['F'], p) == 1 and valuation(data['J'], p) == 0,
                'nonunit multiplier is actually nonunit',
            )
            need(unequal_orders(data, p, e) == case['orders'], 'nonunit control orders')
    checker.check(
        'unequal cells: selected 25, full orders, and nonunit multiplier', True
    )

    maxima = []
    for k, a in ((5, 8), (7, 11)):
        values = []
        for cuts in combinations(range(1, a), k - 1):
            endpoints = (0, *cuts, a)
            word = tuple(endpoints[j + 1] - endpoints[j] for j in range(k))
            values.append(rho(word))
        maxima.append(max(values))
    need(maxima == [1121, 22009], 'prototype maxima')
    envelope = 13 * maxima[1] + 139 * maxima[0]
    need(envelope == 441936 and envelope < 2**19, 'all-prototype mismatch envelope')
    count, minimum, location = 0, None, None
    for m in range(1, 31):
        for n in range(1, 23):
            a, k = 8 * m + 11 * n, 5 * m + 7 * n
            delta = 2**a - 3**k
            if a >= 256 or delta <= 0:
                continue
            sm, rn = (256**m - 243**m) // 13, (2048**n - 2187**n) // -139
            common = gcd(sm, rn)
            need(0 < envelope * common < delta, 'complete finite family remainder')
            ratio = delta // (envelope * common)
            if minimum is None or ratio < minimum:
                minimum, location = ratio, (m, n)
            count += 1
    need((count, minimum, location) == (177, 11, (2, 1)), 'finite remainder coverage')
    need(5 * 256 - 6 * 29 - 6 * 14 * 8 == 434, 'large-range comparison endpoint')
    need(5 * 256 > 6 * 28, 'positive derivative bound above endpoint')
    checker.check(
        'unequal cells: all 177 reduced cells close for every prototype', True
    )

    pattern = unequal['switch']['pattern']
    blocks = [tuple(u) if bit == 0 else tuple(v) for bit in pattern]
    pp = qq = 0
    for index, bit in enumerate(pattern):
        weight = 2 ** sum(map(sum, blocks[:index])) * 3 ** sum(
            map(len, blocks[index + 1 :])
        )
        if bit == 0:
            pp += weight
        else:
            qq += weight
    rr = rho(sum(blocks, ()))
    dd = 2 ** sum(map(sum, blocks)) - 3 ** sum(map(len, blocks))
    c, e, f, j = rho(u), rho(v), 13, -139
    need(
        rr == c * pp + e * qq and dd == f * pp + j * qq,
        'arbitrary switching identities',
    )
    need(gcd(pp, qq) == unequal['switch']['gcd_P_Q'], 'switching witness')
    prime = unequal['switch']['prime']
    m, n = unequal['switch']['m'], unequal['switch']['n']
    need(pattern.count(0) == m and pattern.count(1) == n, 'switch occurrence counts')
    need(
        dd > 0 and least_period(sum(blocks, ())) == sum(map(len, blocks)),
        'switch witness is positive and primitive',
    )
    need(
        gcd(pp, qq) % prime == 0 and two_powers(u, v, m, n)['G'] % prime != 0,
        'counts do not recover geometric divisibility',
    )
    need(
        gcd(dd, rr) % prime == 0 and unequal['mismatch'] % prime != 0,
        'count-only original-gcd divisibility actually fails',
    )
    twin = unequal['twin']
    data = two_powers(twin['U'], twin['V'], twin['m'], twin['n'])
    need(
        all(data[key] == twin[key] for key in ('delta', 'rho', 'N', 'g')),
        'attained twin',
    )
    need(abs(data['N']) * data['G'] >= abs(data['delta']), 'no false twin exclusion')
    for word, expected in (((1, 1, 1, 2, 1, 4), 5), ((1, 2, 2, 1, 2, 2), 59)):
        need(
            two_powers(word[:1], word[1:], 1, 1)['g'] == expected,
            'original (6,10) control',
        )
    checker.check(
        'unequal cells: arbitrary-switch, full-conductor, and twin controls', True
    )

    long_run_checks(checker, controls['long_runs'])
    capacity_checks(checker, controls)

    order_count = rigidity_count = amplitude_count = 0
    for x, y in ((4, 3), (8, 9), (32, 27)):
        for m in range(2, 11):
            dd = abs(x**m - y**m)
            for bits in product((0, 1), repeat=m):
                tt = homogeneous(bits, x, y)
                r = least_period(bits)
                denominator = dd // gcd(dd, tt)
                found = (
                    1
                    if denominator == 1
                    else next(
                        h
                        for h in range(1, m + 1)
                        if m % h == 0
                        and pow(
                            x * pow(y, -1, denominator) % denominator, h, denominator
                        )
                        == 1
                    )
                )
                need(found == r, 'binary denominator order equals least period')
                order_count += 1
                for h in range(1, m + 1):
                    if m % h:
                        continue
                    bb = (x**m - y**m) // (x**h - y**h)
                    need((tt % bb == 0) == (h % r == 0), 'exact binary rigidity')
                    rigidity_count += h < m
                    for alpha in (1, 5, 7, 25, 35, 6, 30, -126):
                        c0 = abs(alpha)
                        for p in (2, 3):
                            while c0 % p == 0:
                                c0 //= p
                        loss = bb // gcd(bb, alpha * tt)
                        need(r <= c0 * loss * gcd(r, h), 'nonsmooth amplitude loss')
                        amplitude_count += 1
    need(
        (order_count, rigidity_count, amplitude_count) == (6132, 15780, 175296),
        'binary finite coverage',
    )
    need(
        least_period((0, 7)) == 2 and homogeneous((0, 7), 4, 3) == 28,
        'nonbinary witness',
    )
    need(28 % (4**2 - 3**2) == 0, 'nonbinary order identity fails')
    checker.check(
        'overlap: exact binary period, order, amplitude bounds, and nonbinary boundary',
        True,
    )

    small = raised_blocks((1, 2, 2), (1, 2))
    control = controls['overlap']
    cell = control['same_cell']
    certify_factors(cell['delta'], cell['factors'])
    for case in cell['variants']:
        data = overlap(small, case['channel'], cell['background'])
        need(
            all(data[key] == cell[key] for key in ('delta', 'B_m', 'B_n', 'H')),
            'overlap cell',
        )
        need(
            all(data[key] == case[key] for key in ('T', 'rho', 'g')),
            'overlap word witness',
        )
        need(least_period(data['word']) == len(data['word']), 'primitive original word')
        for p, _ in cell['factors']:
            overlap_local(data, p)
        need(
            prod(
                p ** min(e, int(valuation(data['rho'], p))) for p, e in cell['factors']
            )
            == data['g'],
            'every original gcd component',
        )
        need(
            overlap_orders(data, case['p'], 1) == case['orders'],
            'overlap selected orders',
        )
    checker.check(
        'overlap: different words select different factors in the same cell', True
    )

    case = control['lift']
    left = [1] * case['ones'] + [0] * (case['m'] - case['ones'])
    right = [1] + [0] * (case['n'] - 1)
    data = overlap(small, left, right)
    overlap_local(data, case['p'])
    need(
        [valuation(data[key], 5) for key in ('delta', 'H', 'B_m', 'D_h', 'T', 'rho')]
        == [4, 0, 2, 2, 1, 1],
        'lift retains shared common-period valuation',
    )
    need(
        overlap_orders(data, 5, 2) == case['selected_orders'],
        'selected order modulo 25',
    )
    need(overlap_orders(data, 5, 4) == case['full_orders'], 'full order modulo 625')
    checker.check('overlap: selection of 25 from the original 5-adic lift', True)

    case = control['wide']
    wide = raised_blocks(case['base'], case['seams'])
    need(
        rho(wide[0, 0]) == case['C']
        and rho(wide[1, 0]) - case['C'] == case['alpha']
        and rho(wide[0, 1]) - case['C'] == case['beta'],
        'wide actual alphabet',
    )
    need(case['alpha'] + case['beta'] > 2**18 + 3**11, 'outside both width exclusions')
    data = overlap(wide, [1] + [0] * (case['m'] - 1), [1] + [0] * (case['n'] - 1))
    need(
        least_period(data['word']) == 132 and sum(data['word']) == 216,
        'primitive wide word',
    )
    overlap_local(data, 5)
    need(
        valuation(data['delta'], 5) == 1 and valuation(data['rho'], 5) == 0,
        'wide deficit',
    )
    need(overlap_orders(data, 5, 1) == case['orders'], 'wide selected order')
    need(
        case['alpha'] + case['beta'] == 7 * 2**6 * 3**8, 'combined nonsmooth amplitude'
    )
    common_word = wide[1, 1] + wide[0, 0] * 7
    common_delta = 2 ** sum(common_word) - 3 ** len(common_word)
    need(
        least_period(common_word) == len(common_word), 'common channel has period eight'
    )
    need(
        8 * gcd(common_delta, rho(common_word)) <= 7 * common_delta,
        'coincident channels obey the nonsmooth-amplitude exclusion',
    )
    checker.check('overlap: legal wide alphabet with noncoprime channel periods', True)

    case = control['cancellation']
    data = overlap(small, case['channel'], case['background'])
    need(
        data['T'] == case['T1'] and data['T2'] == case['T2'],
        'equal-period channel sums',
    )
    need(
        data['delta'] == case['delta'] and data['rho'] == case['rho'],
        'cancellation original word',
    )
    need(
        valuation(data['T'], 5) == valuation(data['T2'], 5) == 0,
        'each channel is a unit',
    )
    need(
        valuation(data['delta'], 5) == valuation(data['rho'], 5) == 2,
        'combined saturation',
    )
    need(data['B_m'] == 1, 'repaired selector makes no false equal-period selection')
    checker.check(
        'overlap: equal-period cancellation defeats the unqualified local rule', True
    )
