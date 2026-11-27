---
name: theory/g2_divergence/L4383_fixed_bank_source_coset_norm/_proof
title: "Argument: Exact fixed-bank coset norm and source-preserving rounding"
desc: "The least useful congruence norm grows linearly in its smallest nonzero value, with a fixed-bank additive error; rounding in the complete zero kernel also preserves optimal source tuning."
tags: []
sources: []
created: 2026-10-27T08:30:00Z
updated: 2026-10-27T08:30:00Z
---

# Argument: Exact fixed-bank coset norm and source-preserving rounding

***

## A nonzero value fiber

The rational weighted l1 ball is compact and its intersections with
rational affine spaces are rational polyhedra. The positive minimum tau
exists and has a rational minimizer x_*. Choose b in K with nb=d.
The vector kd x_*-kb lies in the real span of the integer basis Z_j.
Round its coordinates in that basis. The resulting integer vector gamma
has n gamma=kd, and its distance from kd x_* in W is at most C.
The lower bound follows by scaling any feasible gamma by 1/(kd).

Negative fibers have the same minimum by symmetry. The smallest nonzero
absolute value in dZ divisible by 2^L is d 2^max(0,L-v_2(d)), giving
both bounds for the congruence problem. Short vectors in the zero-value
kernel alone say nothing about this nonzero coset.

## Preserve both complete coefficients

At fixed N, the permitted sources are A=Na_0+a_1q. The convex function
|A|+|2^T N-zA| decreases up to 2^T N/z and increases thereafter;
its minimum on the progression is one of the two bracketing values.
For the chosen B_N one has |B_N|<=z a_1.

Rank two makes the rational real constraints defining tau_crit feasible.
Let x_* be a rational minimizer and choose rational v with Rv=0,nv=0,
Bv=1. The real vector N x_*+B_N v has the exact chosen (N,A) image.
Starting from an integer lift of this same image, round the difference
in an integer basis Z_j^full of ker_Z(R;n;A). The rounding preserves
N,A and B, and gives

```text
||gamma||_1 <= N tau_crit + z a_1 ||v||_1
                 +(1/2) sum_j ||Z_j^full||_1.
```

An exact rational dual for the real l1 problem gives the lower bound
N tau_crit+y_B B_N for a fixed y_B. Hence the optimal coefficient
norm on these pairs is N tau_crit+O_bank(1). An arbitrary HNF lift
can be much larger; its size is not an optimality assertion.

For N=2^L every odd common divisor of A,B divides N, hence is one.
Dyadic content cancels from the surplus, leaving

```text
sigma=T+L-log_2(|A|+|B|).
```

Here A=2^T N/z+O_bank(1), B=O_bank(1), so sigma tends to log_2 z.
The ordinary integer inequality bounds it by log_2 z at every L.
When z has a nontrivial odd part B cannot vanish, and the inequality
is strict. This critical limit is not a supercritical construction.

## Matched-clock value-zero specialization

For actual equal modified profiles, let 2u_(i,s+1)=3^e_s u_(i,s)+epsilon_(i,s),
with -1<=epsilon<=3. If sum gamma=0 and all rows through m-1
vanish, the terminal value is N=(1/2)sum gamma_i epsilon_(i,m-1).
If that last carry row has width w, subtract its midpoint to obtain
|N|<=(w/4)||gamma||_1. In particular nonzero 2^L divisibility
costs at least 2^L/(w/4) in coefficient norm.

For the complete column triangle weight W_col and u_min the least
terminal quotient, W_col>=u_min ||gamma||_1/z_0. The complete odd
content h obeys h 2^v_2(N)<=|N|. Thus
2^v_2(N) h/W_col<=(w/4)z_0/u_min. This bounds the triangle estimate,
not the actual height after cancellation between columns.

The finite tests recompute exact primal and dual solutions, giving
tau=4,2,16/11 on the three retained matched-clock banks. They round
in both the value-zero and complete-zero kernels through L=256,
recompute all primitive pairs, and charge the full projective coefficient
product. No constant uniform in bank size, refinement or order follows.
