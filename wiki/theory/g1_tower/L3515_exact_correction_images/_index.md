---
name: theory/g1_tower/L3515_exact_correction_images
title: Exact images of high-degree correction sources
desc: The literal correction-image module has a finite-dimensional description with both its dyadic contact and its necessary odd congruence.
tags: []
sources: []
id: L3515
statement: |
  Let p>=3 be odd, q=2/p, and f an integer-coefficient formal
  power series with f_0=1. Fix D>=1 and 1<=J<L. Suppose
  h=gcd(f_1,...,f_(L-J)) is positive and odd. Let I be the
  Z-module of images p^L P(q,z), where
  P=sum_(k=1..D) A_k(x)z^k-[sum A_k(x)f(x)^k]_(<=L),
  A_k lies in x^J Z[x], and deg A_k<=L. For an integer r
  congruent to f(q) modulo 2^(L+1), I is exactly the set of
  integer polynomials R of degree at most D satisfying:
  every coefficient of R is divisible by 2^J;
  R(r)=0 modulo 2^(L+1); and R(1)=0 modulo h.
  The constant polynomials in I are exactly 2^(L+1)h Z.
  No small-height assertion follows from this module identity alone.
status: proved
tier: 0
lean: Collatz.L3515.claim
depends_on: []
created: 2026-10-27T14:37:41Z
updated: 2026-12-09T08:08:24Z
---

# Exact images of high-degree correction sources

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3515_exact_correction_images/_proof|_proof]]: Specialization fibers and one finite coefficient gcd determine every image, including its constant subgroup.

***

The [proof](_proof.md) is author-recorded at tier 0. The declaration
named in the `lean:` field, `Collatz.L3515.claim`, exists in the Lean corpus
and passes the axiom audit (propext, Classical.choice, Quot.sound; no sorry,
no native_decide). No `Fidelity.lean` pins and no independent whole-statement
fidelity audit of that declaration are retained, so the tier stays as
recorded. The
[[theory/g1_tower/L3516_controlled_correction_lift/_index|controlled lift theorem]] supplies the separate cost estimate.
The [[research/spine_potential/g1_tower_kill_l527/nonlinear_values/modular_contact/image_lifts|image construction]] explains its place in the open L527 argument.

The odd congruence cannot be discarded, including when the odd gcd is
divisible by the multiplier. Arithmetic identities apply to both offset
signs; no sign guard or integer non-realization follows from the module
identity.

## Roadmap

The stated finite-dimensional correction-image module description is closed at author standing (tier 0), with `Collatz.L3515.claim` landed in the Lean corpus.

- [ ] Independent adversarial verification (tier 1) or whole-statement fidelity audit with a non-author clean Lean gate (tier 2).
- [ ] Resolve the inhomogeneous image and sign-guarded cofinal cost problem in [[research/spine_potential/g1_tower_kill_l527/nonlinear_values/modular_contact/image_lifts|the modular-contact image-lifts sketch]].
