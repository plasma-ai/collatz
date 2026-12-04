---
name: theory/models_computation/L9652_s_adic_residual_compilation/_proof
desc: "Exact argument, source conventions, coefficient costs and limits."
tags: []
sources: []
created: 2026-10-28T13:33:53Z
updated: 2026-10-28T13:33:53Z
---

# theory/models_computation/L9652_s_adic_residual_compilation/_proof

***

## Original numerator convention

For w=(e_0,...,e_(K-1)), let A=sum e_i and

    rho_i=sum_(j=0)^(K-1) 3^(K-1-j) 2^(e_i+...+e_(i+j-1)).

Indices are cyclic and the empty exponent sum is zero. Then
2^e_i rho_(i+1)=3rho_i+D. Each rho_i is odd and positive. A maximal
block starts after an exponent above one and has k-1 consecutive ones
followed by an exponent ell+1>=2. Iterating that block gives

    3^k (rho_s+D)/2^k=2^ell rho_(s+k)+D.

The left quotient is an odd integer: the identity gives divisibility by
2^k, and the right side is odd. These are the full numerators of q_s.
On an ordinary source q_s is both dyadic and a rational with odd
denominator D, hence an odd integer.

## Image and nonzero norm

D is prime to six. The recurrence modulo D multiplies each rho_i by
a unit, so gcd(D,rho_i)=g for every i. A recurrence edge expresses D
as an integer combination of two rho's. Hence gcd(all rho_i)=g.
Adding the q numerators leaves this gcd unchanged, since g is odd and
divides rho_s+D. This proves the image formula. Since g is prime to six,
the minimum nonzero norm in the full image is g/D. An unrestricted
coefficient search succeeds exactly when g<D; it does not prove that
inequality on an ordinary candidate.

For every nonzero integer N,

    sigma(N/D)=|N|/(D*2^v_2(N)*3^v_3(N)).

If the source is integral, D divides N and also its six-free part, so
sigma>=1. For odd coefficient sum N is odd and automatically nonzero;
v_2(N)=0. Odd sparse vectors therefore gain no additional 2-adic saving.

## Literal compilation

Orient c so N=M s>0 and choose u on an exponent-one edge; u.n=D,
u.a=1, its mass is five and height three. With m,k as in the statement,

    h=mc-ksu,  h.n=s,
    v=u-h,     v.n=D-s.

Since every n_j is odd, h has odd coefficient sum and v has even sum.
The claimed literal interval and all support, mass and height bounds
follow. The centered inverse gives |m|<D/2; division of |mM-1| by D
gives the bound for k. An odd support-three vector with coefficients
bounded by two has mass at most five and compiles with support at most
five. A nonzero pair difference compiles with support at most four.

## Ordinary source and controls

A nonterminal positive integer cycle has rotations at least five.
Multiplying 2^e_i=3+1/x_i gives 2^A<2^(7K/4), hence 4A<7K and at
least one e_i=1. This supplies u, not a norm certificate. Proving a
certificate exists for every such ordinary source is target-equivalent
by this consumer and vacuity. No gcd or nonintegrality assumption fills it.
For native p x+c controls use the {2,p}-free numerator and the quotient
((p-2)x+c)/2^k. Integer coordinates again have norm at least one.
