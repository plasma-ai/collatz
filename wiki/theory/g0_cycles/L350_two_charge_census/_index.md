---
name: theory/g0_cycles/L350_two_charge_census
desc: |
  L350 (two-charge census identity): at the corner cell (13,21) with
  prime determinant p = 502829, the pair statistic T(-alpha/beta mod
  p) of the carry-sum ensemble equals, via an explicit bijection, the
  number of closed balanced two-charge chains at the doubled cell
  (26,42) with denominators dividing q = 2^21 + 3^13 — every
  odd-representable T-multiplier is an enumerable cycle census;
  positive-charge censuses all-positive. Proved; map: exact
  (3x+d)-type chains at the corner cell.
tags: []
sources: []
id: L350
statement: |
  Words of the cell (K, A) = (13, 21) and their carry sums S(w) =
  sum_j 3^{K-1-j} 2^{c_j} (c_0 = 0) as on L375; the cell determinant
  is the prime p = 2^21 - 3^13 = 502829, and the doubled cell
  (26, 42) has Delta2 = 2^42 - 3^26 = p q with q = 2^21 + 3^13 =
  3691475 = 5^2 * 149 * 991. T(c) counts ordered ensemble pairs
  (w1, w2) with S(w2) == c S(w1) (mod p).
  (Two-charge census identity) For coprime odd charges (alpha, beta)
  with p not dividing alpha beta: T(-alpha/beta mod p) equals, via an
  explicit bijection, the number of closed balanced two-charge chains
  z -> (3z + gamma_i d')/2^{a_i} at the doubled cell — charge word
  alpha^13 beta^13 from phase 0, denominators d' | q, odd elements of
  both signs, halving word in the doubled cell with the balanced cut
  (the halving splits A|A at the charge boundary; load-bearing),
  counted per (z1, d') tuple with gcd(z1, d') = 1. Every
  odd-representable T-multiplier is an enumerable cycle census;
  positive-charge censuses are provably all-positive and
  negative-charge censuses all-negative (the carry sum has the
  charges' sign termwise at every rotation).
  Realized at the corner cell (ensemble 125970 words): T(-1) = 34264
  (charges (1,1); per-d' spot values 149 -> 8, 991 -> 32,
  q -> 27102), T(1) = 152482, T(-3) = 30101, T(3) = 30618,
  T(-9) = 27900, T(9) = 26952, T(-13/3) = 35461 (charges (13,3)).
  The word-sum floor with its equality case is not part of this
  claim: it is subsumed cell-generically by L371 (ii)/(v), recorded
  at RC-0's (U3) clause. [map: exact (3x+d)-type chains at the
  corner cell]
status: proved
tier: 0
depends_on: []
created: 2026-07-24T12:50:00Z
updated: 2026-10-07T20:45:47Z
---

# theory/g0_cycles/L350_two_charge_census

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L350_two_charge_census/_proof|_proof]]: Proof of L350 (two-charge census identity): the closure algebra of
two-charge chains and the boundary split of the carry sum, parity
and nonvanishing, the gcd-normalization lemma, and the explicit
bijection in both directions between statistic pairs and census
tuples, with the same-sign positivity corollary.

[[theory/g0_cycles/L350_two_charge_census/evidence/_index|evidence/]]: Machine evidence for L350, exact integers throughout: the split
determinant arithmetic at the corner cell, all seven statistic
values of record over the full 125970-word ensemble, the bijection
at three charges (100343 pairs — chains regenerate their words,
fully injective, per-d' spot values), exhaustive window-scan vs
bijection set equality at the toy cells over a 44-pair charge
menu, the balanced-cut rider shown load-bearing, and the sign
structure.

***

**Significance.** The cycle equation at a cell reads x Delta =
rho(w): spectral statistics of the carry sum S = rho over an
ensemble are exactly what a determinant-prime ledger of the corner
cell tabulates. This identity converts them into counted dynamical
objects: a bump or dip of the pair statistic T at an odd multiplier
IS the number of closed balanced two-charge chains — generalized
(3x+d)-type cycles with two charges riding the divisors of
q = 2^21 + 3^13 — at the doubled cell. The conversion is signed
throughout (charges carry signs, positive-charge censuses provably
all-positive, the chains are +1/-1-side objects at once), and it is
exact bookkeeping, not a mean-value argument: every census is an
enumerable set; the statistic is computed at all seven multipliers
of record, and three of them (T(-1), T(3), T(-13/3)) are realized
as censuses through the bijection in the evidence.
The d' = 149 entry of the (1,1) census — one cyclic orbit counted at
its 8 balanced cuts — is the census reading of an honest 3x+149
cycle living inside the corner cell's doubled determinant.

**What the claim carries — and what it does not.** The word-sum
floor that sits beside the census identity at this cell (RC-0's
(U3): rho >= 3^K - 2^K at every rotation) is not part of this
claim. With its equality case it is the two-word
spectrum of
[[theory/g0_cycles/L371_t_equals_f/_index|L371]] (ii), refined per block
count by L371 (v), and that subsumption is recorded at the (U3)
clause of [[theory/g0_cycles/L367_rc0_statement/_index|RC-0]]. This claim
carries the census identity alone — self-contained at the cell,
consuming nothing.

**How to verify.** [_proof.md](_proof.md) proves the identity in two
pages: unrolling closed chains to z1 Delta2 = d' C (the carry sum
over the doubled word), splitting C at the balanced charge boundary
and reducing mod p, parity forcing odd nonzero carry sums, a
gcd-normalization lemma pinning (z1, d') with gcd(z1, d') = 1, and
the rotation identity 2^{a_1} C(sigma u) = 3 C(u) + gamma_1 Delta2
driving the induction that the constructed tuple's own dynamics
regenerate the word — both directions then invert exactly.
`evidence/main.py` re-verifies with fresh code: the split
determinant arithmetic, all seven T values over the full ensemble,
the bijection at charges (1,1), (3,-1), (13,3) with per-d' spot
values, exhaustive scan-vs-image set equality at the toy cells
(5,8) and (5,9) across 44 charge pairs, the load-bearing balanced
cut, and sign structure. ~5 s quick, ~30 s full.

**Standing.** Recorded by its author (tier 0): proof self-contained
in [_proof.md](_proof.md), evidence green in both modes, awaiting an
independent adversarial pass. The statement text was reworded to
remove predecessor identifiers and stale standing glosses; its
mathematical content is unchanged (the text before rewording is this
path's text as it stood on 2026-09-17, which is not retained).
On 2026-10-07 the statement's sign clause was corrected from
"same-sign censuses are provably all-positive" to "positive-charge
censuses are provably all-positive and negative-charge censuses
all-negative" ([_proof.md](_proof.md) sec. 5 proved it for
alpha, beta > 0 only; with both charges negative every z_i is
negative), and its (1,1) list from "per-d' 149 -> 8, 991 -> 32,
q -> 27102" to "per-d' spot values ...", the values at three of
the twelve divisors of q (summing to 27142 of T(-1) = 34264;
_proof.md sec. 6). On 2026-10-07 the nonvanishing step of
_proof.md sec. 2 was repaired: its reason "3 !| d'" fails when 3
divides the charge (z_i = -d', gamma_i = 3), and nonvanishing now
rests on 3 z_i + gamma_i d' = 2^{a_i} z_{i+1} with z_{i+1} odd.

**Area frame.** [[theory/g0_cycles/_index|The g0_cycles chapter frames this
claim as the census half of a split RC-0 row: spectral pair
statistics at the corner cell's prime determinant counted exactly by
closed two-charge chains at the doubled cell]].

## Roadmap

- [x] Census identity proved in both directions, self-contained at
  the cell, consuming nothing; same-sign positivity corollary.
- [x] Evidence green in both modes: all seven T values of record,
  the bijection at three charges, exhaustive scan-vs-image equality
  at the toy cells, the load-bearing balanced cut.
- [x] The word-sum floor is subsumed by L371 (ii)/(v) and
  recorded at RC-0's (U3) clause — not carried here.
- [ ] Independent fresh-context adversarial verification (tier
  0 -> 1).

**Next:**

1. An independent adversarial pass over [_proof.md](_proof.md) and
   the evidence — the only open work; the claim is otherwise closed
   at the cell.

## Research

Approaches and exploratory work concerning L350 are collected in
[[research/g0_cycles/two_charge_census_l350/_index|its research collection]].
