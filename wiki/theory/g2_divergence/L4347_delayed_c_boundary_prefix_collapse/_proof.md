---
name: theory/g2_divergence/L4347_delayed_c_boundary_prefix_collapse/_proof
title: Delayed C-boundary circuits collapse to ordinary prefixes — proof
desc: |
  Complete argument with original coefficient prices, full content and control scope.
tags: []
sources: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T00:00:00Z
---

# Delayed C-boundary circuits collapse to ordinary prefixes — proof

***

Use the shortcut prefix updates P_(t+1)=m*P_t at an expanding
step and P_(t+1)=P_t+(0,beta*2^t) at a contracting step. Here m
is odd, and beta is an odd integer. Fix a word E^e C^k E from T and set
S=e+k, U=T+S. For d>=1 suppose S-d-2,S-d-1,S-d all lie in
the C run. Put v=(1,-3,2) at those positions and zero elsewhere,
and use the original weights rho_t=2^(S-t).

## Exact identity

The original price is 12*2^d. Its shifted row at j is

    F_j=2^(d+1)*(2P_(U-d-2+j)-3P_(U-d-1+j)+P_(U-d+j)).

For j<=d, the two prefix updates within this expression are C updates.
Their deposits are in ratio two, so the expression is zero as a complete
row, not merely after evaluating the source. At j=d+1 it becomes

    2^(d+1)*(2P_(U-1)-3P_U+P_(U+1))
      =2^(d+1)*(m-1)*P_(U-1)
         +(0,beta*(m-3)*2^(U+d)).

For m=3 this is exactly 2^(d+2)*P_(U-1), for either sign of beta.
In the positive ternary case the last C state is z_(U-1)=2w-1,
w=z_U even. The normalized evaluation at the first failure j=d+1
is 2w-1>0. The entire content is
2^(d+2)*gcd(a_(U-1),E_(U-1)). Its primitive row equals the ordinary
prefix's primitive row and has precision U-1, because that prefix has
odd leading coefficient and odd evaluated state. The extra d+2 powers
of two therefore yield no primitive gain.

## Why the first-shift reduction loses higher information

For z=6, T=0, the actual word ECCCE has S=4 and w=2. The coefficient
vector (0,1,-3,2,0) has price 24, F_0=F_1=(0,0), and
F_2=(24,48), evaluating to 192. Its first-shift triple is zero but its
second-shift output is nonzero. Here the first-shift triple means
(sum v_t*z_(T+t), sum rho_t*v_t*a_(T+t+1), sum v_t*z_(T+t+1)).
Consequently the kernel of this three-coordinate first-shift compression
is not contained in the kernel of the second-shift output.

The circuit itself is nongenuine. Adding it to a genuine vector preserves
the final odd coefficient and the earlier zero constraints, while changing
the higher output. Thus discarding these circuits can also discard genuine
directions. The circuit-alone output still collapses to a prefix; combining
it with source-changing directions requires a new full-content calculation.
No useful gain for such combinations is asserted here.

## Controls and scope

For multiplier five the residual constant above is nonzero and must remain,
with the shift z=3x+1=1 mod 3. The signed ternary case has the same
scaled-prefix identity; its fixed point z=0 has a vanishing prefix and is
excluded from any nonzero consumer. There is no appeal to real convergence for
nonvanishing. The evidence reconstructs 41 positive ternary cases and 270
signed/quinary identities from their original integer prefixes.
