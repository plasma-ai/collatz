---
name: theory/g1_tower/L3483_evaluation_fiber_quotient
title: Primitive cone bounds and the shared evaluation fiber
desc: |
  Odd saturation preserves the primitive cone optimum. Added coefficient
  equations act through the shared zero-evaluation fiber, with an exact
  selected-direction cost. A fixed finite set of nonzero residual directions
  cannot supply unbounded primitive bounds.
tags: []
sources: []
id: L3483
statement: |
  Let K be a finite-rank free abelian group, E:K->Gamma a surjection onto
  an integer lattice, F=ker E, and ell:K->Z^r. Choose lifts k_i of a basis
  gamma_i of Gamma. Then E(ker ell) consists exactly of sum a_i gamma_i
  with sum a_i ell(k_i) in ell(F); the least positive scalar transporting
  such a direction is the order of that residual class in Z^r/ell(F),
  when torsion. For rank-two Gamma contained in
  Lambda_T(alpha)={(a,b):a alpha+b=0 mod 2^T}, alpha in Z_2, define
  Q_T(Gamma)=sup 2^T gcd(a,b)_odd/(a+b) over nonzero a,b>=0 in Gamma.
  Odd saturation preserves Q_T. If det Gamma=2^d o with o odd, its odd
  saturation is Gamma+2^d Z^2, and Q_T is 2^T divided by the least
  nonzero positive-cone norm in that saturation. Every such bound is at
  most the least positive representative of alpha modulo 2^T. A fixed
  direction with w=v2(a alpha+b)<infinity has bound at most
  2^w gcd(a,b)_odd/(|a|+|b|) under every scalar transport into Lambda_T.
status: proved
tier: 0
lean: Collatz.L3483.claim
depends_on: []
created: 2026-10-26T00:00:00Z
updated: 2026-12-09T08:08:24Z
---

# Primitive cone bounds and the shared evaluation fiber

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3483_evaluation_fiber_quotient/_proof|_proof]]: Exact integral lifts give the simultaneous residual quotient; odd
saturation and a cone count retain every part of the primitive bound.

***

The [proof](_proof.md) is elementary and author-recorded, tier 0. It supplies
an exact operation on an integer coefficient kernel, including its fiber;
the evaluated image alone need not determine the next image. It proves no
H1 estimate or obstruction to every auxiliary construction.

The
[[research/spine_potential/g1_tower_kill_l527/nonlinear_values/evaluation_fibers/_index|whole-block experiments retain the shared fiber and separate transport from changes of direction]].
Their
[[research/spine_potential/g1_tower_kill_l527/nonlinear_values/evaluation_fibers/evidence/_index|exact evidence reconstructs the kernels, quotients, cone minima and signed controls]].
The residue ceiling is compatible with unbounded certificates on words that
have no positive integer realizer; it is not a prohibition on proving that
the realizer cannot exist.

The declaration named in the `lean:` field, `Collatz.L3483.claim`, exists in
the Lean corpus and passes the axiom audit (propext, Classical.choice,
Quot.sound; no sorry, no native_decide). No `Fidelity.lean` pins and no
independent whole-statement fidelity audit of that declaration are retained,
and no independent review is claimed, so the tier stays as recorded. Nothing
remains open in the stated elementary proposition. The cofinal estimate
needed for L527 is open.

**Verification record.** The complete statement and proof are author-recorded.
They use elementary integer lattice and quotient arguments, with no imported
value theorem. The linked executable checks cover the stated finite image
and fiber experiments; they do not independently review the proof or prove
an asymptotic H1 estimate.

## Roadmap

The stated odd-saturation, evaluation-fiber, and fixed-direction ceiling propositions are closed at author standing (tier 0), with `Collatz.L3483.claim` landed in the Lean corpus.

- [ ] Independent adversarial verification (tier 1) or whole-statement fidelity audit with a non-author clean Lean gate (tier 2).
- [ ] Supply the cofinal primitive H1 estimate needed for [[theory/spine_potential/L527_g1_tower_kill/_index|L527]] in [[research/spine_potential/g1_tower_kill_l527/nonlinear_values/evaluation_fibers/_index|the evaluation-fibers sketch]].
