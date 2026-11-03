---
name: theory/g0_cycles/L897_located_overlap_not_monotone
desc: |
  Located coarse overlap at the actual closing phase can increase
  under refinement, both in the complete balanced mixture and in
  a central even-weight fiber. Exact positive deep-conductor
  counterexamples to a signed monotonicity supplier; tier 0.
tags: []
sources: []
id: L897
statement: |
  Define S(w)=sum_{i:w_i=1} 2^i 3^{sum_{h>i}w_h} and
  T(w)=2S(w)-3(2^{|w|}-3^{|w|_1}). For A=2a, Delta=2^A-3^K>0,
  N=binom(A,K), let f_j be the law of 3^{K-j}T(u) modulo Delta
  on uniform length-a weight-j words, and g_j the law of
  -2^a T(v) modulo Delta on uniform length-a weight-(K-j) words.
  Put p_j=binom(a,j)binom(a,K-j)/N and, for a partition P of
  {0,...,Delta-1}, Q(P)=Delta sum_j p_j sum_{I in P}
  f_j(I)g_j(I)/|I|. For P_0 consisting of the whole residue set
  and P_1 its two intervals of lengths floor(Delta/2) and
  ceil(Delta/2), at (A,K)=(22,13) one has Q(P_0)=1 and
  Q(P_1)=140322590112394027/140104585628461300>1.
  The same failure occurs in a central fiber: at (A,K)=(30,18),
  the functional Q_c(P)=Delta sum_{I in P} f_9(I)g_9(I)/|I|
  has Q_c(P_0)=1 and
  Q_c(P_1)=46308990820275318442/46308822592514664897>1.
  Both cells satisfy 4/7<K/A<log_3(2) and Delta>=2^{A-1}.
  These are actual unshifted carry laws, with their local conductor
  offsets retained. [map: shortcut T]
status: proved
tier: 0
lean: Collatz.L897.claim
depends_on: [L889]
created: 2026-10-20T23:39:44Z
updated: 2026-10-20T23:39:44Z
---

# theory/g0_cycles/L897_located_overlap_not_monotone

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L897_located_overlap_not_monotone/_proof|_proof]]: Exact half-word tables showing positive first-refinement increments
at (22,13) for the full mixture and (30,18) for the central fiber.

[[theory/g0_cycles/L897_located_overlap_not_monotone/evidence/_index|evidence/]]: Exact reconstruction of the two first-split tables and their
positive rational increments. Half-word composition is checked
against the defining sum over positions; no floating arithmetic.

***

**Standing.** Author-recorded by Plasma AI, tier 0. The proof is the
exact finite calculation in [_proof.md](_proof.md), reproduced by
`evidence/main.py`. The declaration named in the `lean:` field,
`Collatz.L897.claim`, exists in the Lean corpus and passes the axiom
audit (propext, Classical.choice, Quot.sound; no sorry, no
native_decide). The Lean statement and proof reuse [[theory/g0_cycles/L889_central_balanced_carry_envelope/_index|L889]]'s word vocabulary (`Word`,
`wt`, `S`, `half`) and its counting lemmas, so `depends_on` lists L889. No `Fidelity.lean` pins and no independent
whole-statement fidelity audit of that declaration are retained, and
there is no independent review, so the card stays author-recorded
(tier 0).

**Role.** This refutes the proposed nonincreasing signed coarse-overlap
supplier for the
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/balanced_phase_exclusion/actual_phase/_index|actual-phase
sketch]]. It also rules out repairing that supplier merely by keeping
the central even-weight fiber. It does not refute an eventual bound on
the terminal signed aggregate, a bound with controlled positive
increments, or a different partition or functional. In particular it
is not a counterexample to L526.

**Verification.** From the repository root run `uv run --no-sync python`
followed by this folder's `evidence/main.py` path. The default and
`--quick` runs check the same two finite witnesses with integer and
rational arithmetic. The exact first-split counts are retained in
`evidence/assets/first_splits.json`.

## Roadmap

The displayed counterexamples are complete at author standing. The
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/balanced_phase_exclusion/actual_phase/located_packets|located
packet inequality]] retains the signed increment and charges its
exceptional part instead of assuming its sign.
