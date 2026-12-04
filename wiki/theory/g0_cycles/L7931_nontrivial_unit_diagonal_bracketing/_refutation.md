---
name: theory/g0_cycles/L7931_nontrivial_unit_diagonal_bracketing/_refutation
desc: "Adjacent ordinary unit paths can bracket the diagonal with all odd cores greater than one while the corresponding fixed-point cell is empty."
tags: []
sources: []
created: 2026-10-28T10:45:01Z
updated: 2026-10-28T10:45:01Z
---

# theory/g0_cycles/L7931_nontrivial_unit_diagonal_bracketing/_refutation

***

Set

    alpha=(1,1,1,1,2,2,1,2,1,1,2,1,1,1,2,3,4).

It has t=17 and a=27. For every integer k>=35 set n=31*2^k. Then

    Phi_alpha(n)=251*2^(k-3)>n+1,
    Phi_alpha(n+1)=3^17*31*2^(k-27)+128<n.

For the lower path use the actual ordinary unit values

    31,47,71,107,161,121,91,137,103,155,233,175,263,395,593,445,167,251.

Their first sixteen physical exponents equal alpha's; the last is 1
rather than 4. Scale all values except the last by 2^k, and the last by
2^(k-3). This is the normalized path from n, all of whose odd cores exceed
1, with least odd core 31. The first strict inequality has difference
3*2^(k-3)-1.

For the upper path write E_j=sum_(i<j)alpha_i. Direct inspection gives
E_j<=2j for every 0<=j<=17. Its exact j-th coordinate is

    B_j=3^j*31*2^(k-E_j)+2^(2j-E_j).

Since k>2j, low(B_j)=2^(2j-E_j), and direct substitution gives every
literal edge 2^alpha_j B_(j+1)=3B_j+low(B_j). Its odd core is
1+3^j*31*2^(k-2j)>1. At j=17 this gives the displayed terminal value.
The second strict inequality follows from
31*(2^27-3^17)*2^(k-27)>128.

At k=35 the starts are (1065151889408,1065151889409) and the ends are
(1078036791296,1024856333696). Their differences from an exchanged seam
are (12884901887,-40295555712), not zero. The physical exponent totals
on the two paths are 24 and 34; the dyadic heights do not close.

## Empty fixed-point cell

A positive integer fixed point would give a cyclic integer row R_j.
Set q_j=nu_2(R_j), y_j=R_j/2^q_j and
v_j=alpha_j+q_(j+1)-q_j. The edge equation says
2^v_j y_(j+1)=3y_j+1, so v_j is its positive exact valuation.
The q heights close; hence sum(v)=27 and this is an ordinary unit cycle
represented by 17 odd steps.

If every odd value of such a cycle were at least 200, multiplication of
its ordinary equations would give

    2^27 = product_j(3+1/y_j) <= (3+1/200)^17.

The exact integer inequality 601^17<2^27*200^17 contradicts this. Its
minimum is an odd integer below 200. For each of the 99 possibilities
3,5,...,199, the executable follows the actual ordinary unit orbit until
it first drops below its start. Every one does within 37 odd steps, so
none can be a cycle minimum. This is the complete finite domain required
by the minimum reduction; no enumeration of 17-words is assumed. A minimum
of 1 gives only the trivial cycle with total 34 in 17 odd steps, not 27.
There is therefore no positive integer fixed point.

This refutes only the stated bracketing implication. It supplies neither a
closed unit source nor a counterexample to the source-conditioned supplier.
Large normalized coordinates here do not imply an arbitrarily large common
odd-core minimum. The full exchanged seam remains the missing hypothesis.
