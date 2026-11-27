"""Height-family controls and arbitrary finite ordinary inverse histories.

All objects below are finite windows, not cycles.  The large-height row is
constructed by exact periodic arithmetic; it is not a new height search.
"""
import json
from math import gcd
from pathlib import Path
from cone import v2

def valuation3(n):
    r = 0
    while n % 3 == 0:
        r += 1
        n //= 3
    return r

def event(J, m, H, Z):
    B = 1 << H
    c = B - 1
    n = m - J
    N = 3 ** m
    R = 3 ** n * (3 ** J + 2 ** J) - 2 ** (m + 1)
    F = R - 2 ** (m + 1) * (Z - 1)
    v, rem = divmod(B * F - R, N)
    if not (rem == 0 and 0 < 3 * v < c):
        raise ArithmeticError('Failed exact check: rem == 0 and 0 < 3 * v < c')
    delta = 1 + v2(Z - 1)
    ell = H + delta
    s = Z - 1 >> delta - 1
    word = [1] * (J - 1) + [2] + [1] * (m - J - 1) + [ell]
    z = v
    for e in word:
        num = 3 * z - c
        if not (num < 0 and v2(num) == e):
            raise ArithmeticError('Failed exact check: num < 0 and v2(num) == e')
        z = num >> e
    if not z == -s:
        raise ArithmeticError('Failed exact check: z == -s')
    r = valuation3(c)
    rho = 1 + valuation3(H)
    if not valuation3(v) == r:
        raise ArithmeticError('Failed exact check: valuation3(v) == r')
    A = sum(word)
    if not A == m + ell:
        raise ArithmeticError('Failed exact check: A == m + ell')
    return dict(J=J, m=m, H=H, Z=Z, B=B, c=c, N=N, R=R, F=F, v=v, s=s, ell=ell, word=word, r=r, rho=rho, A=A)

def lift_with_history(ev, h):
    B, c, N, R, v, s, A, H, r = [ev[k] for k in ('B', 'c', 'N', 'R', 'v', 's', 'A', 'H', 'r')]
    T = A - H
    rho = ev['rho']
    step = 1 << A + 1
    sigma0 = ((1 << T) * (B + s) - R) * pow(N, -1, step) % step
    modulus = 3 ** (rho - r + h + 1)
    reduced_c, reduced_v = (c // 3 ** r, v // 3 ** r)
    target = -reduced_v * pow(reduced_c, -1, modulus) % modulus
    lift = (target - sigma0) * pow(step, -1, modulus) % modulus
    sigma = sigma0 + step * lift
    l = B * sigma + v
    if not (sigma > 0 and l > sigma and (sigma % 2 == l % 2 == 1)):
        raise ArithmeticError('Failed exact check: sigma > 0 and l > sigma and (sigma % 2 == l % 2 == 1)')
    if not (sigma % 3 != 0 and l % 3 != 0):
        raise ArithmeticError('Failed exact check: sigma % 3 != 0 and l % 3 != 0')
    if not (l - sigma) % 3 ** (rho + h + 1) == 0:
        raise ArithmeticError('Failed exact check: (l - sigma) % 3 ** (rho + h + 1) == 0')
    x, y = (l, sigma)
    for e in ev['word'][:-1]:
        if not v2(3 * x + 1) == v2(3 * y + 1) == e:
            raise ArithmeticError('Failed exact check: v2(3 * x + 1) == v2(3 * y + 1) == e')
        x, y = (3 * x + 1 >> e, 3 * y + 1 >> e)
        if not (x > y > 0 and x % 2 == y % 2 == 1):
            raise ArithmeticError('Failed exact check: x > y > 0 and x % 2 == y % 2 == 1')
        if not (x % 3 != 0 and y % 3 != 0):
            raise ArithmeticError('Failed exact check: x % 3 != 0 and y % 3 != 0')
    ell = ev['ell']
    if not v2(3 * x + 1) == ell + H:
        raise ArithmeticError('Failed exact check: v2(3 * x + 1) == ell + H')
    if not v2(3 * y + 1) == ell - H:
        raise ArithmeticError('Failed exact check: v2(3 * y + 1) == ell - H')
    final_l, final_sigma = (3 * y + 1 >> ell - H, 3 * x + 1 >> ell + H)
    if not final_l - B * final_sigma == s:
        raise ArithmeticError('Failed exact check: final_l - B * final_sigma == s')
    if not final_l > final_sigma > 0:
        raise ArithmeticError('Failed exact check: final_l > final_sigma > 0')
    if not (final_l % 3 != 0 and final_sigma % 3 != 0):
        raise ArithmeticError('Failed exact check: final_l % 3 != 0 and final_sigma % 3 != 0')
    if not valuation3(final_l - final_sigma) == rho:
        raise ArithmeticError('Failed exact check: valuation3(final_l - final_sigma) == rho')
    initial_gcd = gcd(v, c)
    x, y = (l, sigma)
    exponents = []
    for _ in range(h):
        candidates = []
        for e in range(2, 8):
            nx, ny = ((1 << e) * x - 1, (1 << e) * y - 1)
            if nx % 3 == ny % 3 == 0 and nx // 3 % 3 and ny // 3 % 3:
                candidates.append((e, nx // 3, ny // 3))
        if not candidates:
            raise ArithmeticError('Failed exact check: candidates')
        e, old_x, old_y = candidates[0]
        if not v2(3 * old_x + 1) == v2(3 * old_y + 1) == e:
            raise ArithmeticError('Failed exact check: v2(3 * old_x + 1) == v2(3 * old_y + 1) == e')
        if not old_x > old_y >= y > 0:
            raise ArithmeticError('Failed exact check: old_x > old_y >= y > 0')
        if not old_x % 2 == old_y % 2 == 1:
            raise ArithmeticError('Failed exact check: old_x % 2 == old_y % 2 == 1')
        W = old_x - B * old_y
        if not (W > 0 and valuation3(W) == r and (gcd(W, c) == initial_gcd)):
            raise ArithmeticError('Failed exact check: W > 0 and valuation3(W) == r and (gcd(W, c) == initial_gcd)')
        if not valuation3(old_x - old_y) >= rho + 1:
            raise ArithmeticError('Failed exact check: valuation3(old_x - old_y) >= rho + 1')
        x, y = (old_x, old_y)
        exponents.append(e)
    return dict(inverse_length=h, lift_parameter=lift, sigma_bits=sigma.bit_length(), final_inverse_sigma_bits=y.bit_length(), inverse_exponents=exponents, gcd_difference_modulus=initial_gcd)
rows = []
for J, m, H, Z in [(2, 3, 31, 2), (3, 5, 340, 4), (5, 12, 354357, 53)]:
    ev = event(J, m, H, Z)
    data = dict(J=J, m=m, H=H, Z=Z, N=ev['N'], R=ev['R'], F=ev['F'], s=ev['s'], ell_minus_H=ev['ell'] - H, head_clock=m - J + 1, three_order=ev['r'], closed_three_clock=ev['rho'], heights_period=2 * 3 ** (m - 1), cases=[lift_with_history(ev, h) for h in (0, 1, 5, 20, 100)])
    rows.append(data)
