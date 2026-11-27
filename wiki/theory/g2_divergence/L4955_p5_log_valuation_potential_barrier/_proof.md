---
name: theory/g2_divergence/L4955_p5_log_valuation_potential_barrier/_proof
title: "Proof: a coefficient barrier for linear P5 log-and-valuation potentials"
desc: |
  L4955: complete author-recorded argument with its scope and controls.
tags: []
sources: []
created: 2026-10-27T09:40:00Z
updated: 2026-10-27T09:40:00Z
---

# Proof: a coefficient barrier for linear P5 log-and-valuation potentials

***

Use the conventions of [[theory/g2_divergence/L4955_p5_log_valuation_potential_barrier/_index|the statement]].

Put n=z+4. The inverse maps become n->8n/9 and
n->(16n+36)/27. For odd v>=3 choose 1<=c<=127, 3 not dividing c,
with c*3^v=49 modulo 64. Such a c exists by taking the odd residue
modulo 64 and, if necessary, adding 64. Set h=(c*3^v-1)/4 and z=9h-4.
Then h=12 modulo 16 and h=2 modulo 3, so both z and g_3(z) are
positive depth-three anchors, and

```text
(v2(z+4),v3(z+4))=(2,2),
g_3(z)+4=4c*3^(v-1),
(v2(g_3(z)+4),v3(g_3(z)+4))=(2,v-1).
```

The real ratio tends to 27/16. Bounded H cannot compensate for a positive
a as v tends to infinity, proving a<=0.

For every integer r>=5 choose a bounded positive odd h, coprime to three,
such that v3(4*2^r*h+1)=1. Modulo nine, multiplication by 4*2^r is
invertible; either residue 2 or 5 gives 4*2^r*h+1 congruent to 3 or 6,
and an odd representative can be chosen bounded by 17. With n=9*2^r*h,
the corresponding depth-three inverse is valid, and its input/output
valuations are (r,2) and (2,0). Its real ratio is again bounded and tends
to 27/16. If b<0 the potential drop tends to minus infinity, so b>=0.

Finally apply the telescoped inequality to the m-step pure depth-two chain
from n=8*9^m to n=8^(m+1). Each z=n-4 is positive and has depth two.
The total odd cost is 2m, and therefore

```text
m[kappa*log2(9/8)+2a-3b]+O(1) >= 2m.
```

Letting m tend to infinity and using a<=0,b>=0 gives the claimed lower
bound for kappa. This does not rule out distributional, adaptive, or
unbounded-correction potentials. The signed control has a positive P5
cycle and cannot have a potential paying every positive cost on that cycle;
no generic sign-insensitive exclusion follows. ∎
