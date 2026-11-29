---
name: theory/g2_divergence/native_remainder/L9133_ordinary_record_product
title: L9133 Ordinary record heights force unbounded homogeneous products
desc: An integer-spacing product bound at record heights characterizes divergence by unbounded homogeneous products for a positive shortcut orbit.
tags: []
sources: []
id: L9133
statement: |
  Let z_t=T^t(n)+1 for one positive integer n, where T(x)=(3x+1)/2
  for odd x and T(x)=x/2 for even x. Let O(t) count the odd T steps
  before time t, and mu(t)=3^O(t)/2^t. If t>0, z_0,...,z_t are
  distinct, and M=z_t is their strict maximum, put L=min_{j<t}z_j.
  Then mu(t)^2 >= M(L-1)/z_0^2. Consequently z_t tends to infinity
  if and only if sup_t mu(t)=infinity. In that case mu is also
  unbounded along the positions immediately before the even T steps.
status: proved
tier: 0
lean: Collatz.L9133.claim
depends_on: []
created: 2026-10-28T04:18:10Z
updated: 2026-11-24T18:27:42Z
---

# L9133 Ordinary record heights force unbounded homogeneous products

[[theory/g2_divergence/native_remainder/_index|..]]

[[theory/g2_divergence/native_remainder/L9133_ordinary_record_product/_proof|_proof]]: Distinct odd shifted values give a telescoping product; positivity and integer recurrence give the divergence equivalence.

***

This estimate uses the spacing of distinct ordinary integers. It does not
assert that the homogeneous product tends to infinity, or that a divergent
orbit has a strictly supercritical limiting odd-step density.

**Standing.** Author-recorded proof, tier 0. The
[[theory/g2_divergence/native_remainder/L9133_ordinary_record_product/_proof|proof]]
is elementary. The declaration named in the `lean:` field,
`Collatz.L9133.claim`, exists in the Lean corpus and passes the axiom audit
(propext, Classical.choice, Quot.sound; no sorry, no native_decide). No
`Fidelity.lean` pins and no independent whole-statement fidelity audit of
that declaration are retained, so the tier stays as recorded. The
[[research/g2_native_remainder/evidence/_index|finite evidence]] replays its
identities at the record heights of source 27 and a positive-forcing control;
the finite check is not its infinite warrant.

## Roadmap

The stated estimate is proved. Its use in
[[theory/g2_divergence/native_remainder/L9134_zero_event_dilation/_index|zero-event growth transport]]
still requires a comparison between two actual originals; the estimate
does not choose a smaller divergent source.
