---
name: theory/g0_cycles/L2187_adaptive_prefix_alternative/_proof
desc: >-
  Geometric prefix growth, subset residues, the nonzero dyadic slope
  and two literal exact-zero counterexamples isolate the remaining branch.
tags: []
sources: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T00:00:00Z
---

# theory/g0_cycles/L2187_adaptive_prefix_alternative/_proof

***

## Prefix density and the two alternatives

Since e_i>=1, the positive literal unit rows give

    y_(i+1)+1 <= (3/2)(y_i+1).

Consequently, under the stated hypothesis on r,

    sum_(j<r) y_j < 2(a+1)(3/2)^r < 2^(r-1)=M.

By [[theory/g0_cycles/L2186_unit_denominator_certificates/_index|L2186]],
q is odd. The rational subset sums therefore have well-defined residues
modulo M, using the inverse of q. There are 2^r subsets but only M
residues. Two different subsets have the same residue. Cancel their
common indices to obtain a nonzero c in {-1,0,1}^r. Their difference
x has |x|<M. Either x=0, or v_2(x)>=r-1. In the latter case x has
denominator prime to six, so v_3(x)>=0 and core(x)<=|x|/M<1.
Counting different subsets does not make their numerical sums different.

## Why a large denominator excludes the zero

Iteration of the actual prefix rows gives

    y_j=(3^j y_0+B_j)/2^S_j,
    S_0=B_0=0,
    S_(j+1)=S_j+e_j,    B_(j+1)=3B_j+2^S_j.

For any nonzero c in {-1,0,1}^r, put S=S_(r-1) and

    U_c=sum_(j<r)c_j 3^j 2^(S-S_j),
    V_c=sum_(j<r)c_j B_j 2^(S-S_j).

The largest index j with c_j nonzero has strictly smaller dyadic
valuation in U_c than any earlier nonzero term: every e_i>=1 and all
3^j and nonzero c_j are odd. Thus U_c is nonzero. An exact zero
sum c_j y_j=0 implies U_c y_0+V_c=0. In reduced form y_0=n_0/q,
gcd(n_0,q)=1, hence q divides U_c. But 0<|U_c|<=H. Therefore q>H
prevents every such zero, proving the detector-or-q<=H alternative.

For the retained L2185 word, exact arithmetic gives r=44, S=53,
M=8796093022208, a denominator q of 24712 bits and H of 71 bits.
Both density inequalities and q>H hold. The prefix theorem thus rejects
this word. L2185's transported six-state detector has coefficient mass
44; it is a different explicit witness, not the signed subset difference
whose existence the pigeonhole argument proves.

## Exact zeros are real alternatives

For the primitive word (1,1,1,1,2,2,2,2,2,2), D=6487 and the
unreduced rotation numerators are

    101257,155129,235937,357149,538967,
    405847,306007,231127,174967,132847.

All states exceed one and their common reduced denominator is 499.
There is the balanced zero

    y_1+y_4+y_7+y_8 = y_0+y_2+y_3+y_5,

with both numerator sums equal to 1100190. With B=max y, one has
10B<864<2^10, and the actual sum of the ten values is below 512.
Thus the subset-density step, even within a single exponent-one/two
cycle, does not justify deleting exact zeros. This example meets that
actual sum bound; it is not claimed to meet the stronger sufficient
geometric condition (4/3)^r>4(a+1) at r=10. For this
zero, U=-1996=-4*499 and V=31156=4*7789, consistent with y_0=7789/499.
This does not assert that no other collision gives a detector.

Ordinary integers and the literal unit also do not force local
nonvanishing. The genuine transient from 27 begins

    27,41,31,47,71,107,161,121,91,137,103,155,233,175,263,395,593.

All seventeen values are at least 27, the first sixteen exponents are
one or two, their sum is below 2^16, and (4/3)^17>4(27+1). Yet

    27+121=41+107=148,

with U=-13 and V=351. This example satisfies the local prefix hypotheses
of the density argument. It is not closed, so it leaves open a future
argument using the extra whole-cycle equality. That is exactly the
remaining global input.

## Integrality and controls

Nonzero combinations of ordinary integer shared values cannot have core
below one. An integer cycle satisfying the prefix-length hypothesis must
therefore use the zero branch. The condition q>H cannot reject q=1.
The geometric growth bound uses multiplier three and positive unit
forcing; it is not silently applied to the sign or multiplier controls.
The shared executable checks their literal rows and keeps them intact.
No independent edge lifts or separate residues replace shared values.
