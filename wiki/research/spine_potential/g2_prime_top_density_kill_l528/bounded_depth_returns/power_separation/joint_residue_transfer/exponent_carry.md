---
name: research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/power_separation/joint_residue_transfer/exponent_carry
title: Exponent lifting retains an endpoint carry
desc: Exact two-adic local phase laws preserve the original power but do not bound the consumed high digits.
tags: []
sources: []
created: 2026-10-27T09:08:46Z
updated: 2026-10-27T09:08:46Z
---

# Exponent lifting retains an endpoint carry

***

Fix one admissible Z_a and put k=3a+2. For every formal P5 word w write
T,O,E for its affine data. Define

```text
U_w = 1-22E/(7*3^O),
kappa_w = log(U_w)/log(3),
L = log(3)/4 = log(9)/8 in Z_2^*.
```

Here U_w is in 1+8 Z_2 and kappa_w is the unique even two-adic exponent
with 3^kappa_w=U_w. The logarithm is two-adic, with log(3)=log(9)/2;
no real logarithm of a negative rational is used. At an actual cut of the
fixed power, with endpoint y,

```text
3^k-U_w = 22*2^T*y/(7*3^O),
v_2(k-kappa_w) = T+v_2(y)-1.                         (1)
```

The second equality is the even-exponent LTE identity. Admissibility
Z_a in D makes k even. This is a power-preserving calculation, not a
substitution of an arbitrary close rational for 3^k.

## Exact finite local phase

Append d and put A=T+d+1. Direct composition gives

```text
U_(wd)/U_w = 1-2^A*11/(7*3^(O+d)*U_w).
```

For r<=A-1, the logarithm series proves

```text
(kappa_(wd)-kappa_w)/2^(T+d-1)
 = -11/(7*3^(O+d)*U_w*L) modulo 2^r.                (2)
```

The degree-j term after normalization has additional order at least
(j-1)A-v_2(j)>=A-1 for j>=2. The first term is odd. Thus the
increment has exact valuation T+d-1. The constant L is 61 modulo 256;
504 word extensions at r=8 check this phase law by independent discrete
logarithm lifting.

At sufficiently deep actual cuts, U_w can be replaced by 3^k at this
fixed precision. The right side then has a finite phase depending on
k+O+d modulo the relevant period. Occurrence of 3^-k is therefore not
an impossibility theorem for finite-state descriptions.

## The unbounded tail

For T>=1 put

```text
q_w=(kappa_w-k)/2^(T-1),
b_(w,d)=(kappa_(wd)-kappa_w)/2^(T+d-1).
```

At an actual departure of depth d, v_2(q_w)=d and

```text
q_(wd)=(q_w+2^d*b_(w,d))/2^(d+1).                   (3)
```

Knowing q_w modulo 2^r supplies only r-d-1 quotient bits. Freely choosing
the missing high bits is a finite nondeterministic model, not a certificate
about the original ordinary integer k.

At a cut of depth e, for r<=T+2e the exact endpoint conjugacy is

```text
q_w = -11*y/(7*3^(k+O)*L) modulo 2^r.              (4)
```

Indeed U_w/3^k=1-Q with Q=22*2^T*y/(7*3^(k+O)) of order T+e+1.
Substitute log(1-Q)/(4L) for kappa_w-k and divide by 2^(T-1).
The first term is (4), and all later terms have order at least T+2e.
Thus the tail at fixed precision is the old endpoint times a known unit;
no real height bound follows from the small size of k alone.

The specific low-state closure
(T,O,D mod16,kappa mod16), D=22E-7*3^O, fails: words 223 and 232
both give (10,7,11,6), while their three kappa bits beginning at position
T are respectively 7 and 4. This refutes that closure only. It does not
refute a larger or multiscale state.

Ten actual eligible cuts of a=40806 and a=1778076 satisfy (4) in the
finite checks. The two nonpower controls agree with 3^k to only five and
ten bits respectively; they cannot be substituted into (1) at arbitrary
precision. No separation inequality is imported for the 3x-1 or 5x+1
controls. The algebraic identities alone exclude neither.

**Failure point.** A uniform digit-plateau bound still needs control of the
full q_w, or a simultaneous estimate that uses its dependence on the one
ordinary k. Equations (2)--(4) give no such bound. The unweighted linear
instrument of
[[theory/g2_divergence/L4750_joint_cut_lattice_height/_index|L4750 has a separate proved height obstruction]],
which cannot be extended to a prohibition on every nonlinear repair.

**Standing.** Author derivations and finite tests. No exact-power boundary
bound is proved. The
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/power_separation/joint_residue_transfer/evidence/_index|evidence]]
recomputes the local phases, tail conjugacy and closure counterexample.
