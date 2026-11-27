"""Exact source-value sections, root carries and all mixed binary jet conditions.

Exact integer/rational checks; guards remain active under Python -O.
"""

from math import comb, gcd, lcm
from flint import fmpz_mat
from .exact import v2, basis, coordinates, contact_image, source, Acoef
from .growing import make, image


def xgcd(a, b):
    if b == 0:
        return (abs(a), 1 if a >= 0 else -1, 0)
    g, x, y = xgcd(b, a % b)
    return (g, y, x - a // b * y)


def bezout(vals):
    g = 0
    c = []
    for v in vals:
        h, a, b = xgcd(g, v)
        c = [a * x for x in c] + [b]
        g = h
    if not sum((a * b for a, b in zip(c, vals))) == g:
        raise ArithmeticError(
            'Failed exact obligation: sum((a * b for a, b in zip(c, vals))) == g'
        )
    return (g, c)


def sat(B):
    m = len(B[0])
    if not len(B) == m:
        raise ArithmeticError('Failed exact obligation: len(B) == m')
    a = v2(int(fmpz_mat(B).det()))
    return basis(B + [[2**a * (i == j) for j in range(m)] for i in range(m)])


def ev(a, C):
    return sum((x * C**j for j, x in enumerate(a)))


def analyze(label, C, B, lifts, cols, M, im):
    if len(B) < len(B[0]):
        return dict(
            label=label,
            C=C,
            rank=len(B),
            full_rank=False,
            captured=all((ev(a, C) == 0 for a in B)),
        )
    S = sat(B)
    d = len(S) - 1
    vals = [ev(row, C) for row in S]
    value, coeff = bezout(vals)
    nu = v2(value)
    if not value == 2**nu:
        raise ArithmeticError('Failed exact obligation: value == 2 ** nu')
    original = [sum((c * s[j] for c, s in zip(coeff, S))) for j in range(d + 1)]
    if not ev(original, C) == value:
        raise ArithmeticError('Failed exact obligation: ev(original, C) == value')
    exponents = []
    for i in range(d):
        row = [-C * (j == i) + (j == i + 1) for j in range(d + 1)]
        z = coordinates(row, S)
        den = lcm(*(int(z[0, j].denominator) for j in range(d + 1)))
        if not den == 2 ** v2(den):
            raise ArithmeticError('Failed exact obligation: den == 2 ** v2(den)')
        exponents.append(v2(den))
        if not all(((z[0, j] * den).denominator == 1 for j in range(d + 1))):
            raise ArithmeticError(
                'Failed exact obligation: all(((z[0, j] * den).denominator == 1 for j in range(d + 1)))'
            )
    a = original[:]
    corrections = []
    for i, b in enumerate(exponents):
        quotient, remainder = divmod(a[i], C * 2**b)
        a[i] = remainder
        a[i + 1] += quotient * 2**b
        corrections.append(quotient)
    if not ev(a, C) == value:
        raise ArithmeticError('Failed exact obligation: ev(a, C) == value')
    if not all((0 <= a[i] < C * 2 ** exponents[i] for i in range(d))):
        raise ArithmeticError(
            'Failed exact obligation: all((0 <= a[i] < C * 2 ** exponents[i] for i in range(d)))'
        )
    z = coordinates(a, S)
    if not all((z[0, j].denominator == 1 for j in range(d + 1))):
        raise ArithmeticError(
            'Failed exact obligation: all((z[0, j].denominator == 1 for j in range(d + 1)))'
        )
    H = sum(((C * 2**b - 1) * C**i for i, b in enumerate(exponents)))
    lower = sum((a[i] * C**i for i in range(d)))
    norm = sum((abs(x) * C**j for j, x in enumerate(a)))
    if not norm == value + 2 * max(lower - value, 0):
        raise ArithmeticError(
            'Failed exact obligation: norm == value + 2 * max(lower - value, 0)'
        )
    if value > H:
        if not (all((x >= 0 for x in a)) and a[-1] > 0):
            raise ArithmeticError(
                'Failed exact obligation: all((x >= 0 for x in a)) and a[-1] > 0'
            )
        if not norm == value:
            raise ArithmeticError('Failed exact obligation: norm == value')
    content = gcd(*a)
    if not content == 2 ** v2(content):
        raise ArithmeticError('Failed exact obligation: content == 2 ** v2(content)')
    V = nu - v2(content)
    if a[-1] > 0:
        if not V > 0:
            raise ArithmeticError('Failed exact obligation: V > 0')
    z = coordinates(a, B)
    den = lcm(*(int(z[0, j].denominator) for j in range(d + 1)))
    if not den % 2:
        raise ArithmeticError('Failed exact obligation: den % 2')
    zz = [int(z[0, j] * den) for j in range(d + 1)]
    contact = [
        sum((zz[i] * lifts[i][j] for i in range(d + 1))) for j in range(len(cols))
    ]
    if not all((sum((x * y for x, y in zip(contact, row))) == 0 for row in M)):
        raise ArithmeticError(
            'Failed exact obligation: all((sum((x * y for x, y in zip(contact, row))) == 0 for row in M))'
        )
    if not im(contact) == [den * x for x in a]:
        raise ArithmeticError(
            'Failed exact obligation: im(contact) == [den * x for x in a]'
        )
    if not gcd(*(den * x for x in a)) == den * content:
        raise ArithmeticError(
            'Failed exact obligation: gcd(*(den * x for x in a)) == den * content'
        )
    primitive = [x // content for x in a]
    if not ev(primitive, C) == 2**V:
        raise ArithmeticError('Failed exact obligation: ev(primitive, C) == 2 ** V')
    jet = [
        [
            sum((comb(j, r) * row[j] * C ** (j - r) for j in range(r, d + 1)))
            for r in range(d + 1)
        ]
        for row in S
    ]
    e = [v2(gcd(*(row[r] for row in jet))) for r in range(d + 1)]
    index = v2(int(fmpz_mat(S).det()))
    kappa = index - sum(e)
    if not max(exponents) <= kappa + max(e[1:]):
        raise ArithmeticError(
            'Failed exact obligation: max(exponents) <= kappa + max(e[1:])'
        )
    normalized = [[row[r] // 2 ** e[r] for r in range(d + 1)] for row in jet]
    if not all((row[r] % 2 ** e[r] == 0 for row in jet for r in range(d + 1))):
        raise ArithmeticError(
            'Failed exact obligation: all((row[r] % 2 ** e[r] == 0 for row in jet for r in range(d + 1)))'
        )
    mixed = basis(normalized)
    if not abs(int(fmpz_mat(mixed).det())) == 2**kappa:
        raise ArithmeticError(
            'Failed exact obligation: abs(int(fmpz_mat(mixed).det())) == 2 ** kappa'
        )
    inv = fmpz_mat(mixed).inv()
    couplings = []
    for j in range(d + 1):
        modulus = lcm(*(int(inv[i, j].denominator) for i in range(d + 1)))
        if modulus == 1:
            continue
        linear = [int(inv[i, j] * modulus) for i in range(d + 1)]
        g = gcd(modulus, *linear)
        modulus //= g
        linear = [a // g for a in linear]
        linear = [(a + modulus // 2) % modulus - modulus // 2 for a in linear]
        if not modulus == 2 ** v2(modulus):
            raise ArithmeticError(
                'Failed exact obligation: modulus == 2 ** v2(modulus)'
            )
        if not all(
            (
                sum((a * b for a, b in zip(linear, row))) % modulus == 0
                for row in normalized
            )
        ):
            raise ArithmeticError(
                'Failed exact obligation: all((sum((a * b for a, b in zip(linear, row))) % modulus == 0 for row in normalized))'
            )
        couplings.append(dict(linear=linear, modulus=modulus))
    return dict(
        label=label,
        C=C,
        d=d,
        full_rank=True,
        nu=nu,
        full_image_binary_index=index,
        jet_orders=e,
        kappa=kappa,
        complete_normalized_jet_basis=mixed,
        complete_mixed_binary_couplings=couplings,
        coupling_root_bound=kappa + max(e[1:]),
        exact_elementary_root_exponents=exponents,
        sufficient_threshold=H,
        threshold_holds=value > H,
        carried_original_polynomial=a,
        norm=norm,
        exact_value=value,
        nonnegative=all((x >= 0 for x in a)),
        content=content,
        primitive=primitive,
        primitive_V=V,
        primitive_norm=norm // content,
        retained_odd_lift_denominator=den,
        contact_l1=sum(map(abs, contact)),
        contact_evaluation_column_l1=sum(
            (
                abs(x)
                * sum(
                    (
                        abs(y) * C**k
                        for k, y in enumerate(
                            im([int(i == j) for j in range(len(cols))])
                        )
                    )
                )
                for i, x in enumerate(contact)
            )
        ),
        full_integral_contact=contact,
    )


def fixed(label, x, p, bands, N):
    B, L, cols, M = contact_image(source(x, N + 5, p), bands, N, p)
    D = max(bands)
    fn = lambda v: [(-1) ** j * a for j, a in enumerate(Acoef(v, cols, D, p))]
    return analyze(label, (p - 2) * x + 1, B, L, cols, M, fn)


def growing(x, N):
    d = s = 6
    B, L, Z, cols, M, K = make(x, d, s, N)
    return analyze(
        'source-62-order-' + str(N),
        x + 1,
        B,
        L,
        cols,
        M[:N],
        lambda v: image(v, cols, d, s),
    )
