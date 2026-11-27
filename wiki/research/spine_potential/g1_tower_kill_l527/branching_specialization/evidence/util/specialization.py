"""Exact specialization controls and replay of integral contact witnesses.

No lattice search is performed. Required input is specialization_contacts.json;
all arithmetic certification uses integers, Fraction, FLINT, or SymPy.
"""

from collections import Counter
from fractions import Fraction
from itertools import product
from math import gcd
from flint import fmpz_poly, nmod_mat
from sympy import factorint
from .sources import coefficients, mod_evaluate
from .contact import powers
from .theta import X, Y, gaussian


def require(condition, message):
    if not condition:
        raise ValueError(message)


F = Fraction


def tate_bank(order, linear_slope=False):
    out = [1] + [0] * order
    support, depth, j = (2, 3, 1)
    state = -9
    current_v = 0
    while support <= order:
        next_v = (support + depth - 2) // 2 if linear_slope else j
        jump = depth + next_v - current_v
        modulus = 1 << jump
        digit = state % modulus
        if (state - digit) // modulus % 2 == 0:
            digit += modulus
        if not (digit > 0 and digit % 2 == 1 and (digit < 2 * modulus)):
            raise ValueError('digit > 0 and digit % 2 == 1 and (digit < 2 * modulus)')
        out[support] = (1 << current_v) * digit
        state = (state - digit) // modulus * 3**depth
        if not state % 2 == 1:
            raise ValueError('state % 2 == 1')
        support += depth
        current_v = next_v
        depth += 1 + j.bit_count() % 2
        j += 1
    return out


def word(kind, n):
    """(S_j, G_j) for j>=0 with S_j<=n, from the evidence sources' rules."""
    rows = [(0, 0)]
    total = gaps = j = 0
    depth = 2
    while True:
        if kind == 'critical_h1':
            depth = j + 4
            nt = total + depth
            ng = (3**nt).bit_length() - 1 - nt
        elif kind == 'shallow_mix':
            depth = None
        else:
            gap = 1
            nt = total + depth
            ng = gaps + 1
        if kind == 'shallow_mix':
            raise ValueError
        if nt > n:
            return rows
        rows.append((nt, ng))
        total, gaps = (nt, ng)
        if kind == 'tm':
            depth += 1 + j.bit_count() % 2
        elif kind == 'constant':
            depth += 1
        j += 1


def orbit_word(x, n):
    """(S_j,G_j) of the shortcut orbit of the positive integer x."""
    rows = [(0, 0)]
    S = G = 0
    bits = []
    for _ in range(4 * n + 200):
        bits.append(x & 1)
        x = (3 * x + 1) // 2 if x & 1 else x // 2
    i = 0
    while i < len(bits):
        d = 0
        while i < len(bits) and bits[i] == 1:
            d += 1
            i += 1
        g = 0
        while i < len(bits) and bits[i] == 0:
            g += 1
            i += 1
        if d == 0 or g == 0 or S + d > n:
            break
        S += d
        G += g
        rows.append((S, G))
    return rows


def shallow_word(n):
    rows = [(0, 0)]
    total = gaps = cell = 0
    while True:
        lengths = [4 * (cell + 1)] + [1] * (2 * (cell + 1) + cell.bit_count() % 2)
        for d in lengths:
            total += d
            gaps += 1
            if total > n:
                return rows
            rows.append((total, gaps))
        cell += 1


def series(rows, N):
    """f as dict {(alpha,beta): coeff}, truncated to alpha+beta<=N."""
    f = {(0, 0): 1}
    for j in range(1, len(rows)):
        S, G = rows[j]
        Gp = rows[j - 1][1]
        for b, s in ((G, 1), (Gp, -1)):
            if S + b <= N:
                f[S, b] = f.get((S, b), 0) + s
    return {k: v for k, v in f.items() if v}


def mul(p, r, N):
    out = {}
    for (a, b), x in p.items():
        for (c, d), y in r.items():
            if a + c + b + d <= N:
                out[a + c, b + d] = out.get((a + c, b + d), 0) + x * y
    return {k: v for k, v in out.items() if v}


def v2(x):
    x = abs(int(x))
    return (x & -x).bit_length() - 1 if x else None


def evaluate(cs, x):
    answer = 0
    for c in reversed(cs):
        answer = answer * x + c
    return answer


def complete_cocycle(p, e, start, blocks=12):
    x = start
    S = G = 0
    prefix = 1
    original_bank = -e * (p - 2) * start
    records = []
    for j in range(blocks):
        if not x % 2:
            raise ValueError('x % 2')
        y = (p - 2) * x + e
        if not y > 0:
            raise ValueError('y > 0')
        d = v2(y)
        if not (d and d >= 1):
            raise ValueError('d and d >= 1')
        if not p**S * original_bank - prefix == -e * 2 ** (S + G) * y:
            raise ValueError('p ** S * original_bank - prefix == -e * 2 ** (S + G) * y')
        mantissa = y >> d
        if not mantissa % 2:
            raise ValueError('mantissa % 2')
        prefix_value = p**S * original_bank - prefix
        if not v2(prefix_value) == S + G + d:
            raise ValueError('v2(prefix_value) == S + G + d')
        if not abs(prefix_value) == 2 ** (S + G + d) * mantissa:
            raise ValueError('abs(prefix_value) == 2 ** (S + G + d) * mantissa')
        old_x = x
        for _ in range(d):
            if not x % 2:
                raise ValueError('x % 2')
            x = (p * x + e) // 2
        g = 0
        while x % 2 == 0:
            x //= 2
            g += 1
        if not g >= 1:
            raise ValueError('g >= 1')
        next_prefix = p**d * prefix + 2 ** (S + d + G) * (2**g - 1)
        elimination = next_prefix - p**d * prefix
        if not v2(elimination) == S + d + G:
            raise ValueError('v2(elimination) == S + d + G')
        if not elimination >> S + d + G == 2**g - 1:
            raise ValueError('elimination >> S + d + G == 2 ** g - 1')
        A, B, C = (prefix - 2 ** (S + G), 2 ** (S + G), p**S)
        tail_bank = -e * (p - 2) * old_x
        if not C * original_bank == A + B * tail_bank:
            raise ValueError('C * original_bank == A + B * tail_bank')
        V = [2 * original_bank, -original_bank - 2, 1]
        forward = [
            V[2] * A * A + V[1] * C * A + V[0] * C * C,
            B * (2 * V[2] * A + V[1] * C),
            V[2] * B * B,
        ]
        if not evaluate(forward, tail_bank) == C * C * evaluate(V, original_bank) == 0:
            raise ValueError(
                'evaluate(forward, tail_bank) == C * C * evaluate(V, original_bank) == 0'
            )
        if not forward[1] ** 2 - 4 * forward[0] * forward[2] == (B * C) ** 2 * (
            V[1] ** 2 - 4 * V[0] * V[2]
        ):
            raise ValueError(
                'forward[1] ** 2 - 4 * forward[0] * forward[2] == (B * C) ** 2 * (V[1] ** 2 - 4 * V[0] * V[2])'
            )
        U = [3, -5, 2]
        backward = [
            U[2] * A * A - U[1] * A * B + U[0] * B * B,
            C * (U[1] * B - 2 * U[2] * A),
            U[2] * C * C,
        ]
        if not evaluate(backward, original_bank) == B * B * evaluate(U, tail_bank):
            raise ValueError(
                'evaluate(backward, original_bank) == B * B * evaluate(U, tail_bank)'
            )
        if not backward[1] ** 2 - 4 * backward[0] * backward[2] == (B * C) ** 2 * (
            U[1] ** 2 - 4 * U[0] * U[2]
        ):
            raise ValueError(
                'backward[1] ** 2 - 4 * backward[0] * backward[2] == (B * C) ** 2 * (U[1] ** 2 - 4 * U[0] * U[2])'
            )
        records.append(
            dict(
                j=j,
                x=old_x,
                d=d,
                g=g,
                S=S,
                G=G,
                mantissa=mantissa,
                elimination_order=S + d + G,
                elimination_odd_part=2**g - 1,
            )
        )
        S, G, prefix = (S + d, G + g, next_prefix)
    return dict(p=p, e=e, start=start, blocks=len(records), records=records)


def sum_quadratics(P, Q):
    """Res_t(P(t),Q(Z-t)), with coefficient order ascending."""
    c, b, a = map(fmpz_poly, ([P[0]], [P[1]], [P[2]]))
    f = fmpz_poly(Q)
    ee = fmpz_poly([-Q[1], -2 * Q[2]])
    d = fmpz_poly([Q[2]])
    return (a * f - c * d) ** 2 - (a * ee - b * d) * (b * f - c * ee)


def hensel_odd_root(precision):
    root = 1
    for k in range(1, precision):
        if (root * root + root + 2) % (1 << k + 1):
            root += 1 << k
    if not (root * root + root + 2) % (1 << precision) == 0:
        raise ValueError('(root * root + root + 2) % (1 << precision) == 0')
    return root


def norm_controls():
    separated = sum_quadratics([0, -1, 1], [0, -3, 1])
    z = fmpz_poly([0, 1])
    if not separated == z * (z - 1) * (z - 3) * (z - 4):
        raise ValueError('separated == z * (z - 1) * (z - 3) * (z - 4)')
    results = []
    for K in (8, 16, 32, 64):
        x, y = (2**K, 2 ** (K + 1))
        if not v2(x * (x - 1)) == K:
            raise ValueError('v2(x * (x - 1)) == K')
        if not v2(y * (y - 3)) == K + 1:
            raise ValueError('v2(y * (y - 3)) == K + 1')
        norm_order = v2(separated(x + y))
        if not norm_order == K + 2:
            raise ValueError('norm_order == K + 2')
        scale = 1 << K
        P = [2 * scale * scale, scale, 1]
        Q = [9 - 3 * scale + 2 * scale * scale, 6 - scale, 1]
        norm = sum_quadratics(P, Q)
        if not norm == (z + 3) ** 2 * ((z + 3) ** 2 + 7 * scale * scale):
            raise ValueError(
                'norm == (z + 3) ** 2 * ((z + 3) ** 2 + 7 * scale * scale)'
            )
        precision = 5 * K + 32
        modulus = 1 << precision
        root = hensel_odd_root(precision)
        a = (scale * root + (1 << 2 * K + 1)) % modulus
        b = (-3 - a) % modulus
        va = v2(evaluate(P, a) % modulus)
        vb = v2(evaluate(Q, b) % modulus)
        if not va == vb == 3 * K + 1:
            raise ValueError('va == vb == 3 * K + 1')
        if not v2((2 * a + scale) % modulus) == K:
            raise ValueError('v2((2 * a + scale) % modulus) == K')
        if not v2((2 * b + 6 - scale) % modulus) == K:
            raise ValueError('v2((2 * b + 6 - scale) % modulus) == K')
        if not norm(-3) == 0:
            raise ValueError('norm(-3) == 0')
        trunc = root % scale
        fixed_P = [trunc * trunc + scale * scale, -2 * trunc, 1]
        fixed_Q = [(3 + trunc) ** 2 + scale * scale, 2 * (3 + trunc), 1]
        fixed_norm = sum_quadratics(fixed_P, fixed_Q)
        if not fixed_norm == (z + 3) ** 2 * ((z + 3) ** 2 + 4 * scale * scale):
            raise ValueError(
                'fixed_norm == (z + 3) ** 2 * ((z + 3) ** 2 + 4 * scale * scale)'
            )
        fixed_a, fixed_b = (root, (-3 - root) % modulus)
        fixed_va = v2(evaluate(fixed_P, fixed_a) % modulus)
        fixed_vb = v2(evaluate(fixed_Q, fixed_b) % modulus)
        fixed_da = v2((2 * fixed_a - 2 * trunc) % modulus)
        fixed_db = v2((2 * fixed_b + 2 * (3 + trunc)) % modulus)
        if not (fixed_va == fixed_vb and fixed_va in (2 * K, 2 * K + 1)):
            raise ValueError('fixed_va == fixed_vb and fixed_va in (2 * K, 2 * K + 1)')
        if not (fixed_da == fixed_db and fixed_da >= K + 1):
            raise ValueError('fixed_da == fixed_db and fixed_da >= K + 1')
        if not fixed_norm(-3) == 0:
            raise ValueError('fixed_norm(-3) == 0')
        results.append(
            dict(
                K=K,
                separated_branch_orders=[K, K + 1],
                separated_norm_order=norm_order,
                clustered_branch_orders=[va, vb],
                clustered_derivative_orders=[K, K],
                fixed_branch_truncation=trunc,
                fixed_branch_orders=[fixed_va, fixed_vb],
                fixed_branch_derivative_orders=[fixed_da, fixed_db],
                original_bank=-3,
                norm_at_original_bank=0,
            )
        )
    return results


def cluster_area(r, lam):
    return r * r / 2 - max(r - lam, Fraction(0)) ** 2 / Fraction(16, 5)


def mixed_geometry():
    samples = []
    for lam in map(Fraction, ['1/4', '1/2', '3/4', '1', '3/2', '2', '4']):
        r = Fraction(3, 2) + lam
        excess = cluster_area(r, lam) + cluster_area(r / 2, lam) - 3 * lam
        expected = (
            (140 * lam * lam - 228 * lam + 135) / 256
            if lam <= Fraction(3, 2)
            else (40 * lam * lam - 72 * lam + 45) / 64
        )
        if not excess == expected > 0:
            raise ValueError('excess == expected > 0')
        samples.append(
            dict(
                lambda_num=lam.numerator,
                lambda_den=lam.denominator,
                excess_num=excess.numerator,
                excess_den=excess.denominator,
            )
        )
    if not 228**2 - 4 * 140 * 135 < 0:
        raise ValueError('228 ** 2 - 4 * 140 * 135 < 0')
    if not 72**2 - 4 * 40 * 45 < 0:
        raise ValueError('72 ** 2 - 4 * 40 * 45 < 0')
    thin_area = (
        Fraction(169, 50) - Fraction(128, 101) + Fraction(169, 200) - Fraction(9, 202)
    )
    if not thin_area == Fraction(11769, 4040) < 3:
        raise ValueError('thin_area == Fraction(11769, 4040) < 3')
    if not 4 * thin_area / (3 - thin_area) < 140:
        raise ValueError('4 * thin_area / (3 - thin_area) < 140')
    return dict(
        critical_aspect_samples=samples,
        thin_cone_slope=[1, 100],
        thin_cone_mixed_area=[11769, 4040],
        thin_cone_variable_area=3,
        thin_cone_height_exponent=140,
    )


def shifted(r, m, h):
    if not (r >= m >= 2 and m % 2 == 0):
        raise ValueError('r >= m >= 2 and m % 2 == 0')
    gauss = gaussian(m, X)
    a = [
        (-1) ** j * X ** ((2 * r + 1 + 2 * h) * j - j * (j - 1) // 2) * gauss[j]
        for j in range(m + 1)
    ]
    R = r + h
    ar = [
        (-1) ** j * X ** ((2 * R + 1) * j - j * (j - 1) // 2) * gauss[j]
        for j in range(m + 1)
    ]
    if not a == ar:
        raise ValueError('a == ar')
    aval = sum((c * Y**j for j, c in enumerate(a)))
    for phase in (0, 1):
        tail_coeff = lambda n: X ** (n * n + (2 * h + phase) * n)
        b = sum(
            (
                sum((a[j] * tail_coeff(n - j) for j in range(min(m, n) + 1))) * Y**n
                for n in range(r + 1)
            )
        )
        for n in range(r + 1, r + m // 2 + 1):
            if not sum((a[j] * tail_coeff(n - j) for j in range(m + 1))) == 0:
                raise ValueError(
                    'sum((a[j] * tail_coeff(n - j) for j in range(m + 1))) == 0'
                )
        prefix = sum((X ** (n * n + phase * n) * Y**n for n in range(h)))
        pullback_b = aval * prefix + X ** (h * h + phase * h) * Y**h * b
        direct_b = sum(
            (
                sum(
                    (
                        ar[j] * X ** ((n - j) ** 2 + phase * (n - j))
                        for j in range(min(m, n) + 1)
                    )
                )
                * Y**n
                for n in range(R + 1)
            )
        )
        if not pullback_b == direct_b:
            raise ValueError('pullback_b == direct_b')
    return dict(r=r, m=m, h=h, original_R=R, exact_identity=True)


def geometry():
    out = []
    for L in (40, 80, 160, 320):
        N = 11 * L // 4
        rows = sum((min(N - a, 3 * a // 5 + L) + 1 for a in range(N + 1)))
        area = F(723, 256) * L * L
        if not abs(F(rows) - area) <= 4 * (N + 1):
            raise ValueError('abs(F(rows) - area) <= 4 * (N + 1)')
        out.append(
            dict(
                L=L,
                N=N,
                unknowns=3 * (L + 1) ** 2,
                envelope_rows=rows,
                leading_area_numerator=723 * L * L,
                leading_area_denominator=256,
            )
        )
    if not F(723, 256) < 3:
        raise ValueError('F(723, 256) < 3')
    if not 3**5 < 2**8:
        raise ValueError('3 ** 5 < 2 ** 8')
    if not F(11, 4) - F(8, 5) - 1 == F(3, 20):
        raise ValueError('F(11, 4) - F(8, 5) - 1 == F(3, 20)')
    return out


def quotient_heights():
    count = 0
    for deg in range(5):
        for a in product(range(-2, 3), repeat=deg + 1):
            if not any(a):
                continue
            y = [-2 * a[0]] + [a[i - 1] - 2 * a[i] for i in range(1, len(a))] + [a[-1]]
            x = (
                [-2 * a[0]]
                + [3 * a[i - 1] - 2 * a[i] for i in range(1, len(a))]
                + [3 * a[-1]]
            )
            if not max(map(abs, a)) <= max(map(abs, y)):
                raise ValueError('max(map(abs, a)) <= max(map(abs, y))')
            if not max(map(abs, a)) <= max(map(abs, x)):
                raise ValueError('max(map(abs, a)) <= max(map(abs, x))')
            count += 1
    return dict(nonzero_quotients_tested=count, Y_minus_2_and_3X_minus_2=True)


def source(kind, precision):
    return (
        tate_bank(precision) if kind == 'tate_bank' else coefficients(kind, precision)
    )


def words(kind, precision):
    if kind.startswith('orbit:'):
        return orbit_word(int(kind.split(':')[1]), precision)
    return shallow_word(precision) if kind == 'shallow' else word(kind, precision)


def bank_for(kind):
    if kind.startswith('orbit:'):
        return -int(kind.split(':')[1])
    return {'digit_minus_seven': -7, 'tate_bank': -3}.get(kind)


def root_denominator(image):
    c, b, a = image
    require(a != 0, 'Quadratic leading coefficient')
    result = 1
    for prime, exponent in factorint(abs(a)).items():

        def valuation(n):
            if not n:
                return 2 * exponent
            value = 0
            while n % prime == 0:
                n //= prime
                value += 1
            return value

        power = max(0, exponent - valuation(b), (exponent - valuation(c) + 1) // 2)
        result *= int(prime) ** power
    require(
        result * b % a == 0 and result * result * c % a == 0,
        'Integral scaled root coefficients',
    )
    for prime in factorint(result):
        smaller = result // int(prime)
        require(
            smaller * b % a != 0 or smaller * smaller * c % a != 0,
            'Minimal root denominator',
        )
    return result


def check_newton(residual, precision, image, eta, expected_minimum, positions):
    pairs = [(n + v2(c), n) for n, c in enumerate(residual) if c]
    minimum = min((v for v, _ in pairs), default=None)
    actual_positions = [n for v, n in pairs if v == minimum]
    require(
        minimum == expected_minimum and actual_positions == positions,
        'Exact grouped Newton coefficients',
    )
    if minimum is not None:
        require(minimum < precision, 'Omitted coefficients cannot lower minimum')
    if len(positions) == 1:
        value = evaluate(image, eta) % (1 << precision)
        require(
            value != 0 and v2(value) == minimum,
            'Unique minimum certifies nonzero value',
        )


def replay_bivariate(groups):
    counts = Counter()
    displayed = {
        (245269, -250954, 54069): (37 * 2**28, 54069, 14, 7158468),
        (337051, -583510, 259515): (-35 * 2**28, 259515, 14, 8658744),
        (168920429, -142776402, 27024181): (1933 * 2**40, 27024181, 19, 234452870400),
    }
    seen = set()
    for group in groups:
        kind, L, N, precision = (group[k] for k in ('kind', 'L', 'N', 'precision'))
        f = series(words(kind, precision), precision)
        truncated = {ab: c for ab, c in f.items() if sum(ab) <= N}
        fp = [{(0, 0): 1}, truncated, mul(truncated, truncated, N)]
        bank = bank_for(kind)
        diagonal = [0] * (precision + 1)
        for (a, b), c in f.items():
            diagonal[a + b] += c * 3**b
        eta = mod_evaluate(diagonal, precision)
        expected_eta = (
            bank % (1 << precision)
            if bank is not None
            else mod_evaluate(coefficients(kind, precision), precision)
        )
        require(eta == expected_eta, 'Complete-word diagonal specialization')
        dp = powers(diagonal, 2, precision)
        for row in group['rows']:
            P = row['P']
            require(
                P and all(len(t) == 4 and all(type(c) is int for c in t) for t in P),
                'Full integer polynomial array',
            )
            require(
                len({tuple(t[:3]) for t in P}) == len(P), 'Unique polynomial monomials'
            )
            image = [0, 0, 0]
            value_contact, derivative_contact = Counter(), Counter()
            W = 0
            for k, a, b, c in P:
                require(
                    0 <= k <= 2 and 0 <= a <= L and 0 <= b <= L and c != 0,
                    'Bivariate degree and coefficient domain',
                )
                weight = 2 ** (a + b) * 3 ** (L - a)
                image[k] += c * weight
                W += abs(c) * weight
                for (u, v), coefficient in fp[k].items():
                    if a + b + u + v <= N:
                        value_contact[a + u, b + v] += c * coefficient
                if 'K' in group and k:
                    for (u, v), coefficient in fp[k - 1].items():
                        if a + b + u + v < group['K']:
                            derivative_contact[a + u, b + v] += k * c * coefficient
            require(
                not any(value_contact.values())
                and not any(derivative_contact.values()),
                'Every formal value and derivative coefficient',
            )
            require(
                image == row['image'] and W == row['W'],
                'Literal full image and coefficient cost',
            )
            value = evaluate(image, eta) % (1 << precision)
            require(value % (1 << (N + 1)) == 0, 'Paid dyadic value contact')
            actual_bank = None if bank is None else evaluate(image, bank)
            require(
                actual_bank == row['bank_value'], 'Retain exact original-bank value'
            )
            if bank is not None:
                counts['bank_zeros'] += actual_bank == 0
                if W * (abs(bank) + 1) ** 2 < 2 ** (N + 1):
                    require(actual_bank == 0, 'Cheap actual-bank image must vanish')
            if 'K' in group:
                K = group['K']
                derivative = (image[1] + 2 * image[2] * eta) % (1 << precision)
                require(derivative % (1 << K) == 0, 'Dyadic derivative contact')
                vp, vd = (
                    (v2(value) if value else precision),
                    (v2(derivative) if derivative else precision),
                )
                require(
                    (vp, vd)
                    == (
                        row['value_order_lower_bound'],
                        row['derivative_order_lower_bound'],
                    ),
                    'Exact values or explicitly capped lower bounds',
                )
                content = gcd(*image)
                primitive = [x // content for x in image] if content else image
                require(primitive == row['primitive_image'], 'Full image content')
                require(
                    2 * K - (v2(content) or 0) == row['primitive_contact'],
                    'Primitive contact loss',
                )
                leading = v2(image[2])
                cluster = (
                    None if leading is None else min((vp - leading) // 2, vd - leading)
                )
                require(
                    leading == row['leading_valuation']
                    and cluster == row['all_root_cluster_lower_bound'],
                    'Leading coefficient paid before root clustering',
                )
                if primitive[2]:
                    denominator = root_denominator(primitive)
                    require(
                        denominator == row['least_integral_root_denominator'],
                        'Exact algebraic root denominator',
                    )
                    c, b, a = primitive
                    disc = b * b - 4 * a * c
                    if disc:
                        odd_denominator = denominator >> v2(denominator)
                        price_squared = Fraction(odd_denominator**2 * abs(disc), a * a)
                        require(
                            price_squared >= Fraction(2) ** (2 * cluster),
                            'Nonzero discriminant precision ceiling',
                        )
                    signature = tuple(primitive)
                    if signature in displayed:
                        require(
                            (disc, denominator, cluster, W) == displayed[signature],
                            'Displayed finite witness',
                        )
                        require(
                            v2(disc) % 2 == 0 and (disc // 2 ** v2(disc)) % 8 == 5,
                            'Displayed polynomial has no dyadic root',
                        )
                        seen.add(signature)
            else:
                residual = [0] * (precision + 1)
                for k, a, b, c in P:
                    for n in range(a + b, precision + 1):
                        residual[n] += c * 3**b * dp[k][n - a - b]
                check_newton(
                    residual,
                    precision,
                    image,
                    eta,
                    row['minimum'],
                    row['minimum_positions'],
                )
                require(
                    v2(value) == row['evaluated_order'],
                    'Recorded finite evaluated order',
                )
            counts['vectors'] += 1
    require(
        counts['vectors'] == 66 and counts['bank_zeros'] == 21,
        'Full retained bivariate scope and zeros',
    )
    require(seen == set(displayed), 'All three displayed nonsquare witnesses retained')


def replay_univariate(groups):
    counts = Counter()
    for group in groups:
        kind, L, N, precision = (group[k] for k in ('kind', 'L', 'N', 'precision'))
        f = source(kind, precision)
        fp = powers(f, 2, precision)
        eta, bank = mod_evaluate(f, precision), bank_for(kind)
        for row in group['rows']:
            P = row['P']
            require(
                len(P) == 3 and all(len(a) == L + 1 for a in P),
                'Univariate coefficient domain',
            )
            require(
                all(type(c) is int for a in P for c in a),
                'Integral univariate coefficients',
            )
            residual = [
                sum(
                    c * fp[k][n - i]
                    for k, a in enumerate(P)
                    for i, c in enumerate(a[: n + 1])
                )
                for n in range(precision + 1)
            ]
            require(not any(residual[: N + 1]), 'Complete univariate formal contact')
            require(
                next(n for n, c in enumerate(residual) if c) == row['formal_order'],
                'First formal residual coefficient',
            )
            weights = [2**i * 3 ** (L - i) for i in range(L + 1)]
            image = [sum(c * w for c, w in zip(a, weights)) for a in P]
            W = sum(abs(c) * w for a in P for c, w in zip(a, weights))
            require(
                image == row['image'] and W == row['W'],
                'Full univariate image and literal cost',
            )
            check_newton(
                residual,
                precision,
                image,
                eta,
                row['newton_minimum'],
                row['minimum_indices'],
            )
            require(
                v2(evaluate(image, eta) % (1 << precision)) == row['evaluated_order'],
                'Univariate evaluated order',
            )
            original = None if bank is None else evaluate(image, bank)
            require(original == row['bank_value'], 'Univariate exact bank value')
            cheap = None if bank is None else W * (abs(bank) + 1) ** 2 < 2 ** (N + 1)
            require(
                cheap == row['cheap_for_bank'] and (not cheap or original == 0),
                'Bank-weighted integer ceiling',
            )
            counts['vectors'] += 1
            counts['bank_zeros'] += original == 0
    require(
        counts == Counter(vectors=27, bank_zeros=5), 'Full retained univariate scope'
    )


def analytic_controls(orders):
    for precision in (128, 512, 2048, 6000):
        tm = coefficients('tm', precision)
        for linear in (False, True):
            cs = tate_bank(precision, linear)
            require(
                mod_evaluate(cs, precision) == -3 % (1 << precision),
                'Fixed Tate integer bank',
            )
            require(
                [i for i, c in enumerate(cs) if c]
                == [i for i, c in enumerate(tm) if c],
                'Exact TM support',
            )
            if linear:
                require(
                    all(v2(c) == (i - 2) // 2 for i, c in enumerate(cs) if i and c),
                    'Radius-greater-than-one valuations',
                )
            else:
                require(
                    all(v2(a) == v2(b) for a, b in zip(cs, tm) if a),
                    'Exact TM coefficient valuations',
                )
    require(len(orders) == 9, 'Nine exact maximal-order tests')
    for row in orders:
        kind, L = row['kind'], row['L']
        size = 3 * (L + 1)
        fp = powers(source(kind, size + 16), 2, size + 16)
        matrix = nmod_mat(
            [
                [fp[k][n - i] if n >= i else 0 for k in range(3) for i in range(L + 1)]
                for n in range(size)
            ],
            row['prime'],
        )
        determinant = int(matrix.det())
        require(
            determinant != 0 and determinant == row['determinant_mod_prime'],
            'Nonsingular exact modular contact matrix',
        )
        require(
            size - 1 == row['maximum_order'],
            'Dimension and determinant maximal formal order',
        )


def algebra_controls():
    total = 0
    for p, e, start in (
        (3, 1, 3),
        (3, 1, 7),
        (3, 1, 27),
        (3, -1, 5),
        (3, -1, 17),
        (5, 1, 1),
        (5, 1, 13),
    ):
        total += complete_cocycle(p, e, start)['blocks']
    require(total == 84, 'Complete full-word and cyclic transport scope')
    norm_controls()
    mixed_geometry()
    geometry()
    require(
        quotient_heights()['nonzero_quotients_tested'] == 3900,
        'Full quotient height test domain',
    )
    for r, m, h in ((4, 2, 0), (4, 2, 1), (6, 4, 3), (12, 6, 6), (20, 12, 7)):
        shifted(r, m, h)
