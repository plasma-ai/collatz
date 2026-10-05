---
name: research/models_computation/trajectory_forcing_kill_l41/doors/beyond_the_five_classes
desc: |
  Open door: what the claim does NOT kill. Per-shape affine measures
  with residue-keyed coefficients fall to L51 for every finite
  modulus (and to L43's exact cones at modulus 2); still live are
  matrix shapes without the standard-form convention (permutation
  blocks realize the mod-p refinements), measures whose values do
  not factor through Q_{>=0} (lexicographic pairs, ordinal targets),
  and non-per-step schemes (macro-step measures on T-segments,
  RFC-style orders, match-bound certificates). Open.
tags: []
sources: []
status: open
created: 2026-07-23T17:05:00Z
updated: 2026-09-05T00:54:50Z
---

# research/models_computation/trajectory_forcing_kill_l41/doors/beyond_the_five_classes

[[research/models_computation/trajectory_forcing_kill_l41/doors/_index|..]]

***

**The boundary.** The theorem constrains strictly step-decreasing
measures defined on a step-closed S, and its five corollary classes
are exactly the families whose encoding trajectories are forced
monotone (C1-C3) or forced eventually per-residue affine over
Q_{>=0} (C4/C5 via Lemma N). Everything a certificate search might
try that escapes one of those two forcings walks through this door,
subject to the residual-gap constraints: its trajectory must be
non-monotone, non-periodic, and strictly decreasing along every
segment chain.

**Killed since, by other claims.** Per-shape affine measures with
coefficients keyed on n mod M are dead for every finite modulus M:
the mod-2 instance by
[[theory/models_computation/L43_affine_measure_unsat/_index|L43]]'s
exact rational cone computation (UNSAT
with a hand-checkable core), and the whole ladder at once by L51 --
this claim's own (C4)/(C5) kill is the composition of Lemma N with
L51. Per-residue polynomial trajectories fall to
[[theory/models_computation/L90_polynomial_trajectory_impossibility/_index|L90]]
(the
polynomial generalization of L51). Macro-step measures relaxing
strictness to segment boundaries localize to strict T-monovariant
search and inherit these constraints on the boundary trajectory --
that program lives on the macro-step claims, not here.

**Still open.** Three families are neither killed here nor by the
named successors: (1) matrix-shaped measures without the
standard-form convention -- permutation blocks realize exactly the
mod-p refinements, and dropping M[1,1] >= 1 breaks the
row-expansion argument of (C3); (2) measures whose well-founded
target does not embed in Q_{>=0} -- lexicographic pairs mixing an
affine magnitude with 2-adic data, ordinal-valued measures --
which L51's rate propagation cannot reach; (3) certificate methods
that are not step-decreasing configuration measures at all
(RFC-style orders on derivations, match-bound and automata
certificates). Any survivor must consume unbounded 2-adic data or
genuine nonlinearity, and by
[[theory/models_computation/L42_cousin_kill_rig/_index|L42]]'s cousin-rig
discipline the +1
sign must enter essentially -- an argument invariant under the
3n-1 mirror is unsound. A candidate should be validated on orbit
samples and falsifier gates before any claim.
