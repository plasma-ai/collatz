"""Independent check of the conductor certificate of claim L13549 (Section 9).

Route: rigorous interval arithmetic (mpmath.iv, outward rounding, 256 bits)
for log 2, log 3, the true coefficients A_k, B_k of the imported recursion,
and the true logarithmic factor; endpoints found by integer bisection on the
inequality itself. The author's route uses six-digit rational brackets,
the envelopes of Lemma 9.3, the cap e^(16 2^-k) on the log factor, and
closed-form ceil/floor. Every decision below is a certain interval
comparison or exact integer/Fraction arithmetic.
"""
from fractions import Fraction as Fr

from mpmath import iv

iv.prec = 256

B_PAR, N_BLOCKS, Q_MAX = 327500, 240000, 3570000
L_LABELS = 2 * 3 ** (B_PAR + 1)
A_TOTAL = L_LABELS + 1
D_ODD = 2 * N_BLOCKS
K_TOTAL = N_BLOCKS * A_TOTAL
H_STAR = Q_MAX + D_ODD
# The author's printed intervals J_k (main.py output), checked here, not trusted.
AUTHOR = [(68, 654937), (169, 982328), (164093, 1309637), (398358, 1625058),
          (672331, 1938518), (969869, 2253588), (1282114, 2570114),
          (1604779, 2885830), (1937210, 3196363), (2282784, 3493658),
          (2651003, 3762108), (3062462, 3970484), (3559259, 4055466)]


def ivq(x):
    """Interval enclosing the rational x."""
    x = Fr(x)
    return iv.mpf(x.numerator) / iv.mpf(x.denominator)


def less(x, y):
    """True only when every point of x is below every point of y."""
    return x.b < y.a


def check(condition, label):
    if not condition:
        raise SystemExit(f'FAIL: {label}')
    print(f'ok  {label}')


LN2, LN3 = iv.log(2), iv.log(3)
LN_L = LN2 + (B_PAR + 1) * LN3

# Author's brackets for log 2 and log 3, against independent enclosures.
for name, lo, hi, true in [('log 2', Fr(693147, 10**6), Fr(693148, 10**6), LN2),
                           ('log 3', Fr(1098612, 10**6), Fr(1098613, 10**6), LN3)]:
    check(less(ivq(lo), true) and less(true, ivq(hi)), f'{lo} < {name} < {hi}')

# Exponents of the imported theorem, exactly.
alphas, gammas, nus = [], [], []
alpha, gamma, nu = Fr(1, 2), Fr(0), Fr(1)
for k in range(13):
    alphas.append(alpha); gammas.append(gamma); nus.append(nu)
    gamma, nu = ((1 + gamma + alpha * nu) / (2 * (1 + alpha)),
                 (1 + nu) / 2 + (1 + gamma - nu) * alpha / (2 * (1 + alpha)))
    alpha = Fr(1, 2 ** (k + 3) - 2)
for k in range(13):
    check(alphas[k] == Fr(1, 2 ** (k + 2) - 2) and gammas[k] <= 1 and nus[k] >= 1 and gammas[k] < 1,
          f'k={k}: alpha=1/{1/alphas[k]}, gamma={gammas[k]} < 1, nu={nus[k]} >= 1')


def big_c(t):
    """C(t) = 1/(1 - 3^-t) as an interval, t an interval."""
    return 1 / (1 - iv.exp(-t * LN3))


# True coefficients by the recursion with Q = 3, M = 3, s = 1.
A_co, B_co = [iv.mpf(1)], [iv.mpf(3)]
for k in range(1, 13):
    a = ivq(alphas[k - 1])
    a_sq = 24 * (A_co[-1] + B_co[-1]) * big_c(a) + 6 + 6 * A_co[-1] * big_c(1 + a)
    b_sq = iv.exp((1 + a) * LN2) * B_co[-1] * iv.exp((1 + a) * LN3) * big_c(1 - a)
    A_co.append(iv.sqrt(a_sq)); B_co.append(iv.sqrt(b_sq))
for k in range(1, 13):
    check(less(A_co[k], iv.mpf(2 ** (k + 5))) and less(B_co[k], iv.mpf(16)),
          f'Lemma 9.3 at k={k}: A_k in [{float(A_co[k].a):.4f}, {float(A_co[k].b):.4f}] < {2**(k+5)}, '
          f'B_k <= {float(B_co[k].b):.4f} < 16')

# The decreasing term carries the log factor at the largest printed endpoint,
# so every statement below holds for all h <= H_CAP, which exceeds H_*.
H_CAP = 4055466
LOG_FACTOR_TOP = iv.log(1 + H_CAP * LN3)
CEIL = -19 - LN2  # each term at most e^-19 / 2


def term_up(k, h):
    """log of the increasing term with the true log factor at h."""
    return (iv.log(A_co[k]) + ivq(alphas[k]) * h * LN3 + ivq(gammas[k] - 1) * LN_L
            + ivq(Fr(1, 2 ** k)) * iv.log(1 + h * LN3))


def term_down(k, h):
    """log of the decreasing term with the log factor capped at H_CAP."""
    return (iv.log(B_co[k]) - ivq(alphas[k]) * h * LN3 + ivq(nus[k] - 1) * LN_L
            + ivq(Fr(1, 2 ** k)) * LOG_FACTOR_TOP)


def largest_true(predicate, lo, hi):
    """Largest h in [lo, hi] with predicate(h), predicate(lo) true, predicate(hi + 1) false."""
    if not (predicate(lo) and not predicate(hi + 1)):
        raise SystemExit('FAIL: bisection bracket')
    while lo < hi:
        mid = (lo + hi + 1) // 2
        if predicate(mid):
            lo = mid
        else:
            hi = mid - 1
    return lo


mine = []
for k in range(13):
    hi = largest_true(lambda h: less(term_up(k, h), CEIL), 1, 10 ** 8)
    lo = 1 + largest_true(lambda h: not less(term_down(k, h), CEIL), 0, 10 ** 8)
    check(less(term_down(k, lo), CEIL) and less(term_up(k, hi), CEIL), f'k={k}: own interval [{lo}, {hi}]')
    mine.append((lo, hi))
    a_lo, a_hi = AUTHOR[k]
    check(lo <= a_lo and a_hi <= hi, f'k={k}: author interval [{a_lo}, {a_hi}] inside own [{lo}, {hi}]')
    # Direct validation of the author's interval with the true bound.
    total = iv.exp(term_up(k, a_hi)) + iv.exp(term_down(k, a_lo))
    check(less(total, iv.exp(iv.mpf(-19))),
          f'k={k}: on [{a_lo}, {a_hi}] the factor is below {float(total.b):.3e} < e^-19 = {float(iv.exp(iv.mpf(-19)).a):.3e}')


def covered(intervals, start):
    """Largest c such that [start, c] lies in the union; sweep in order of left end."""
    reach = start - 1
    for lo, hi in sorted(intervals):
        if lo <= reach + 1:
            reach = max(reach, hi)
    return reach


check(covered(AUTHOR, B_PAR + 3) == 4055466, f'author intervals cover [{B_PAR + 3}, 4055466] exactly to that end')
check(covered(AUTHOR, B_PAR + 3) >= H_STAR, f'author intervals cover every conductor {B_PAR + 3}..{H_STAR}')
check(covered(mine, B_PAR + 3) >= H_STAR, f'own intervals cover every conductor {B_PAR + 3}..{H_STAR}')
# The log factor cap the page uses: log(1 + h log 3) < 16 for h <= H_*.
check(less(LOG_FACTOR_TOP, iv.mpf(16)), f'log(1 + {H_CAP} log 3) <= {float(LOG_FACTOR_TOP.b):.4f} < 16')
check(H_CAP >= H_STAR == 4050000, 'H_* = 3570000 + 480000 = 4050000 <= H_CAP')

# Fourier margin: 3^H e^(-19N) < 1/2 at H = H_*, and the atom bound (45).
excess = H_STAR * LN3 - 19 * N_BLOCKS
check(less(excess, -LN2), f'H_* log 3 - 19N <= {float(excess.b):.4f} < -log 2')
check(less(excess, iv.mpf(-1)), 'H_* log 3 - 19N < -1, i.e. 3^H e^(-19N) < e^(-1)')

# K and the comparison K < 3^327513, by exact integers.
check(K_TOTAL == 1440000 * 3 ** 327500 + 240000, 'K = 1440000 3^327500 + 240000')
check(K_TOTAL < 3 ** 327513, 'K < 3^327513 (exact integers)')
check(K_TOTAL > 3 ** 327512, 'K > 3^327512 (the exponent 327513 is the least that works)')
check(3 ** 200 < 2 ** 317, 'log_2 3 < 317/200 (3^200 < 2^317)')
check(Fr(317, 200) * 327513 + 4 < 2 ** 19, '(317/200) 327513 + 4 < 2^19')
check(19 * N_BLOCKS - H_STAR * Fr(1098613, 10**6) == Fr(2212347, 20), 'page margin 19N - H_* u_3 = 2212347/20')
print('ALL OWN CHECKS PASS')
