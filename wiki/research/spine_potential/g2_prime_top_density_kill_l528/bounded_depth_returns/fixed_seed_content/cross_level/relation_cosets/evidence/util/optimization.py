"""All odd contents and dyadic tails of the seven genuine rank-one cosets.

Exact rational comparisons replace rounded surplus comparisons.  The finite
optimizer is complete for raw evaluation valuations <= precision.  Discrete
logarithms are only used with explicit prime-power order checks and a CRT
compatibility check; huge-exponent forms are represented symbolically.
"""

from fractions import Fraction
from functools import lru_cache
from math import gcd, isqrt, log2

from sympy import factorint, n_order

from .checks import require
from .cosets import egcd
from .relations import v2


def max_content(r, h, D):
    """Factor-free version of the primewise maximum-content formula."""
    g0 = gcd(r, h, D)
    remaining = abs(D) // g0
    bad = abs(h) // g0
    while (common := gcd(remaining, bad)) > 1:
        remaining //= common
    return g0 * remaining


@lru_cache(None)
def prove_prime(n):
    """Lucas certificates with fully certified factorization of n-1.

    For each prime q|n-1, a witness has order containing the full q-part
    modulo every prime divisor of n. Thus each divisor is at least n.
    A bounded witness search fails explicitly if no certificate is found.
    """
    if n == 2:
        return True
    require(n > 2 and n % 2 == 1, 'prime certificate domain')
    for q, _ in factor(n - 1):
        for a in range(2, min(n, 10000)):
            if pow(a, n - 1, n) == 1 and gcd(pow(a, (n - 1) // q, n) - 1, n) == 1:
                break
        else:
            raise AssertionError(('Lucas certificate witness search exhausted', n, q))
    return True


@lru_cache(None)
def factor(n):
    result = tuple(((int(p), int(e)) for p, e in factorint(n).items()))
    product = 1
    for p, e in result:
        require(prove_prime(p), 'recursively certified prime factor')
        product *= p**e
    require(product == n, 'optimization: product == n')
    return result


def divisors(n):
    """Complete divisors from a checked prime factorization."""
    values = [1]
    for p, e in factor(n):
        values = [d * p**j for d in values for j in range(e + 1)]
    return sorted(values)


@lru_cache(None)
def subgroup(modulus):
    """Baby-step table covering the whole explicitly checked cyclic subgroup."""
    if modulus == 1:
        return (1, 1, {0: 0}, 0)
    order = int(n_order(2, modulus))
    require(pow(2, order, modulus) == 1, 'optimization: pow(2, order, modulus) == 1')
    for p, _ in factor(order):
        require(
            pow(2, order // p, modulus) != 1,
            'optimization: pow(2, order // p, modulus) != 1',
        )
    width = isqrt(order) + 1
    table, value = ({}, 1)
    for j in range(width):
        table.setdefault(value, j)
        value = 2 * value % modulus
    inverse_giant = pow(pow(2, width, modulus), -1, modulus)
    return (order, width, table, inverse_giant)


def log_in_subgroup(target, modulus):
    if modulus == 1:
        return (0, 1)
    order, width, table, inverse_giant = subgroup(modulus)
    value = target % modulus
    for i in range((order + width - 1) // width):
        j = table.get(value)
        if j is not None:
            exponent = i * width + j
            if exponent < order:
                require(
                    pow(2, exponent, modulus) == target % modulus,
                    'optimization: pow(2, exponent, modulus) == target % modulus',
                )
                return (exponent, order)
        value = value * inverse_giant % modulus
    return None


def power_class(C, B, odd):
    """All e >= 0 with odd*2^e = C mod positive odd B, or None."""
    common = gcd(odd, B)
    if gcd(C, B) != common:
        return None
    modulus = B // common
    target = (
        C // common * pow(odd // common, -1, modulus) % modulus if modulus > 1 else 0
    )
    exponent, period = (0, 1)
    for p, e in factor(modulus):
        pp = p**e
        local = log_in_subgroup(target, pp)
        if local is None:
            return None
        a, m = local
        g, s, _ = egcd(period, m)
        if (a - exponent) % g:
            return None
        shift = (a - exponent) // g * s % (m // g)
        exponent += period * shift
        period *= m // g
        exponent %= period
    require(
        odd * pow(2, exponent, B) % B == C % B,
        'optimization: odd * pow(2, exponent, B) % B == C % B',
    )
    require(
        pow(2, period, modulus) == 1 if modulus > 1 else True,
        'optimization: pow(2, period, modulus) == 1 if modulus > 1 else True',
    )
    return (exponent, period)


def all_progressions(row):
    f, v, z = (row['coset_generator_image'], row['formal_hnf'][0], row['z0'])
    h = gcd(*v)
    p, q = (v[0] // h, v[1] // h)
    _, alpha, beta = egcd(p, q)
    r, D = (alpha * f[0] + beta * f[1], p * f[1] - q * f[0])
    G = max_content(r, h, D)
    Go = G >> v2(G)
    out = []
    for g in divisors(Go):
        g = int(g)
        common = gcd(h, g)
        require(r % common == 0, 'optimization: r % common == 0')
        period = g // common
        j0 = -r // common * pow(h // common, -1, period) % period if period > 1 else 0
        base = [(f[i] + j0 * v[i]) // g for i in (0, 1)]
        step = [period * v[i] // g for i in (0, 1)]
        require(
            all(
                ((f[i] + j0 * v[i]) % g == 0 and period * v[i] % g == 0 for i in (0, 1))
            ),
            'optimization: all(((f[i] + j0 * v[i]) % g == 0 and period * v[i] % g == 0 for i in (0, 1)))',
        )
        E0, E1 = (base[0] * z + base[1], step[0] * z + step[1])
        require(E1, 'optimization: E1')
        ideal = gcd(E0, E1)
        odd_ideal = ideal >> v2(ideal)
        unbounded = E0 == 0 or v2(E0) >= v2(E1)
        out.append(
            dict(
                g=g,
                j0=j0,
                period=period,
                base=base,
                step=step,
                E0=E0,
                E1=E1,
                odd_ideal=odd_ideal,
                unbounded=unbounded,
            )
        )
    return (f, v, (r, h, D), G, out)


def optimize(row, precision=200):
    f, v, normal, G, progressions = all_progressions(row)
    z = row['z0']
    best = None
    checked = 0
    for item in progressions:
        base, step, E0, E1 = (item[k] for k in ('base', 'step', 'E0', 'E1'))
        precisions = range(precision + 1) if item['unbounded'] else [v2(E0)]
        for m in precisions:
            modulus = 2**m
            common = gcd(E1, modulus)
            if E0 % common:
                continue
            stride = modulus // common
            u0 = (
                -E0 // common * pow(E1 // common, -1, stride) % stride
                if stride > 1
                else 0
            )
            origin = [base[i] + u0 * step[i] for i in (0, 1)]
            delta = [stride * x for x in step]
            candidates = set()
            for value, difference in (
                (origin[0], delta[0]),
                (origin[1], delta[1]),
                (origin[0] * z + origin[1], delta[0] * z + delta[1]),
            ):
                if difference:
                    center = -value // difference
                    candidates.update(range(center - 1, center + 3))
            for k in candidates:
                A, B = (origin[i] + k * delta[i] for i in (0, 1))
                content = gcd(A, B)
                A, B = (A // content, B // content)
                evaluation = A * z + B
                if not evaluation:
                    continue
                ratio = Fraction(2 ** v2(evaluation), abs(A) + abs(B))
                require(ratio <= z, 'optimization: ratio <= z')
                checked += 1
                if best is None or ratio > best[0]:
                    u = u0 + k * stride
                    j = item['j0'] + item['period'] * u
                    actual_content = gcd(f[0] + j * v[0], f[1] + j * v[1])
                    require(
                        [f[i] + j * v[i] for i in (0, 1)]
                        == [actual_content * A, actual_content * B],
                        'optimization: [f[i] + j * v[i] for i in (0, 1)] == [actual_content * A, actual_content * B]',
                    )
                    best = (
                        ratio,
                        dict(
                            primitive=[A, B],
                            evaluation=evaluation,
                            content=actual_content,
                            formal_multiplier=j,
                            precision=v2(evaluation),
                            surplus=log2(ratio),
                        ),
                    )
    h = gcd(*v)
    p, q = (v[0] // h, v[1] // h)
    nu = p * z + q
    direction = Fraction(abs(nu), abs(p) + abs(q))
    powers = []
    minimum_odd = None
    for odd in range(1, 32, 2):
        found = []
        for item in progressions:
            if not item['unbounded'] or odd % item['odd_ideal']:
                continue
            E0, E1 = (item['E0'], item['E1'])
            a = v2(E1)
            Bmod = abs(E1) >> a
            C = E0 // 2**a % Bmod
            for sign in (1, -1):
                answer = power_class(C, Bmod, sign * odd)
                if answer is not None:
                    exponent, period = answer
                    found.append(
                        dict(
                            odd=sign * odd,
                            raw_precision_offset=a + exponent,
                            exponent_period=period,
                            odd_content_divisor=item['g'],
                            j_progression=[item['j0'], item['period']],
                            E0=E0,
                            E1=E1,
                        )
                    )
        if found:
            minimum_odd, powers = (odd, found)
            break
    tail = None
    for item in progressions:
        if not item['unbounded']:
            continue
        denom = Fraction(item['odd_ideal'] * (abs(p) + abs(q))) - Fraction(
            abs(normal[2]) * (z + 1), item['g'] * 2 ** (precision + 1)
        )
        if denom > 0:
            bound = Fraction(abs(nu)) / denom
            tail = max(tail or 0, bound)
        else:
            tail = 'unbounded by this estimate'
            break
    global_result = None
    if not any((i['unbounded'] for i in progressions)):
        global_result = dict(kind='attained finite optimum', witness='best')
    elif minimum_odd == 1 and p and q:
        D = normal[2]
        require(
            2 ** (precision + 1) * abs(p) > abs(D),
            'optimization: 2 ** (precision + 1) * abs(p) > abs(D)',
        )
        require(
            2 ** (precision + 1) * abs(q) > abs(D) * z,
            'optimization: 2 ** (precision + 1) * abs(q) > abs(D) * z',
        )
        require(
            2 ** (precision + 1) * 2 * (abs(p) + abs(q)) > abs(D) * (z + 1),
            'optimization: 2 ** (precision + 1) * 2 * (abs(p) + abs(q)) > abs(D) * (z + 1)',
        )
        kappa = z * (1 if q > 0 else -1) - (1 if p > 0 else -1)
        favorable = []
        for item in powers:
            if item['odd'] * D * kappa >= 0:
                continue
            m, period = (item['raw_precision_offset'], item['exponent_period'])
            if m <= precision:
                m += ((precision - m) // period + 1) * period
            g = item['odd_content_divisor']
            favorable.append(
                dict(raw_precision=m, odd_content=g, evaluation_sign=item['odd'])
            )

        def smaller(x, y):
            gx, gy = (x['odd_content'], y['odd_content'])
            mx, my = (x['raw_precision'], y['raw_precision'])
            bx, by = (gx.bit_length() + mx, gy.bit_length() + my)
            if bx != by:
                return bx < by
            return gx * 2 ** max(0, mx - my) < gy * 2 ** max(0, my - mx)

        winner = None
        for item in favorable:
            if winner is None or smaller(item, winner):
                winner = item
        require(best[0] < direction, 'optimization: best[0] < direction')
        if winner is None:
            global_result = dict(
                kind='unattained supremum',
                ratio=[direction.numerator, direction.denominator],
            )
        else:
            global_result = dict(
                kind='attained symbolic optimum',
                **winner,
                numerator=abs(nu),
                denominator_main=abs(p) + abs(q),
                denominator_subtraction_numerator=abs(D * kappa),
                formula='numerator / (denominator_main - denominator_subtraction_numerator/(odd_content*2^raw_precision))',
            )
    return dict(
        z0=z,
        times=row['times'],
        shift=row['shift'],
        transformed=list(normal),
        maximal_content=G,
        odd_content_classes=len(progressions),
        requested_raw_precision_cap=precision,
        candidates_checked=checked,
        best=best[1],
        best_ratio=[best[0].numerator, best[0].denominator],
        direction_ratio=[direction.numerator, direction.denominator],
        direction_surplus=log2(direction),
        least_odd_tail=minimum_odd,
        tail_surplus_limit=log2(direction / minimum_odd) if minimum_odd else None,
        tail_power_progressions=powers,
        fixed_raw_valuation=not any((i['unbounded'] for i in progressions)),
        tail_ratio_upper=[tail.numerator, tail.denominator]
        if isinstance(tail, Fraction)
        else tail,
        global_optimization=global_result,
    )
