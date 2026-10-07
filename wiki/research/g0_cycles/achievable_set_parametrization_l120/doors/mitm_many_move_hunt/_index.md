---
name: research/g0_cycles/achievable_set_parametrization_l120/doors/mitm_many_move_hunt
desc: |
  Door (walled): the many-move delta-lattice hunt -- exact MITM
  window optimization of |rho mod D|/D over sliding windows of |T|
  pairwise non-adjacent double-2 sites, at rungs k = 971, 15601,
  190537. Calibrated negative: certified window optima track the
  information floor D/3^|T| at distribution level, with no onset of
  concentration as D grows from 1530 to ~302,000 bits; lattice
  reduction is structurally out (far-CVP: box optimum ~ D 3^-|T|
  far above lambda_1).
tags: []
sources: []
status: walled
created: 2026-07-23T21:30:00Z
updated: 2026-10-07T20:57:13Z
---

# research/g0_cycles/achievable_set_parametrization_l120/doors/mitm_many_move_hunt

[[research/g0_cycles/achievable_set_parametrization_l120/doors/_index|..]]

***

**The idea.** L120 parametrizes the achievable set of a rung (n, k):
words reachable from the base word by displacement-valid moves. Over
a sliding window of |T| pairwise non-adjacent double-2 sites the
FULL ternary box u in {-1, 0, +1}^T is displacement-valid, so the
hunt space is exactly 3^|T|: search it for a composite move whose
residue |rho mod D|/D collapses far below generic scale -- a
concentration phenomenon would be a new instrument against the rung.

**The search (exact, certified).** Meet-in-the-middle over
ternary-Gray partial-sum enumeration with a two-phase key-radius
coverage guarantee: every reported window value is the certified
window optimum, not a heuristic best, re-certified end-to-end
through independent candidate evaluation. Coverage: k = 971 at
|T| = 20 (15 windows) and |T| = 30 (9 windows); k = 15601 at
|T| = 20 and |T| = 30 (12 windows, complete); k = 190537 at
|T| = 20 -- D ranging from 1530 to ~302,000 bits.

**The wall (calibrated negative).** Window optima TRACK THE
INFORMATION FLOOR D/3^|T| (normalized 3^-|T|) at distribution
level: e.g. at k = 971, |T| = 30, optima 1.4e-17..5.3e-15 against
floor 4.9e-15; the deepest points sit tens to hundreds of times
below the floor, consistent with order statistics of ~uniform
per-window minima -- which is itself the equidistribution read.
The law holds unchanged at the third rung: growing D by two
hundredfold in bits produces NO onset of concentration. The
composite deltas behave equidistributed mod D, improving the
single-move baselines by 5-11 orders while never beating the floor
class. Lattice-reduction escalation is a separate honest negative:
at density |T|/log2 D ~ 0.01-0.02, exact-LLL bases contain zero
box-shaped target rows, and repaired ternary-integral embeddings
with exact LLL + Schnorr-Euchner enumeration yield zero box-feasible
hits at |T| in {16, 40, 48} -- the hunt is a far-CVP problem (box
optimum ~ D 3^-|T| far above lambda_1), so reduction-based methods
are structurally out and MITM's 3^{|T|/2} cost is the honest cost
of the search class.

**What would reopen it.** A structural (non-search) mechanism
forcing residue concentration on a named sub-family of composite
moves -- anything that beats the D/3^|T| floor class by argument
rather than enumeration. Absent that, deeper |T| costs 3^{|T|/2}
per window against a target that recedes at 3^-|T|: the search
class itself is out of reach.

**Source note (2026-10-06).**
[[../library/openai_2026_subset_sum_time_2_power_0_49n/_index|An unrefereed release preprint]]
claims a uniform randomized bounded-error word-RAM algorithm
deciding worst-case {0,1} Subset Sum in O(2^{0.49 n}) word
operations on every execution, on inputs of polynomial bit length
(b <= n^c, with b the largest bit length among the target and the
n integers), on a word RAM with words of about 4(n + b) bits
(claims checked, proofs not verified). If the claim holds, the
2^{n/2} meet-in-the-middle rate is not a lower bound for randomized
subset-sum decision on such inputs. It does not touch this door,
for three reasons that bind. The hunt is an optimization: it
returns the certified window optimum of |rho mod D|/D, which an
exact-target yes/no decision neither locates nor certifies, a
bounded-error negative answer certifying nothing. The box is
ternary: a window value over u in {-1, 0, +1}^T is a {0,1}
instance only on two items per site (u_i + 1 = v_i + w_i over two
copies of each coefficient, repeated integers being allowed), so
n = 2|T| and the preprint's rate reads 2^{0.98 |T|}, above the
3^{|T|/2}, about 2^{0.79 |T|}, of the ternary meet-in-the-middle
used here; the preprint names Subset Balancing over a fixed
finite coefficient set C (of which {-1, 0, +1} is one case; the
print names no particular set) only as related work, with no
claim of its own. And the bound is asymptotic, for
n >= N_c with constants C_c and N_c the theorem does not give,
under the hypothesis b <= n^c, while D here runs to ~302,000
bits at |T| <= 30. MITM's 3^{|T|/2} remains the honest cost of
the certified search class, and the wall's verdict is unchanged.
