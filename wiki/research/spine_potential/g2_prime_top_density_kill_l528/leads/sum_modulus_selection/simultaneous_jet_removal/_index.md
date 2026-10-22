---
name: research/spine_potential/g2_prime_top_density_kill_l528/leads/sum_modulus_selection/simultaneous_jet_removal
title: Simultaneous evaluation-factor removal and its integral lattice
desc: |
  Removing all evaluation factors at once preserves order and degree.
  A qualifying finite window has an expensive complete multiplier
  lattice for a chosen pair, while row selection and degree filtering
  repair it. The whole-family height question remains open.
tags: []
sources: []
created: 2026-10-21T00:00:00Z
updated: 2026-10-21T06:22:32Z
---

# Simultaneous evaluation-factor removal and its integral lattice

[[research/spine_potential/g2_prime_top_density_kill_l528/leads/sum_modulus_selection/_index|..]]

[[research/spine_potential/g2_prime_top_density_kill_l528/leads/sum_modulus_selection/simultaneous_jet_removal/evidence/_index|evidence/]]: Replay the actual qualifying window and verify complete integer
jet kernels, saturation, an all-output height lower bound and
the distinct row-change and filtered-degree repairs.

***

**Standing.** Author-recorded construction and finite test by Plasma AI.
The test concerns the entire correction lattice of a supplied pair,
including primitive normalization. It does not refute selection from
the complete bounded family or an unbounded-level source theorem.

## Removing the whole local factor in one step

Put alpha=128/243, C=243X-128, s=3r+1 and D=2r. Let U,V be
integral pairs of order s, meaning QF-P=0 modulo X^s, with degrees
d_U,d_V<=D. Suppose det(U,V) has exact C-multiplicity m>=1 and
Q_U(alpha)!=0. In Q[X]/(C^m) put f=Q_V/Q_U. The determinant
condition gives P_V=f P_U in the same ring.

Any integral multipliers a,b satisfying

```text
a+b f=0 modulo C^m,
deg a<=D+m-d_U, deg b<=D+m-d_V, b(alpha)!=0              (1)
```

therefore give

```text
J=(aU+bV)/C^m,
det(U,J)=b det(U,V)/C^m,
H(Q_J)<=[H(Q_U)||a||_1+H(Q_V)||b||_1]/115^m.             (2)
```

Gauss's lemma proves integrality, C(0)!=0 preserves order, and (1)
proves degree at most D and independent evaluations. The last bound
uses H(CT)>=115H(T). Clearing the rational coefficients of the
degree-less-than-m representative of f supplies some (a,b); it
does not bound their height. Thus simultaneous division avoids
charging a separate loss at each factor, but it does not pay the
nontrivial direction of the integral jet lattice.

The [[research/spine_potential/g2_prime_top_density_kill_l528/leads/sum_modulus_selection/degree_adapted_removal/_index|filtered-family
argument]] supplies formal rank two in the height-2^r box at degree
ceil(s/2)+ceil(2 log_2(2r+1)), with a logarithmic minimum C index.
The pair attaining that index must come from that same family. The
example below deliberately distinguishes a full-degree chosen pair
from the filtered family.

## The entire small multiplier lattice can be expensive

Use the retained
[[research/spine_potential/g2_prime_top_density_kill_l528/leads/sum_modulus_selection/c_local_removal/_index|r=891
source and order basis]]. Write its integral columns as
A_0=(G,H), B_0=(R,P), where

```text
deg A_0=deg B_0=1337, deg H=deg R=1336,
det(A_0,B_0)=Delta X^2674, Delta!=0,
H(G) has 23 binary digits, H(R) has 457 binary digits.
```

Its actual F_5 difference jump has complexities 890 and 892 at
lengths 1781 and 1782. The two window ranks are 891 and 892,
and the complete signed-run bound is E_r<11690/250<r/10.
All these qualifications are replayed by the evidence.

Set k=445, L=2^864+1, f=L+X^k, and for m=1 or 2 put

```text
U=f A_0+C^m B_0, V=(f+1)A_0+2C^m B_0.
```

Both primitive columns have degree D=1782 and height below 2^891.
Their determinant is C^m(f-1)Delta X^s, so the C multiplicity is
exactly m. Condition (1) permits only deg a,deg b<=m for these
full-degree inputs. Define S=a+b and T=a+2b. Every resulting J is

```text
J=K A_0+T B_0,
K=((f-1)S+T)/C^m,
T(alpha)=-(f(alpha)-1)S(alpha).                          (3)
```

The nonzero condition b(alpha)!=0 is equivalent to S(alpha)!=0.
If S_*=243^m S(alpha) and T_*=243^m T(alpha), both are integers,
and (3) gives

```text
243^k T_*=-[(L-1)243^k+128^k]S_*.
```

The bracket is prime to 3. Hence 243^k divides S_*, and

```text
|T(alpha)|>(L-1)243^(k-m),
H(T)>(115/243)(L-1)243^(k-m).                           (4)
```

Since det(A_0,J)=T Delta X^s, the coefficient triangle inequality
and H(P_J)<=(D+1)H(Q_J) imply

```text
H(Q_J) > |Delta|115(L-1)243^(k-m)
          /[243*1338*((D+1)H(G)+H(H))] > 2^(5r).        (5)
```

The last comparison is checked with exact integers for each m.
This is an all-output lower bound in this specified multiplier
lattice; it is not a bound inferred from a reduced basis height.

Primitive normalization cannot evade (5) here. The evidence takes
the integer kernel of all m jet equations by a unimodular Hermite
transformation, maps its m+2 basis vectors to Q_J, and computes
the index of their image in its saturation. That index is one
for both m=1 and m=2. Every primitive normalization of an output
is therefore another output of the same lattice. Its numerator
is the integral truncation of Q_J F, so saturation in Q coordinates
also supplies the entire pair. Its nonzero evaluation survives.

## Row choice and the filtered family remain different questions

This example does not block removal after a row change. The short
difference T_0=V-U=A_0+C^m B_0 has degree 1337+m. Therefore

```text
(U-f T_0)/C^m=(1-f)B_0
```

has degree at most D, independent evaluation and denominator height
with 1321 binary digits. The multiplier f fits the allowance for
the lower-degree row. When expressed in the original U,V, those
larger multipliers have cancellation above degree D+m; condition
(1) did not allow that cancellation. This explains the failure's
scope rather than repairing (5) inside its stated lattice.

Nor do the full-degree U,V satisfy the smaller filtered-degree
hypothesis. At r=891 that degree is 1359, leaving multiplier
allowance 425 when m=2. Replacing f by L+X^22 gives inputs of
degree 1359. The direct multipliers a=-(f+1), b=f now fit, and

```text
(aU+bV)/C^2=(f-1)B_0
```

again has 1321-bit height and independent evaluation. Thus the
same source is an inexpensive control of the filtered construction,
not a counterexample to it. In fact the original short bounded
family already contains A_0,B_0 with independent evaluations.

## Post-mortem and surviving obligation

Simultaneous division pays the algebraic representation and degree
bookkeeping. Its proposed generic coefficient saving fails for
arbitrary full-degree pairs even after the complete multiplier
lattice and primitive normalization are allowed. The failure is
the nonzero evaluation direction: many cheap homogeneous directions
do not reduce its forced denominator. Counting jet equations or
bounding the degrees of a basis therefore does not prove the
required exponential height.

The surviving construction must choose rows from the same filtered
bounded family, retain its minimum local index, and pay all row
changes and the actual nonzero quotient height. Neither a finite
bad pair nor its finite repair supplies this for every residual
source at unbounded levels. This account gives no modular selector,
no weighted extension, and no resolution of P5 or L528. A distinct
[[research/spine_potential/g2_prime_top_density_kill_l528/leads/sum_modulus_selection/primitive_factor_failure/_index|primitive-factor
consumer]] pays one other route's extraction cost while retaining
its own source and noncancellation gaps.
