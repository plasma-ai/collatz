"""Exact first tests of the J-renewal induction and its lost hypotheses.

The formal CRT cases test the algebra on a larger domain; they are not
crossing seeds and are never counted as counterexamples to SD.
"""
import json
from pathlib import Path
from cone import direct, v2

def clocks(J, L, b):
    H = J + L
    c = (1 << H) - 1
    Q = ((1 << L) - b) * 3 ** J + c
    eta = v2(Q)
    if eta < 2:
        return dict(J=J, H=H, eta=eta)
    X = Q >> eta
    V = 3 ** (eta - 1) * X - c
    return dict(J=J, H=H, eta=eta, theta=v2(V), s=V >> v2(V))
J, L, b = (5, 58, 90708549361072325)
v, s, ell = direct(J, 6, 63)
if not b == v + 1 >> J:
    raise ArithmeticError('Failed exact check: b == v + 1 >> J')
actual = [clocks(j, L, b) for j in (J - 2, J, J + 2)]
if not actual[1]['theta'] == ell - 1 == 65:
    raise ArithmeticError("Failed exact check: actual[1]['theta'] == ell - 1 == 65")
if not actual[0]['eta'] == actual[2]['eta'] == 3:
    raise ArithmeticError("Failed exact check: actual[0]['eta'] == actual[2]['eta'] == 3")
if not actual[0]['theta'] == 5 < 61:
    raise ArithmeticError("Failed exact check: actual[0]['theta'] == 5 < 61")
if not actual[2]['theta'] == 1 < 65:
    raise ArithmeticError("Failed exact check: actual[2]['theta'] == 1 < 65")
formal = 0
zero_terminal = 0
for H in range(6, 97):
    B = 1 << H
    for eta in range(2, 101):
        xr = -pow(3 ** (eta - 1), -1, B) % B
        xr9 = (B - 1) * pow(1 << eta, -1, 9) % 9
        for lift in (0, 1, 7):
            X = xr + B * ((xr9 - xr) * pow(B, -1, 9) % 9 + 9 * lift)
            Q = (1 << eta) * X
            V = 3 ** (eta - 1) * X - (B - 1)
            if not (V >= 0 and V % B == 0):
                raise ArithmeticError('Failed exact check: V >= 0 and V % B == 0')
            if V == 0:
                zero_terminal += 1
                continue
            Qp = (Q - 8 + 5 * (B >> 2)) // 9
            if not 9 * Qp == Q - 8 + 5 * (B >> 2):
                raise ArithmeticError('Failed exact check: 9 * Qp == Q - 8 + 5 * (B >> 2)')
            Qn = 9 * Q + 8 - 5 * B
            en = v2(Qn)
            Vn = 3 ** (en - 1) * (Qn >> en) - (4 * B - 1)
            if eta >= 4:
                if not v2(Qp) == en == 3:
                    raise ArithmeticError('Failed exact check: v2(Qp) == en == 3')
                Vp = 9 * (Qp >> 3) - ((B >> 2) - 1)
                if eta < H - 2:
                    expected = eta - 3
                elif eta > H - 2:
                    expected = H - 5
                else:
                    expected = H - 4 + eta % 2
                if not v2(Vp) == expected < H - 2:
                    raise ArithmeticError('Failed exact check: v2(Vp) == expected < H - 2')
                if not v2(Vn) == (2 if eta == 4 else 1) < H + 2:
                    raise ArithmeticError('Failed exact check: v2(Vn) == (2 if eta == 4 else 1) < H + 2')
            elif eta == 3:
                if not en == H:
                    raise ArithmeticError('Failed exact check: en == H')
                if not v2(Vn) == (2 if H % 2 else 1):
                    raise ArithmeticError('Failed exact check: v2(Vn) == (2 if H % 2 else 1)')
            elif not (en == 2 and v2(Vn) == 1):
                raise ArithmeticError('Failed exact check: en == 2 and v2(Vn) == 1')
            formal += 1
residue_checks = 0
for e in range(4, 13):
    modulus = 1 << e
    period = 1 << e - 2
    if not pow(3, period, modulus) == 1:
        raise ArithmeticError('Failed exact check: pow(3, period, modulus) == 1')
    if not pow(3, period // 2, modulus) != 1:
        raise ArithmeticError('Failed exact check: pow(3, period // 2, modulus) != 1')
    powers = {pow(3, j, modulus) for j in range(period)}
    if not len(powers) == period:
        raise ArithmeticError('Failed exact check: len(powers) == period')
    for a in range(1, modulus, 2):
        if not (pow(a, -1, modulus) in powers) == (a % 8 in (1, 3)):
            raise ArithmeticError('Failed exact check: (pow(a, -1, modulus) in powers) == (a % 8 in (1, 3))')
        residue_checks += 1
data = dict(actual_lost_high=actual, formal_neighbor_checks=formal, zero_terminal_skipped=zero_terminal, exact_residue_period_checks=residue_checks)
