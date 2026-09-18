"""Reviewer leg C: (ii) implications tested exactly at k <= 4000 for all
sixteen certified cells (the evidence never tests the conclusions), the
(iii) integer chain in a different integer form, share constants, and
small-k sanity of the two rate inputs. Own code, exact integers."""
import math
from fractions import Fraction
fails = []
def check(name, ok):
    print(('  [ok] ' if ok else '  [FAIL] ') + name)
    if not ok: fails.append(name)

def jumps(m, K):
    """is_jump[j] for j = 2..K via bit_length rule."""
    J = [None, None]; nu, p = 1, m
    for j in range(2, K + 1):
        if p.bit_length() <= j: J.append(True); nu += 1; p *= m
        else: J.append(False)
    return J

def S_table(m, K, E, J):
    g = [0] * (E + 1); g[0] = 1; S = [None, 1]
    for j in range(2, K + 1):
        if J[j]: g = [g[e] + (g[e + 1] if e < E else 0) for e in range(E + 1)]
        else:    g = [g[e] + (g[e - 1] if e > 0 else 0) for e in range(E + 1)]
        S.append(sum(g))
    return S

def full_table(m, K, J):
    g = [1]; N = [None, 1]
    for j in range(2, K + 1):
        if J[j]: g = [g[e] + (g[e + 1] if e + 1 < len(g) else 0) for e in range(len(g))]
        else:    g = [g[e] + (g[e - 1] if e > 0 else 0) for e in range(len(g))] + [g[-1]]
        N.append(sum(g))
    return N

CERTS = {
 (3, 512): {2:((5,3),(7,4)), 4:((9,5),(28,15)), 5:((28,15),(17,9)), 6:((15,8),(243,128)),
            7:((15,8),(39,20)), 8:((17,9),(39,20)), 12:((19,10),(39,20)), 16:((19,10),(39,20)),
            24:((19,10),(63,32)), 32:((19,10),(63,32)), 48:((19,10),(255,128))},
 (5, 256): {2:((7,4),(9,5)), 4:((15,8),(39,20)), 8:((19,10),(63,32)), 16:((19,10),(255,128)), 32:((19,10),(2,1))},
}
K = 4000
for (m, L), certs in CERTS.items():
    J = jumps(m, K)
    for E, ((ln, ld), (un, ud)) in sorted(certs.items()):
        S = S_table(m, K, E, J)
        ok_lo = ok_up = True
        slack_lo = slack_up = None
        for k in range(1, K + 1):
            # lower: S >= (num/den)^(k-L)
            if k >= L: ok_lo &= S[k] * ld ** (k - L) >= ln ** (k - L)
            else:      ok_lo &= S[k] * ln ** (L - k) >= ld ** (L - k)
            # upper: S <= (2 den/num)^L (num/den)^k  <=>  S num^L den^k <= (2den)^L num^k
            ok_up &= S[k] * un ** L * ud ** k <= (2 * ud) ** L * un ** k
        # log-slack at k = K for the record
        slack_lo = math.log(S[K]) - (K - L) * math.log(ln / ld)
        slack_up = L * math.log(2 * ud / un) + K * math.log(un / ud) - math.log(S[K])
        check(f'm={m}, L={L}, E={E}: (ii) conclusions hold exactly for all k<={K}: S_E(k) >= ({ln}/{ld})^(k-L) and S_E(k) <= (2*{ud}/{un})^L ({un}/{ud})^k  [log-slack at k={K}: lower {slack_lo:.1f}, upper {slack_up:.1f}]', ok_lo and ok_up)

# (iii) integer chain, alternative integer form: P(J) <=> 4750000^J 10^512 >= 2 * 4665780^J 19^512
A, B = 19 * 500 ** 2, 20 * 483 ** 2
check(f'monotonicity driver 19*500^2 = {A} > 20*483^2 = {B}', A > B)
def P(J): return A ** J * 10 ** 512 >= 2 * B ** J * 19 ** 512
Jstar = (math.log(2) + 512 * math.log(19 / 10)) / math.log(A / B)
check(f'float estimate of the crossing J* = {Jstar:.3f} lies in (18408, 18409]', 18408 < Jstar <= 18409)
check('exact: P(18409) true, P(18408) false, P(0), P(1000), P(18000) false, P(30000) true', P(18409) and not P(18408) and not P(0) and not P(1000) and not P(18000) and P(30000))
# equivalence of the two integer forms at the crossing
def P_card(J): return 19 ** J * 10 ** 512 * 500 ** (2 * J) >= 2 * 20 ** J * 19 ** 512 * 483 ** (2 * J)
check('card integer form agrees with the alternative form at J = 18408, 18409', P_card(18409) == P(18409) and P_card(18408) == P(18408))
# L498 constant and the vhat derivation
R_num, R_den = 65 ** 65, 24 ** 24 * 41 ** 41
check('R = 65^65/(24^24 41^41) < (1932/1000)^65 (L498 isolating interval, upper end)', R_num * 1000 ** 65 < 1932 ** 65 * R_den)
check('vhat: (1932/1000)/2 = 483/500 exactly', Fraction(1932, 1000) / 2 == Fraction(483, 500))
check('c u^J = (19/10)^(J-512) / 2^J identity at J = 700 (Fraction)', Fraction(10, 19) ** 512 * Fraction(19, 20) ** 700 == Fraction(19, 10) ** (700 - 512) / 2 ** 700)
# share constants
ups = {E: CERTS[(3, 512)][E][1] for E in CERTS[(3, 512)]}
check('share base 10 num < 19 den exactly for E in {2,4,5,6} among the recorded m=3 uppers', sorted(E for E in ups if 10 * ups[E][0] < 19 * ups[E][1]) == [2, 4, 5, 6])
# where the share bound first drops below 1 (float logs), for the record
for E in (2, 4, 5, 6):
    un, ud = ups[E]
    const = 512 * math.log(2 * ud / un) + 512 * math.log(1.9)
    base = math.log(10 * un / (19 * ud))
    J = 1
    while const + math.log(J) + J * base >= 0: J = int(J * 1.5) + 1
    lo, hi = J // 2, J
    while hi - lo > 1:
        mid = (lo + hi) // 2
        if const + math.log(mid) + mid * base < 0: hi = mid
        else: lo = mid
    print(f'      info: E={E}, upper {un}/{ud}: share bound < 1 first at J ~ {hi} (bound at J1=18409 is exp({const + math.log(18409) + 18409*base:.1f}))')
# sanity of the rate inputs at small k (base-case coverage only; L497/L498 are consumed, not verified)
J3 = jumps(3, K); N3 = full_table(3, K, J3)
ok_floor = all((N3[k] * 10 ** (k - 512) >= 19 ** (k - 512)) if k >= 512 else (N3[k] * 19 ** (512 - k) >= 10 ** (512 - k)) for k in range(1, K + 1))
ok_upper = all(N3[k] ** 65 * R_den ** k <= R_num ** k for k in range(1, K + 1))
check(f'sanity (not a verification of L497/L498): N_3(k) >= (19/10)^(k-512) and N_3(k)^65 <= R^k for k<={K}', ok_floor and ok_upper)
# telescoped ledger vs c u^J for J <= 2000 (P false there; report the ratio)
g0 = None
print('LEG C:', 'ALL PASS' if not fails else f'{len(fails)} FAIL')
raise SystemExit(0 if not fails else 1)
