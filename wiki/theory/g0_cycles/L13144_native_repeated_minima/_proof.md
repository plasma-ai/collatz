---
name: theory/g0_cycles/L13144_native_repeated_minima/_proof
desc: "Exact native minima at counts (17,27) coexist with thirty-nine smaller returns at two through four laps. Complete argument and exact finite domain."
tags: []
sources: []
created: 2026-10-30T12:02:00Z
updated: 2026-10-30T12:02:00Z
---

# theory/g0_cycles/L13144_native_repeated_minima/_proof

***

## Exact one-lap minima

Direct recurrence verifies the two stated source words, with
minima 385057 and 11293 and forcings 14303 and 355. The full
states are retained in
[native_witnesses.json](../../../research/g0_cycles/source_context_carries/profile_selection/evidence/assets/native_witnesses.json).
The complete normalized transfer of L13141 finds no smaller
target in either case. It also recovers the forcing-355
reduction from the distinct least-maximum fixture with
minimum 30449 to the stated 11293 target.

There is a separate exhaustive integer check not using that
transfer. For every positive odd candidate $m$ below the
claimed minimum, iterate
$T_c(x)=(3x+c)/2^{\nu_2(3x+c)}$. Reject if a state is
less than $m$; otherwise stop at first return or the stated
length bound, accumulating all exponents. A cycle with
minimum $m$ follows exactly this deterministic path and
never triggers the lower-state rejection. Thus the scan
cannot miss any smaller-minimum cycle. Each cycle occurs
once, at its minimum. The one-lap checks cover all 192528
odd inputs below 385057 and all 5646 below 11293.
None returns with counts $(17,27)$. Since $\gcd(17,27)=1$,
no shorter primitive cycle has a repeated presentation
with these counts.

## Repeated returns and completeness of the finite census

The same direct procedure at forcing 14303, with all
192528 minima and first-return bound 68, executes 821498
odd steps. Retain returns whose exponent sum has ratio
$27/17$ to length. These counts must be $(17n,27n)$.
The exact totals for $n=1,2,3,4$ are $0,23,13,3$,
with least minima for $n=2,3,4$ equal to
$186401,209185,145441$. Each retained return has distinct
states before closure, so its period is primitive.
The scan is complete only through 68 steps.

## Full repeated-source admission

For each target word $f$ and states $Y$, repeat the
seventeen-letter source $n$ times and integrate
$H_{i+1}-H_i=f_i-e_i$. The count equality closes the
heights. Normalize $\min H=0$ and set
$u_i=2^{H_i}Y_i-X_{i\bmod17}$. Every coordinate is an
integer, and direct subtraction gives
$M u=c(2^H-1)$. Positive inversion makes $u\ge0$.
The literal target, carry rows, strict minimum, and
the exact weighted admission
$$
2^{27n}-3^{17n}\ \mid\
c\sum_i3^{17n-1-i}2^{e_0+\cdots+e_{i-1}}
  (2^{H_i}-1)
$$
are checked independently for all thirty-nine records.
This is payment of the whole new determinant.

For the twenty-three two-lap records the evidence also
checks both sum and difference congruences at $G=355$
and $P+Q=263357891$, as derived in the
[[research/g0_cycles/source_context_carries/profile_selection/repeated_returns|two-lap
factorization]]. Ninety-seven direct dyadic lap transitions
check the homogeneous monodromy description. These are
additional literal checks, not ordinary existence premises.


The [[research/g0_cycles/source_context_carries/profile_selection/evidence/_index|evidence entry point]] reruns the stated finite checks under optimized Python.
