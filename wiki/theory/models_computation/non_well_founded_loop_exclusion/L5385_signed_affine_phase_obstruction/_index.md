---
name: theory/models_computation/non_well_founded_loop_exclusion/L5385_signed_affine_phase_obstruction
desc: "Signed affine translations cannot repair the fixed critical semidefinite phase with leading state zero."
tags: []
sources: []
id: L5385
statement: |
  Identify (x,y,z) with the real symmetric matrix ((x,y),(y,z)), and let
  D={(x,y,z):z>=0}. Set F0(x,y,z)=(x+z,z,z),
  T0(x,y,z)=(x-2y+3z,z,z), A0=F0, B0(x,y,z)=(x+z,y,z), C0=T0.
  For U in {F,T,A,B,C} let U(X)=U0(X)+p_U, where p_U is arbitrary
  except that (p_U)_z>=0. Composition acts on columns. Suppose each of
  AF-FA, BF-TA, CF-FB, AT-TB, BT-FC and CT-TC is positive-semidefinite
  at every X in D. With leading state 0, suppose A(0)-T(0),
  B(0)-F(F(0)) and C(0)-T(F(0)) are positive-semidefinite.
  Let R(x,y,z)=x, and suppose R(F(X))-R(X)>=0 and
  R(T(X))-R(C(X))>=0 for every X in D.
  Then (p_U)_z=0 for every U, (p_F)_x=0 and (p_T)_x=(p_C)_x.
  Every state reachable from 0 by these five maps has z=0, and both
  dynamic comparisons are equalities on all such states.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T14:14:25Z
---

# theory/models_computation/non_well_founded_loop_exclusion/L5385_signed_affine_phase_obstruction

[[theory/models_computation/non_well_founded_loop_exclusion/_index|..]]

[[theory/models_computation/non_well_founded_loop_exclusion/L5385_signed_affine_phase_obstruction/_proof|_proof]]: Zero-bottom carry defects and leading boundaries force every reachable dynamic margin to vanish.

***

This closes the signed-translation repair of the fixed algebra in the
[[research/models_computation/non_well_founded_loop_exclusion/cone_interpretations|semidefinite construction]].
States themselves need not be positive-semidefinite; the order compares
their differences. The domain permits arbitrary signed x and y, and
every translation may have signed x and y coordinates.

The [proof](_proof.md) uses only the six constant carry defects and the
three boundaries. It does not depend on a solver verdict or on L5383.

## Standing

Author-recorded, tier 0, without independent review or Lean verification.
The leading state is exactly zero. Translating an arbitrary leading
state with positive z to zero would change D, so this statement does
not claim that normalization without changing its hypotheses.

## How to verify

Compute the bottom coordinates of the six carry defects. Their sum is
zero, so positivity makes each zero. Check the boundary deductions and
then the middle coordinates of the resulting zero-bottom PSD matrices.

## Roadmap

The stated author argument has no remaining gap. Other linear phases,
other invariant domains and leading states with positive z are outside
its scope. It supplies no general affine obstruction or cycle theorem.
