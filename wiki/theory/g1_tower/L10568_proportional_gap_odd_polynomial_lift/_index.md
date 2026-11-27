---
name: theory/g1_tower/L10568_proportional_gap_odd_polynomial_lift
desc: A five-column adjugate gives cofinal odd polynomial membership, with quadratic degree and a fully charged insufficient height bound.
tags: []
sources: []
id: L10568
statement: On either progression of L10567, put delta*=D+1, L=2hm-h^2-(D+1)^2 and J=floor((26(m-D-1)+275)/20). The normalized outer u-source P of L10563 has P(0)=1, degree L, and P=1 modulo 2^J coefficientwise over Z_(2)[t]. A five-column adjugate of Gamma(t^(e+j)P), divided by the two-part of its constant minor and multiplied by a^(5(L+22h)), gives an integral polynomial multiplier of degree at most 5L whose original input at u=1 lies in the odd class of L10567. Its coefficient 1-norm has logarithm at most 5(L+22h)log2(a)+O(h). Grouping at y=1 reduces the degree bound to 5 floor(L/10), with the same point input and height bound. This proves cofinal membership, not a useful original-bank margin.
status: proved
tier: 0
depends_on:
- L10563
- L10567
created: '2026-10-29T00:00:00Z'
updated: 2026-10-29T11:25:45Z
---

# theory/g1_tower/L10568_proportional_gap_odd_polynomial_lift

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L10568_proportional_gap_odd_polynomial_lift/_proof|_proof]]: A five-column adjugate gives cofinal odd polynomial membership, with quadratic degree and a fully charged insufficient height bound.

***

**Standing.** Author-recorded auxiliary result, tier 0. No independent verification,
strict-keystone ruling, fixed-tape exclusion or whole-pillar conclusion is asserted.

[[theory/g1_tower/L10568_proportional_gap_odd_polynomial_lift/_proof|The proof]] gives the precise construction and limitations.

**Dependency roles.** [[theory/g1_tower/L10563_proportional_gap_scalar_deformation/_index|L10563 supplies the direct source deformation and its homogeneous coefficient estimate]]; [[theory/g1_tower/L10567_proportional_gap_odd_value_class/_index|L10567 supplies the exact odd-class value and original-bank consumer]].

## How to verify

Read the proof and its named premises. From the repository root, run:

```sh
uv run --no-sync python -O wiki/research/spine_potential/g1_tower_kill_l527/proportional_gap/evidence/main.py --odd-descent-only
```

[[research/spine_potential/g1_tower_kill_l527/proportional_gap/evidence/_index|The evidence contract]] states the finite domain,
exact arithmetic, retained witnesses and limitations. The uniform arguments
remain author-recorded proofs; finite replay does not promote their standing.

## Roadmap

The stated auxiliary result is complete. The useful cofinal coefficient bound
for the prescribed odd class remains open in
[[research/spine_potential/g1_tower_kill_l527/proportional_gap/odd_descent|the affine polynomial sketch]].
