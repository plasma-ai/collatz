---
name: theory/models_computation/L9898_separable_energy_hinge_obstruction/_proof
desc: "Author proof with exact integer compatibility and explicit scope."
tags: []
sources: []
created: 2026-10-28T12:42:04Z
updated: 2026-10-28T12:42:04Z
---

# theory/models_computation/L9898_separable_energy_hinge_obstruction/_proof

***

## Native inequality and exact balances

[[theory/models_computation/L9883_local_feature_circulation/_index|L9883 defines the actual q and local data f=(q,H,b0,b1,b10)]].
[[theory/models_computation/L9893_complete_window_odd_lift/_index|L9893 reduces strict descent to S(n)-S(E(n/2))>k(n/2)]]
on every even unit source n>1. Set S(1)=0.

The retained assets `hinge_dual_exact.json` and
`joint_fit_dual_exact.json` contain 18 and 17 positive rational weights,
each of total mass one, on literal even unit sources. The checker computes
each exit m=E(n/2), its clock k, and every intervening native step.
In both balances, the weighted H drop is nonpositive, every local f
indicator with H<=64 cancels exactly, and the weighted clock is positive.
The local cancellations therefore permit arbitrary signed corrections on
this explicitly bounded set, not merely nonnegative corrections.

For each q,p form the signed finite measure with atoms

```text
z(x)=Q_p(x)/H(x)^(p+2),
weight = +y H(n)^(p+2) at x=n,
weight = -y H(m)^(p+2) at x=m,
```

keeping only endpoints of state q and omitting the halt value. The weighted
hinge drops are F_+(t)=integral(z-t)_+ dmu and
F_-(t)=integral(t-z)_+ dmu. These are piecewise affine functions of t
with breakpoints exactly at the retained z values. The checker verifies
nonpositivity at all breakpoints and at zero, and verifies total mass
mu(R)<=0. Above the largest breakpoint, F_+=0 and F_- has nonpositive
slope. Below zero, F_-=0 and F_+(t)=F_+(0)-t mu(R)<=0. Therefore
both are nonpositive for EVERY real threshold, not only a sampled grid.
The positive scaling that converts rational thresholds to integral
coefficients does not change any sign.

The first certificate needs 130 breakpoint/orientation checks and the
second 128. Their weighted clocks are, respectively,

```text
238104886932825420445685681237223721124563752102561003408830981217337619056 /
133932232919279197017402338740599747008516130788369040551092014851692017411,

730530752157302320043927878304739368946994990360219391772711809572034797 /
209209113848287467181046664570819043738297652263493544155353825368553659.
```

Every allowed raw feature has nonpositive weighted drop. Thus so does S,
contradicting the strictly positive weighted clock that payment requires.
The second certificate also has nonpositive drop for every q-guarded
fixed centroid piece [2Q1-HQ0]_+. This proves the stated enlargement's
exclusion. No floating-point dual or stored feature matrix is trusted.

## Exact escape and scope

At q=17, the centroid piece has positive weighted drop against the first
certificate, as recomputed from the same literal inputs. It does not
escape the second certificate. The retained `joint_hinge_common.json`
gives the two directions and exact positive gains stated on the card;
the checker recomputes all four gains. These pieces use HQ0 and can
depend non-monotonically on height. They are outside the separable class.
An escaping weighted column does not prove pointwise payment.

The cutoff H<=64 is a hypothesis. The certificates do not cancel arbitrary
corrections at all larger heights. Nor does the result assert a uniform
obstruction for every finite cutoff, every nonlinear recovery, or general
finite lexicographic tuples. All endpoints are obtained from the same
native source used in their edge; independent CRT or profile realizers
play no role. The known signed control cycles preclude strict global
descent of every total candidate on those control maps.
