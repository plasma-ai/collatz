"""Exact arithmetic helpers; every certificate obligation is checked under Python -O."""

from fractions import Fraction as Q
from .exact import ev, v2, ppow


def divide_actual(v, mod):
    C = mod.C
    D = mod.D
    rows = [[0] * (D + 1) for _ in range(mod.d + 1)]
    for a, (j, h) in zip(v, mod.cols):
        rows[j][h] = a
    A = [[0] * (D + 1) for _ in range(mod.d)]
    carry = rows[-1]
    for j in range(mod.d - 1, -1, -1):
        A[j] = list(carry)
        carry = [a - C * b for a, b in zip(rows[j], carry)]
    rem = carry
    B = []
    prev = 0
    for i in range(D):
        b = Q(mod.p * prev - rem[i], 2)
        if not b.denominator == 1:
            raise ArithmeticError('Exact obligation failed: b.denominator == 1')
        B.append(int(b))
        prev = int(b)
    if not rem[-1] == mod.p * prev:
        raise ArithmeticError('Exact obligation failed: rem[-1] == mod.p * prev')
    P = ppow(mod.c, mod.d, len(mod.c))
    value = [
        sum((A[j][h] * P[j][n - h] for j in range(mod.d) for h in range(min(n, D) + 1)))
        for n in range(len(mod.c))
    ]
    order = next((i for i, a in enumerate(value) if a), len(value))
    JA = [
        (-1) ** j * sum((A[j][h] * 2**h * mod.p ** (D - h) for h in range(D + 1)))
        for j in range(mod.d)
    ]
    if not mod.E(v) == [C * JA[0]] + [
        C * JA[j] - JA[j - 1] for j in range(1, mod.d)
    ] + [-JA[-1]]:
        raise ArithmeticError(
            'Exact obligation failed: mod.E(v) == [C * JA[0]] + [C * JA[j] - JA[j - 1] for j in range(1, mod.d)] + [-JA[-1]]'
        )
    u = []
    for i, ci in enumerate(mod.c):
        z = Q(ci + (C if not i else mod.p * u[-1]), 2)
        if not z.denominator == 1:
            raise ArithmeticError('Exact obligation failed: z.denominator == 1')
        u.append(int(z))
    residual = []
    for n in range(len(mod.c)):
        residual.append(
            (B[n] if n < len(B) else 0)
            - sum((u[n - i] * value[i] for i in range(n + 1)))
        )
    mixed_order = next((i for i, a in enumerate(residual) if a), len(residual))
    return dict(
        A_contact_order=order,
        mixed_contact_order=mixed_order,
        divided_image=JA,
        divided_value=ev(JA, C),
        divided_value_v2=v2(ev(JA, C)),
    )
