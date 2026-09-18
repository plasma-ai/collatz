"""Attack A5 (part 2): numerical instantiation of (iii)'s existence
clause at J = J1 = 18409 (and a sweep of smaller J), from the exact
untruncated cocycle to level 2*J1 = 36818, m = 3.

Computed exactly (Python ints):
  N(j) and g_j(0) for j <= 2 J1, by the reviewer's own recursion
  (list form; move table from the statement).
Checks at J = J1:
  (a) telescoped death ledger over (J, 2J]:
      N(J)/2^J - N(2J)/2^(2J) == sum_{jump j in (J,2J]} g_(j-1)(0)/2^j
      (exact, common denominator 2^(2J));
  (b) number of jump levels in (J, 2J] is >= 1 and <= J;
  (c) the two inputs instantiated at k = J and k = 2J:
      N(J) * 10^(J-512) >= 19^(J-512)   [L497 floor at k = J]
      N(2J)^65 * (24^24 41^41)^(2J) <= 65^(65*2J)   [L498(b) at k = 2J]
      and N(2J) * 500^(2J) <= 483^(2J) * 2^(2J)... i.e. N(2J)/2^(2J) <= vhat^(2J);
  (d) the forced mass: sum >= (c/2) u^J, exact;
  (e) pigeonhole: max_j g_(j-1)(0)/2^j >= (c/2) u^J / J, exact, and the
      witnessed jump j*;
  (f) the share at j* for E in {2,4,5,6}: Shed_E(j*)/g_(j*-1)(0) <=
      (2den/num)^512 (19/10)^512 J (10num/(19den))^J, exact, using the
      reviewer's truncated DP to level j*; also the intermediate
      S_E(j*-1) <= (2den/num)^512 (num/den)^(j*-1).
  (g) a sweep: for J in a grid below and above J1, whether the
      UNCONDITIONAL telescoped sum already exceeds (c/2) u^J / J * (#jumps)
      (it should, hugely, since the L497 floor is loose), and the actual
      max-term / bound ratio.
Also for the record: the exact position where the actual N(k)/2^k
first drops below c u^k (never, if the floor is right) -- checked for
all k <= 2J1.
"""

import sys
import time
from fractions import Fraction
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from indep import driving_fast, trunc_vectors

J1 = 18409
K = 2 * J1
m = 3
t0 = time.time()
s = driving_fast(m, K)      # s_2 .. s_K
print(f'driving word to {K}: {time.time()-t0:.1f}s', flush=True)

# untruncated cocycle, list form, index = excess
g = [1]
N = [None, 1]           # N[j]
g0 = [None, 1]          # g0[j] = g_j(0)
jump = [None, None]     # jump[j] = s_j for j >= 2
t0 = time.time()
for j in range(2, K + 1):
    sj = s[j - 2]
    if sj == 0:
        g = [g[0]] + [g[e] + g[e - 1] for e in range(1, len(g))] + [g[-1]]
    else:
        g = [g[e] + g[e + 1] for e in range(len(g) - 1)] + [g[-1]]
    N.append(sum(g) if j % 500 == 0 or j in (J1, K) else None)
    g0.append(g[0])
    jump.append(sj)
    if j % 4000 == 0:
        print(f'  level {j}: len {len(g)}, {time.time()-t0:.0f}s', flush=True)
print(f'cocycle to {K}: {time.time()-t0:.0f}s', flush=True)
# recompute N exactly at needed points via ledger from a known point:
# N was stored at multiples of 500 and for j >= J1-1; fill the rest by the
# ledger identity forward from N[1] = 1 (cheap, one int per level)
Nfull = [None, 1]
for j in range(2, K + 1):
    Nfull.append(2 * Nfull[j - 1] - (g0[j - 1] if jump[j] == 1 else 0))
for j in range(2, K + 1):
    if N[j] is not None:
        assert N[j] == Nfull[j], j
print('ledger-propagated N agrees with summed N at all stored levels: True', flush=True)
N = Nfull

c = Fraction(10, 19) ** 512
u = Fraction(19, 20)
vhat = Fraction(483, 500)
R_num, R_den = 65 ** 65, 24 ** 24 * 41 ** 41

def instantiate(J, verbose=True):
    twoJ = 2 * J
    jumps = [j for j in range(J + 1, twoJ + 1) if jump[j] == 1]
    # (a) telescoping, common denominator 2^(2J)
    lhs = N[J] * (1 << (twoJ - J)) - N[twoJ]
    rhs = sum(g0[j - 1] << (twoJ - j) for j in jumps)
    tele = lhs == rhs
    # (b)
    cnt_ok = 1 <= len(jumps) <= J
    # (c) inputs at k = J and k = 2J
    floor_ok = N[J] * 10 ** (J - 512) >= 19 ** (J - 512) if J >= 512 else N[J] >= 1
    l498_ok = N[twoJ] ** 65 * R_den ** twoJ <= R_num ** twoJ
    vhat_ok = N[twoJ] * 500 ** twoJ <= 483 ** twoJ * (1 << twoJ)
    # (d) forced mass, exact
    total = Fraction(rhs, 1 << twoJ)
    forced = (c / 2) * u ** J
    forced_ok = total >= forced
    # (e) pigeonhole
    terms = [(Fraction(g0[j - 1], 1 << j), j) for j in jumps]
    mx, jstar = max(terms)
    bound = forced / J
    pig_ok = mx >= bound
    ratio_log10 = None
    if mx > 0 and bound > 0:
        from math import log10
        # log10 of ratio via bit lengths (approx) -- fine for display
        ratio_log10 = (mx.numerator.bit_length() - mx.denominator.bit_length()
                       - bound.numerator.bit_length() + bound.denominator.bit_length()) * 0.30103
    if verbose:
        print(f'J={J}: #jumps in (J,2J] = {len(jumps)} (1<=#<=J: {cnt_ok}); '
              f'telescoping exact: {tele}; L497 floor at k=J: {floor_ok}; '
              f'L498(b) at k=2J: {l498_ok}; N(2J)/2^2J <= vhat^2J: {vhat_ok}; '
              f'sum >= (c/2)u^J: {forced_ok}; max term >= (c/2)u^J/J: {pig_ok} '
              f'at j* = {jstar} (log10 margin ~ {ratio_log10:.0f})', flush=True)
    return tele and cnt_ok and floor_ok and l498_ok and vhat_ok and forced_ok and pig_ok, jstar

ok_all, jstar = instantiate(J1)
# (f) shares at j* for the certified set
CERT = {2: (7, 4), 4: (28, 15), 5: (17, 9), 6: (243, 128)}
for E, (num, den) in CERT.items():
    vecs = trunc_vectors(m, jstar, E)
    S_prev = sum(vecs[jstar - 2])          # S_E(j*-1)
    shed = vecs[jstar - 2][0]              # Shed_E(j*) = g^E_(j*-1)(0)
    ii_upper = (Fraction(S_prev) <= Fraction(2 * den, num) ** 512 * Fraction(num, den) ** (jstar - 1))
    share = Fraction(shed, g0[jstar - 1])
    share_bound = (Fraction(2 * den, num) ** 512 * Fraction(19, 10) ** 512 * J1
                   * Fraction(10 * num, 19 * den) ** J1)
    share_ok = share <= share_bound
    # log10 of share (display)
    from math import log10
    sh_log = (share.numerator.bit_length() - share.denominator.bit_length()) * 0.30103
    sb_log = (share_bound.numerator.bit_length() - share_bound.denominator.bit_length()) * 0.30103
    print(f'  E={E} (num/den={num}/{den}): S_E(j*-1) <= (2den/num)^512 (num/den)^(j*-1): {ii_upper}; '
          f'share Shed_E(j*)/g_(j*-1)(0) ~ 10^{sh_log:.0f} <= bound ~ 10^{sb_log:.0f}: {share_ok}', flush=True)
    ok_all &= ii_upper and share_ok
# (g) sweep of J values (the conditional statement is for J >= J1 only;
# below J1 the unconditional instance may still hold because the floor
# input is loose -- reported for information, not as a claim surface)
for J in (600, 2000, 5000, 9000, 12000, 15000, 18000, 18408):
    ok, _ = instantiate(J)
# the floor input at every k <= 2J1 (instantiating L497(iii) as data)
bad = [k for k in range(512, K + 1) if not (N[k] * 10 ** (k - 512) >= 19 ** (k - 512))]
print(f'L497 floor N(k) >= (19/10)^(k-512) holds at every 512 <= k <= {K}: {not bad}'
      + (f' (first failure {bad[0]})' if bad else ''), flush=True)
bad2 = [k for k in range(1, K + 1, 97) if not (N[k] ** 65 * R_den ** k <= R_num ** k)]
print(f'L498(b) N(k)^65 <= R^k holds at sampled k (step 97) <= {K}: {not bad2}', flush=True)
print('ALL OK' if ok_all else 'SOME CHECK FAILED')
