"""Grader's exact check of the conductor certificate of claim L13549 (Section 9.3 and (45)).

Route: integers and Fractions only. No floating point takes part in any
decision (floats appear only in printed figures) and no third-party package is
used. log 2 = 2 atanh(1/3) and log 3 = log 2 + 2 atanh(1/5); exp, log and sqrt
of rationals are enclosed by series with explicit remainders; every enclosure
is rounded outward to a multiple of 2^-PREC.

What it checks, given the imported bound (42) as the premise page states it:
1. The intervals J_k of (43), recomputed from the page's formula, equal the
   printed ones, and their union covers every conductor b+3 .. H_*.
2. On each J_k, the true bound of (42) divided by L, with the true
   coefficients A_k, B_k of the premise's recursion and the true logarithmic
   factor, is below e^-19. The increasing term is evaluated at the right end;
   the decreasing term at the left end, after an exact check that it does
   decrease there. Done for a natural logarithm and for a base-2 logarithm in
   the factor (1 + log m)^(2^-k).
3. Every elementary inequality behind Lemma 9.3 and (44), including those the
   frozen certificate does not code; the margin behind (45); K and K < 3^327513.
"""
from fractions import Fraction as F
from math import isqrt

PREC = 320
ONE = 1 << PREC


def check(condition, label):
    if not condition:
        raise SystemExit(f'FAIL: {label}')
    print(f'ok  {label}')


def down(x):
    """Largest multiple of 2^-PREC that is at most x."""
    return F((x.numerator << PREC) // x.denominator, ONE)


def up(x):
    """Least multiple of 2^-PREC that is at least x."""
    return F(-(((-x.numerator) << PREC) // x.denominator), ONE)


def atanh_enclosure(z, terms=90):
    """Bounds for atanh(z) = sum z^(2j+1)/(2j+1), 0 <= z <= 1/3."""
    if not (0 <= z <= F(1, 3)):
        raise SystemExit('FAIL: atanh argument out of range')
    lo = hi = F(0)
    p_lo, p_hi, z2_lo, z2_hi = down(z), up(z), down(z * z), up(z * z)
    for j in range(terms):
        lo += down(p_lo / (2 * j + 1))
        hi += up(p_hi / (2 * j + 1))
        p_lo, p_hi = down(p_lo * z2_lo), up(p_hi * z2_hi)
    hi += up(p_hi / ((2 * terms + 1) * (1 - z2_hi)))
    return lo, hi


LOG2 = tuple(2 * v for v in atanh_enclosure(F(1, 3)))
_half = atanh_enclosure(F(1, 5))
LOG3 = (LOG2[0] + 2 * _half[0], LOG2[1] + 2 * _half[1])


def log_enclosure(x):
    """Bounds for log x, x a positive rational."""
    j = x.numerator.bit_length() - x.denominator.bit_length()
    y = x / F(2) ** j
    while y >= 2:
        y, j = y / 2, j + 1
    while y < 1:
        y, j = y * 2, j - 1
    a_lo, a_hi = atanh_enclosure((y - 1) / (y + 1))
    if j >= 0:
        return down(j * LOG2[0] + 2 * a_lo), up(j * LOG2[1] + 2 * a_hi)
    return down(j * LOG2[1] + 2 * a_lo), up(j * LOG2[0] + 2 * a_hi)


def exp_enclosure(x, terms=60):
    """Bounds for exp(x), x >= 0 rational: Taylor series at x/2^s <= 1/2, then s squarings."""
    s = 0
    while x > F(1, 2) * 2 ** s:
        s += 1
    y_lo, y_hi = down(x / 2 ** s), up(x / 2 ** s)
    t_lo = t_hi = F(1)
    lo = hi = F(0)
    for j in range(terms):
        lo, hi = lo + t_lo, hi + t_hi
        t_lo, t_hi = down(t_lo * y_lo / (j + 1)), up(t_hi * y_hi / (j + 1))
    hi += 2 * t_hi  # remainder <= t_n / (1 - y/(n+1)) <= 2 t_n
    for _ in range(s):
        lo, hi = down(lo * lo), up(hi * hi)
    return lo, hi


def exp_bounds(x):
    """Bounds for exp(x), x any rational."""
    if x >= 0:
        return exp_enclosure(x)
    lo, hi = exp_enclosure(-x)
    return down(1 / hi), up(1 / lo)


def sqrt_up(x):
    return F(isqrt(-((-x.numerator << (2 * PREC)) // x.denominator)) + 1, ONE)


def c_upper(t):
    """Upper bound for C(t) = 1/(1 - 3^-t), t > 0 rational."""
    power_hi = exp_bounds(-t * LOG3[0])[1]
    return up(1 / (1 - power_hi))


# Parameters of the claim.
B_PAR, N_BLOCKS, Q_MAX = 327500, 240000, 3570000
H_STAR = Q_MAX + 2 * N_BLOCKS
L_LABELS = 2 * 3 ** (B_PAR + 1)
K_TOTAL = N_BLOCKS * (L_LABELS + 1)
LOGL = (LOG2[0] + (B_PAR + 1) * LOG3[0], LOG2[1] + (B_PAR + 1) * LOG3[1])
PRINTED = [(68, 654937), (169, 982328), (164093, 1309637), (398358, 1625058),
           (672331, 1938518), (969869, 2253588), (1282114, 2570114),
           (1604779, 2885830), (1937210, 3196363), (2282784, 3493658),
           (2651003, 3762108), (3062462, 3970484), (3559259, 4055466)]

# The page's rational brackets for log 2 and log 3.
l2, u2, l3, u3 = F(693147, 10**6), F(693148, 10**6), F(1098612, 10**6), F(1098613, 10**6)
check(l2 < LOG2[0] and LOG2[1] < u2, 'the page brackets 0.693147 < log 2 < 0.693148 hold')
check(l3 < LOG3[0] and LOG3[1] < u3, 'the page brackets 1.098612 < log 3 < 1.098613 hold')

# Exponents, transcribed from the premise page's recursion.
alphas, gammas, nus = [], [], []
gamma, nu = F(0), F(1)
for k in range(13):
    alpha = F(1, 2 ** (k + 2) - 2)
    alphas.append(alpha); gammas.append(gamma); nus.append(nu)
    gamma, nu = ((1 + gamma + alpha * nu) / (2 * (1 + alpha)),
                 (1 + nu) / 2 + (1 + gamma - nu) * alpha / (2 * (1 + alpha)))
check(all(g < 1 for g in gammas) and all(v >= 1 for v in nus), 'gamma_k < 1 and nu_k >= 1 for k = 0..12')

# Elementary inequalities behind Lemma 9.3 that the page states.
check(exp_bounds(F(1))[0] > F(8, 3), 'e > 8/3')
check(c_upper(F(1, 2)) < 3 and c_upper(F(3, 2)) < 3, 'C(1/2) < 3 and C(3/2) < 3')
check(c_upper(F(1, 6)) < 7, 'C(1/6) < 7, used for A_2')
check(all(c_upper(alphas[k - 1]) < 2 ** (k + 1) for k in range(3, 13)), 'C(alpha_(k-1)) < 2^(k+1) for k = 3..12')
check(all(c_upper(1 + a) < 3 for a in alphas), 'C(1 + alpha_k) < 3 for k = 0..12')
check(exp_bounds(F(3, 2) * (LOG2[1] + LOG3[1]))[1] * c_upper(F(1, 2)) < 54, '6^(3/2) C(1/2) < 54, so B_1^2 < 54 B_0')
for k in range(2, 13):
    a = alphas[k - 1]
    check(exp_bounds((1 + a) * LOG2[1])[1] < F(9, 4) and exp_bounds(a * LOG3[1])[1] < F(5, 4)
          and c_upper(1 - a) < F(7, 4), f'k={k}: 2^(1+alpha) < 9/4, 3^alpha < 5/4, C(1-alpha) < 7/4')

# True coefficients of the premise's recursion, Q = M = 3, s = 1, as upper bounds.
A_hi, B_hi = [F(1)], [F(3)]
for k in range(1, 13):
    a = alphas[k - 1]
    a_sq = 24 * (A_hi[-1] + B_hi[-1]) * c_upper(a) + 6 + 6 * A_hi[-1] * c_upper(1 + a)
    b_sq = exp_bounds((1 + a) * LOG2[1])[1] * B_hi[-1] * exp_bounds((1 + a) * LOG3[1])[1] * c_upper(1 - a)
    A_hi.append(sqrt_up(a_sq))
    B_hi.append(sqrt_up(b_sq))
check(all(A_hi[k] < 2 ** (k + 5) and B_hi[k] < 16 for k in range(1, 13)),
      'Lemma 9.3 at the true coefficients: A_k < 2^(k+5) and B_k < 16 for k = 1..12')

# 1. The intervals J_k from formula (43) of the page.
ell, uu = l2 + (B_PAR + 1) * l3, u2 + (B_PAR + 1) * u3
recomputed = []
for k in range(13):
    a_k = F(0) if k == 0 else (k + 5) * u2
    c_k = u3 if k == 0 else 4 * u2
    t_k = 20 + F(16, 2 ** k)
    low = (c_k + (nus[k] - 1) * uu + t_k) / (alphas[k] * l3)
    high = ((1 - gammas[k]) * ell - a_k - t_k) / (alphas[k] * u3)
    recomputed.append((-((-low.numerator) // low.denominator), high.numerator // high.denominator))
check(recomputed == PRINTED, 'formula (43) gives exactly the 13 printed intervals')
reach = B_PAR + 2
for low, high in sorted(PRINTED):
    if low <= reach + 1:
        reach = max(reach, high)
check(reach == 4055466 and reach >= H_STAR, f'the intervals cover every conductor {B_PAR + 3}..{reach}, beyond H_* = {H_STAR}')
check(log_enclosure(1 + H_STAR * LOG3[1])[1] < 16, 'log(1 + h log 3) < 16 for h <= H_*')
check(1 + H_STAR * LOG3[1] / LOG2[0] < exp_bounds(F(16))[0], 'log(1 + h log_2 3) < 16 for h <= H_*, so (44) holds for a base-2 log too')

# 2. The true bound on each J_k, for two readings of the logarithm in (1 + log m).
LOGBASE = {'natural': (F(1), F(1)), 'base 2': (1 / LOG2[1], 1 / LOG2[0])}
E19 = exp_bounds(F(-19))[0]
for base, (scale_lo, scale_hi) in LOGBASE.items():
    worst = F(0)
    for k, (low, high) in enumerate(PRINTED):
        log_a = F(0) if k == 0 else log_enclosure(A_hi[k])[1]
        log_b = LOG3[1] if k == 0 else log_enclosure(B_hi[k])[1]
        # The decreasing term decreases on [low, oo): alpha_k log3 (1 + h c) > 2^-k c, c = log_base(3) scale.
        check(alphas[k] * LOG3[0] * (1 + low * LOG3[0] * scale_lo) > F(1, 2 ** k) * LOG3[1] * scale_hi,
              f'{base}, k={k}: the decreasing term decreases from h = {low}')
        factor_hi = log_enclosure(1 + high * LOG3[1] * scale_hi)[1]
        factor_lo = log_enclosure(1 + low * LOG3[1] * scale_hi)[1]
        term_up = log_a + alphas[k] * high * LOG3[1] + (gammas[k] - 1) * LOGL[0] + F(1, 2 ** k) * factor_hi
        term_down = log_b - alphas[k] * low * LOG3[0] + (nus[k] - 1) * LOGL[1] + F(1, 2 ** k) * factor_lo
        total = exp_bounds(term_up)[1] + exp_bounds(term_down)[1]
        worst = max(worst, total)
        check(total < E19, f'{base}, k={k}: on [{low}, {high}] the factor is at most {float(total):.4e} < e^-19')
    print(f'    {base}: largest bound {float(worst):.4e}, e^-19 = {float(E19):.4e}')

# 3. The Fourier margin behind (45), K, and its comparison.
margin = 19 * N_BLOCKS - H_STAR * LOG3[1]
check(margin > 1, f'19N - H_* log 3 > {float(margin):.2f} > 1, so 3^H e^(-19N) < 1/e for every H <= H_*')
check(exp_bounds(F(1))[0] > 2, 'e > 2, so 1/e < 1/2 and every unit atom of (45) exceeds (3/2 - 1/2) 3^-H')
check(19 * N_BLOCKS - H_STAR * u3 == F(2212347, 20), 'the page margin 19N - H_* u_3 equals 2212347/20')
check(K_TOTAL == 1440000 * 3 ** 327500 + 240000 and K_TOTAL < 3 ** 327513, 'K = 1440000 3^327500 + 240000 < 3^327513')
print('ALL GRADER CHECKS PASS')
