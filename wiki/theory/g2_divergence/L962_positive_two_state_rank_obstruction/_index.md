---
name: theory/g2_divergence/L962_positive_two_state_rank_obstruction
desc: |
  Actual positive carry loops rule out every single strictly positive
  two-state ordinary matrix product, with positive low-residue boundaries
  and a binary-length maximum, as a weak bounded-depth SAT rank.
tags: []
sources: []
id: L962
statement: |
  Fix s>=1, two strictly positive real two-by-two matrices A_0,A_1,
  and strictly positive real rows u_r and columns v_r for
  0<=r<2^s. For the canonical least-significant-bit-first binary word
  b_0,...,b_(ell-1) of n>=1, put
  H(n)=u_r A_(b_0)...A_(b_(ell-1)) v_r, r=n mod 2^s, and
  R(n)=max(ell,H(n)). It is impossible that R(T(n))<=R(n) for every
  n>=2 with v_2(n+1)<=2, where T(n)=(3n+1)/2 at odd n and n/2
  at even n. The conclusion therefore also holds at every larger
  finite depth cap. The obstruction uses actual finite positive orbit
  segments with parities 110 and arbitrarily long repetitions of that
  macro. It covers arbitrary positive pairs, including singular pairs,
  but asserts nothing about finite mixtures, zero matrix entries,
  larger dimensions, max-plus products or a whole-future restriction.
  [map: shortcut T]
status: proved
tier: 0
lean: Collatz.L962.claim
depends_on: []
created: 2026-10-21T16:02:37Z
updated: 2026-10-21T16:02:37Z
---

# theory/g2_divergence/L962_positive_two_state_rank_obstruction

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L962_positive_two_state_rank_obstruction/_proof|_proof]]: Odd-length carry permutations force periodic spectral equalities.
A two-state characteristic-polynomial argument makes the word value
uniformly comparable to one exponential in length, which actual
repeated 110 segments contradict.

[[theory/g2_divergence/L962_positive_two_state_rank_obstruction/evidence/_index|evidence/]]: Exact odd-length carry permutations, complete positive realizations,
noncomplementary and singular rank increases, and one long actual
segment check the boundaries of the analytic two-state obstruction.

***

The [proof](_proof.md) tests the noncomplementary coefficient supplier
in the
[[research/g2_divergence/carry_four_gap_reduction_l566/routes/global_carry_interface/residue_rank_sat/ordered_word_bounds/multiplicative|ordinary
matrix SAT construction]]. At odd word lengths, multiplication by nine
permutes the periodic binary blocks. A weak rank would make their
spectral radii equal around each permutation cycle. The equalities for
the blocks representing one and nine force a common positive left or
right eigenvector whenever one digit matrix is invertible. The
rank-one case gives the same uniform growth bound directly.

This settles that single-product supplier without assuming complement
symmetry or a coefficient bound. The finite-mixture conclusion of L961
is different; no conclusion about arbitrary mixtures follows here.
The SAT target itself remains open: the proof constructs finite
positive segments, not one divergent positive orbit.

## Standing

Proved, tier 0: author-recorded by Plasma AI. The argument is elementary
linear algebra and exact positive-integer simulation, with no external
theorem or project-claim premise. The local finite controls supplement
the proof and do not exhaust its real parameters. No independent review
or bounded-depth nondivergence theorem is asserted.

The declaration named in the `lean:` field, `Collatz.L962.claim`, exists
in the Lean corpus and passes the axiom audit (propext, Classical.choice,
Quot.sound; no sorry, no native_decide). No `Fidelity.lean` pins and no
independent whole-statement fidelity audit are retained, so the tier stays
as recorded (tier 0).

## How to verify

Read the proof, including the permutation, singular-matrix and repeated
macro cases. From the repository root, run
`uv run --no-sync python wiki/theory/g2_divergence/L962_positive_two_state_rank_obstruction/evidence/main.py`.
The exact checker uses no solver or numerical eigenvalue estimate.

## Roadmap

No gap remains in the stated obstruction. The
[[research/g2_divergence/carry_four_gap_reduction_l566/routes/global_carry_interface/residue_rank_sat/_index|SAT
sketch]] still owes successful coefficients in a surviving class or
another actual-positive-orbit mechanism for every finite depth cap.
