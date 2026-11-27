---
name: theory/models_computation/annular_gluing/L5001_anchored_boundary_tightness/finite_elimination
title: "Finite elimination and the tightness equivalence"
desc: "Monotone finite-domain envelopes retain cycles and exact exterior addresses; their pointwise finiteness is C-equivalent."
tags: []
sources: []
created: 2026-10-26T06:28:43Z
updated: 2026-10-26T06:28:43Z
---

# Finite elimination and the tightness equivalence

***

Write S(n)=(3n+1)/2^v2(3n+1), n_t=S^t(n), and j(n)=floor(log2(n))
on positive odd integers. Let B=2^J and stop an orbit at its first hit of 1 or of an actual integer
at least B. Denote that time by T_B(n); set T_B(n)=0 for n>=B or n=1.
If an interior cycle prevents exit, retain it and put the value at infinity.
For definiteness the tested boundary baseline is b(n)=8*j(n), b(1)=0.
Define

    U_B(n)=max_(0<=t<=T_B(n)) [t+b(n_t)].             (9)

An infinite stopped path has U_B(n)=infinity. Formula (9) is exact hierarchical
elimination with every exterior address retained. It is the minimal majorant
of b satisfying the interior inequalities

    U_B(n)=max(b(n),1+U_B(Sn)), 1<n<B,

and U_B=b on the exterior. The maximum with b is deliberate: the raw exit
value T_B+b(n_T) need not be monotone when the finite domain is enlarged.

**Properties: proved.** The domains increase, so T_B and U_B are nondecreasing
in B. For each fixed n the limit U(n)=sup_B U_B(n) is finite if and only if
n reaches 1. In the forward direction, for any t before hitting 1 choose B
above every point in the first t steps; then U_B(n)>=t. If there is no hit,
the supremum is infinite. In the reverse direction the finite orbit supplies
a finite maximum in (9). A finite pointwise limit obeys every global
unit-descent inequality and is bounded below by zero.

The unsolved gluing requirement is

    (ABT) For each fixed positive odd m, sup_J U_(2^J)(m) < infinity.   (10)

It is C-equivalent. The construction makes finite Schur elimination and
boundary comparison available; it does not prove (10), and it is not claimed
as progress merely for renaming the target.

**First test.** The screen uses exponents J=8,10,12,14,16,18,20,22 and all
odd starts below 2048, with additional canonical-chain starts. It checks
monotonicity and every tested interior edge exactly. For example:

| J | U_(2^J)(27) | U_(2^J)(703) |
| --- | --- | --- |
| 8 | 78 | 72 (703 is exterior) |
| 10 | 106 | 81 |
| 12 | 120 | 101 |
| 14 | 120 | 124 |
| 16 | 120 | 162 |
| 18 | 120 | 163 |
| 20 | 120 | 163 |
| 22 | 120 | 163 |

Those two stabilized values are attained at (time,value)=(32,3077) and
(43,50165). The finite sample stabilizes because those sampled orbits reach
1; it proves no uniform bound for other integers.

The controls explain why a finite interior pass is insufficient. The 3n-1
17-cycle has a finite exterior-value solution at B=64 and an interior cycle
at B=128. The 5n+1 13-cycle does the same. The 5n+1 17-cycle has a finite
solution at B=32 and an interior cycle at B=64. The 3n-1 5-cycle becomes an
interior cycle at B=8. The script reports the exact contradictions 0>=7,
0>=3, 0>=3, and 0>=2, respectively.

This repair genuinely absorbs finite returns without discarding a boundary
term. Its named broken link is anchored boundary tightness (10), not local
solvability. No compactness theorem supplies finite real values without such
pointwise bounds; an escaping ray can satisfy every finite truncation while
its value at the original vertex tends to infinity.
