---
name: theory/models_computation/L9931_moving_offset_core_bound/_proof
title: "A moving-offset bound for finitely many power-family cores: proof"
desc: "A published two-logarithm estimate bounds each fixed number of later cores, while its coefficient cost prevents a uniform payment conclusion."
tags: []
sources: []
created: "2026-10-29T00:00:00Z"
updated: "2026-10-29T00:00:00Z"
---

# A moving-offset bound for finitely many power-family cores: proof

***

[[theory/models_computation/L9930_power_family_continuation/_index|L9930 supplies the original power-family path]]
and v=(9^s-1)/8. Every quantity below belongs to this source's actual
trajectory. Its affine composition gives

```text
x_t=(3^(2s+o_t)+D_t)/2^(t+3), D_0=-1,
D_(t+1)=D_t on an even step,
D_(t+1)=3D_t+2^(t+3) on an odd step.
```

The first step is odd, so D_1=5. The all-odd comparison sequence is
7*3^t-8*2^t; it is increasing and dominates either update. Also each
odd update makes D prime to 3, and an even update preserves it.
This proves the stated bounds for t>=1, with D_0 separately retained.

## Published input and its specialization

The external premise is
[[../library/bugeaud_laurent_1996_padic_distance_powers/theorem_3|Bugeaud--Laurent (1996), Theorem 3]],
in the authors' copy, Section 2, pages 2-4. Its setting and statement
are consumed as published; its general proof is not reconstructed here.
The cited formula is the page 4 display, with its field and unit
setting on pages 2-4. Finite checks below do not verify its general proof.

For E>=1 and C>=3 odd, not a power of 3, take alpha_1=3,
alpha_2=-C,b_1=E,b_2=1,p=2. Multiplicative independence follows
from a prime factor of C other than 3. Both are rational 2-adic
units, D=f=e=g=1, and log A_1=log3, log A_2=logC are valid height
parameters. Negative rational units are permitted. The theorem gives

```text
v2(3^E+C) <= [48 log3 logC/(log2)^4]
 *max(log(E/logC+1/log3)+log(log2)+0.4,10)^2.
```

The other max term 10log2 is smaller than 10. Using
log3<2, logC<bitlen(C), log2>2/3 bounds the prefactor by
486 bitlen(C). Also log3>1,logC>1 and
log(log2)+0.4<log2 bound the maximum by
max(bitlen(E)+2,10). Thus

```text
v2(3^E+C)<=500 bitlen(C) max(bitlen(E)+2,10)^2.
```

The particular pair (9,-7,s,1) similarly gives the first regenerated
depth an O((log s)^2) bound. Its coefficient cannot be reused unchanged
for the subsequent cores.

## Both actual valuations and the dependent face

At an odd core put E=2s+o_t,J=t+3,C=D_t+2^J. Then
1<C<=7*3^t and bitlen(C)<=2t+3, including t=0,C=7. Its odd
length k has k+J=v2(3^E+C). If C=3^q, LTE gives
v2(3^E+3^q)<=2, including E=q, whereas J+k>=4. Thus the
actual compatibility excludes the dependent face.

After the odd run,

```text
D'=3^k C-2^(J+k),
a+J+k=v2(3^(E+k)+D').
```

Here D'>=5 is odd and prime to 3, so (3,-D') is independent.
The same height bound at time t+k applies to D'. As E<=2s+t,
the published estimate gives

```text
t+k+3<=P(s,t),
t+k+a+3<=P(s,t+k)<=P(s,P(s,t)).
```

The coefficient P is increasing in t. Iteration proves the bound
A_r. Since P(s,t)=O((t+1)(log(s+t))^2), induction at fixed r gives
A_r=O_r((log s)^(4r)). The implicit constant depends on r.

## Fixed-depth return obstruction and an explicit threshold

For fixed r, A_r=o(s). Every native step satisfies T(x)>=x/2, so
T^t(v)>=(9^s-1)/2^(t+3). Relative to m=2^(2s-1)-1 this tends
to infinity uniformly for t<=A_r. If the halt occurred in fewer
than r cores, the same bound at its end would give 1>m, a
contradiction. Thus all r cores exist and remain above m for large s.

For an explicit sufficient condition put ell=bitlen(s),
M=max(ell+4,10), A=1000M^2. If t<=s, then P(s,t)<=A(t+3).
If 3A^(2r)<=s, induction through the 2r half-cores gives
t+3<=3A^(2r)<=s. For s>=13, the exact inequality
9^12>4*8^12 shows T^t(v)>m even when t<=s. Sufficient ell
values for r=1,2,3,4,5 are 45,96,150,206,264. At each threshold,
3A^(2r)<=2^(ell-1) and (ell+5)^(4r)<=2(ell+4)^(4r);
the latter ratio decreases thereafter, proving persistence.

This excludes only return below m in a fixed number of post-v cores.
It does not exclude F_2 peak capture, which can occur before return
below m. The [[research/models_computation/nonlinear_divisibility_reserves/compatible_continuations/power_continuation|remaining offset payment problem]]
requires a bound uniform in the number of actual cores. Neither
the O_r estimate nor repeated use of a fixed coefficient supplies it.

The positive-offset envelope uses the native plus sign. With 3x-1,
the same initial affine representation has D_1=-11 rather than 5;
with 5x+1 the multiplying powers are different. No termination
conclusion follows from a finite-depth estimate in any of these maps.
The four actual signed/quinary cycles remain controls for a proposed
global rank, and the level and score-window readouts have unpaid
edges on them. Positivity of isolated centres is not a separator.
