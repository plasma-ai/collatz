"""Independent re-implementation, from the page text, of the information profile of Sections 5-6 and of (37).

Reviewer's own program; it imports nothing from the frozen evidence.

The profile follows the rule stated in Section 5 ("The finite harmonic
profile") with the rows (13)-(15) of Section 5 and (18)-(20) of Section 6.
The startup sum (37) follows Section 8.1-8.3.  Rounding differs from the
frozen certificate: information tails are rounded up at 2^-400, square roots
up (and, for the diagnostic bracket, down) at 2^-100.

Variants (first argument):
  spec          the page's rule: kernel bootstrap for 3 <= h <= 17, old row and shifts s = 0..8;
  no-bootstrap  the same without the kernel values for 3 <= h <= 17 (J_1, J_2 kept);
  bootstrap-K   the same with the kernel values only for 3 <= h <= K;
  old-row       Section 5's row only (no continuous reference).
"""

import sys
from bisect import bisect_right
from fractions import Fraction as F
from math import isqrt

VARIANT = sys.argv[1] if len(sys.argv) > 1 else 'spec'
assert VARIANT in ('spec', 'no-bootstrap', 'old-row') or VARIANT.startswith('bootstrap-')

HORIZON = 1 << 30
COEFFICIENT = 6 * (1 << 96)
KERNEL_RECORD = {   # the frozen kernel's printed upper bounds J_h <= num/den, levels 3..17
    3: (1572495238309246, 7599824371187712), 4: (3550821385122489, 22799473113563136),
    5: (8277615440901256, 68398419340689408), 6: (20036572325923895, 205195258022068224),
    7: (49487298073040776, 615585774066204672), 8: (124707082654938696, 1846757322198614016),
    9: (318036279911380156, 5540271966595842048), 10: (820111763609092131, 16620815899787526144),
    11: (2129014714554585924, 49862447699362578432), 12: (5561627158041583320, 149587343098087735296),
    13: (14598342848427841193, 448762029294263205888), 14: (38496256609490621131, 1346286087882789617664),
    15: (101923101138673044162, 4038858263648368852992), 16: (270804108711791536535, 12116574790945106558976),
    17: (721826295116164556505, 36349724372835319676928),
}
PAGE_TABLE = {3: 9, 4: 12, 5: 16, 6: 20, 7: 24, 8: 29, 9: 34, 10: 40, 11: 46, 12: 53, 13: 61, 14: 69, 15: 79,
              16: 89, 17: 100}
assert all(PAGE_TABLE[h] * num < 2 * den for h, (num, den) in KERNEL_RECORD.items()), 'page table vs kernel record'
if VARIANT == 'no-bootstrap':
    BOOTSTRAP = {}
elif VARIANT.startswith('bootstrap-'):
    BOOTSTRAP = {h: p for h, p in PAGE_TABLE.items() if h <= int(VARIANT.split('-')[1])}
else:
    BOOTSTRAP = PAGE_TABLE


def ceil_log2(h):
    return (h - 1).bit_length()


def row_value(r, m, S, numerator, denominator, z):
    """floor(S / B) for B = numerator/denominator + 2^-b min(m, 1 + 80000 r/(317 z))."""
    b = min(128, z * z // (112000 * r))
    tail = F(317 * z + 80000 * r, 317 * z)
    if tail > m:
        tail = F(m)
    B = F(numerator, denominator) + tail / (1 << b)
    return (S / B).__floor__()


# ------------------------------------------------------------- the profile
starts, values = [1, 2], [3, 7]          # J_1 <= 2/3, J_2 <= 2/7
before = [0, 3]                          # before[i] = sum of p(s) over s < starts[i]
rows = 0
largest = (F(0), None)
h = 3
while h < HORIZON:
    c = ceil_log2(h)
    best = max(values[-1], BOOTSTRAP.get(h, 0))
    for a in range(793, 901):
        r = a * h // 1000
        if r <= 0:
            continue
        assert 10 * r <= 9 * h
        m = h - r
        i = bisect_right(starts, m) - 1
        S = before[i] + (m - starts[i] + 1) * values[i]       # S = 2 sum_{s<=m} 1/U_s
        candidates = [(7 * c + 128, 18, 400 * r - 317 * h)]   # Section 5, (15)
        if VARIANT != 'old-row':
            for s in range(9):
                if (1 << r) >= 3**s:                          # hypothesis 2^r >= 3^s of Proposition 6.2
                    p3 = 3**s
                    candidates.append(((350 * c + 4739) * 19 * p3 + 12000, 900 * 19 * p3, 400 * r - 317 * (h + s)))
        for numerator, denominator, z in candidates:
            if z <= 0:
                continue
            rows += 1
            best = max(best, row_value(r, m, S, numerator, denominator, z))
    before.append(before[-1] + (h - starts[-1]) * values[-1])
    starts.append(h)
    values.append(best)
    following = min(HORIZON, -(-101 * h // 100))
    ratio = F(2 * following**7, best * COEFFICIENT)
    if ratio > largest[0]:
        largest = (ratio, (h, following))
    h = following
assert F(2, 3) * 2**7 < COEFFICIENT and F(2, 7) * 3**7 < COEFFICIENT

print(f'variant {VARIANT}: {len(starts) - 2} bins from h = 3, {rows} row computations,'
      f' largest ratio to 6*2^96 {float(largest[0]):.9f} in {largest[1]}')
# The induction beyond 2^30 is independent of the coefficient, so an envelope that fails at 6*2^96
# is replaced by the smallest integer multiple of 2^96 that it does satisfy.
multiple = 1 if largest[0] < 1 else (largest[0] * 6).__floor__() + 1
envelope_ok = largest[0] < 1
print(f'envelope J_h <= 6*2^96 h^-7 below 2^30: {envelope_ok}; tail coefficient used: {multiple}*2^96 m^-6'
      if not envelope_ok else 'envelope J_h <= 6*2^96 h^-7 below 2^30: True')

# ------------------------------------------------------------- the startup sum (37)
E_BITS = 400
tail_from_horizon = -(-(multiple << 96 << E_BITS) // (HORIZON - 1)**6)
suffix = [0] * (len(starts) + 1)          # suffix[i]: sum over bins i.. of their full length times 2/p, scaled
suffix[-1] = tail_from_horizon
for i in range(len(starts) - 1, -1, -1):
    end = starts[i + 1] if i + 1 < len(starts) else HORIZON
    suffix[i] = suffix[i + 1] + -(-(2 * (end - starts[i]) << E_BITS) // values[i])


def information_tail(m):
    """Upper bound on E(m) = sum_{s >= m+1} J_s, scaled by 2^E_BITS."""
    if m + 1 >= HORIZON:
        return -(-(multiple << 96 << E_BITS) // m**6)
    i = bisect_right(starts, m + 1) - 1
    end = starts[i + 1] if i + 1 < len(starts) else HORIZON
    return suffix[i + 1] + -(-(2 * (end - m - 1) << E_BITS) // values[i])


def width(z):
    n = 16 * z * ceil_log2(z)
    root = isqrt(n)
    return root + (root * root < n)


def rejection(z):
    return F(2, 1 << (40 * ceil_log2(z) // 21))


ROOT_BITS = 100


def sqrt_bracket(x):
    """Floor and ceiling of sqrt(x) at 2^-ROOT_BITS for a nonnegative Fraction x."""
    scaled = x * (1 << (2 * ROOT_BITS))
    low = isqrt(scaled.numerator // scaled.denominator)
    high_square = -(-scaled.numerator // scaled.denominator)
    high = isqrt(high_square)
    high += high * high < high_square
    return F(low, 1 << ROOT_BITS), F(high, 1 << ROOT_BITS)


D = 385000
P = 33 * D // 4
delta, S_j, V_j = D, P, width(P)
mixing = [F(0), F(0)]
reject = [F(0), F(0)]
least_gate = None
for j in range(320):
    following = delta + -(-delta // 10)
    gate = F(83, 200) * S_j - V_j - F(317, 200) * (delta + following)
    least_gate = gate if least_gate is None else min(least_gate, gate)
    H_j = F(97, 128) * (2 * V_j + 1)
    lo, hi = sqrt_bracket(H_j * F(information_tail(delta), 1 << E_BITS))
    mixing[0] += lo
    mixing[1] += hi
    lo, hi = sqrt_bracket(H_j * rejection(delta))
    reject[0] += lo
    reject[1] += hi
    S_j += delta
    V_j += width(delta)
    delta = following

# The late tail of Section 8.3 for j >= 320, recomputed: first terms 2 j^(1/4) h^(-11j/4) and
# 2^-8 j^(1/4) h^(-7j/10) at j = 320 with j^(1/4) < 43/10, geometric ratios 4/5 and 19/20.
growth = F(11, 10)
assert F(43, 10)**4 > 320
assert F(97, 128) * (2 * 34001 + 1) < 2**16
assert V_j**2 <= 34001**2 * 320 * growth**320 and S_j >= F(999, 100) * delta and 10 * V_j <= delta
assert F(321, 320) < F(4, 5)**4 * growth**11 and F(321, 320)**5 < F(19, 20)**20 * growth**14   # ratios, all j >= 320
assert D**6 > 2**110 and D**19 > 2**340
late = 5 * 2 * multiple * F(43, 10) * growth**-880 + 20 * F(1, 256) * F(43, 10) * growth**-224
total_upper = mixing[1] + reject[1] + late
print(f'least packing gate for j < 320: {least_gate} = {float(least_gate)}')
print(f'mixing sum in [{float(mixing[0]):.15f}, {float(mixing[1]):.15f}]')
print(f'rejection sum in [{float(reject[0]):.15f}, {float(reject[1]):.15f}]')
print(f'late tail (j >= 320) at most {float(late):.3e}')
print(f'(37) total at most {float(total_upper):.15f}; margin below 13/10: {float(F(13, 10) - total_upper):.6f}')
initial = F(580942593925936926324790140478170, 1 << 108) - F(1, 1 << 18)
print(f'root floor 4/3 - 13/10 = {float(F(4, 3) - F(13, 10)):.6f}; initial mean {float(initial):.10f} vs (4/3)^2 = {16 / 9:.10f}')
if VARIANT == 'spec':
    page_mix, page_rej = F('1.263877624803113'), F('0.035401088729648')
    print('page decimal for mixing is an upper bound of the bracket:', page_mix >= mixing[1],
          '| lies inside the bracket rounded to 15 places:', abs(float(page_mix - mixing[0])) < 1e-15)
    print('page decimal for rejection is an upper bound of the bracket:', page_rej >= reject[1])
verdict = total_upper < F(13, 10) and least_gate > 8 and (envelope_ok or VARIANT != 'spec')
print(('ok    ' if verdict else 'FAIL  ') + f'variant {VARIANT}: gate > 8 for j < 320 and (37) < 13/10'
      + ('' if envelope_ok else f' (with the weaker envelope {multiple}*2^96 m^-6 beyond 2^30)'))
raise SystemExit(0 if verdict else 1)
