---
name: g2_divergence/b1/L9_bad_set_structure/leads/choice_conservativity_grave
desc: |
  Dead lead, no reopening condition for the literal form:
  choice/forcing/diagonalization cannot construct a divergent
  integer -- forcing adds no naturals (Shoenfield absoluteness
  covers even the instrument layer), ZFC is conservative over ZF
  for arithmetic sentences, and the threshold set is 0'-decidable
  with a Delta^0_2 least element. The Banach-limit mean variant
  dies with it; the arithmetic-hierarchy ledger is the banked
  asset, its per-point leg citing L29.
tags: []
sources: []
status: dead
created: 2026-07-27T00:00:00Z
updated: 2026-07-27T00:00:00Z
---

# g2_divergence/b1/L9_bad_set_structure/leads/choice_conservativity_grave

[[g2_divergence/b1/L9_bad_set_structure/leads/_index|..]]

***

**Status: dead** (obstruction below; the literal form has no
reopening condition).

The buried idea: a Banach-Tarski-flavored axiom-of-choice
construction -- a diagonalization with choice over the grid of
n x T(n) -- of an integer that must exist and must never reach 1.
Existence of a divergent integer is an arithmetic statement, and
choice is conservative there. Three independent nails, each
sufficient:

1. **Forcing adds no naturals.** Arithmetic truth is identical in
   V and V[G], so no forcing extension changes whether a divergent
   integer exists; Shoenfield Sigma^1_2-absoluteness is overkill by
   two levels and covers even the second-order instrument layer
   (invariant measures, closed sets, subshifts).
2. **ZFC is conservative over ZF for arithmetic sentences** (via
   Godel's constructible L), so the axiom of choice can never
   manufacture a divergent integer that ZF does not already decide.
3. **Choice is infinitely overqualified.** The threshold set
   S_V = {m > V : sigma_T(m) = infinity} of
   [[g2_divergence/b1/L9_bad_set_structure/_index|L9]](d) has
   Pi^0_1 membership (the orbit never dips below m), so it is
   0'-decidable outright, and if it is nonempty its least element
   is Delta^0_2 -- limit-computable, found by unbounded search with
   one halting oracle. A hypothetical counterexample already sits
   two rungs below where choice operates.

**The mean-flavored variant dies with it.** The symmetry group (the
affine shadow Z[1/6] semidirect Z^2) is amenable, so Tarski's
theorem gives invariant finitely-additive measures on EVERY G-set:
no Banach-Tarski-style paradox is available in the symmetry group
at all. And the choice-built invariant object always exists and
always says nothing: empirical measures along the first
(1/2) log_2 N steps of the orbit of N, followed by any Banach limit
over N, give a finitely-additive T-invariant mean vanishing on
every finite set -- an orbit at infinity -- and the construction
succeeds identically for every 3n +- 1-type map, provably
convergent cousins included. Zero information: choice builds states
on the corona, never vectors.

**Banked asset: the arithmetic-hierarchy ledger.** "n reaches 1" is
Sigma^0_1, so the conjecture is Pi^0_2. "A nontrivial cycle exists"
is Sigma^0_1 (a finite witness), so G0 is Pi^0_1 -- refutable by a
finite object. Per point, "n divergent" is Pi^0_1 only through
[[wall/foundations/L29_divergence_dichotomy/_index|L29]]'s
bounded-iff-eventually-periodic dichotomy: naively divergence is
unboundedness, a Pi^0_2 condition, and the dichotomy converts it to
"no orbit value repeats," which is Pi^0_1. Hence "a divergent
integer exists" is Sigma^0_2 and no-divergence is Pi^0_2. That
placement is the logic-level shadow of why G0 and G2' are different
wars: a nontrivial cycle is a finite witness; divergence has none.
The L29 citation is load-bearing -- without it the Sigma^0_2
placement is unwarranted -- and together with L9(d)'s definition of
the bad set it is this entry's one corpus dependency: not a
reformulation, a permanent obstruction record, and that citation is
the bridge.

**Obstruction.** Conservativity is unconditional: no strengthening
of choice, no forcing extension, and no diagonalization scheme can
produce a divergent integer that ZF arithmetic does not already
provide, and the mean-flavored variant produces only
information-free corona states. No reopening condition exists for
the literal form. What the grave still owes is citation grade: the
absoluteness facts (Shoenfield; Godel-L conservativity; the
0'-decidability of the threshold set via L9(d)/L29) stand at
textbook-recall grade, and one confirming textbook pass is the
entire remaining cost. The living transmutation of the
diagonalization instinct is compactness, not choice: the sibling
grave
[[g2_divergence/b1/L9_bad_set_structure/leads/compact_never_dip_skeleton/_index|compact_never_dip_skeleton]]
carries it, and its "choice adds no bound that compactness does
not" is the compact form of this record.
