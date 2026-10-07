---
name: research/models_computation/trajectory_forcing_kill_l41/doors/beyond_the_five_classes
desc: |
  Open door: what the claim does NOT kill. Per-shape affine measures
  with residue-keyed coefficients fall to L51 for every finite
  modulus (and to L43's exact cones at modulus 2), per-residue
  polynomial trajectories to L90 and L139, and lexicographic pairs
  with a v_2(n+1)-keyed secondary to L140; still live are matrix
  shapes without the standard-form convention (permutation blocks
  realize the mod-p refinements), measures whose values do not
  factor through Q_{>=0} (other lexicographic pairs, ordinal
  targets), and non-per-step schemes (macro-step measures on
  T-segments, RFC-style orders, match-bound certificates). Open.
tags: []
sources: []
status: open
created: 2026-07-23T17:05:00Z
updated: 2026-10-07T20:53:02Z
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
coefficients keyed on the a-count residue i mod M (and on j mod M')
are dead for every finite modulus M:
the mod-2 instance by
[[theory/models_computation/L43_affine_measure_unsat/_index|L43]]'s
exact rational cone computation (UNSAT
with a hand-checkable core), and the whole ladder at once by L51 --
this claim's own (C4)/(C5) kill is the composition of Lemma N with
L51. Per-residue polynomial trajectories fall to
[[theory/models_computation/L90_polynomial_trajectory_impossibility/_index|L90]]
(the
polynomial generalization of L51). The encoding trajectory of any
strictly step-decreasing measure strictly drops across every
T-segment (the L17 segment facts behind this claim's (I) and (II)),
so by
[[theory/models_computation/L138_ms_localization_theorem/_index|L138]]'s
localization it is the boundary of an MS certificate:
[[theory/models_computation/L139_tie_forcing_theorem/_index|L139]]'s
Corollary S kills it in eventually per-residue polynomial form, and
[[theory/models_computation/L140_nonaffine_boundary_empty/_index|L140]]'s
shape (a) kills the lexicographic pairs whose primary is eventually
per-residue polynomial into Q_{>=0} and whose secondary is a
function of v_2(n+1), or of (n mod Q, min(v_2(n+1), K)), into any
well-founded order. Macro-step measures relaxing
strictness to segment boundaries localize to strict T-monovariant
search and inherit these constraints on the boundary trajectory --
that program lives on the macro-step claims, not here.

**Still open.** Three families are neither killed here nor by the
named successors: (1) matrix-shaped measures without the
standard-form convention -- permutation blocks realize exactly the
mod-p refinements, and dropping M[1,1] >= 1 breaks the
row-expansion argument of (C3); (2) measures whose well-founded
target does not embed in Q_{>=0} -- lexicographic pairs mixing an
affine magnitude with 2-adic data beyond the v_2(n+1)-keyed
secondaries L140 empties, ordinal-valued measures -- which L51's
rate propagation cannot reach; (3) certificate methods
that are not step-decreasing configuration measures at all
(RFC-style orders on derivations, match-bound and automata
certificates). Any survivor must consume unbounded 2-adic data or
genuine nonlinearity, and by
[[theory/models_computation/L42_cousin_kill_rig/_index|L42]]'s cousin-rig
discipline the +1
sign must enter essentially -- an argument invariant under the
3n-1 mirror is unsound. A candidate should be validated on orbit
samples and falsifier gates before any claim.
