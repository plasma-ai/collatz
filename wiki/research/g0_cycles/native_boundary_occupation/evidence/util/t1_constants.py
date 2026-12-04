"""Exact constants for the terminal run-change theorem at unit offset."""

from fractions import Fraction as F
from itertools import product
from nb import P, split, core, T

TC = {core(z + b) for z in (1, 2) for b in P}
S = sorted({d for c in TC for d in range(1, c + 1) if c % d == 0})
if S != [1, 5, 7, 11, 13, 19, 23, 31, 35, 43, 83, 137]:
    raise ArithmeticError('Terminal input core set changed')
theta_values = {
    split(z + b)[1] + 2 * split(z + b)[2] - (z == 2) for z in (1, 2) for b in P
}
if theta_values != {-1, 0, 1, 2, 3, 5}:
    raise ArithmeticError('Terminal theta values changed')
SMAX = max(S)
AMAX = max(P)
if not (SMAX == 137 and AMAX == 136):
    raise ArithmeticError('Failed exact obligation: SMAX == 137 and AMAX == 136')


def qset(tmax):
    out = []
    for t in range(1, tmax + 1):
        for D in range(-6, 7):
            if (t + D) % 2 or t + D < 0:
                continue
            j = (t + D) // 2
            for s in S:
                for s2 in S:
                    out.append((F(s2 * 2**t, s * 3**j), t, D, s, s2))
    return out


B = 304641


def upper(t, B):
    return (1 + F(1, 3 * B)) ** t * (1 + F(AMAX, B))


def lower(t):
    j = (t + 6) // 2
    return F(2**t, SMAX * 3**j)


TMAX = 57
if not (lower(58) > upper(58, B) and lower(59) > upper(59, B)):
    raise ArithmeticError(
        'Failed exact obligation: lower(58) > upper(58, B) and lower(59) > upper(59, B)'
    )
if not F(4, 3) > (1 + F(1, 3 * B)) ** 2:
    raise ArithmeticError('Failed exact obligation: F(4, 3) > (1 + F(1, 3 * B)) ** 2')
Qs = qset(TMAX)
eta_minus = min((1 - Q for Q, *_ in Qs if Q < 1))
eta_plus = min((Q - 1 for Q, *_ in Qs if Q > 1))
wm = [r for r in Qs if r[0] < 1 and 1 - r[0] == eta_minus][0]
wp = [r for r in Qs if r[0] > 1 and r[0] - 1 == eta_plus][0]
print('eta_minus', eta_minus, float(eta_minus), wm[1:])
print('eta_plus', eta_plus, float(eta_plus), wp[1:])
xA_minus = AMAX * (1 - eta_minus) / eta_minus
print('case A, Q<1: x <=', float(xA_minus))
if not upper(TMAX, B) < 1 + eta_plus:
    raise ArithmeticError('Failed exact obligation: upper(TMAX, B) < 1 + eta_plus')
lo, hi = (1, B)
while lo + 1 < hi:
    mid = (lo + hi) // 2
    if upper(TMAX, mid) < 1 + eta_plus:
        hi = mid
    else:
        lo = mid
print('case A, Q>1: min window row <=', lo)
worst = 0
for t in range(1, 6):
    for U in product((0, 1), repeat=t):
        k = sum(U)
        c = 0
        A, C, Dn = (1, 0, 1)
        for bit in U:
            if bit:
                A *= 3
                C = 3 * C + Dn
            Dn *= 2
        for a in P:
            for a2 in P:
                L = C + 2**t * a2 - 3**k * a
                if L == 0:
                    continue
                v = split(abs(L))[2]
                if v < k:
                    continue
                g = v - k
                worst = max(worst, SMAX * 3**g - 1)
print('case B: x <=', worst)
same_time = SMAX * 3**4 - 1
print('same-time anchors: x <=', same_time)
B0 = max(int(xA_minus) + 1, lo, worst, same_time, 181439)
print('B0 =', B0)
import sys

reach = bytearray(B0 + 1)
reach[1] = 1
reach[2] = 1
for n in range(3, B0 + 1):
    x = n
    path = []
    while x >= n or not reach[x]:
        if x <= B0 and reach[x]:
            break
        path.append(x)
        x = T(1, x)
        if x < n:
            break
    reach[n] = 1
if not all(reach[1:]):
    raise ArithmeticError('Failed exact obligation: all(reach[1:])')
print('basin: every 2<=n<=B0 reaches a smaller resolved row; 1 is the base case')

if (eta_minus, eta_plus, worst, same_time, B0) != (
    F(1, 2241),
    F(43789593895, 70324954583769),
    33290,
    11096,
    304641,
):
    raise ArithmeticError('Run-separation constants changed')
