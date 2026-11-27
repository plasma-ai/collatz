---
name: theory/models_computation/L10915_local_switch_height_growth/_refutation
title: "Uniform local switch-height growth \u2014 refutation"
desc: "An ordinary native root family produces unbounded jumps of the fully priced switch ratio, without refuting a global uniform bound."
tags: []
sources: []
created: 2026-10-29T05:20:00Z
updated: 2026-10-29T05:20:00Z
---

# Uniform local switch-height growth — refutation

***

Let g>=1. CRT supplies W modulo Rp^2 with

```text
q^(g+1)W=R (mod p^2), q^g W=106 (mod R).
```

Among three consecutive positive representatives choose one for which
the root below has no predecessor. Their y_0 residues modulo p are
three distinct classes, while only y_0=0,-1 modulo p allow predecessors.
Thus 0<W<3Rp^2. Put

```text
u_0=(q^(g+1)W-R)/p^2, u_1=(q^g W+1)/p,
y_0=q u_0, s=(y_0+9)/R.
```

Both u_0,u_1 and s are positive integers. The identities
qu_1=pu_0+1 and q^g W=pu_1-1 show that the same root s has the
native epsilon word 01 followed by g zeros. Positivity, the physical
coset y_0=106 modulo R and every native guard hold. u_1 is odd and
3-free, while W has bounded size independent of g.

At prefixes 01 and 010, respectively, the full prices satisfy

```text
M_after=p M_before-q,
P_before=(u_0)_*u_1, P_after=(u_0)_*W_*.
```

In particular M_after/M_before>=p-1, and
u_1/W_*>q^g/p. Since one switch is added,

```text
Z_after/Z_before >=(p-1)^2 q^(3g)/(4096 p^3).
```

This tends to infinity. The first instance g=1 has
s=1637907,W=5303587; g=2 has s=184090131,W=4656944.
The root sizes obey log2 s=7g+O(1). Thus the source still pays these
finite examples; no single ordinary survivor is constructed.
