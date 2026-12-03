"""Exact small-depth model of the offset law and of the joint (total, offset) information.

Reviewer's own program; it imports nothing from the frozen evidence.

Part A computes the stationary densities rho_n on G_n = Z/3^n exactly, for
n <= 7, by the backward Markov recursion with the gap summed in closed form
over each residue class modulo the period 2*3^(n-1) of 2 modulo 3^n:

    rho_n(y) = sum_c 3 * 2^(P-c)/(2^P - 1) * rho_(n-1)((2^c y - 1)/3),

over 1 <= c <= P with 2^c y = 1 mod 3.  It then brackets J_n with integer
floors and ceilings at scale 2^-200 and compares with the first lines of the
frozen kernel record (which uses a forward fixed-point recursion with a
truncated gap and explicit error units; the two routes share no step).

Part B computes, for words of n <= 6 fair letters and totals s <= 64, the
exact number of compositions of s with each offset residue modulo 3^6, and
from it J*_h(n) = sum_s P(L_n = s) J_h(Y_n | L_n = s) exactly up to the
explicit tail 2 P(L_n > 64).  Note k_bar_(r,h) = J*_h(r)/2.  It tests the
information rules (3), (72) and (73), and J*_h(n) <= F_h = J*_h(h).

Part C checks the transfer convention of Section 7, rho_Q = sum over all
words w of length d of T_(w,Q) rho_(Q-d), at Q = 4 and d = 1, 2, 3, with
the infinite word family grouped by gap residues and exact geometric weights.
"""

from fractions import Fraction as F
from math import comb

import numpy as np

FAILURES = []


def check(label, condition):
    print(('ok    ' if condition else 'FAIL  ') + label)
    if not condition:
        FAILURES.append(label)


# ---------------------------------------------------------------- Part A
LEVELS = 7
numerators = [[1]]   # numerators[n][y], common denominator denominators[n]
denominators = [1]
for n in range(1, LEVELS + 1):
    modulus = 3**n
    coarse = 3**(n - 1)
    period = 2 * 3**(n - 1)
    previous = numerators[-1]
    row = [0] * modulus
    for y in range(modulus):
        if y % 3 == 0:
            continue
        total = 0
        value = y
        for c in range(1, period + 1):
            value = value * 2 % modulus          # 2^c y mod 3^n
            if value % 3 != 1:
                continue
            x = (value - 1) // 3 % coarse
            total += (1 << (period - c)) * previous[x]
        row[y] = 3 * total
    numerators.append(row)
    denominators.append(denominators[-1] * ((1 << period) - 1))
    check(f'level {n}: densities average to one', sum(row) == denominators[-1] * modulus)

SCALE_BITS = 200
J_bracket = {}
for n in range(1, LEVELS + 1):
    coarse = 3**(n - 1)
    fine, fine_den = numerators[n], denominators[n]
    parent, parent_den = numerators[n - 1], denominators[n - 1]
    lower = upper = 0
    for p in range(coarse):
        if parent[p] == 0:
            continue
        children = sum(fine[p + k * coarse]**2 for k in range(3))
        num = children * parent_den << SCALE_BITS
        den = fine_den**2 * parent[p] * 3**n
        lower += num // den
        upper += -(-num // den)
    J_bracket[n] = (F(lower, 1 << SCALE_BITS) - 1, F(upper, 1 << SCALE_BITS) - 1)


def exact_J(n):
    coarse = 3**(n - 1)
    total = F(0)
    for p in range(coarse):
        if numerators[n - 1][p] == 0:
            continue
        rho_p = F(numerators[n - 1][p], denominators[n - 1])
        for k in range(3):
            rho_y = F(numerators[n][p + k * coarse], denominators[n])
            total += rho_y**2 / rho_p
    return total / 3**n - 1


check('J_1 = 2/3 exactly', exact_J(1) == F(2, 3))
check('J_2 = 2/7 exactly', exact_J(2) == F(2, 7))
print('      J_3 exact =', float(exact_J(3)))

KERNEL = {   # first lines of the frozen record small_digit_information_results_17.txt
    1: F(562949953421699, 844424930131968),
    2: F(723792797258115, 2533274790395904),
    3: F(1572495238309246, 7599824371187712),
    4: F(3550821385122489, 22799473113563136),
    5: F(8277615440901256, 68398419340689408),
    6: F(20036572325923895, 205195258022068224),
    7: F(49487298073040776, 615585774066204672),
}
P_TABLE = {3: 9, 4: 12, 5: 16, 6: 20, 7: 24}
for n in range(1, LEVELS + 1):
    lo, hi = J_bracket[n]
    print(f'      J_{n} in [{float(lo):.15f}, {float(hi):.15f}]  kernel upper {float(KERNEL[n]):.15f}'
          f'  kernel slack {float(KERNEL[n] - hi):.3e}')
    check(f'kernel enclosure is sound at level {n}: J_{n} <= kernel upper bound', hi <= KERNEL[n])
    if n in P_TABLE:
        check(f'J_{n} < 2/{P_TABLE[n]}', hi < F(2, P_TABLE[n]))
for n in range(1, LEVELS):
    check(f'monotonicity J_{n + 1} <= J_{n}', J_bracket[n + 1][1] <= J_bracket[n][0])

# ---------------------------------------------------------------- Part B
H = 6
S_MAX = 64
MODULUS = 3**H
inverse_two = (MODULUS + 1) // 2
inv2_power = [pow(inverse_two, s, MODULUS) for s in range(S_MAX + 1)]
counts = [np.zeros((S_MAX + 1, MODULUS), dtype=np.int64)]
counts[0][0, 0] = 1
for i in range(1, H + 1):
    old = counts[-1]
    cumulative = np.cumsum(old, axis=0)          # cumulative[T] = sum_{t <= T} old[t]
    new = np.zeros_like(old)
    for T in range(1, S_MAX + 1):
        shift = 3**(i - 1) * inv2_power[T] % MODULUS
        new[T] = np.roll(cumulative[T - 1], shift)
    counts.append(new)
for n in range(1, H + 1):
    check(f'composition counts for n = {n} letters', all(int(counts[n][s].sum()) == (comb(s - 1, n - 1) if s >= n else 0)
                                                        for s in range(S_MAX + 1)))


def tail_probability(n):
    return 1 - sum((F(comb(s - 1, n - 1), 1 << s) for s in range(n, S_MAX + 1)), F(0))


def J_star(h, n):
    """Bracket of J*_h(n), the chi-square information of digit h given (L_n, digits < h)."""
    total = F(0)
    for s in range(n, S_MAX + 1):
        fine = counts[n][s].reshape(-1, 3**h).sum(axis=0)
        coarse = fine.reshape(3, 3**(h - 1)).sum(axis=0)
        part = F(0)
        for p in range(3**(h - 1)):
            cp = int(coarse[p])
            if cp == 0:
                continue
            part += F(sum(int(fine[p + k * 3**(h - 1)])**2 for k in range(3)), cp)
        total += (3 * part - comb(s - 1, n - 1)) / F(1 << s)
    return total, total + 2 * tail_probability(n)


Jstar = {(h, n): J_star(h, n) for h in range(1, H + 1) for n in range(1, H + 1)}
for h in range(1, H + 1):
    print(f'      F_{h} = J*_{h}({h}) in [{float(Jstar[h, h][0]):.12f}, {float(Jstar[h, h][1]):.12f}]')
check('0 <= J*_h(n) <= 2 for all h, n <= 6', all(0 <= lo and hi <= 2 for lo, hi in Jstar.values()))


def compare(cases, label):
    """Each case is (key, left bracket, right bracket) for a claimed inequality left <= right.

    A case is certified when left_upper <= right_lower, refuted when
    left_lower > right_upper, and otherwise lies within the truncation tail.
    """
    certified = refuted = 0
    within = []
    for key, (left_lo, left_hi), (right_lo, right_hi) in cases:
        if left_hi <= right_lo:
            certified += 1
        elif left_lo > right_hi:
            refuted += 1
            print('      REFUTED', key, float(left_lo), float(right_hi))
        else:
            within.append((key, float(left_hi - right_lo)))
    print(f'      {label}: {certified} certified, {len(within)} within the truncation tail, {refuted} refuted')
    if within:
        print('      cases within the tail (key, width):', within[:6], '...' if len(within) > 6 else '')
    check(label + ': no case refuted, every undecided case within the 2 P(L > 64) tail',
          refuted == 0 and all(width < 1e-9 for _, width in within))


compare([((h, n), Jstar[h + 1, n + 1], Jstar[h, n]) for h in range(1, H) for n in range(1, H)],
        '(72) J*_(h+1)(n+1) <= J*_h(n), 1 <= h, n <= 5')
check('F_(h+1) <= F_h for h <= 5 (certified strictly)', all(Jstar[h + 1, h + 1][1] <= Jstar[h, h][0] for h in range(1, H)))
compare([((h, n), Jstar[h, n], Jstar[h, h]) for h in range(1, H + 1) for n in range(h, H + 1)],
        'J*_h(n) <= F_h for h <= n <= 6')
cases_73 = []
for h in range(2, H + 1):
    for r in range(1, h):
        for n in range(r + 1, H + 1):
            right_lo = Jstar[h, r][0] * Jstar[h - r, n - r][0] / 2
            right_hi = Jstar[h, r][1] * Jstar[h - r, n - r][1] / 2
            cases_73.append(((h, r, n), Jstar[h, n], (right_lo, right_hi)))
compare(cases_73, f'(73) J*_h(n) <= (J*_h(r)/2) J*_(h-r)(n-r), 1 <= r < h <= 6, r < n <= 6 ({len(cases_73)} cases)')
strict_73 = [(key, float(right[0] - left[1])) for key, left, right in cases_73 if key[2] == key[0]]
print('      (73) with n = h (the form used for F): least certified margin', min(m for _, m in strict_73))
stationary_cases = [(h, r) for h in range(2, H + 1) for r in range(1, h)]
check('(3) J_h(mu) <= k_bar_(r,h) J_(h-r)(mu) with k_bar = J*_h(r)/2, all 1 <= r < h <= 6',
      all(J_bracket[h][1] <= Jstar[h, r][0] / 2 * J_bracket[h - r][0] for h, r in stationary_cases))
check('k_bar_(1,h) = 1 (a one-letter offset is determined by its total)',
      all(abs(Jstar[h, 1][0] / 2 - 1) < F(1, 10**12) for h in range(1, H + 1)))

# ---------------------------------------------------------------- Part C
Q = 4
for d in (1, 2, 3):
    period = 2 * 3**(Q - 1)
    modulus = 3**Q
    small = 3**(Q - d)
    rho_small = [F(numerators[Q - d][z], denominators[Q - d]) for z in range(small)]
    target = [F(numerators[Q][yv], denominators[Q]) for yv in range(modulus)]
    built = [F(0)] * modulus
    geometric = F(1, (1 << period) - 1)        # sum_k 2^-(c + k P) = 2^(P-c)/(2^P - 1)

    def walk(depth, total_residue, offset, weight):
        if depth == d:
            # sigma_w(z) = 3^d 2^-deg z + off(w); the weight wt(w) = 3^d 2^-deg w is
            # already summed over the residue class inside `weight`.
            unit = pow(2, -total_residue, modulus)
            for z in range(small):
                built[(3**d * unit * z + offset) % modulus] += 3**d * weight * rho_small[z]
            return
        for c in range(1, period + 1):
            total = total_residue + c
            term = 3**depth * pow(2, -total, modulus)
            walk(depth + 1, total % period, (offset + term) % modulus, weight * (1 << (period - c)) * geometric)

    walk(0, 0, 0, F(1))
    check(f'(25) at Q = {Q}, d = {d}: sum over all length-{d} words of T_(w,Q) rho_(Q-d) equals rho_Q exactly',
          built == target)

print()
print('FAILURES:', FAILURES if FAILURES else 'none')
raise SystemExit(1 if FAILURES else 0)
