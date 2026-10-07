---
name: research/models_computation/dk_exactly_regular_l20/doors/cousin_rig_extension
desc: |
  Dormant door: extend the D_k regularity layer to cousin step
  data (m, b) beyond (3, +1). The threshold form of L20's
  _proof.md step 1 uses rho_p >= 0, which holds for b = +1; for
  b = -1 the prefix functional can be negative and a no-dip prefix
  (d_p < 0) can descend on a finite piece instead of nowhere. The
  threshold trichotomy for odd m >= 3 and b = +-1 is claim L129
  (held outside this cluster); this door tracks what a cousin-rig
  D_k page would need from it.
tags: []
sources: []
status: dormant
created: 2026-07-23T16:30:00Z
updated: 2026-10-07T20:51:07Z
---

# research/models_computation/dk_exactly_regular_l20/doors/cousin_rig_extension

[[research/models_computation/dk_exactly_regular_l20/doors/_index|..]]

***

**Dormant** (nothing wrong; the general form lives in a
claim outside this cluster and nobody has assembled the extension).

**The boundary.**
[[theory/models_computation/L20_dk_exactly_regular/_proof|L20's _proof.md]]
step 1 splits on the sign of
d_p = 2^j - 3^{a_p} and uses rho_p >= 0 to kill the d_p < 0 branch
for every n >= 1. That inequality is exactly where b = +1 enters:
the rho recursion rho' = m^v rho + v b 2^i stays nonnegative only
for b > 0. At b = -1 the functional can be negative and the
d_p < 0 branch can admit solutions: there the class members that
descend at step j are those in the finite piece
1 <= n <= ceil(rho_p/d_p) - 1, so D_k is no longer a union of rays
{n >= N_p}. So L20's statement is scoped to (3, +1), and the
regularity of cousin-rig descent sets is not a corollary of its
proof.

**The program.** The threshold trichotomy for odd m >= 3 and
b = +-1 — rays at d_p > 0, finite pieces at d_p < 0 with
rho_p < 0 (possible only for b = -1), empty otherwise — is claim
[[theory/models_computation/L129_dk_machine_rederivation/_index|L129]]
(proved, tier 0), held
outside this cluster; a cousin-rig D_k regularity page would cite
its case analysis in place of _proof.md step 1, keep the same
encoding convention (LSB-first canonical, complete DFA), and
re-derive the per-class collapse of _proof.md step 3, which
rests on "all
inequalities point the same way" and must be reargued where finite
pieces enter (a finite piece is still regular, so regularity itself
should survive; the collapsed one-threshold-per-class form does
not). Nothing here is blocked; the door is dormant until someone
wants cousin-rig descent automata.
