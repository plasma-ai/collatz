---
name: theory/models_computation/L11872_balanced_coin_native_factors/_proof
desc: "Balanced recoding yields near-maximal native source floors while avoiding both constant triples, and lowers the required finite-difference order by one; proof."
tags: []
sources: []
created: 2026-10-29T14:06:49Z
updated: 2026-10-29T14:06:49Z
---

# theory/models_computation/L11872_balanced_coin_native_factors/_proof

***

**Standing.** Author-recorded, with no independent verification.

The first-collision and binary-coefficient argument is supplied by
[[theory/models_computation/L11871_coin_native_price_hierarchy/_index|L11871]].
Every pair 01 or 10 contains both digits, so at most two equal digits
can meet at a pair boundary. Thus the recoded word avoids both triples.
Its generating template is

    E_bal(z)=z/(1-z^2)+(1-z)F(z^2).

The equality is valid coefficientwise through degree 2L-1. Evaluation
at rho=8/9 modulo 8^(2L), using the finite native prefix identity,
gives

    g=-(1/9)E_bal(rho)
      =-8/17-9^(2S-2)/P_2=-C_2/P_2       mod8^(2L).

Each factor 9^(2A_i)-8^(2A_i) is divisible by 17, because
9=-8 mod17. Therefore C_2 is an integer. The same product estimate
as in L11871 gives P_2/9^(2S)>1/9. Consequently

    0<C_2/P_2<8/17+1/9<1.

The positive integer P_2g+C_2 is divisible by 8^(2L), proving the
source floor and discharging its exact negative rational root.

To check the filter and its complete endpoint put
H_bal=2S-s-1 and p=p_bal. Multiplication gives

    p(z)E_bal(z)=p(z)z/(1-z^2)+(1-z)^(-s).

The polynomial p is palindromic, of degree H_bal. For coefficient
indices j+H_bal with j>=0, the first term has value p(1)/2.
Indeed p(-1)=0, so its even and odd coefficient masses agree. At
the boundary index H_bal the excluded last coefficient has the opposite
parity to the required sum, so that parity mass is already complete.
The second term has coefficient
binom(j+H_bal+s-1,s-1). Hence throughout the retained word

    (p*e_bal)_j=p(1)/2+binom(j+H_bal+s-1,s-1).

Its (s-1)-st difference is one when s>=2. For s=1 the score itself
is the constant p(1)/2+1. The filter degree is H_bal+s-1=2S-2,
so m_bal=2L-2S+1 is exactly the allowed constancy parameter.

The filter state has the exact identity

    8^(2S-2)Z=P_2g+C_2.

It follows either by finite affine substitution or by the polynomial-growth
real-template calculation in L11871, with c(r)=P_2/8^(2S-2) and
template root -C_2/P_2. This use of a real template computes a
finite affine constant; it asserts no binary infinite integer path.

Since P_2<9^(2S) and S=O_s(t^s), the leading logarithmic source
price is 3(2L)-O_s(S). The subtraction C_2/P_2 is bounded by one,
so it does not change the stated asymptotic bound. Given an intermediate
length k, choose the largest available 2L<=k and append the needed
prefix of 010101.... The original word ends in 01 because L-1 is
odd and f_(L-1)=0; the join also avoids both triples. The gap between
consecutive lengths is O_s(t^s), proving the all-length assertion.

The coding lowers the derivative order from s to s-1. It does not
preserve the original hierarchy level. Nor does avoidance of two short
words prove recurrence: the branching avoiding language in the research
owner misses this entire family and has positive native realizers at
every finite length in its construction.
