---
name: theory/g2_divergence/L4951_p5_factorial_separated_consumers/_proof
title: "Proof: factorial and separated-band P5 counting criteria"
desc: |
  L4951: complete author-recorded argument with its scope and controls.
tags: []
sources: []
created: 2026-10-27T09:40:00Z
updated: 2026-10-27T09:40:00Z
---

# Proof: factorial and separated-band P5 counting criteria

***

Use the conventions of [[theory/g2_divergence/L4951_p5_factorial_separated_consumers/_index|the statement]].

Every summand (R_B(t))_r counts ordered r-tuples of distinct labelled
representations (b,a,p) at that integer translation. In particular the t=0
summand is (S_B)_r, and all summands are nonnegative. If S_B>=r,

```text
(S_B-r+1)^r <= (S_B)_r <= C^(r)_B.
```

For smaller S_B the displayed upper bound is immediate. This proves the
inequalities. Expanding (u)_3=u^3-3u^2+2u gives the signed formula, since
sum_t R_B(t)=sum_b |F_b||P_b|. Repeated-pair strata are subtracted exactly;
the zero-translation multiplicity is retained.

L1016 implies that an infinite P5 orbit has N_b=r_b(0)>=1 for every
b>=b_0. Thus S_B>=B-O(1), contradicting C^(r)_B=o(B^r).
For the separated criterion the zero translation alone gives

```text
D_rho(B) >= 2 sum_(ceil(rho*b_0)<=c<=B)
                  (floor(c/rho)-b_0+1)
            = B^2/rho+O_(rho,b_0)(B).
```

This contradicts D_rho(B)=o(B^2). The separated criterion uses eventual
occupancy directly; it need not bound a large count concentrated in one band.

All finite inequalities apply to arbitrary integer sets with band labels.
For example the bookkeeping sets F_3=P_3={12}, F_4=P_4={20},
F_5=P_5={40} have S=3 and C^(3)=6, so the selected fibre survives.
They are not claimed to be the complete P5 sets. The 3x-1 positive cycle
fails the large-band occupancy premise; 5x+1 does not inherit the ternary
no-band-skipping premise. A generic incidence identity proves no dynamical
exclusion without its missing arithmetic bound. ∎
