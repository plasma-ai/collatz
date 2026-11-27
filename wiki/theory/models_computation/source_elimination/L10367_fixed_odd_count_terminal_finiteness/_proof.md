---
name: theory/models_computation/source_elimination/L10367_fixed_odd_count_terminal_finiteness/_proof
title: "Effective finiteness of odd power terminals at each fixed odd count: proof"
desc: "For every fixed number of odd letters, only effectively finitely many odd power heads can first reach 1 within that count."
tags: []
sources: []
created: 2026-10-28T08:40:00Z
updated: 2026-10-28T08:40:00Z
---

# Effective finiteness of odd power terminals at each fixed odd count: proof

***

All logarithms are natural. The native entrance formulas and the exact
Yu and Matveev substitutions are established in
[[theory/models_computation/source_elimination/L10366_odd_power_three_odd_terminals/_index|L10366]]; this proof uses their constants, not its
finite m search.

## Carry recursion for one positive original

Fix an odd m>=5. While its orbit is preterminal, write the value just
after its j-th odd step as

    Y_j=(3^(m+j)+C_j)/2^E_j.

The first odd step gives C_1=-1, E_1=2. For a=v2(m+1), the
second gives C_2=2^(a+2)-3>=5, E_2=a+3. For j>=2 put

    V_j=v2(3^(m+j)+C_j)=E_j+v2(Y_j).

If another odd step occurs before the first 1, exact division of
Y_j by its full even part followed by that odd step gives

    C_(j+1)=3C_j+2^V_j,    E_(j+1)=V_j+1.             (1)

Thus every C_j for j>=2 is a positive odd integer.

## Effective height bound

Yu's Theorem 1, with F=Q(zeta_3), alpha_1=3, alpha_2=-C_j,
exponents m+j and -1 and B=m+j, satisfies all the field, unit and
nonvanishing hypotheses checked in L10366. Its constant is less
than 2^31, with heights log 3 and log C_j. Consequently

    V_j<2^32 log(C_j) log(m+j).                       (2)

Fix r>=2 and put K=m+r, L=log K and H_j=log C_j. Since
C_2<=4m+1, H_2<3L. From (1)--(2), for 2<=j<r,

    H_(j+1)<=log 4+max(H_j,V_j log 2)<2^33 H_j L.

Here H_j>=log 5, L>=log 7 and log 2<1 make the last inequality
strict. Induction yields

    H_r<3*2^(33(r-2))*L^(r-1).                       (3)

Let D_j=3^(m+j)+C_j. Formula (1) gives
D_(j+1)=3D_j+2^V_j<=4D_j. This is also valid for the first-to-second
transition, since D_1=3^(m+1)-1 is positive and 2^V_1 divides D_1.
Therefore D_r<=4^(r-1)D_1<4^(m+r).

If the first terminal has exactly r odd steps, then Y_r is a
power of two and D_r=2^ell with ell<2K. Since C_r>0,

    Lambda=ell log 2-K log 3=log(1+C_r/3^K)>0.

The same two-logarithm application of Matveev as in L10366 gives
log Lambda>-2^33*(1+log(2K)). Combining Lambda<C_r/3^K with (3)
proves

    K log 3 < 3*2^(33(r-2))*(log K)^(r-1)
               +2^33*(1+log(2K)).                   (4)

## A computable cutoff and its quantifiers

For fixed r>=2 set A=3*2^(33(r-2)) and
p(t)=A*t^(r-1)+2^33*(t+2). Since log 3>1 and log 2<1, (4)
implies K<p(log K). Search integers t0>=r until 2^t0>p(t0);
this uses only integer arithmetic and terminates because an exponential
eventually exceeds a fixed polynomial. For t>=t0, p'(t)/p(t)<1,
as each summand has logarithmic derivative at most (r-1)/t or
1/(t+2). Hence exp(t)/p(t) is increasing and already exceeds 1
at t0. No K>=3^t0 can satisfy K<p(log K).

This provides a computable cutoff for exactly r odd letters. Take
the maximum of the finitely many cutoffs for counts 2 through r
and 5 for the zero- and one-odd cases; the explicit cases m=1,3
and the smaller-count exclusion of L10366 complete the statement
for at most r odd letters. For r=0 or 1, M_r=5 suffices.

The argument asserts that any terminal word below a fixed count
has bounded m. It does not assert that another m has a terminal word.
If all those orbits terminate, their counts must therefore grow
without a fixed ceiling. The degree and coefficient of the bound
depend on r, so (4) supplies no uniform limit as r grows.
