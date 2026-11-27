---
name: theory/g2_divergence/L4844_ternary_full_pd_completions/_proof
title: "Proof of L4844"
desc: "Author proof of L4844 with its exact quantifiers and limitations."
tags: []
sources: []
created: 2026-10-28T02:51:41Z
updated: 2026-10-28T02:51:41Z
---

# Proof of L4844

***

Write the seeds in the cylinder as n_m=r+2^M m, with 0<=r<2^M. If o_t
counts odd inputs before t, exact forcing gives

    x_t(n_m)=x_t(r)+3^(o_t)2^(M-t)m, 0<=t<=M.

At an odd state, T(x)+1=3(x+1)/2, so the depth decreases by one at each
consecutive odd step and reaches zero at the next even state. The final
even bit therefore determines all depths through M-1. After any odd step
the state is a unit modulo3, and later odd steps and halvings preserve
this property. Hence x_M(r) is a unit modulo3.

The powers of2 exhaust the units modulo3^k. One direct proof starts from
v3(4-1)=1. If v3(y-1)=l>=1, expansion of y^3-1 shows that its valuation
is l+1. Thus v3(4^(3^j)-1)=j+1 and the order of4 modulo3^k is3^(k-1).
The order of2 is even and its square has that order, so it is2*3^(k-1),
the number of units. It follows that infinitely many unbounded exponents
j satisfy 2^j=x_M(r) modulo3^(o_M). For those sufficiently large j put

    m_j=(2^j-x_M(r))/3^(o_M)>0.

Then x_M(n_(m_j))=2^j. Its remaining orbit consists of halvings followed
by the1,2 cycle. Every later depth is at most1. Since d_N>=1, all the
full-pd inequalities after M follow; those before M are the hypotheses.

The affine slopes of two distinct state times have different2-adic
valuations M-t. Each state equality therefore excludes at most one m.
L4823 similarly excludes at most one m for each specified lag collision,
and only finitely many such triples occur before N. Removing this finite
set leaves infinitely many positive completions with distinct states
through N and P_N=0. L4823 gives their stated logarithmic lower bound.

All fixed prefix slopes are positive, so x_t(n_(m_j)) tends to infinity.
The reciprocal sum tends to zero. Writing the N-step affine equation as
2^N x_N=3^(o_N)n+c_N gives

    sigma_N/sigma_0=1+c_N/(3^(o_N)n),

so its logarithm tends to zero as well. Taking the limit in the proposed
uniform upper bound proves the final necessary inequality. If C_0 is
replaced by an unrestricted C(n_(m_j),V), this limiting argument has no
such conclusion. True-weight integrals also vary with m and are not
finite-word functions without an additional theorem.

## Finite witnesses and limits of the arithmetic

The evidence starts with the first12 parities of27 and completes at time12
to2^991 and2^14113. Appending the known even bit produces the required
boundary convention. The resulting seeds have bit lengths989 and14111;
the checked full-pd cuts are5,6,7,9,11. The infinite tail test is justified
by the power-of-two endpoint, not by a finite stopping heuristic.

The power-of-two completion step is specific arithmetic, not an assertion
for every odd multiplier. For the21x+1 shortcut, the word11 from seed1
ends at116 modulo441. The powers of2 modulo441 have period42 and omit116.
This refutes that completion step for this cylinder, not every possible
full-pd completion by another tail. For5x+1 the tail of1 is
1,3,8,4,2,1, so the ternary tail proof cannot simply be reused. Positive
signed cycles are not excluded. All original seeds remain ordinary
integers; no2-adic continuation is substituted for one of them.
