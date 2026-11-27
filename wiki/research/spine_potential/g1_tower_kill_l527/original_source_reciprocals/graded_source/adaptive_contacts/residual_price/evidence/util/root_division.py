"""Integral orbit series and division of the full actual-root coefficient module.

Exact integer/rational checks; guards remain active under Python -O.
"""

from fractions import Fraction as Q
from .exact import (
    source,
    cols_of,
    matrix,
    Acoef,
    powers,
    v2,
    kernel,
    contact_image,
    lift_polynomial,
)


def conv(a, b, N):
    out = [0] * N
    for i, x in enumerate(a[:N]):
        for j, y in enumerate(b[: N - i]):
            out[i + j] += x * y
    return out


def literal_u(x, p, N):
    C = (p - 2) * x + 1
    c = source(x, N + 1, p)
    u = []
    prev = 0
    for k in range(N):
        num = c[k] + (C if k == 0 else p * prev)
        if not num % 2 == 0:
            raise ArithmeticError('Failed exact obligation: num % 2 == 0')
        u.append(num // 2)
        prev = u[-1]
    state = x
    E = 0
    replay = []
    for k in range(N):
        while state % 2 == 0:
            if not state:
                raise ArithmeticError('Failed exact obligation: state')
            state //= 2
            E += 1
        bank = (p - 2) * state + 1
        direct = Q(2) ** (E - 1) * bank
        if not (direct.denominator == 1 and direct == u[k]):
            raise ArithmeticError(
                'Failed exact obligation: direct.denominator == 1 and direct == u[k]'
            )
        replay.append(dict(k=k, even_count=E, state=state, u=u[k]))
        state = (p * state + 1) // 2
    q = Q(2, p)
    partial = Q(C)
    for k in range(N):
        partial += c[k] * q**k
        if not u[k] * q**k == partial / 2:
            raise ArithmeticError(
                'Failed exact obligation: u[k] * q ** k == partial / 2'
            )
        if C > 0:
            if not (u[k] > 0 and u[k] * q**k >= Q(C, 2)):
                raise ArithmeticError(
                    'Failed exact obligation: u[k] > 0 and u[k] * q ** k >= Q(C, 2)'
                )
    return (c, u, replay)


def divide_contact(v, cols, C, p, D, d=4):
    pol = [[0] * (D + 1) for _ in range(d + 1)]
    for a, (j, h) in zip(v, cols):
        pol[j][h] = a
    A = [[0] * (D + 1) for _ in range(d)]
    A[-1] = pol[-1][:]
    for j in range(d - 2, -1, -1):
        A[j] = [x - C * y for x, y in zip(pol[j + 1], A[j + 1])]
    rem = [x - C * y for x, y in zip(pol[0], A[0])]
    B = [0] * D
    work = rem[:]
    for k in range(D, 0, -1):
        if not work[k] % p == 0:
            raise ArithmeticError('Failed exact obligation: work[k] % p == 0')
        B[k - 1] = work[k] // p
        work[k] -= p * B[k - 1]
        work[k - 1] += 2 * B[k - 1]
    if not work == [0] * (D + 1):
        raise ArithmeticError('Failed exact obligation: work == [0] * (D + 1)')
    back = [[0] * (D + 1) for _ in range(d + 1)]
    for j in range(d):
        for h, t in enumerate(A[j]):
            back[j][h] += C * t
            back[j + 1][h] += t
    for h, t in enumerate(B):
        back[0][h] -= 2 * t
        back[0][h + 1] += p * t
    if not back == pol:
        raise ArithmeticError('Failed exact obligation: back == pol')
    allowed = set(cols)
    if not all(
        (
            not a or (j, h) in allowed
            for j, row in enumerate(back)
            for h, a in enumerate(row)
        )
    ):
        raise ArithmeticError(
            'Failed exact obligation: all((not a or (j, h) in allowed for j, row in enumerate(back) for h, a in enumerate(row)))'
        )
    image = [
        (-1) ** j * sum((t * 2**h * p ** (D - h) for h, t in enumerate(row)))
        for j, row in enumerate(A)
    ]
    full = [0] * (d + 1)
    for j, a in enumerate(image):
        full[j] += C * a
        full[j + 1] -= a
    if not full == [(-1) ** j * a for j, a in enumerate(Acoef(v, cols, D, p))]:
        raise ArithmeticError(
            'Failed exact obligation: full == [(-1) ** j * a for j, a in enumerate(Acoef(v, cols, D, p))]'
        )
    return (A, B, image, full)


def run(label, x, p, bands, N):
    C = (p - 2) * x + 1
    D = max(bands)
    c, u, states = literal_u(x, p, N + 3)
    cols = cols_of(bands)
    P = powers(c, N)
    M = matrix(P, cols, N)
    value_row = [2**h * p ** (D - h) * (-C) ** j for j, h in cols]
    roots = kernel(M + [value_row])
    UP = [conv(u, row, N) for row in P[:4]]
    quotient_nonzero = []
    nonzero_images = 0
    for v in roots:
        A, B, img, full = divide_contact(v, cols, C, p, D)
        residual = [
            (B[k] if k < len(B) else 0)
            - sum(
                (A[j][h] * UP[j][k - h] for j in range(4) for h in range(min(D, k) + 1))
            )
            for k in range(N)
        ]
        if not residual == [0] * N:
            raise ArithmeticError('Failed exact obligation: residual == [0] * N')
        nonzero_images += bool(any(full))
        val = sum((a * C**j for j, a in enumerate(img)))
        if val:
            quotient_nonzero.append(
                dict(
                    value=val,
                    v2=v2(val),
                    divided_original_polynomial=img,
                    original_polynomial=full,
                )
            )
        if C > 0:
            norm = sum((abs(a) * C**j for j, a in enumerate(full)))
            normA = sum((abs(a) * C**j for j, a in enumerate(img)))
            b = [a * C**j for j, a in enumerate(img)]
            tv = (
                abs(b[0])
                + sum((abs(b[j] - b[j - 1]) for j in range(1, 4)))
                + abs(b[-1])
            )
            if not norm == C * tv:
                raise ArithmeticError('Failed exact obligation: norm == C * tv')
            if not (2 * C * normA <= 4 * norm and norm <= 2 * C * normA):
                raise ArithmeticError(
                    'Failed exact obligation: 2 * C * normA <= 4 * norm and norm <= 2 * C * normA'
                )
    least = min(quotient_nonzero, key=lambda a: a['v2'], default=None)
    return dict(
        label=label,
        p=p,
        C=C,
        bands=bands,
        N=N,
        complete_actual_root_kernel_rank=len(roots),
        nonzero_root_images_in_basis=nonzero_images,
        escaped_quotient_basis_count=len(quotient_nonzero),
        least_quotient_conductor_witness=least,
        original_source=c[:N],
        orbit_series=u[:N],
        literal_replay=states[:N],
    )


def seed_seven_unit_quotient():
    x = 7
    C = 8
    p = 3
    D = 5
    N = 14
    bands = [D] * 5
    c, u, _ = literal_u(x, p, N)
    B, L, cols, M = contact_image(c, bands, N, p)
    lift = lift_polynomial([-C, 1, 0, 0, 0], B, L, cols, M, D, p)
    contact = [0] * len(cols)
    for j, h, v in lift['contact']:
        contact[cols.index((j, h))] = v
    A, b, img, full = divide_contact(contact, cols, C, p, D)
    den = lift['odd_denominator']
    if not (full == [-C * den, den, 0, 0, 0] and img == [-den, 0, 0, 0]):
        raise ArithmeticError(
            'Failed exact obligation: full == [-C * den, den, 0, 0, 0] and img == [-den, 0, 0, 0]'
        )
    if not v2(sum((a * C**j for j, a in enumerate(img)))) == 0:
        raise ArithmeticError(
            'Failed exact obligation: v2(sum((a * C ** j for j, a in enumerate(img)))) == 0'
        )
    return dict(
        C=C,
        N=N,
        odd_denominator=den,
        contact=contact,
        original_polynomial=full,
        divided_original_polynomial=img,
        A=A,
        B=b,
    )


def rational_controls():
    q = Q(2, 3)
    F = q / (1 - 2 * q)
    U = 1 / (1 - 2 * q)
    if not (F == -2 and U == -3):
        raise ArithmeticError('Failed exact obligation: F == -2 and U == -3')
    Fs = q * q / (1 - 2 * q * q)
    Us = -(2 + 3 * q) / (1 - 2 * q * q)
    if not (Fs == 4 and Us == -36):
        raise ArithmeticError('Failed exact obligation: Fs == 4 and Us == -36')
    q5 = Q(2, 5)
    F5 = 7 * q5 * q5 / (1 - 8 * q5 * q5)
    U5 = (2 + 5 * q5) / (1 - 8 * q5 * q5)
    if not (F5 == -4 and U5 == -Q(100, 7)):
        raise ArithmeticError('Failed exact obligation: F5 == -4 and U5 == -Q(100, 7)')
    numerator = [0, 0, 0, 1, 4, 44, -48]
    c = source(7, 24)
    for k in range(24):
        if not c[k] - (2 * c[k - 1] if k else 0) == (
            numerator[k] if k < len(numerator) else 0
        ):
            raise ArithmeticError(
                'Failed exact obligation: c[k] - (2 * c[k - 1] if k else 0) == (numerator[k] if k < len(numerator) else 0)'
            )
    if not sum((a * q**j for j, a in enumerate(numerator))) / (1 - 2 * q) == -8:
        raise ArithmeticError(
            'Failed exact obligation: sum((a * q ** j for j, a in enumerate(numerator))) / (1 - 2 * q) == -8'
        )
    cols = cols_of([6, 1, -1, -1, -1])
    v = [-numerator[h] if j == 0 else [1, -2][h] for j, h in cols]
    A, b, img, full = divide_contact(v, cols, 8, 3, 6)
    if not (full == [-8 * 3**5, 3**5, 0, 0, 0] and img == [-(3**5), 0, 0, 0]):
        raise ArithmeticError(
            'Failed exact obligation: full == [-8 * 3 ** 5, 3 ** 5, 0, 0, 0] and img == [-3 ** 5, 0, 0, 0]'
        )
    if not b == [4, -2, -3, -4, -4, 16]:
        raise ArithmeticError('Failed exact obligation: b == [4, -2, -3, -4, -4, 16]')
    U7 = sum((a * q**j for j, a in enumerate(b))) / (1 - 2 * q)
    if not U7 == -Q(356, 81):
        raise ArithmeticError('Failed exact obligation: U7 == -Q(356, 81)')
    return dict(
        ternary_U=str(U),
        signed_U=str(Us),
        quinary_U=str(U5),
        seed_seven_U=str(U7),
        seed_seven_exact_contact=v,
        seed_seven_columns=cols,
        seed_seven_original_polynomial=full,
        seed_seven_divided_polynomial=img,
    )
