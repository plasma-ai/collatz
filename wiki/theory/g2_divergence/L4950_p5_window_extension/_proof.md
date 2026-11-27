---
name: theory/g2_divergence/L4950_p5_window_extension/_proof
title: "Proof: a fixed-source extension of the P5 windows"
desc: |
  L4950: complete author-recorded argument with its scope and controls.
tags: []
sources: []
created: 2026-10-27T09:40:00Z
updated: 2026-10-27T09:40:00Z
---

# Proof: a fixed-source extension of the P5 windows

***

Use the conventions of [[theory/g2_divergence/L4950_p5_window_extension/_index|the statement]].

The block multipliers are 9/8 and 27/16, and every anchor is at least
four. Thus anchors strictly increase to infinity, with consecutive ratio at
most 27/16+1/8<2. The first crossing of 2^b lies below 2^(b+1), so every
sufficiently large band is visited.

For the prefix of m blocks from the fixed z_0, let K=sum d_i, J=K+m,
and P_m=3^K/2^J. Iteration gives

```text
z_m=P_m(z_0+sigma_m),
sigma_m=(1/2)sum_(i=1)^m P_i^(-1),  0<=sigma_m<4.
```

The last bound follows from P_i>=(9/8)^i. Since m>=K/3,
P_m<=2^(beta*K). An anchor in band b therefore satisfies

```text
K >= (b-log2(z_0+4))/beta.
```

Because kappa<1/beta and z_0 is fixed, this eventually exceeds K'_b.
Its actual positive prefix supplies that past; the infinite future supplies
every prescribed finite L'_b, with all endpoint guards. Counting each integer
once still leaves at least one hit in every large band. Hence the cumulative
joint count, and also the past count, is at least B-O(1).

The conclusion concerns ordinary anchors of one fixed orbit. Sources allowed
to grow with b would invalidate the displayed comparison. The positive 3x-1
cycle has no strict growth and supplies no large-band occupancy. The 5x+1
blocks may jump over dyadic bands. Thus this consumer does not exclude either
control system. No universal count for the stated windows is proved. ∎
