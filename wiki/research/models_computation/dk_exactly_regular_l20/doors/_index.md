---
name: research/models_computation/dk_exactly_regular_l20/doors
desc: |
  Doors of L20: the walled refutation program against exact
  regularity (threshold-straddling sweeps, independent comparator
  semantics, independent minimization — all agreeing with the
  orbit oracle), the dormant state-complexity growth program
  (odd k, beyond k = 18, a structural account of the ~x1.8 rate),
  and the dormant cousin-rig extension tracking what a general
  (m, b) descent-automata page would need.
tags: []
sources: []
created: 2026-07-23T16:28:46Z
updated: 2026-10-07T21:23:57Z
---

# research/models_computation/dk_exactly_regular_l20/doors

[[research/models_computation/dk_exactly_regular_l20/_index|..]]

[[research/models_computation/dk_exactly_regular_l20/doors/cousin_rig_extension/_index|cousin_rig_extension/]]: Dormant door: extend the D_k regularity layer to cousin step
data (m, b) beyond (3, +1). The threshold form of L20's
_proof.md step 1 uses rho_p >= 0, which holds for b = +1; for
b = -1 the prefix functional can be negative and a no-dip prefix
(d_p < 0) can descend on a finite piece instead of nowhere. The
threshold trichotomy for odd m >= 3 and b = +-1 is claim L129
(held outside this cluster); this door tracks what a cousin-rig
D_k page would need from it.

[[research/models_computation/dk_exactly_regular_l20/doors/refute_exact_regularity/_index|refute_exact_regularity/]]: Walled door: the refutation program against exact regularity and
the exact minimal counts — hunt a semantic mismatch in the
comparator via complete per-class threshold-straddling sweeps
(past the exhaustive segment only at k = 18), an independent
DFA from different comparator semantics, and
independent minimization with a distinguishability certificate.
Walled by the exactness of the threshold decomposition
(_proof.md steps 1-2); every probe agrees with the orbit oracle.

[[research/models_computation/dk_exactly_regular_l20/doors/state_complexity_growth/_index|state_complexity_growth/]]: Dormant door: characterize the growth of the minimal D_k state
counts. The nine even-k data points grow about x1.8 per two
levels — exponential but far below the 2^k trie bound — and odd-k
minimal sizes are not claimed (a reviewer harness computes them).
Open program: minimal sizes at odd k, counts beyond k = 18, and a
structural account (which classes share comparators, how the
Beatty first-dip levels of L21 shape the state count) turning the
observed rate into a theorem.

***

The doors of L20: one walled refutation program and two dormant
extension programs, each on its own page.
