"""Exact rational certificates for two specified Pell intersections.

The one external premise is Matveev 2000, Corollary 2.3, with C_1 <= 2^38.
Candidate reduction integers may be found numerically; every acceptance below
uses Fraction inequalities, including logarithm enclosures and distance bounds.
"""

from fractions import Fraction as F
from math import isqrt


def check(condition, message):
    if not condition:
        raise ArithmeticError(message)


def log_small(x, terms=90):
    """Enclose log(x) for rational 1 <= x <= 2 by the atanh series."""
    check(1 <= x <= 2, "log series range")
    z = (x - 1) / (x + 1)
    zz, power, total = z * z, z, F(0)
    for k in range(terms):
        total += power / (2 * k + 1)
        power *= zz
    tail = 2 * power / ((2 * terms + 1) * (1 - zz))
    return 2 * total, 2 * total + tail


LOG2 = log_small(F(2))


def log_rational(x):
    check(x > 0, "positive logarithm argument")
    if x < 1:
        lo, hi = log_rational(1 / x)
        return -hi, -lo
    k = 0
    while x >= 2:
        x /= 2
        k += 1
    lo, hi = log_small(x)
    return lo + k * LOG2[0], hi + k * LOG2[1]


def log_unit(x, y, d):
    scale = 10**45
    root = isqrt(d * scale * scale)
    check(root**2 <= d * scale**2 < (root + 1)**2, "sqrt enclosure")
    lo = F(x) + F(y * root, scale)
    hi = F(x) + F(y * (root + 1), scale)
    return log_rational(lo)[0], log_rational(hi)[1]


def ratio(a, b):
    check(b[0] > 0, "positive interval divisor")
    vals = [x / y for x in a for y in b]
    return min(vals), max(vals)


def integer_distance(bounds):
    lo, hi = bounds
    nearest = (lo + F(1, 2)).numerator // (lo + F(1, 2)).denominator
    check(nearest - F(1, 2) < lo <= hi < nearest + F(1, 2), "one nearest integer")
    lower = F(0) if lo <= nearest <= hi else min(abs(lo - nearest), abs(hi - nearest))
    upper = max(abs(lo - nearest), abs(hi - nearest))
    return lower, upper, nearest


def odd_sequence(P, Q, x, y, limit):
    X, Y = P * x * x + Q * y * y, 2 * x * y
    result = []
    for j in range(1, limit + 1, 2):
        check(P * x * x - Q * y * y == 1, "conic recurrence")
        result.append((j, x, y))
        x, y = X * x + Y * Q * y, X * y + Y * P * x
    return result


def certify(A, B, C, D, base1, base2, q):
    R0, t0 = base1
    t1, S0 = base2
    check(C * R0**2 - A * t0**2 == B * t1**2 - D * S0**2 == 1, "bases")
    X1, Y1 = C * R0**2 + A * t0**2, 2 * R0 * t0
    X2, Y2 = B * t1**2 + D * S0**2, 2 * t1 * S0
    # No smaller unit in the displayed orders; all solutions use odd powers.
    for d, X, Y in [(A*C, X1, Y1), (B*D, X2, Y2)]:
        for y in range(1, Y):
            xx = 1 + d * y*y
            check(isqrt(xx)**2 != xx, "least order unit")
        check(X*X - d*Y*Y == 1, "unit norm")
    full_units = {(33,22,34,21): [(1122,67,2),(462,43,2)],
                  (21,112,1030,111): [(21630,2059,14),(777,223,8)]}
    for d,X,Y in full_units[(A,B,C,D)]:
        check(all(d % (p*p) for p in range(2,isqrt(d)+1)), "squarefree field radicand")
        check(X*X-d*Y*Y == 1, "full field unit")
        for y in range(1,Y):
            check(isqrt(1+d*y*y)**2 != 1+d*y*y, "least full field unit")
    l1, l2 = log_unit(X1, Y1, A*C), log_unit(X2, Y2, B*D)
    lr = log_rational(F(B, A))
    check(4 < l1[0] <= l1[1] < 9 and 4 < l2[0] <= l2[1] < 9, "log ranges")
    check(-2 < lr[0] <= lr[1] < 2, "rational log range")
    # Heights A_i = 18,18,12 work for both fixtures. C0 < 10^17.
    check(4 * log_rational(F(max(F(B,A).numerator, F(B,A).denominator)))[1] < 12, "rational height")
    C0 = 2**38 * 16 * 18 * 18 * 12 * 3
    check(C0 < 10**17, "Matveev constant bound")
    check(2*(F(B,A)+1) < 13, "upper form constant")
    check(2*(F(B,A)+1) < X2, "linear form is below one")
    # N=max(j,J), N<3J+1; J log eta2 < log13+C0(1+log N).
    # For N>=M the contradictory bound follows from log M<60,
    # 4(M-1)/3 > 3+61*C0, and increasing left-minus-right thereafter.
    M = 10**20
    check(4*(M-1) > 3*(3+61*C0), "global bound at M")
    check(4*M > 3*C0, "global bound monotonicity")
    kappa, nu = ratio(l1, l2), ratio(lr, l2)
    nk = integer_distance(tuple(q*x for x in kappa))
    nn = integer_distance(tuple(q*x for x in nu))
    eps = nn[0] - M * nk[1]
    check(eps > F(1, 100), "positive reduction separation")
    # kappa*j-J+nu < 4 eta2^-J; distance to Z gives eps < 4q eta2^-J.
    eta2_lower = X2 + Y2 * isqrt(B*D)
    cutoff = 1
    while F(4*q, eta2_lower**cutoff) >= eps:
        cutoff += 1
    seq2 = odd_sequence(B, D, t1, S0, cutoff-1)
    tmax = max(t for _, t, _ in seq2)
    seq1 = []
    j, R, t = 1, R0, t0
    while t <= tmax:
        seq1.append((j, R, t))
        R, t = X1*R + Y1*A*t, X1*t + Y1*C*R
        j += 2
    by_t = {t: (j,R) for j,R,t in seq1}
    solutions = []
    for J,t,S in seq2:
        if t in by_t:
            j,R = by_t[t]
            check(C*R*R-A*t*t == B*t*t-D*S*S == 1, "solution equations")
            H=C*D
            X,Y=A*B*H*t*t,A*B*H*H*t*R*S
            check(Y*Y == X*(X+B*H)*(X-A*H), "cubic image")
            solutions.append((j,J,t,R,S))
    eps_display=F((eps*1000).numerator//(eps*1000).denominator,1000)
    check(F(1,100) < eps_display <= eps, "printed epsilon lower bound")
    return {"ABCD":[A,B,C,D], "N_bound":M, "q":q,
            "epsilon_lower":str(eps_display),
            "epsilon_gt_1_over_100":True, "J_strictly_below":cutoff,
            "solutions":solutions, "nearest_qkappa":nk[2], "nearest_qnu":nn[2]}


def run():
    fixtures = [(33,22,34,21,(1,1),(1,1),1109705462854099795633),
                (21,112,1030,111,(1,7),(1,1),861861114116002011406)]
    return [certify(*fixture) for fixture in fixtures]
