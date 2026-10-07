---
name: theory/g2_divergence/b2/L436_forced_phase_procedure/_proof
desc: |
  Proof of L436 (forced-phase procedure): the soundness lemma by
  folding Ax4 around cycles and inverting its two clauses along
  backward trees, then the two finite certificates -- (1,5) killed at
  the edge 7 -> 13 (valuation of 25), (1,7) killed at the edge
  25 -> 38 (valuation of 83) -- with every division exact.
tags: []
sources: []
created: 2026-07-23T22:14:27Z
updated: 2026-10-07T20:13:50Z
---

# theory/g2_divergence/b2/L436_forced_phase_procedure/_proof

***

Setting per the statement: Level-M members with modulus 2^j
([[theory/g2_divergence/b2/L33_tminus_cycle_exclusion_kill/_index|L33]]'s
family), and the fold algebra (C)/(R) of
[[theory/g2_divergence/b2/L433_tao_grade_axioms/_index|L433]](L1):
theta(T^k x) = (3^a theta(x) + R_w(beta))/2^k with
R_w(beta) = beta R_w, R_w := sum_{t=1..a} 3^(a-t) 2^(i_t) in Z (the
coefficient of beta is beta-free -- homogeneity).

## Part I: soundness of the procedure

Assume (theta, beta) satisfies Ax4 for T_b, with beta a unit of Z_3.

**(a) Cycles pin the phase.** Let C be a cycle through x with parity
word w of length k and a >= 1 ones. Folding Ax4 around the cycle
(L433(L1), applied to the k steps returning to x):

    theta(x) = (3^a theta(x) + beta R_w) / 2^k,

a linear equation over Q_3 whose coefficient 2^k - 3^a is nonzero
(even minus odd) and a 3-adic unit (2^k - 3^a == 2^k != 0 mod 3).
Its unique solution is theta(x) = beta R_w / (2^k - 3^a). Since the
denominator is a unit, cycle points themselves never violate
Z_3-membership. (All-even cycles, a = 0, do not exist in Level-M:
n / 2^k = n forces n = 0, which is not in X.)

**(b) Backward trees are forced, with no freedom.** Every point of
the grand orbit of C reaches C by a unique forward path, so induction
along that path assigns forced values. Write theta = beta q. The even
clause of Ax4 at 2z reads theta(z) = theta(2z)/2, i.e.
q(2z) = 2 q(z) (in Level-M, T(2z) = z always). The odd clause at a
genuine odd preimage y of z (T(y) = z, y odd) reads
theta(z) = (3 theta(y) + beta)/2, i.e. q(y) = (2 q(z) - 1)/3. From
(a), every forced value is beta times a rational, uniquely determined
-- the procedure has no choices on the tree.

**(c) Refutation criterion.** theta(y) = beta (2 q(z) - 1)/3 must lie
in Z_3. beta is a unit, so it cancels from the valuation:
membership holds iff v3(2 q(z) - 1) >= 1 (or 2 q(z) - 1 = 0, when
theta(y) = 0 in Z_3 -- legal). A single genuine odd edge y -> z with
2 q(z) - 1 != 0 and v3(2 q(z) - 1) <= 0 therefore refutes Ax4 for T_b
outright: for every theta and every unit beta simultaneously.
(Non-unit beta is excluded by Ax4's own unit clause.) QED.

Every step is an exact consequence of Ax4's clauses; the procedure is
sound (what it forces, any compliant pair must satisfy) and complete
on the tree (no freedom exists there).

## Part II: the two certificates

Both instances are j = 2: T(n) = n/2 (n even), (3n + b1)/2
(n == 1 mod 4), (3n + b3)/2 (n == 3 mod 4).

**(i) (b1, b3) = (1, 5): offsets in distinct classes mod 3.**
Certificate arithmetic (every division exact):

- Forward orbit into the cycle: 7 -> 13 -> 20 -> 10 -> 5 -> 8 -> 4
  -> 2 -> 1. (T(7) = (21 + 5)/2 = 13 via the b3-branch, 7 == 3
  mod 4; T(13) = (39 + 1)/2 = 20 via b1, 13 == 1 mod 4; T(5) =
  (15 + 1)/2 = 8 via b1, 5 == 1 mod 4.)
- The cycle through 1 is {1, 2}: T(1) = (3 + 1)/2 = 2, T(2) = 1.
  Word (1, 0): a = 1, k = 2, R_w = 2^0 = 1, so by I(a)
  q(1) = 1/(4 - 3) = 1, and around the cycle q(2) = 2 q(1) = 2.
- Backward along the orbit (I(b)): q(4) = 4, q(8) = 8; the odd edge
  5 -> 8 gives q(5) = (2 * 8 - 1)/3 = 5; q(10) = 10, q(20) = 20; the
  odd edge 13 -> 20 gives q(13) = (2 * 20 - 1)/3 = 13.
- The genuine odd edge 7 -> 13: 2 q(13) - 1 = 25, and
  v3(25) = 0 <= 0. By I(c), no (theta, beta) satisfies Ax4. QED.

**(ii) (b1, b3) = (1, 7): both offsets == 1 mod 3.** This menu fails
L33's (Nd) at j = 2 (b1 and b3 differ mod 4, so the odd residues 3 and
5 mod 8 both map to 0 mod 4), so it is not a Level-M member; the
certificate uses only the map and Ax4's clauses. Certificate:

- Forward orbit: 25 -> 38 -> 19 -> 32 -> 16 -> 8 -> 4 -> 2 -> 1.
  (T(25) = (75 + 1)/2 = 38 via b1, 25 == 1 mod 4; T(19) =
  (57 + 7)/2 = 32 via b3, 19 == 3 mod 4; 38 even.)
- Cycle {1, 2} as in (i): q(1) = 1; doubling along
  2, 4, 8, 16, 32 gives q(32) = 32.
- The odd b3-edge 19 -> 32 forces q(19) = (2 * 32 - 1)/3 = 21 --
  LEGAL (v3(63) = 2 >= 1), but the phase departs from the identity:
  q(19) = 21 != 19. Then q(38) = 2 q(19) = 42.
- The genuine odd edge 25 -> 38: 2 q(38) - 1 = 83, and
  v3(83) = 0 <= 0. By I(c), refuted. (The other genuine odd
  preimage, 23 -> 38 via b3 -- T(23) = (69 + 7)/2 = 38 -- fails on
  the same numerator 83.) QED.

## Remarks

- The certificates have no cutoff caveat: each is a finite chain of
  exact equalities plus one valuation. The evidence's depth-25
  forced-tree sweeps (which find 99 contradiction edges among 1815
  forced nodes for (1, 5), 742 among 3603 for (1, 7), the first in
  BFS order being the certificate edges y = 7 and y = 25) are
  corroborating observations only.
- Instance (ii) shows, for its map, the failure is driven by mixing
  itself, not by a bad residue class: all offsets are units, all are
  1 mod 3, and the kill still fires -- through the deviation
  dynamics described on the claim page.
- What a general classification would additionally need is stated
  exactly in the [GAP-J2a'] door: an escape argument on the infinite
  tree (every nonzero-deviation component eventually offers a
  genuine odd edge at 3-nondividing deviation), treatment of cycles
  other than the one through 1 (the same analysis applies per cycle;
  one contradiction anywhere refutes), and components that never
  reach a cycle (there theta has one free value per component and
  the constraints form an inverse system -- possibly satisfiable, but
  irrelevant to any instance whose cycle tree already contradicts).
