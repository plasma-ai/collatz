"""Machine evidence for L102 (KL-profile transport; the exponent-complete wall).

Re-verifies, in exact integer arithmetic:

  1. The exact affine forms of the order isomorphisms:
     phi_G(n) = 2mn - (2m - 1) (n odd) / 2mn - (4m - 2) (n even) and
     phi_F(n) = 4mQ + i + 2 for n = (4m - 2)Q + i, against their
     definitions, for m in {3, 4, 5, 10, 101} over an n-range.
  2. The two-sided bounds: 2m(n - 2) + 2 <= phi_G(n) < 2mn (both ends
     attained -- negative controls: the upper bound is never attained,
     the lower is) and lam n <= phi_F(n) < lam n + 2 <= (lam + 2) n in
     cleared-denominator form, lam = 2m/(2m - 1).
  3. Track structure: phi_G and phi_F are strictly increasing and
     their images partition an initial segment of Z+.
  4. The ratio floors of the theorem: G-track small-q cases
     phi_G(1) = 1, phi_G(2) = 2 (ratio exactly 1/(2m)) and
     3 phi_G(q) > 2mq for q >= 3 (ratio > 1/3); F-track
     3 (2m - 1) phi_F(q) > (6m - 2) q (ratio > 1/3), all q.
  5. A finite transport instance (Part 2's mechanism): the
     depth-capped genuine C-tree above root q = 5, pushed through
     phi_G at m = 3, satisfies the pointwise pushforward inequality
     #(phi_G(P) cap [1, x]) >= #(P cap [1, x/6]) on a dense x-grid.
  6. The Corollary 3 constant brackets by the integer-power scheme:
     17/10000 < c_* 6^(-27/64) < 18/10000, compared as 64th powers in
     explicit integers (c_* the exact rational of L52).

Deterministic; no randomness, no floats. Runtime: well under a second
in quick mode (n-range 2 x 10^3, BFS cap 10^4), about ten seconds in
full mode (n-range 10^5, BFS cap 10^6).
"""

import pathlib
import sys

from tools import Checker, evidence_parser

arguments = evidence_parser('Verify L102: transport certificates and brackets.').parse_args()
checker = Checker()

N_RANGE = 2 * 10**3 if arguments.quick else 10**5
BFS_CAP = 10**4 if arguments.quick else 10**6
M_VALUES = (3, 4, 5, 10, 101)


def phi_g(n, m):
    """Order isomorphism Z+ -> U_G: pairs (2j-1, 2j) -> (4m(j-1)+1, 4m(j-1)+2)."""
    j = (n + 1) // 2
    return 4 * m * (j - 1) + (1 if n % 2 == 1 else 2)


def phi_f(n, m):
    """Order isomorphism Z+ -> U_F: n = (4m-2)Q + i, i in [1, 4m-2] -> 4mQ + i + 2."""
    q_blk, i = divmod(n - 1, 4 * m - 2)
    return 4 * m * q_blk + (i + 1) + 2


# --- 1. exact affine forms ------------------------------------------------

checker.check(f'1. phi_G(n) = 2mn - (2m-1) (n odd) / 2mn - (4m-2) (n even), '
              f'm in {M_VALUES}, n <= {N_RANGE}',
              all(phi_g(n, m) == (2 * m * n - (2 * m - 1) if n % 2 == 1
                                  else 2 * m * n - (4 * m - 2))
                  for m in M_VALUES for n in range(1, N_RANGE + 1)))
checker.check(f'1. phi_F block form matches the affine form '
              f'(2m-1) phi_F(n) = 2mn + (2m-1)(2 - i) + (i)(0) checked as '
              f'offset in [0, 2): 0 <= phi_F(n) - lam n < 2 cleared',
              all(0 <= (2 * m - 1) * phi_f(n, m) - 2 * m * n < 2 * (2 * m - 1)
                  for m in M_VALUES for n in range(1, N_RANGE + 1)))

# --- 2. two-sided bounds with negative controls -----------------------------

checker.check(f'2. 2m(n-2) + 2 <= phi_G(n) < 2mn, all m in {M_VALUES}, n <= {N_RANGE}',
              all(2 * m * (n - 2) + 2 <= phi_g(n, m) < 2 * m * n
                  for m in M_VALUES for n in range(1, N_RANGE + 1)))
checker.check('2. negative control: the lower bound is attained (every even n), '
              'the upper never',
              all(phi_g(n, 3) == 6 * (n - 2) + 2 for n in range(2, 100, 2))
              and all(phi_g(n, 3) != 6 * n for n in range(1, 100)))
checker.check(f'2. lam n <= phi_F(n) < lam n + 2 <= (lam + 2) n cleared by (2m-1), '
              f'all m in {M_VALUES}, n <= {N_RANGE}',
              all(2 * m * n <= (2 * m - 1) * phi_f(n, m)
                  and (2 * m - 1) * phi_f(n, m) < 2 * m * n + 2 * (2 * m - 1)
                  and 2 * m * n + 2 * (2 * m - 1) <= (6 * m - 2) * n or n < 1
                  for m in M_VALUES for n in range(1, N_RANGE + 1)))

# --- 3. track structure ------------------------------------------------------

for m in (3, 5):
    g_img = {phi_g(n, m) for n in range(1, N_RANGE + 1)}
    f_img = {phi_f(n, m) for n in range(1, N_RANGE + 1)}
    top = min(max(g_img), max(f_img))
    checker.check(f'3. m = {m}: images of phi_G and phi_F are disjoint and '
                  f'partition [1, {top}]',
                  not (g_img & f_img)
                  and set(range(1, top + 1)) <= (g_img | f_img))
    checker.check(f'3. m = {m}: both isomorphisms strictly increasing on [1, {N_RANGE}]',
                  all(phi_g(n, m) < phi_g(n + 1, m) for n in range(1, N_RANGE))
                  and all(phi_f(n, m) < phi_f(n + 1, m) for n in range(1, N_RANGE)))

# --- 4. ratio floors ----------------------------------------------------------

checker.check('4. G-track small q: phi_G(1) = 1 and phi_G(2) = 2 for every m '
              f'in {M_VALUES} (ratio exactly 1/(2m))',
              all(phi_g(1, m) == 1 and phi_g(2, m) == 2 for m in M_VALUES))
checker.check(f'4. G-track q >= 3: 3 phi_G(q) > 2mq (ratio > 1/3), m in {M_VALUES}',
              all(3 * phi_g(q, m) > 2 * m * q
                  for m in M_VALUES for q in range(3, N_RANGE + 1)))
checker.check('4. q >= 3 arithmetic: 1 - 2/q >= 1/3, i.e. 2q >= 6',
              all(2 * q >= 6 for q in range(3, 100)))
checker.check(f'4. F-track all q: 3 (2m-1) phi_F(q) > (6m-2) q (ratio > 1/3), '
              f'm in {M_VALUES}',
              all(3 * (2 * m - 1) * phi_f(q, m) > (6 * m - 2) * q
                  for m in M_VALUES for q in range(1, N_RANGE + 1)))

# --- 5. finite transport instance ---------------------------------------------

def pred_c(root, cap):
    """Depth-unbounded, value-capped backward orbit of the charter map C."""
    seen = {root}
    frontier = [root]
    while frontier:
        nxt = []
        for v in frontier:
            children = [2 * v]
            if v % 3 == 1 and (v - 1) // 3 % 2 == 1 and (v - 1) // 3 >= 1:
                children.append((v - 1) // 3)
            for child in children:
                if child <= cap and child not in seen:
                    seen.add(child)
                    nxt.append(child)
        frontier = nxt
    return seen


P = pred_c(5, BFS_CAP)
M3 = 3
image = sorted(phi_g(n, M3) for n in P)
source = sorted(P)
grid = list(range(phi_g(5, M3), 6 * BFS_CAP, max(1, 6 * BFS_CAP // 500)))
checker.check(f'5. transport instance: #(phi_G(P) cap [1, x]) >= #(P cap [1, x/6]) '
              f'for P = Pred_C(5) capped at {BFS_CAP}, m = 3, {len(grid)} grid points',
              all(sum(1 for y in image if y <= x)
                  >= sum(1 for n in source if 6 * n <= x) for x in grid))
checker.check('5. root membership (k = 0): 5 in P and phi_G(5) in phi_G(P)',
              5 in P and phi_g(5, M3) in set(image))

# --- 6. Corollary 3 constant brackets -------------------------------------------

C_NUM = 8095023335726428583502783
C_DEN = 2166063406385685928716795904
# provenance pin: the local transcription must equal L52's filed constant
# digit-for-digit (the brackets alone tolerate ~1e-4, far above 1 ulp)
_l52 = (pathlib.Path(__file__).resolve().parents[3]
        / 'b1/L52_predecessor_floor_sharpened/_index.md').read_text()
checker.check('6. provenance: c_* == the constant on the filed L52 statement',
              f'c_* = {C_NUM}/{C_DEN}' in _l52)
checker.check('6. 17/10000 < c_* 6^(-27/64): 17^64 d^64 6^27 < n^64 10^256',
              17**64 * C_DEN**64 * 6**27 < C_NUM**64 * 10**256)
checker.check('6. c_* 6^(-27/64) < 18/10000: n^64 10^256 < 18^64 d^64 6^27',
              C_NUM**64 * 10**256 < 18**64 * C_DEN**64 * 6**27)
checker.check('6. sanity: c_* < 1 as a rational', C_NUM < C_DEN)

sys.exit(checker.finish())
