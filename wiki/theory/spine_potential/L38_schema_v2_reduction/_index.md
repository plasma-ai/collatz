---
name: theory/spine_potential/L38_schema_v2_reduction
desc: |
  L38 (schema-v2 reduction): certificates built from symbol-reading
  stopping rules -- firing (O1), one uniform margin (O2), base cases
  (O3) -- imply the conjecture; fixed-length global rules are the
  bounded special case; all unbounded arithmetic is localized into
  (O1). Proved; map: Syr -> C.
tags: []
sources: []
id: L38
statement: |
  Schema-v2 reduction: if a valid schema-v2 certificate exists -- a
  potential Phi(n) = n^alpha g(t(n)) (alpha > 0 rational, gauge
  g >= g_min > 0), a partition (K) of the odd integers > 1 into
  finitely many residue classes and finitely many
  uniformly-described parametric families -- (K) is the partition
  scope other claims cite -- and a stopping rule reading (v,t)-symbol
  prefixes only, satisfying firing (O1: the rule fires from every
  point of every class; per-member finiteness for families,
  discharged uniformly in the parameter), uniform margin (O2: one
  rational q < 1 for every first-stop window from every class member
  at or above its class threshold, thresholds inclusive), and base
  cases (O3: N* = sup of the thresholds is finite and every odd
  1 < n < N* verified to reach 1) -- then every positive odd integer
  reaches 1 under Syr, hence the Collatz conjecture. Fixed-length
  GLOBAL rules are the bounded special case (the v1 schema is NOT
  embedded); the arithmetic wall is localized into (O1).
  [map: Syr -> C]
status: proved
tier: 0
depends_on: [L24, L25, L26, L27, L28, L37]
created: 2026-07-23T12:30:00Z
updated: 2026-10-07T22:43:26Z
---

# theory/spine_potential/L38_schema_v2_reduction

[[theory/spine_potential/_index|..]]

[[theory/spine_potential/L38_schema_v2_reduction/_proof|_proof]]: Proof of L38 (schema-v2 reduction): a valid schema-v2 certificate
-- symbol-reading stopping rules with firing (O1), one uniform
margin (O2), and base cases (O3) -- forces every positive odd
integer to reach 1, by a telescoping descent with exact treatment
of empty windows, inclusive thresholds, and the potential's lower
bound; with the first-stop and family-firing conventions settled
on-page.

[[theory/spine_potential/L38_schema_v2_reduction/evidence/_index|evidence/]]: Machine evidence for L38: a standalone exact-arithmetic checker
for finite schema-v2 instantiations, acceptance and rejection
witnesses, cross-validation of symbolic windows against real
orbits, and mutation falsifiability legs.

***

**Significance.** This is the route's load-bearing reduction: it
converts the conjecture into the existence of a single finite-flavored
object -- a schema-v2 certificate -- and localizes every unbounded
difficulty into one obligation, the firing condition (O1). The
stopping rules read exactly the (v,t)-symbol alphabet fixed by
[[theory/spine_potential/L37_vt_transition_structure/_index|L37]], which is
what makes "symbol-reading" a real restriction with real theorems
about it:
[[theory/spine_potential/L39_negative_cycle_shadows/_index|L39]] kills the
congruence discharge of (O1) for give-back
rules within the finite-residue fragment, and the capstone L62 prices
whole certificate scopes to zero. Those kills have content only
because this reduction is proved -- they close doors on a wall that
would otherwise not exist.

**Scope and honesty.** The schema does NOT embed schema v1 (residue gauges fall
outside (P); class-indexed lengths are not symbols-only -- two exact witnesses
on the [[research/spine_potential/schema_v2_reduction_l38/doors/v1_embedding/_index|v1
embedding door]]); the true special case is fixed-length global rules, where
(O1) is immediate. The reduction itself is unconditional, but producing a
certificate is exactly as hard as (O1): the margin (O2) and base cases (O3) of
any concrete instantiation are finite exact-arithmetic checks, while (O1)
quantifies over the real orbit and is the claim's open frontier (the
[[research/spine_potential/schema_v2_reduction_l38/doors/firing_wall/_index|firing wall
door]]). For parametric families, (O1) demands per-member finiteness with one
uniform-in-parameter discharge and no uniform bound -- a settled convention
(_proof.md Remark 4) whose consequence, a genuine residual gap at the capstone,
is owned by L62's ledger.

**How to verify.** [_proof.md](_proof.md) is a self-contained
telescoping argument: an empty-window exclusion, a descent sequence
built from first-stop windows, the q^i telescope against the exact
lower bound g_min * max(N*, 3)^alpha, and the base-case finish; the
load-bearing precision points (the explicit double supposition in
Step 2, inclusive thresholds, the lower-bound guard) are marked
where they act.
`evidence/main.py` re-authors the finite-instantiation checker
standalone and runs acceptance witnesses (a strictly-descending toy
map; a real t-gauge obligation on the class 3 mod 8 with q = 9/10 and
inclusive threshold 2), rejection witnesses (partition enforcement,
all-ones legibility), cross-validation of every symbolic window
against real orbits, and mutation legs proving the scans detect
corrupted windows and sub-bound margins.

**Standing.** Proved by the self-contained argument in
[_proof.md](_proof.md), which consumes
[[theory/spine_potential/L24_windowed_descent_schema/_index|L24]] (schema
placement),
[[theory/spine_potential/L25_reaching_one_equivalence/_index|L25]] (transfer
to Collatz), and
[[theory/spine_potential/L37_vt_transition_structure/_index|L37]] (the
symbol alphabet and its determinacy); the context claims
[[theory/spine_potential/L26_schema_v1_reduction/_index|L26]],
[[theory/spine_potential/L27_schema_v1_impossibility/_index|L27]], and
[[theory/spine_potential/L28_excursion_obstruction_105/_index|L28]] (schema
v1, its impossibility theorem, and the first-return-window obstruction for
t-gauges) delimit the scope of the
special-case conjunct. The claim is author-recorded at tier 0. An
independent fresh-context refutation review -- re-derivation of
Steps 1-4 and all three doors with hand-verified embedding witnesses; a
finite-model axiom search realizing structural kills spread across
(O1), (O2), and (O3) on bad systems against hundreds of passes on a
reaching control, including an inclusive-versus-strict threshold
probe that accepts under the strict misreading and is killed by the
inclusive reading of record; a self-designed exactly-tight margin
witness (an obligation holding with equality at its threshold point,
failing strictly below it, and rejected under a strict-margin
misreading); an exact descent-ledger replay of the telescope on real
orbits; and external mutations of the evidence harness, all caught -- is
described here as having failed to refute the claim; no report, grade or
verification record of that review is retained in this repository, so it
warrants no tier, and the claim stands as author-recorded until a record
is filed under `evidence/verify/`. Two review observations are recorded
as evidence scope, not defects: the filed acceptance witness's chained
classes are structurally chain-length-1 (an iterate from 3 mod 8
lands in 1 or 5 mod 8, never back in class), so Step 2's chaining is
exercised by the review's ledger replays rather than by the filed
witness; and the filed evidence realizes tightness at thresholds
while below-threshold obligation failure was realized by the
review. No Lean declaration for this claim exists in this tree, and
no tier is asserted on kernel grounds.

**Area frame.** [[theory/spine_potential/_index|The spine_potential chapter
frames this claim as the certificate stratum's load-bearing
reduction: the schema-v2 object whose (O1) firing wall is where every
kill of the stratum lands its weight]].

## Roadmap

- [x] The reduction proved in [_proof.md](_proof.md): a valid schema-v2
  certificate forces every positive odd integer to reach 1.
- [ ] Tier 1: needs a record filed under `evidence/verify/` -- the subject
  revision and paths, an independent fresh-context reviewer's report with
  its restatement, attacks and verdict, and a grade by a grader distinct
  from author and reviewer; the review this card describes left none.
- [x] Scope honesty settled: schema v1 is NOT embedded (two exact witnesses on
  the walled
  [[research/spine_potential/schema_v2_reduction_l38/doors/v1_embedding/_index|v1_embedding]]
  door); fixed-length global rules are the bounded special case; all unbounded
  arithmetic is localized into (O1).
- [x] Walled:
  [[research/spine_potential/schema_v2_reduction_l38/doors/finite_model_attacks/_index|finite_model_attacks]]
  (attack designs preserved as the standing falsification protocol).
- [ ] The open frontier:
  [[research/spine_potential/schema_v2_reduction_l38/doors/firing_wall/_index|firing_wall]]
  -- discharge (O1) for some concrete rule-and-partition pair.
- [ ] Evidence scope (recorded, not defects): the filed acceptance
  witness's classes are chain-length-1, and below-threshold obligation
  failure is realized by the review rather than the filed legs.

**Next:**

1. Attack (O1) through the firing wall's unblocked route: new
   arithmetic reading neither congruences nor density (the congruence
   discharge is killed within the finite-residue fragment by
   [[theory/spine_potential/L39_negative_cycle_shadows/_index|L39]], the
   parametric give-back case is owned by L62's ledger, and L39 excludes
   a density discharge conditionally on L31) -- any candidate must fire
   through the recharge transitions
   [[theory/spine_potential/L37_vt_transition_structure/_index|L37]] shows are
   realized on full residue classes.
2. Retire the two evidence-scope observations: file an acceptance
   witness with genuinely chained classes and a below-threshold
   obligation-failure leg.

## Research

Approaches and exploratory work concerning L38 are collected in
[[research/spine_potential/schema_v2_reduction_l38/_index|its research collection]].
