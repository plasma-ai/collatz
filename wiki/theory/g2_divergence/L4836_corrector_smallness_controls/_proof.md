---
name: theory/g2_divergence/L4836_corrector_smallness_controls/_proof
title: "Proof of L4836"
desc: "Author proof of L4836: An actual all-odd family has bounded carries but unbounded Haar error; a specified shallow formal word has polynomial return products and unbounded future carries."
tags: []
sources: []
created: 2026-10-27T23:19:21Z
updated: 2026-10-27T23:19:21Z
---

# Proof of L4836

## Integer characters

For any exact ternary prefix, the t-th exponents of P_N and H_N differ by the integer 3^o_N R_N(t). Distinct time frequencies make their squared L2 differences add. A pair of unequal integer spatial characters has squared L2 distance two. Therefore

    ||P_N-H_N||_2^2=2 #{t<N:R_N(t) != 0}.

Starting at 2^m-1 gives x_t=3^t 2^(m-t)-1 for t<=m. The first m steps are odd, x_t>=x_0, and L4835's sum is a finite geometric sum:

    R_m(t)=sum_(j<m-t)2^j/3^(j+1)=1-(2/3)^(m-t).

This proves all claimed estimates. The spatial covering in P_N preserves Haar logarithmic mass; it does not make the carry characters small. On any fixed positive source with infinitely many odd steps, the number of nonzero rows also tends to infinity with the last odd position.

## A formal polynomial return product

The blocks A=110 and B=10 have homogeneous factors g_A=9/8,g_B=3/4 and pullbacks rho_A=5/9,rho_B=1/3. Let M=100, p_i=((i+M)/M)^2 and gamma_0=1. At block i choose B if (3/4)gamma_i>=p_(i+1), and choose A otherwise; put gamma_(i+1)=g gamma_i. Induction gives

    p_i<=gamma_i<(3/2)p_i.

For B the lower bound is its selection rule, and the upper bound follows from the previous bound. For A, failure of that rule gives gamma_i<(4/3)p_(i+1), hence the upper bound after multiplication by 9/8. Its lower bound follows from p_(i+1)/p_i<9/8. Thus the rule exists at every step by exact rational comparison.

There are infinitely many A blocks, since an eventual B tail would contradict gamma_i>=p_i. The concatenated word has no 111, and every A start has formal depth two. Every future depth is at most two, so each such start is full pd under d_(k+h)<=d_k+floor(2h/3).

Run the prescribed real affine branches from 3 and write its block-boundary values as gamma_i sigma_i. Then

    sigma_i=3+sum_(j<i)rho_j/gamma_j,
    sigma_infinity<=3+5(M+1)/9=532/9.

The upper estimate follows from rho_j<=5/9 and sum_(j>=0)(j+M)^(-2)<=(M+1)/M^2. The boundary states tend to infinity. For the future pullback, multiply the remaining sum by gamma_i and use 1/3<=rho_j<=5/9 and the enclosure for gamma_j. The integral estimates for that decreasing reciprocal-square sum give

    2(i+M)/9 <= gamma_i sum_(j>=i)rho_j/gamma_j
              <=5(i+M+1)/6.

The return multiplier product from the initial boundary lies between (2/3)(M/(i+M))^2 and (M/(i+M))^2. It tends to zero polynomially, with an unbounded future pullback.

The first prescribed bits are 1101. The actual source 3 gives 3,5,8,4,2, whose fourth bit is zero. The formal fourth branch would send 4 to 13/2; equivalently the four-bit ordinary seed residue is 11 modulo 16, not 3. Thus this construction refutes automatic geometric contraction from the relaxed real and formal-pd inputs. It supplies no counterexample to a theorem retaining one ordinary integer source through all cuts.
