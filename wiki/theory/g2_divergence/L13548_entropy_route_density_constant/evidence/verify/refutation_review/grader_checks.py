"""Grader's own exact checks for claim L13548 (Sections 4, 5, 8 and 14 inputs that the grade relies on).

Grader's own program; it imports nothing from the frozen evidence and reads
one file: the frozen kernel record, passed as the first argument.  Integers
and Fraction decide every comparison.

1. The kernel record against the bootstrap table: the margin 2/p_h - J_h(upper)
   at each level 3..17, and the least one.
2. The seed of Section 8.4: w(p), the shifted Chernoff exponent, the margin
   of (39) as written and with the kernel's eta_22, and that r is a unit.
3. Section 4's closing step stated with the factor it needs:
   12^7 (1 + 1/m)^7 F_0(m) < 1/4 at m = 100 * 12^7.
4. The fixed-length schedule of Section 8, run exactly far beyond the
   certificate's j < 320: the packing gate (33), the scale bounds (29), the
   late width envelope (36), V_j <= delta_j/10, S_j >= 9.99 delta_j, the
   facts n < 13 delta_j and 13 delta_j <= 15 delta_(j-1) that Section 14.3
   uses, and the late terms of (37) computed term by term against the
   page's tail bound 2^-28.
"""

import re
import sys
from fractions import Fraction as F
from math import isqrt
from pathlib import Path

FAILURES = []


def check(label, condition):
    print(('ok    ' if condition else 'FAIL  ') + label)
    if not condition:
        FAILURES.append(label)


def log_upper(x, terms=40):
    """Upper bound of log(x), rational x >= 1, by halving into [1, 2] and the atanh series with remainder."""
    power = 0
    while x > 2:
        x /= 2
        power += 1
    z = (x - 1) / (x + 1)
    series = 2 * sum((z**(2*j + 1) / (2*j + 1) for j in range(terms)), F(0))
    remainder = 2 * z**(2*terms + 1) / ((2*terms + 1) * (1 - z*z))
    two = F(2)
    zt = (two - 1) / (two + 1)
    log2_hi = 2 * sum((zt**(2*j + 1) / (2*j + 1) for j in range(terms)), F(0)) \
        + 2 * zt**(2*terms + 1) / ((2*terms + 1) * (1 - zt*zt))
    return series + remainder + power * log2_hi


def log2_lower(terms=40):
    z = F(1, 3)
    return 2 * sum((z**(2*j + 1) / (2*j + 1) for j in range(terms)), F(0))


def ceil_log2(z):
    return (z - 1).bit_length()


def width(z):
    n = 16 * z * ceil_log2(z)
    r = isqrt(n)
    return r + (r * r < n)


def sqrt_up(x):
    """Upper bound of sqrt(x) for a nonnegative Fraction, at 2^-200."""
    scaled = x * (1 << 400)
    n = -(-scaled.numerator // scaled.denominator)
    r = isqrt(n)
    r += r * r < n
    return F(r, 1 << 200)


# ------------------------------------------------------------------ 1. kernel record
record = Path(sys.argv[1]).read_text()
levels = {int(h): F(int(n), int(d)) for h, n, d in re.findall(r'level=(\d+) J_upper=(\d+)/(\d+)', record)}
table = {3: 9, 4: 12, 5: 16, 6: 20, 7: 24, 8: 29, 9: 34, 10: 40, 11: 46, 12: 53, 13: 61, 14: 69, 15: 79, 16: 89, 17: 100}
margins = {h: F(2, p) - levels[h] for h, p in table.items()}
check('kernel record: J_h(upper) < 2/p_h at every level 3..17', all(m > 0 for m in margins.values()))
least = min(margins, key=lambda h: margins[h])
print(f'      least margin 2/p_h - J_h(upper): {float(margins[least]):.3e} at h = {least};'
      f' relative to 2/p_h: {float(margins[least] / F(2, table[least])):.3e}')
for h in (15, 16, 17):
    print(f'      h = {h}: J_h(upper) = {float(levels[h]):.10f}, 2/p_h = {float(F(2, table[h])):.10f},'
          f' margin {float(margins[h]):.3e}')

# ------------------------------------------------------------------ 2. seed of Section 8.4
D = 385000
P = 33 * D // 4
wp = width(P)
print(f'      w(p) = {wp}, ceil(log2 p) = {ceil_log2(P)}')
exponent = F((wp - 22)**2, 12 * (P - 22))
check('shifted Chernoff exponent (w(p)-22)^2/(12(p-22)) >= 41 (7/10) >= 41 log 2, so eps_shift <= 2^-40',
      exponent >= 41 * F(7, 10))
print(f'      exponent {float(exponent):.4f} against 41 * 7/10 = {41 * 0.7:.1f}')
written = F(89, 50) - F(1, 1 << 18) - F(16, 9)
kernel_eta = F(580942593925936926324790140478170, 1 << 108)
exact = kernel_eta - F(1, 1 << 18) - F(16, 9)
check('(39) as written: 89/50 - 2^-18 > 16/9', written > 0)
print(f'      margin as written {float(written):.4e}; with the kernel eta_22 {float(exact):.4e}')
check('the selected residue r = 27758094806 is a unit mod 3, so every lift y mod 3^q is a unit', 27758094806 % 3 != 0)
check('q = p + d = 3561250 <= 3570000 (hypothesis of L13549 clause (a))', P + D == 3561250 <= 3570000)

# ------------------------------------------------------------------ 3. Section 4 closing step
m = 100 * 12**7
a0_lo = F(4, 3) * log2_lower()
F0_upper = (log_upper(F(m)) + 16) / (2 * a0_lo * m) + F(1, 1 << 64)   # exp(-5m/256) < 2^-64 since 5m/256 > 64
check('5m/256 > 64 (so exp(-5m/256) < 2^-64 because log 2 < 1)', F(5 * m, 256) > 64)
value = 12**7 * (1 + F(1, m))**7 * F0_upper
check('12^7 (1 + 1/m)^7 F_0(m) < 1/4 at m = 100 * 12^7', value < F(1, 4))
print(f'      12^7 (1 + 1/m)^7 F_0(m) <= {float(value):.6f}')

# ------------------------------------------------------------------ 4. the schedule
J_EXT = 4000
h_num, h_den = 11, 10
delta, S, V = D, P, wp
previous_delta = None
gate_ok = scale_ok = s_ok = env_ok = late_ok = window_ok = dilation_ok = True
least_gate = None
late_sum = F(0)
late_first = None
for j in range(J_EXT):
    following = delta + -(-delta // 10)
    gate = F(83 * S - 200 * V - 317 * (delta + following), 200)
    least_gate = gate if least_gate is None else min(least_gate, gate)
    gate_ok &= gate > 8
    # (29): d h^j <= delta_j < (d + 10) h^j and 10 delta - 7d/4 - 10 j <= S <= 10 delta - 7d/4, S >= 33 delta/4.
    scale_ok &= D * h_num**j <= delta * h_den**j < (D + 10) * h_num**j
    scale_ok &= 4 * (10 * delta - 10 * j) - 7 * D <= 4 * S <= 4 * 10 * delta - 7 * D and 4 * S >= 33 * delta
    # Section 14.3: n < S_j + delta_j + delta_(j+1) <= 13 delta_j, and 13 delta_j <= 15 delta_(j-1).
    window_ok &= S + delta + following <= 13 * delta
    if previous_delta is not None:
        dilation_ok &= 13 * delta <= 15 * previous_delta
    if j >= 320:
        s_ok &= 100 * S >= 999 * delta and 10 * V <= delta
        env_ok &= V * V * h_den**j <= 34001**2 * j * h_num**j
        # late terms of (37): sqrt(H_j) (sqrt(2^96 delta^-6) + sqrt(eps(delta))), H_j = (97/128)(2V + 1).
        H = F(97, 128) * (2 * V + 1)
        eps = F(2, 1 << (40 * ceil_log2(delta) // 21))
        term = sqrt_up(H * F(1 << 96, delta**6)) + sqrt_up(H * eps)
        late_sum += term
        if late_first is None:
            late_first = term
    S += delta
    V += width(delta)
    previous_delta = delta
    delta = following
check(f'packing gate (33) > 8 for every 0 <= j < {J_EXT}', gate_ok)
print(f'      least gate {least_gate} = {float(least_gate)}')
check(f'(29) scale and length bounds for every 0 <= j < {J_EXT}', scale_ok)
check(f'Section 14.3: S_j + delta_j + delta_(j+1) <= 13 delta_j and 13 delta_j <= 15 delta_(j-1) for j < {J_EXT}',
      window_ok and dilation_ok)
check(f'S_j >= 9.99 delta_j and V_j <= delta_j/10 for 320 <= j < {J_EXT}', s_ok)
check(f'(36) V_j <= 34001 sqrt(j) h^(j/2) for 320 <= j < {J_EXT}', env_ok)
check(f'late terms of (37) for 320 <= j < {J_EXT} sum below the page tail bound 2^-28', late_sum < F(1, 1 << 28))
print(f'      late terms: first (j = 320) {float(late_first):.3e}, sum over 320 <= j < {J_EXT}: {float(late_sum):.3e}'
      f' (page bound 2^-28 = {2.0**-28:.3e})')

print()
print('FAILURES:', FAILURES if FAILURES else 'none')
raise SystemExit(1 if FAILURES else 0)
