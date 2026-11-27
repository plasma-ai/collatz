"""Exact checks for source-preserving phase budgets.

No finite check here verifies the imported Subspace Theorem or its
ineffective asymptotic consequences.  Products, constructors, original
guards, and counterexamples are checked with integers and Fractions.
"""

from fractions import Fraction

from util import source_transfer as a
from util.algebra import original, replay


def valuation(n, p):
    a.need(n != 0, 'finite valuation')
    n = abs(n)
    answer = 0
    while n % p == 0:
        n //= p
        answer += 1
    return answer


def phase(n):
    a.need(n > 0 and n % 2, 'positive odd start')
    k = a.v2(n + 1)
    v = (n + 1) >> k
    top = 3**k * v - 1
    e = a.v2(top)
    nxt = top >> e
    ell = a.v2(nxt + 1)
    w = (nxt + 1) >> ell
    a.need(3**k * v + 2**e - 1 == 2 ** (e + ell) * w, 'two-run identity')
    return {'n': n, 'k': k, 'v': v, 'e': e, 'next': nxt, 'ell': ell, 'w': w}


def product_at_places(coords, forms2):
    product = Fraction(1)
    for x in coords:
        product *= abs(x)
        product /= 3 ** valuation(x, 3)
    for x in forms2:
        product /= 2 ** valuation(x, 2)
    return product


def two_run_product(n):
    row = phase(n)
    k, v, e, ell = (row[key] for key in ('k', 'v', 'e', 'ell'))
    x, y = 3**k * v, 2**e
    product = product_at_places((x, y, 1), (x + y - 1, y, 1))
    expected = Fraction(v // 3 ** a.v3(v), 2 ** (e + ell))
    a.need(product == expected, 'unbounded-tail three-coordinate product')
    return row, product


def multi_run_vector(n, r):
    rows = []
    cur = n
    for _ in range(r):
        row = phase(cur)
        rows.append(row)
        cur = row['next']
    ks = [row['k'] for row in rows]
    es = [row['e'] for row in rows[:-1]]
    N = sum(ks[:-1])
    D = sum(ks[1:]) + sum(es)
    coords = [3**N * rows[0]['v']]
    coeffs = []
    for j, e in enumerate(es):
        c = 2**e - 1
        A = sum(ks[1 : j + 1]) + sum(es[:j])
        B = sum(ks[j + 1 : -1])
        coeffs.append(c)
        coords.append(c * 2**A * 3**B)
    total = 2**D * rows[-1]['v']
    a.need(sum(coords) == total, 'positive sparse multi-run identity')
    actual = product_at_places(coords, (total, *coords[1:]))
    numerator = rows[0]['v'] // 3 ** a.v3(rows[0]['v'])
    for c in coeffs:
        numerator *= c // 3 ** a.v3(c)
    expected = Fraction(numerator, 2**D)
    a.need(actual == expected, 'multi-run fixed-form product')
    a.need(
        actual <= Fraction(rows[0]['v'], 2 ** sum(ks[1:])), 'tail-height paid exactly'
    )
    # The proof joins offsets across bounded connecting gaps.  Test every
    # grouping for these small fixed dimensions, including the exact
    # partial-sum divisibilities used to exclude exceptional hyperplanes.
    for mask in range(1 << max(0, r - 2)):
        grouped = []
        starts = []
        group = 0
        start = 0
        for j, term in enumerate(coords[1:]):
            if group == 0:
                start = j
            group += term
            if j == r - 2 or mask & (1 << j):
                Astart = sum(ks[1 : start + 1]) + sum(es[:start])
                Blast = sum(ks[j + 1 : -1])
                divisor = 2**Astart * 3**Blast
                coeff, rem = divmod(group, divisor)
                a.need(
                    rem == 0 and coeff > 0 and coeff % 2,
                    'grouped positive odd coefficient',
                )
                grouped.append(group)
                starts.append(Astart)
                group = 0
        partial = coords[0]
        for j, group in enumerate(grouped):
            partial += group
            precision = starts[j + 1] if j + 1 < len(grouped) else D
            a.need(
                valuation(partial, 2) == precision,
                'actual grouped partial-sum precision',
            )
            a.need(
                valuation(group, 2) == starts[j], 'actual grouped coordinate precision'
            )
        a.need(partial == total, 'grouped numerator endpoint')
    return rows, actual


def log_two_mod_three(target, precision):
    """Hensel lift the unique log modulo 2*3^(precision-1)."""
    a.need(target % 3, 'primitive-root target')
    exponent = 0 if target % 3 == 1 else 1
    period = 2
    modulus = 3
    for _ in range(1, precision):
        modulus *= 3
        candidates = [exponent + digit * period for digit in range(3)]
        hits = [e for e in candidates if pow(2, e, modulus) == target % modulus]
        a.need(len(hits) == 1, 'unique ternary discrete-log lift')
        exponent = hits[0]
        period *= 3
    a.need(pow(2, exponent, modulus) == target % modulus, 'complete discrete log')
    return exponent, period


def nested_sources():
    p, q, K, e = 1, 1, 4, 1
    pars = a.r2_parameters(p, q, K)
    aa, b, L, M, v0 = pars
    precision = aa + 2 * q + 1 + K
    modulus = 3**precision
    rows = []
    for J in (1, 2, 3, 8, 16, 32, 64):
        w_class = (3**K * v0 + 1) * pow(2, -(J + 1), modulus) % modulus
        target = 1 + 3**J * w_class
        t, period = log_two_mod_three(target, J + precision)
        if t == 0:
            t += period
        # These are full-precision congruences of the actual F0 family.
        # The huge integers 2^t and n remain exact symbolic integers.
        full_modulus = 3 ** (J + precision)
        a.need(
            pow(2, t, full_modulus) == target % full_modulus,
            'full original ternary guard',
        )
        a.need(a.v3(t) == J - 1 and t % 2 == 0, 'exact v3(2^t-1)=J by LTE')
        a.need(t > 2 * J + 100, 'positive large original')
        a.need(pow(3, t - 1, 8) == 3, 'second complete even tail has length one')
        a.need(
            3**57 > 2**87 and t >= 4, 'both nested transitions stay above original rank'
        )
        quotient_mod = (pow(2, t, full_modulus) - 1) // 3**J
        a.need(quotient_mod == w_class, 'symbolic w residue')
        a.need((2 ** (J + 1) * w_class - 1 - 3**K * v0) % modulus == 0, 'r2 v residue')
        rows.append(
            {
                'J': J,
                't': str(t),
                'ell': str(t - 1),
                'modulus_exponent': J + precision,
                'w_expression': f'(2^{t}-1)/3^{J}',
                'source_expression': 'use w, v=(2^(J+1)*w-1)/81, u=(1+4*v)/9, n=(2^78*(32*u-5)-B)/3^51',
                'verified_without_expanding_source': True,
            }
        )
    # Small models test the same Hensel constructor and literal phase identity.
    models = []
    for J in range(1, 6):
        precision = 3
        w_class = 1 + 3 * (J % 4)
        if w_class % 3 == 0:
            raise AssertionError('model unit')
        t, period = log_two_mod_three(1 + 3**J * w_class, J + precision)
        if t == 0:
            t += period
        w = (2**t - 1) // 3**J
        n = 2**J * w - 1
        row = phase(n)
        a.need(
            (row['k'], row['e'], row['ell'], row['w']) == (J, 1, t - 1, 1),
            'expanded two-long-run model',
        )
        a.need(w % 3**precision == w_class % 3**precision, 'model residue')
        models.append({'J': J, 't': t, 'source_bits': n.bit_length()})
    return {'actual_symbolic_sources': rows, 'expanded_models': models}


def actual_block_panels(data):
    rows = []
    checks = 0
    for old in data['r2']:
        n = 2 ** old['J'] * int(old['w']) - 1
        source = n
        completed = 0
        maximum_e = 0
        total_odd = 0
        # First two adaptive block lengths are computed literally, so an
        # entire phase crossing their endpoint is not silently counted.
        x = n
        length = n.bit_length()
        for _ in range(length):
            x = a.T(x)
        horizon = length + x.bit_length()
        while completed < horizon:
            row, _ = two_run_product(n)
            checks += 1
            span = row['k'] + row['e']
            remaining = horizon - completed
            total_odd += min(row['k'], remaining)
            maximum_e = max(maximum_e, min(row['e'], max(0, remaining - row['k'])))
            completed += span
            n = row['next']
        for r in (2, 3, 5, 8):
            multi_run_vector(source, r)
            checks += 1
        rows.append(
            {
                'J': old['J'],
                'lift': old['lift'],
                'boundary_bits': source.bit_length(),
                'two_block_literal_horizon': horizon,
                'two_block_odds': total_odd,
                'two_block_evens': horizon - total_odd,
                'largest_even_tail_in_window': maximum_e,
            }
        )
    return {'exact_form_products': checks, 'rows': rows}


def large_unpaid_tails():
    rows = []
    for K in (64, 128, 256, 512):
        e = K // 4
        pars = a.r2_parameters(1, 1, K)
        aa, b, L, M, v0 = pars
        binary = 2 ** (e + 1)
        target = (1 + 2**e) * pow(3, -K, binary) % binary
        lift = ((target - v0) // 2) * pow(M, -1, 2**e) % 2**e
        v = v0 + 2 * M * lift
        n, R, X, Y, z = a.r2_rebuild(1, 1, K, v, pars)
        top = 3**K * v - 1
        a.need(a.v2(top) == e, 'exact large tail')
        nxt = top >> e
        a.need(a.rank(nxt) > R, 'large even tail is still unpaid')
        rows.append(
            {
                'K': K,
                'e': e,
                'source_bits': n.bit_length(),
                's': a.v3(nxt + 1),
                'rank_ratio': str(Fraction(a.rank(nxt), R)),
            }
        )
    return rows


def controls():
    out = []
    for c, sign, starts in ((3, -1, (5, 17, 41)), (5, 1, (13, 17, 27))):
        for n in starts:
            # z is chosen so that an odd shortcut multiplies z by c/2.
            z = n - 1 if c == 3 else 3 * n + 1
            k = a.v2(z)
            v = z >> k
            cur = n
            for _ in range(k):
                a.need(cur % 2, 'control odd phase')
                cur = a.shortcut(cur, c, sign)
            a.need(cur % 2 == 0, 'control actual tail begins')
            e = a.v2(cur)
            cur >>= e
            znext = cur - 1 if c == 3 else 3 * cur + 1
            ell = a.v2(znext)
            w = znext >> ell
            tail_sign = -1 if c == 3 else 1
            a.need(
                c**k * v + tail_sign * (2**e - 1) == 2 ** (e + ell) * w,
                'control exact coupled phase',
            )
            out.append(
                {
                    'c': c,
                    'sign': sign,
                    'start': n,
                    'next': cur,
                    'k': k,
                    'e': e,
                    'ell': ell,
                }
            )
    return out


def dp_joint():
    rows = []
    for p, q in ((14, 14), (14, 15), (15, 14), (14, 40), (40, 14), (20, 40)):
        first = 'D' + 'P' * p
        second = first + 'D' + 'P' * q
        code = second + 'D'
        n = original(code, 3075, 15)
        whole = replay(n, code)
        before = replay(n, first)
        after = replay(n, second)
        u = (before['z'] + 61) // 4
        nxt = (after['z'] + 61) // 4
        F = 6561 * u + 152597
        a.need(
            u % 8192 == 4619 and nxt % 8192 == 4619, 'same original adjacent D guards'
        )
        a.need(
            a.v3(u) == 7 * p and a.v2(F) == 11 * q + 14,
            'coupled adjacent p and q valuations',
        )
        a.need(
            3 ** (7 * q) * F == 2 ** (11 * q + 14) * nxt, 'adjacent source recurrence'
        )
        product = Fraction(u, 3 ** (7 * p) * 2 ** (11 * q + 14))
        a.need(
            product == Fraction(u // 3 ** a.v3(u), 2 ** a.v2(F)),
            'adjacent two-form product',
        )
        rows.append(
            {
                'p_previous': p,
                'p_current': q,
                'source': str(n),
                'source_bits': n.bit_length(),
                'u_bits': u.bit_length(),
                'product': str(product),
                'source_clock': whole['source_clock'],
                'companion_clock': whole['companion_clock'],
            }
        )
    return rows


def run(block_data):
    return {
        'scope': 'exact identities, symbolic full-source guards, and finite first tests; no asymptotic threshold computed',
        'nested': nested_sources(),
        'actual_block_panels': actual_block_panels(block_data),
        'large_unpaid_tails': large_unpaid_tails(),
        'controls': controls(),
        'dp_joint': dp_joint(),
    }
