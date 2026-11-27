---
name: theory/spine_potential/L10853_one_age_head_moment_nonexpansion/_refutation
desc: "One-age nonexpansion fails at low moments by exact complete-band witnesses and at the eighth moment by the all-odd family. Complete argument."
tags: []
sources: []
created: 2026-10-29T00:04:10Z
updated: 2026-10-29T00:04:10Z
---

# theory/spine_potential/L10853_one_age_head_moment_nonexpansion/_refutation

***

Use the positive shortcut map T(x)=x/2 for even x and (3x+1)/2
for odd x; lambda_t(z)=3^o_t(z)/2^t. Put sigma=7/20,
w(z)=2^((7/5)v_3(z+1))/(z+1)^(7/4), B_H=[2^H,2^(H+1)), and
W_H=sum_(B_H)w. Let ell(x)=max(1,floor(log_2 x)), R(x)=T^ell(x)(x),
and tau_g(z) be its actual successive sample times. Set

```text
gamma(z)=min{g>=1:R^g(z)<=z/2}, infinity allowed,
p_g(z)=1_(g<gamma(z))lambda_tau_g(z)^sigma,
a(z)=sum_(g>=3)p_g(z),
V_(H,g,q)=sum_(z in B_H)w(z)p_g(z)^q.
```

The threshold belongs to the original z. Every source keeps its complete
actual future; an infinite head and its cycle tail are not removed.

For q=2 and q=3/2 the following intervals are rational enclosures of
V_(H,7,q)/V_(H,6,q), not rounded equalities:

| H | q | Lower bound | Upper bound |
| --- | --- | --- | --- |
| 21 | 2 | 1.3852840658216 | 1.3852840658218 |
| 22 | 2 | 1.9126365105712 | 1.9126365105715 |
| 22 | 3/2 | 1.0649619073550 | 1.0649619073553 |

There are exactly 710 age-six survivors in B_21 and 957 in B_22.
The checker enumerates every original in those bands, retaining only
those whose first six sampled endpoints exceed THEIR original half
threshold. It replays every emitted path independently in Python.
For q in {3/2,2}, put e=14q, an integer. The coefficient's fortieth power is

```text
[w(z)lambda_t(z)^(sigma*q)]^40
 = 2^(56 v_3(z+1))*3^(e o_t(z)) / [(z+1)^70*2^(e t)].
```

Exact integer fortieth-root brackets at scale 2^80 enclose both moments.
The lower numerators of V_7-V_6 in units 2^-80 are respectively
45080402028120234, 43821937549307380 and 1267735109190983, all positive.
This certifies failures at the displayed cutoff, not at every possible
larger cutoff and not for a positive-defect allowance.

For q=8 use z_H=2^(H+1)-1. Its first H steps are all odd,
R(z_H)=2*3^H-1>z_H/2, and w(z_H)=2^(-7(H+1)/4). The
[[theory/spine_potential/L10851_head_moment_decoupling/_index|explicit source-band bound]] gives

```text
V_(H,1,8)/V_(H,0,8)
 >= [8*2^(7/4)]^(-1)*2^(((14/5)log_2(3/2)-1)H).
```

The exponent is positive, since 3^14>2^19. The ratio tends to infinity,
so first-age nonexpansion at q=8 fails after every finite band cutoff.
This says nothing against a growing HEAD_8 bound for the complete late
sum. The repair keeps actual bursts and uses two-window signed defects.
