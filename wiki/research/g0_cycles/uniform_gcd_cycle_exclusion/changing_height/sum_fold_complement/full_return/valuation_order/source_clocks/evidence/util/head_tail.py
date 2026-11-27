"""Head clock compression of a single-two cone, no height-cutoff extension."""
import json
from pathlib import Path
from cone import direct, v2

def compress(J, H, v):
    L = H - J
    c = (1 << H) - 1
    a, r = divmod(c - v, 1 << J)
    if not (r == 0 and a % 2):
        raise ArithmeticError('Failed exact check: r == 0 and a % 2')
    b = (1 << L) - a
    if not (v == (1 << J) * b - 1 and b % 2):
        raise ArithmeticError('Failed exact check: v == (1 << J) * b - 1 and b % 2')
    if not 0 < 3 * b <= (1 << L) - 1:
        raise ArithmeticError('Failed exact check: 0 < 3 * b <= (1 << L) - 1')
    Q = 3 ** J * a + c
    return dict(a=a, b=b, K=v2(Q) - 2, X=Q >> v2(Q))
rows = []
carry_checks = 0
reset_checks = 0
for L in range(1, 9):
    events = []
    for J in range(1, 65):
        H = J + L
        c = (1 << H) - 1
        for b in range(1, ((1 << L) - 1) // 3 + 1, 2):
            v = (1 << J) * b - 1
            if not 0 < 3 * v < c:
                continue
            q = 3 ** J * ((1 << L) - b) + c
            if J >= 3:
                old_c = (1 << H - 2) - 1
                old_q = 3 ** (J - 2) * ((1 << L) - b) + old_c
                if not (q == 9 * old_q - 5 * old_c + 3 and c == 4 * old_c + 3):
                    raise ArithmeticError('Failed exact check: q == 9 * old_q - 5 * old_c + 3 and c == 4 * old_c + 3')
                carry_checks += 1
                old_eta = v2(old_q)
                if old_eta >= 4 and H - 2 >= 4:
                    if not v2(q) == 3:
                        raise ArithmeticError('Failed exact check: v2(q) == 3')
                    reset_checks += 1
                if old_eta == 3:
                    old_V = 9 * (old_q >> 3) - old_c
                    if not q == 8 * old_V + 3 * (1 << H - 2):
                        raise ArithmeticError('Failed exact check: q == 8 * old_V + 3 * (1 << H - 2)')
            k = v2(q) - 2
            if k < 0:
                continue
            X = q >> k + 2
            t = 3 ** (k + 1) * X - c
            if t <= 0:
                continue
            ell = 1 + v2(t)
            s = t >> ell - 1
            if ell <= H:
                continue
            if not direct(J, k, H) == (v, s, ell):
                raise ArithmeticError('Failed exact check: direct(J, k, H) == (v, s, ell)')
            events.append((J, k, H, v, s, ell, b))
    rows.append(dict(L=L, J_max=64, events=events))
for J, m, H in [(2, 3, 13), (2, 3, 31), (2, 3, 49), (2, 3, 67), (3, 5, 16), (5, 12, 63)]:
    k = m - J - 1
    v, s, ell = direct(J, k, H)
    z = compress(J, H, v)
    if not z['K'] == k:
        raise ArithmeticError("Failed exact check: z['K'] == k")
    if not 3 ** (k + 1) * z['X'] - (1 << H) + 1 == (1 << ell - 1) * s:
        raise ArithmeticError("Failed exact check: 3 ** (k + 1) * z['X'] - (1 << H) + 1 == (1 << ell - 1) * s")
