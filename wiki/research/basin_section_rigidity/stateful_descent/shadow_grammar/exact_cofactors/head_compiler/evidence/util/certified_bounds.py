"""Rational logarithm/continued-fraction checks for the fixed-row bounds.

No floating-point computation supplies an inequality. Matveev's published
Corollary 2.3 is an explicit external premise, not verified by this program.
"""
from fractions import Fraction as F
import json


def require(ok, message):
    if not ok:
        raise ValueError(message)


def atanh_log(t, terms=180):
    """Enclose log((1+t)/(1-t)), 0 <= t < 1, by rational series."""
    require(0 <= t < 1, "atanh input")
    power = t
    result = F(0)
    for j in range(terms):
        result += 2 * power / (2*j+1)
        power *= t*t
    tail = 2 * power / ((2*terms+1)*(1-t*t))
    return result, result+tail


LN2 = atanh_log(F(1, 3))
LN3 = atanh_log(F(1, 2))


def log_interval(x):
    require(x > 0, "positive log argument")
    x = F(x)
    shift = 0
    while x >= 2:
        x /= 2
        shift += 1
    while x < 1:
        x *= 2
        shift -= 1
    lo, hi = atanh_log((x-1)/(x+1))
    if shift >= 0:
        return lo+shift*LN2[0], hi+shift*LN2[1]
    return lo+shift*LN2[1], hi+shift*LN2[0]


def convergents(limit=10**13):
    lo, hi = LN3[0]/LN2[1], LN3[1]/LN2[0]
    pm, p, qm, q = 0, 1, 1, 0
    result = []
    while q <= limit:
        a, b = lo.numerator//lo.denominator, hi.numerator//hi.denominator
        require(a == b, "insufficient rational precision")
        pm, p, qm, q = p, a*p+pm, q, a*q+qm
        result.append((p, q, a))
        lo, hi = 1/(hi-a), 1/(lo-a)
    return result


def abs_form(p, q):
    lo, hi = p*LN2[0]-q*LN3[1], p*LN2[1]-q*LN3[0]
    require(lo*hi > 0, "form not separated from zero")
    return (lo, hi) if lo > 0 else (-hi, -lo)


CF = convergents()
RHO = F(105665, 100000)
require(2*LN3[1] < RHO*3*LN2[0], "rho rounding")
require(LN2[0] > F(69, 100), "log 2 lower bound")


def exclude(alpha, gamma, constant):
    """Exclude every X in [Q, 10^13) from the exponential upper bound.

    |Lambda| <= constant * 3^(-(X-gamma)/alpha).
    Best approximation gives |Lambda| > ln(2)/(q_j+q_(j+1)).
    """
    failures = []
    for j, ((p, q, _), (_, q1, _)) in enumerate(zip(CF, CF[1:])):
        left = (q-gamma)/alpha * LN3[0]
        right = log_interval(constant*(q+q1)*F(100, 69))[1]
        if left <= right:
            failures.append(j)
    j0 = max(failures)+1
    Q = CF[j0][1]
    delta = abs_form(*CF[j0-1][:2])[0]
    return Q, delta


def tail(alpha, gamma, constant):
    """Use the imported additive lower bound with C < 6e8, B* <= 4X.

    At X >= 10^13 the exponential upper bound is below the Matveev
    lower bound. Its difference has positive derivative thereafter.
    """
    X = 10**13
    require((X-gamma)/alpha*LN3[0] > log_interval(constant)[1],
            "small-form condition")
    lhs = (X-gamma)/alpha*LN3[0] - log_interval(constant)[1]
    rhs = 600000000*(1+log_interval(4*X)[1])
    require(lhs > rhs, "Matveev tail cutoff")
    require(LN3[0]/alpha > F(600000000, X), "tail monotonicity")


def main():
    # C1(2,1) <= e * 30^5 * 2^(7/2); bound e<11/4, sqrt(2)<10/7.
    c_upper = F(11, 4) * 30**5 * 8*F(10, 7)*LN2[1]*LN3[1]
    require(c_upper < 600000000, "Matveev specialization constant")
    rows = []
    for k in range(1, 11):
        alpha = 1+(k-1)*RHO**max(0, k-1)
        gamma = k+2*(k-1)*RHO**max(0, k-2)*(F(2, 3)+(k-1)*(RHO/2-F(1, 3)))
        C = F(7, 3)*4**k
        Q, delta = exclude(alpha, gamma, C)
        tail(alpha, gamma, C)
        N = C/delta
        bound = N.numerator//N.denominator+1
        rows.append(dict(k=k, Q=Q, strict_integer_bound=bound,
                         delta_display=float(delta), alpha_display=float(alpha),
                         gamma_display=float(gamma)))
    alpha, gamma = F(205665, 100000), F(4391, 1000)
    require(alpha >= 1+RHO, "two-row alpha")
    require(gamma > 2+2*log_interval(12)[1]/(3*LN2[0]), "two-row gamma")
    Q, delta = exclude(alpha, gamma, F(264))
    tail(alpha, gamma, F(264))
    require(Q == 41, "two-row CF cutoff")
    require(F(264, 3**9) < delta, "K0 >= 9 exclusion")
    require(8**6 > 12*3**8, "t >= 6 exclusion")
    # The exhaustive C census also follows starts that do not return
    # by row 10. Its intermediate units are still larger than the initial unit,
    # so the same prefix packet bound prevents unsigned-128 overflow.
    census_bound = 2393449200
    require(3**20 > census_bound+3, "census initial ternary valuation")
    packet_bound = 9*RHO**8*(F(2, 3)+19*RHO/2+9*(RHO/2-F(1, 3)))
    require(packet_bound < 175, "census packet bound")
    value_bound = (census_bound+3)*F(3, 2)**10*F(9, 8)**175
    require(3*value_bound+20 < 2**127, "unsigned-128 arithmetic safety")
    print(json.dumps(dict(continued_fraction=CF, fixed_rows=rows,
                         two_rows=dict(Q=Q, K0_max=8, t_max=5),
                         matveev_tail_from=10**13,
                         census_packet_bound=174), indent=2))


if __name__ == '__main__':
    main()
