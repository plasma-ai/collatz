---
name: research/g2_divergence/b1/bad_set_structure_l9/leads/choice_conservativity_grave
desc: |
  Closed (refuted): no reopening condition for the literal form;
  choice/forcing/diagonalization cannot construct a divergent
  integer -- forcing adds no naturals (Shoenfield absoluteness
  covers even the instrument layer), ZFC is conservative over ZF
  for arithmetic sentences, and the threshold set is 0'-decidable
  with a Delta^0_2 least element. The Banach-limit mean variant
  dies with it; the arithmetic-hierarchy ledger is the banked
  asset, its per-point leg citing L29.
tags: []
sources: []
research_state: closed
review_status: unreviewed
created: 2026-07-27T00:00:00Z
updated: 2026-10-07T20:47:24Z
---

# research/g2_divergence/b1/bad_set_structure_l9/leads/choice_conservativity_grave

[[research/g2_divergence/b1/bad_set_structure_l9/leads/_index|..]]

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
   [[theory/g2_divergence/b1/L9_bad_set_structure/_index|L9]](d) has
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
[[theory/wall/foundations/L29_divergence_dichotomy/_index|L29]]'s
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
the literal form. The absoluteness facts (Shoenfield; Godel-L
conservativity; the 0'-decidability of the threshold set via
L9(d)/L29) were first recorded at textbook-recall grade; the
textbook confirmation below supplies their locators, from books the
library does not hold, so the locators are unchecked against a held
copy. The living transmutation of the
diagonalization instinct is compactness, not choice: the sibling
grave
[[research/g2_divergence/b1/bad_set_structure_l9/leads/compact_never_dip_skeleton/_index|compact_never_dip_skeleton]]
carries it, and its "choice adds no bound that compactness does
not" is the compact form of this record.

**Textbook confirmation of the three nails.**

1. Jech, *Set Theory: The Third Millennium Edition*, Theorem
   25.20, states Shoenfield absoluteness for Sigma^1_2 and Pi^1_2
   relations between the universe and the relevant inner models.
   Applied inside a set-forcing extension V[G], with V as its inner
   model, this gives the same truth value for parameter-free
   sentences at those levels; first-order arithmetic sentences lie
   below them. Thus V and V[G] agree on the arithmetic existence
   assertion used here.
2. Jech, Chapter 13 (especially Theorem 13.3 and the ensuing
   constructibility argument), proves that L is an inner model of
   ZFC and has the same natural numbers; see also Kunen, *Set
   Theory: An Introduction to Independence Proofs*, Chapter VI,
   Sections 2 and 4. Hence, for an arithmetic sentence phi, every
   model M of ZF has an internal L^M satisfying ZFC and agreeing
   with M about phi. By completeness, ZFC proving phi entails ZF
   proving phi.
3. Soare, *Turing Computability: Theory and Applications* (2016),
   the chapters “Turing Reducibility” and “The Arithmetical
   Hierarchy,” supplies the jump/arithmetical-hierarchy and Limit
   Lemma identifications. A Pi^0_1 set is decidable in 0'; searching
   that decision procedure gives the least member when one exists.
   The resulting least-member procedure is 0'-computable and hence
   has a Delta^0_2, equivalently limit-computable, approximation.
   Applied to S_V, the computable matrix is T^k(m) >= m, quantified
   over every k >= 1, with L9(d) identifying that set and L29
   supplying the per-point divergence reading.
