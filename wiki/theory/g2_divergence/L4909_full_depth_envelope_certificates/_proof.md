---
name: theory/g2_divergence/L4909_full_depth_envelope_certificates/_proof
title: "Finite certificates for the full depth envelope: proof"
desc: "Positive ternary growth gives a finite full-envelope cutoff and an exact even-head identity."
tags: []
sources: []
created: 2026-10-27T12:50:00Z
updated: 2026-10-27T12:50:00Z
---

# Finite certificates for the full depth envelope: proof

***

Write z=x+1. At an odd step z'=3z/2; at an even step
z'=(z+1)/2<=3z/2. Thus z(T^s x)<=(3/2)^s z(x), and

```text
2^(3d(T^s x)-2s) <= (x+1)^3*(27/32)^s.
```

The upper bound tends to zero. Since the score at time zero is
nonnegative, its integer maximum is attained at a finite clock. Taking
s=0 in the corresponding uniform upper estimate gives
D(x)<=3 log2(x+1).

For 0<=s<k the state 2^(k-s)u is even, so its current depth is zero.
At time k the remaining orbit is exactly u's orbit. Its scores are shifted
by -2k. The time-zero score is zero if k>0, and D(u)>=0 handles k=0.
This proves the even-head identity and its sufficient zero-envelope
certificate.

For the final assertion, apply the same growth inequality from x=T^t(n).
For every s>=0,

```text
2^(3d(T^s x)-2(t+s))
 <= (x+1)^3*2^(-2t)*(27/32)^s <= 2^B.
```

The observed maximum B is attained and no future score exceeds it.
Thus the cutoff certifies the entire future without assuming convergence.

## Scope and controls

The arithmetic uses one positive ordinary integer and the real growth
factor 3/2. The analogous quinary ratio is 125/32>1 and does not prove
finiteness by this argument. Signed ternary also has an upper growth bound;
the certificate excludes none of its cycles. Current depth zero by itself
is not a bound on D. ∎
