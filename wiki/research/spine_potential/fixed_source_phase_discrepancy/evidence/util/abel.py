"""Exact first tests of an ordered logarithmic-area / Abel budget.

Finite checks only.  The general budget is a conjectural arithmetic input.
"""
from fractions import Fraction as F
from math import log

from .common import orbit, sigma_only, cut


from .checks import need


def log_interval(n, terms=64):
    """Rational lower/upper bounds for log of a positive rational."""
    n = F(n)
    need(n > 0, n)
    k = 0
    while n >= 2:
        n /= 2
        k += 1
    while n < 1:
        n *= 2
        k -= 1

    def core(x):
        t = (x - 1) / (x + 1)
        lo = 2 * sum((t**(2*j+1) / (2*j+1) for j in range(terms)), F(0))
        error = 2 * t**(2*terms+1) / ((2*terms+1) * (1-t*t))
        return lo, lo + error

    low, high = core(n)
    l2, u2 = core(F(2))
    if k >= 0:
        return low+k*l2, high+k*u2
    return low+k*u2, high+k*l2


def abel_coefficients(os, z, q, K):
    A = (1-z) * sum((z**(u-q)*os[u] for u in range(q, K)), F(0))
    B = (1-z) * sum((z**(u-q)*u for u in range(q, K)), F(0))
    return A, B  # A log(a) - B log(2)


def run():
    print("CESARO AREA: EXACT CERTIFICATES FOR EVERY PREFIX BEFORE THE DIP")
    starts = list(range(17, 33)) + [3, 7, 703, 10087, 63728127]
    for m in starts:
        S = sigma_only(m, 10000)
        need(S is not None, (m, "unresolved source"))
        xs, os, _, _, _ = orbit(m, S)
        odd_area = 0
        max_ratio = (0.0, 0)
        for H in range(1, S+1):
            odd_area += os[H-1]
            time_area = H*(H-1)//2
            # log(3)*sum o_u - log(2)*sum u <= H*log(m+1).
            need(3**odd_area <= 2**time_area * (m+1)**H,
                 (m, H, odd_area, time_area, "area budget fails"))
            ratio = (odd_area*log(3)-time_area*log(2))/(H*log(m+1))
            if ratio > max_ratio[0]:
                max_ratio = (ratio, H)
        print({"m": m, "sigma": S, "all_prefixes_certified": S,
               "max_area_ratio": max_ratio[0], "at_H": max_ratio[1]})

    print("SELECTED-CUT ABEL PHASE IDENTITY: BOTH BOUNDARIES RETAINED")
    for H in (22, 55, 65):
        for m in (27, 31):
            xs, os, _, _, S = orbit(m, H)
            q = cut(xs, 6, H)
            K = min(H, S) if S is not None else H
            z = F(31, 32)
            A, B = abel_coefficients(os, z, q, K)
            n = K-q
            phase = sum((z**(u-q) * (-1 if xs[u]&1 else 1)
                         for u in range(q, K)), F(0))
            geom = (1-z**n)/(1-z)
            rhs_A = os[q] - z*phase/2 + z*geom/2 - z**n*os[K]
            rhs_B = q + z*geom - z**n*K
            need((A, B) == (rhs_A, rhs_B), (m, H, q, "Abel phase identity"))
            print({"m": m, "H": H, "q": q, "z": str(z),
                   "weighted_area": float(A)*log(3)-float(B)*log(2),
                   "initial_height": os[q]*log(3)-q*log(2),
                   "terminal_boundary": float(z**n)*(os[K]*log(3)-K*log(2))})

    print("CONTROLS: FINITE EXACT COUNTEREXAMPLES TO THE SAME BUDGET")
    for a, c, m, H_expected in ((3, -1, 5, 74), (5, 1, 7, 11)):
        xs, os, _, _, S = orbit(m, 300, a, c)
        odd_area = 0
        first_failure = None
        for H in range(1, 301):
            if S is not None and H > S:
                break
            odd_area += os[H-1]
            time_area = H*(H-1)//2
            if a**odd_area > 2**time_area * (m+1)**H:
                first_failure = H
                break
        need(first_failure == H_expected, (a, c, m, first_failure))
        print({"map": (a, c), "m": m, "first_failure": first_failure,
               "odd_area": odd_area, "time_area": time_area})
        z, D = (F(63, 64), 200) if a == 3 else (F(7, 8), 22)
        A, B = abel_coefficients(os, z, 0, D)
        la, ua = log_interval(a)
        l2, u2 = log_interval(2)
        lm, um = log_interval(m+1)
        lower = A*la-B*u2
        need(lower > um, (a, c, m, "Abel violation not certified"))
        print({"map": (a, c), "m": m, "Abel_z": str(z), "H": D,
               "certified_lower_excess": float(lower-um)})

    print("MOVING ALL-ODD SOURCES: FINITE POSITIVITY BUDGET PASSES")
    for H in (20, 40, 80, 160):
        m = 2**H-1
        xs, os, _, _, _ = orbit(m, H)
        need(os[-1] == H, (H, "not all odd"))
        odd_area = H*(H-1)//2
        need(3**odd_area <= 2**odd_area * (m+1)**H, (H, "all-odd budget"))
        print({"H": H, "ratio": (H-1)*log(1.5)/(2*H*log(2))})
