#!/usr/bin/env python3
"""Evidence for L393 (exact factorization + fake-DIV emptiness + Z_2 fence).

What this checks
----------------
1. The ledger identities behind (b), exactly (Fractions): along
   reference orbits (seeds 27, 703, 26623, 2^20 - 1, run to 1),
   at every odd index p: x_p = y_p R_p with y_p = x_0 P_p
   (the L325(c) transfer), and the tame-value bound
   x_p <= x_0 P_p 2^W at every W-tame index (W = 0..8) -- the
   emptiness mechanism (tame values distinct and bounded when the
   reciprocal sum is banked) verified pointwise with no logs.
2. The dip-cost chain, exactly: at every W-tame index p with
   x_p >= 2^d (d = bit length - 1), P_p >= 2^{d-W}/x_0 as exact
   rationals -- the algebraic core of the quantified dip cost
   (the ln form follows by monotonicity of ln, not re-verified).
3. The Z_2 fence's machine core: the all-odd parity word is
   never-tame at every checked depth ((3/2)^k > 2^W fails only at
   k <= W/log2(3/2), checked exactly as 3^k vs 2^{k+W}); for
   N = 8..200 (step 8), the unique residue class mod 2^N realizing
   its length-N prefix exists (Terras bijection, constructed by
   lifting), is realized by a GENUINE integer orbit (the smallest
   positive representative's T-orbit executes the prefix), and the
   classes NEST (C_{N+8} == C_N mod 2^N) -- the 2-adic limit point
   witnessed to depth 200.
4. Distinctness guard: reference orbits' odd values are pairwise
   distinct up to entry into the terminal cycle at 1 (the
   distinct-values hypothesis of the emptiness argument is real on
   the scanned data).

Exact integer/Fraction arithmetic in every verdict path; no floats.
Deterministic. Exit 0 iff all checks pass.

Runtime: ~1 s (--quick and full identical; the cost is the N = 200
Terras lift's big-integer orbit).
"""

import sys
from fractions import Fraction

from tools import Checker, evidence_parser, syr_step

REFERENCE_SEEDS = [27, 703, 26623, 2**20 - 1]

arguments = evidence_parser(
    "Verify L393: the ledger transfer and tame-value bound behind "
    "the fake-DIV emptiness, the exact dip-cost chain, and the "
    "Terras-lifting realizability fence (nested classes to 2-adic "
    "depth 200) behind the V1 provability gap."
).parse_args()
checker = Checker()


def odd_points(seed):
    """Odd points of the T-orbit from odd seed, stopping at 1."""
    points = [seed]
    x = seed
    while x != 1:
        x, _ = syr_step(x)
        points.append(x)
    return points


# ---- 1 + 2. ledger identities, tame-value bound, dip cost --------------------
transfer_ok = True
tame_bound_ok = True
dip_ok = True
distinct_ok = True
for seed in REFERENCE_SEEDS:
    points = odd_points(seed)
    distinct_ok &= len(set(points)) == len(points)
    e_p = 0
    p_prod = Fraction(1)
    three_p = 1
    for p, x in enumerate(points):
        r_p = Fraction(three_p, 1 << e_p)
        y_p = Fraction(x) / r_p
        if y_p != seed * p_prod:
            transfer_ok = False
        for w in range(0, 9):
            if r_p <= 1 << w:  # W-tame index
                if Fraction(x) > seed * p_prod * (1 << w):
                    tame_bound_ok = False
                d = x.bit_length() - 1
                if p_prod < Fraction(1 << max(d - w, 0), seed):
                    dip_ok = False
        if x == 1:
            break
        p_prod *= 1 + Fraction(1, 3 * x)
        nxt, v = syr_step(x)
        e_p += v
        three_p *= 3
checker.check("(b) ledger transfer x_p = x_0 P_p R_p, exact", transfer_ok)
checker.check("(b) tame-value bound x_p <= x_0 P_p 2^W at tame indices", tame_bound_ok)
checker.check("(b) dip-cost core P_p >= 2^{d-W}/x_0 at tame indices", dip_ok)
checker.check("reference orbits have pairwise distinct odd points", distinct_ok)


# ---- 3. the Z_2 fence: never-tame word realized by nested classes ------------
def t_step_parity(x):
    if x % 2:
        return (3 * x + 1) // 2, 1
    return x // 2, 0


def terras_class(word_prefix):
    """Residue r mod 2^N (N = len(word_prefix)) realizing the parity
    prefix, by direct lifting: try both lifts at each level."""
    residue, mod = 0, 1
    for level in range(1, len(word_prefix) + 1):
        found = None
        for cand in (residue, residue + mod):
            x = cand if cand > 0 else cand + (mod << 1)
            # simulate level T-steps of the CLASS: parity of step i is
            # well-defined for i < level when x is taken mod 2^level;
            # use a concrete representative and check the prefix.
            rep = x
            ok = True
            for i in range(level):
                if rep % 2 != word_prefix[i]:
                    ok = False
                    break
                rep, _ = t_step_parity(rep)
            if ok:
                found = cand
                break
        if found is None:
            return None
        residue = found
        mod <<= 1
    return residue


word_len = 200
word_prefix = [1] * word_len  # the all-odd word

never_tame_ok = True
for w in range(0, 9):
    threshold = 2 * w + 2  # generous integer bound above W/log2(3/2)
    for k in range(threshold, word_len + 1):
        if 3**k <= (1 << (k + w)):
            never_tame_ok = False
checker.check(
    "all-odd word never-tame past k = 2W+2 (3^k > 2^{k+W}, exact)", never_tame_ok
)

fence_exists_ok = True
fence_orbit_ok = True
fence_nest_ok = True
prev_residue, prev_mod = None, 1
for n in range(8, word_len + 1, 8):
    residue = terras_class(word_prefix[:n])
    if residue is None:
        fence_exists_ok = False
        continue
    mod = 1 << n
    seed = residue if residue % 2 == 1 and residue > 0 else residue + mod
    x = seed
    for i in range(n):
        if x % 2 != word_prefix[i]:
            fence_orbit_ok = False
            break
        x, _ = t_step_parity(x)
    if prev_residue is not None and residue % prev_mod != prev_residue:
        fence_nest_ok = False
    prev_residue, prev_mod = residue, mod
checker.check("Terras class exists at every depth N = 8..200", fence_exists_ok)
checker.check("genuine integer orbits execute the prefix", fence_orbit_ok)
checker.check("classes nest (2-adic limit witnessed)", fence_nest_ok)

sys.exit(checker.finish())
