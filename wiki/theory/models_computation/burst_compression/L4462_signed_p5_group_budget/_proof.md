---
name: theory/models_computation/burst_compression/L4462_signed_p5_group_budget/_proof
title: "A dominant source in the signed P5 identity"
desc: "The exact bank identity A+11B=1-Q excludes every zero subsum containing the source."
tags: []
sources: []
created: 2026-10-27T16:43:58Z
updated: 2026-10-27T16:43:58Z
---

# A dominant source in the signed P5 identity

***

For depths k_i in {2,3} and complete even tails e_i=1, let

```text
8u_next=9u+1 (k=2),       16u_next=27u-1 (k=3),
u=(z+1)/3,               u_0 positive odd.
```

Set q_i=2^(k_i+1)/3^k_i, Q_i=product_(h<i) q_h. Define

```text
A=sum_(k_i=2) Q_i/9,     B=sum_(k_i=3) Q_i/27.
```

Term by term 1-q_i is 1/9 at k=2 and 11/27 at k=3, so

```text
A+11B=1-Q_r,             A>=0, B>=0, 0<Q_r<1.
```

The elementary signed deposits, divided by 3^N, have positive sum A and
negative magnitude B. Thus their negative magnitude is strictly less than
3^N/11, while the source is X=3^N u_0>=3^N. The same bound holds after any
grouping, since cancellation inside a group can only reduce the sum of
negative magnitudes. Every subset containing X consequently has positive
sum. In fact |G_l|<3^N<=X for every group, so the actual height is H=X.

For a contiguous group its local E is odd and not divisible by 3: the first
deposit determines parity, and the last deposit determines its residue
modulo 3. The source u_0 and all actual intermediate u are odd. Hence the
exact form product, with coordinates at infinity and 3 and total at 2, is

```text
core_(2,3)(u_0) * product_l |E_l| / 2^L.
```

Apply [[theory/models_computation/burst_compression/L4460_distinguished_subsum_budget/_index|the distinguished-subsum theorem]] with a_i=1, S={2,3}, T={2}. At fixed group count, every
exceptional subspace is accounted for by ND0. This handles internal bounded
blocks without bounding a merge cost or changing the source.

This is a signed-budget result only. It supplies no cofinal grouping
with a power saving, excludes no formal two-adic orbit by itself, and does
not supply general H2 coverage by P5. The [[theory/models_computation/burst_compression/L4464_no33_signed_deposit_floor/_index|no-33 fixed-group product floor]] remains in force. All constants still depend on the fixed
dimension.

The coordinate substitution follows from z=3u-1 and the complete
burst recurrence in [[theory/models_computation/burst_compression/L4461_positive_burst_group_budget/_index|the positive burst identity]]: for k=2 the additive term is 4-3=1,
and for k=3 it is 8-9=-1. After the first P5 burst z is 2 modulo 3,
so u is an ordinary positive odd integer. No formal seed is substituted
for that integer.
