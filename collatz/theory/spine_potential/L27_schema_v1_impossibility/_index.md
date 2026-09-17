---
name: theory/spine_potential/L27_schema_v1_impossibility
desc: |
  L27 (schema v1 impossibility): no schema-v1 certificate exists for
  any potential n^alpha * gamma(n mod 2^tau) -- the trailing-ones
  chains (integer shadows of the 2-adic fixed point -1 of T) defeat
  every finite partition, every window choice, and every
  bounded-depth gauge. Proved; map: Syr.
tags: []
sources: []
id: L27
statement: |
  For the potential family Phi(n) = n^alpha * gamma(n mod 2^tau) --
  exponent alpha > 0, gauge depth tau >= 0, gamma a table of
  positive rationals on the odd residues mod 2^tau (constantly 1
  when tau = 0), margin 0 < q < 1 -- with t(n) the trailing-ones
  count of odd n: (i) pointwise, for EVERY alpha > 0, every window
  length L >= 1, and every odd n with t(n) >= L + max(tau, 1), the
  L-block window strictly increases Phi: Phi(Syr^L(n)) > Phi(n);
  such n inhabit every class -1 mod 2^d beyond every threshold.
  (ii) NO schema-v1 certificate (conditions (C1)-(C4) of L26, whose
  potential form is the alpha = 1 member) exists -- trailing-ones
  chains defeat every finite adaptive partition, every choice of
  per-class window lengths, every bounded-DEPTH gauge, and every
  margin. [map: Syr]
status: proved
tier: 0
depends_on: [L26]
created: 2026-07-23T12:35:00Z
updated: 2026-09-05T00:54:50Z
---

# theory/spine_potential/L27_schema_v1_impossibility

[[theory/spine_potential/_index|..]]

[[theory/spine_potential/L27_schema_v1_impossibility/_proof|_proof]]: Proof of L27 (schema v1 impossibility): the trailing-ones
mechanism (D1)-(D3), the two-part theorem (pointwise increase for
every alpha, emptiness at alpha = 1), the real-alpha addendum, and
the scope remarks (calibration, 2-adic reading, search redirect,
mirror refutation).

[[theory/spine_potential/L27_schema_v1_impossibility/evidence/_index|evidence/]]: Machine evidence for L27: exhaustive (D1)/(D2) cross-checks,
symbolic (D3) chains, part (i) at five rational alphas with
canceled gauges, part (ii) by forced negativity and an
adaptive-refinement certificate search, the mirror refutation,
the search-redirect legs, and mutation falsifiability.

***

**Significance.** This is the emptiness theorem for the certificate space
that [[theory/spine_potential/L26_schema_v1_reduction/_index|L26]] makes precise:
the finite-obligation framework built on the gauged size potential
Phi(n) = n^alpha * gamma(n mod 2^tau) admits no instance. The obstruction
is a single uniform witness family, the trailing-ones classes -1 mod 2^d:
their window valuations are forced, their gauge factors cancel, and their
size ratio grows like (3/2)^L, so every obligation coefficient a
certificate would need turns negative. The kill is structural -- the
obligation set is infeasible -- not a report that a search found nothing.

**What is killed, exactly.** Every potential of the form "size times a
bounded-depth 2-adic local correction", under every finite adaptive-class
certificate with per-class amortization windows of any lengths: pure size
Phi = n (tau = 0), all weightings n^alpha, and all corrections reading only
finitely many low bits of n. Part (i) is pointwise for every real alpha > 0 (see
the addendum on the proof page); part (ii) is the schema emptiness at alpha = 1,
the potential form pinned by L26's definition. The theorem does NOT kill gauges
pricing unbounded statistics (e.g. theta^{t(n)}), lexicographic potentials
beyond discretized size, non-size-anchored potentials, or history-dependent
window selection -- that scope line is load-bearing and the open front lives
behind
[[research/spine_potential/schema_v1_impossibility_l27/doors/unbounded_statistic_gauges/_index|the
unbounded-statistic door]].

**How to verify.** [_proof.md](_proof.md) is self-contained given the block
algebra (B1)/(B2) on
[[theory/spine_potential/L26_schema_v1_reduction/_proof|L26's proof page]]: the
trailing-ones mechanism (D1)-(D3) is three elementary 2-adic digit
computations, and both parts of the theorem follow in a page.
`evidence/main.py` cross-checks (D1)/(D2) exhaustively, (D3) symbolically,
part (i) with cross-multiplied integer powers at several rational alphas
including alpha < 1, and part (ii) both by the forced-negativity
computation on adversarial gauges and by an adaptive-refinement
certificate search that the all-ones lineage survives at every depth;
mutation legs prove the harness falsifiable.

**Standing.** Proved by the self-contained argument in
[_proof.md](_proof.md), and author-recorded at tier 0. An independent
fresh-context refutation review -- re-derivation of (D1)-(D3) and the
part (ii) forcing chain, exhaustive dichotomy checks with exact drop
equality, a hypothesis-sharpness probe on the m >= 2 requirement,
non-integer-alpha evasion attempts on part (i), an adaptive
evading-certificate search with bribed gauges, and an interface leg
feeding assembled would-be certificates to an independent checker of the
schema this claim empties -- is described here as having failed to refute
the claim; no report, grade or verification record of that review is
retained in this repository, so it warrants no tier, and the claim stands
as author-recorded until a record is filed under `evidence/verify/`. No
Lean declaration for this claim exists in this tree, and no tier is
asserted on kernel grounds.

**Area frame.** [[theory/spine_potential/_index|The spine_potential chapter
frames this claim as the certificate stratum's first emptiness
theorem: the trailing-ones kill of schema v1, whose scope line marks
where the surviving gauge families begin]].

## Roadmap

- [x] Both parts proved in [_proof.md](_proof.md) -- pointwise increase
  for every alpha > 0, schema emptiness at alpha = 1 -- by the
  trailing-ones mechanism (D1)-(D3).
- [ ] Tier 1: needs a record filed under `evidence/verify/` -- the subject
  revision and paths, an independent fresh-context reviewer's report with
  its restatement, attacks and verdict, and a grade by a grader distinct
  from author and reviewer; the review this card describes left none.
- [x] Evidence green: exhaustive (D1)/(D2), symbolic (D3), part (i) at
  five rational alphas, part (ii) by forced negativity and the
  adaptive-refinement certificate search, mutation falsifiability.
- [x] Walled doors:
  [[research/spine_potential/schema_v1_impossibility_l27/doors/evading_certificate/_index|evading_certificate]],
  [[research/spine_potential/schema_v1_impossibility_l27/doors/statement_scope/_index|statement_scope]].
- [ ] The open front:
  [[research/spine_potential/schema_v1_impossibility_l27/doors/unbounded_statistic_gauges/_index|unbounded_statistic_gauges]]
  -- everything the scope line leaves alive: gauges pricing unbounded statistics
  (theta^{t(n)}), parametric obligation families, history-dependent windows,
  non-size-anchored potentials.

**Next:**

1. Price the v >= 2 recharge for the theta-gauge survivor: which
   classes feed large-t targets, at what density of occurrence along a
   single orbit -- the t-indexed parametric obligation family the open
   door names (by part (ii), no flat finite schema can work).
2. Take the history-dependent survivors through the straddle remark of
   [[theory/spine_potential/L28_excursion_obstruction_105/_index|L28]]: window
   rules schema v1 cannot express are where the door says the positive
   program resumes.

## Research

Approaches and exploratory work concerning L27 are collected in
[[research/spine_potential/schema_v1_impossibility_l27/_index|its research collection]].
