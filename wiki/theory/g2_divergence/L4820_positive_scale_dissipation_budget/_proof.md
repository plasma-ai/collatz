---
name: theory/g2_divergence/L4820_positive_scale_dissipation_budget/_proof
title: "Proof of L4820"
desc: "Author proof of L4820: Closing retained phase banks under earlier scales yields an exact nonnegative dissipation identity and a finite first-moment criterion for the full original mass."
tags: []
sources: []
created: 2026-10-27T17:05:33Z
updated: 2026-10-27T17:05:33Z
---

# Proof of L4820

***

Write V_r=Vhat_(j,r) and keep N fixed. The scale closure is nested in r and in j; its columns still lie in the original coherent support at the current cut and scale. Indeed the support cutoff is nondecreasing in both variables, and an eligible pair remains eligible when the cut grows. Finite-dimensional dependence removal changes no span.

For any fixed target Q, scale lambda, and trial space, its quadratic functional obeys

    Lambda_lambda(q)=Lambda_lambda(q_min)+||q-q_min||_(G_lambda)^2

inside the trial space. This is the normal equation with the full unweighted inner product present. Apply it first in V_(r-1), then in V_r. Since

    Lambda_(4lambda)(q_prev)
      = Lambda_lambda(q_prev)+3lambda||Q_N q_prev||_2^2,

the two Pythagorean differences give the displayed three-term identity. Each term is nonnegative. In a nonorthogonal column basis the unweighted Gram matrix must be retained; it is not the identity.

The optimized constant trial gives w_r<=g_r=N/(N+4^r), because ||Q_N||_2^2=N by its distinct time exponents. This also proves w_r tends to zero and sum_r w_r is finite for each fixed N. Summation by parts gives, without dropping a final row,

    S_J=sum_(r<J)w_r
       =Jw_(J-1)+sum_(1<=r<J)r(w_(r-1)-w_r).

Equivalently, with d_r=w_r-(3/4)w_(r-1),

    S_J/4=w_0+sum_(1<=r<J)d_r-(3/4)w_(J-1).

Tonelli applied to w_r=sum_(k>r)Delta_k gives

    sum_r w_r=sum_(r>=1)r Delta_r,  sum_(r>=1)Delta_r=w_0<=1.

The first identity, rather than the second, is the needed uniform estimate. For the constant-only bank at N=4^k and J=k+1, the omitted boundary would be Jw_(J-1)=(k+1)/2, so it cannot be ignored at the ordinary critical cutoff.

Now put L=ceil(log_4 N), b=ceil(log_4(L+1)) and J=L+b+2. Then

    N4^(-J)<=1/(16(L+1)),  J<=4(L+1).

For example b<=L+1 for every integer L>=0, which proves the second inequality. Hence

    Jw_(J-1)<=4JN4^(-J)<=1,
    sum_(r>=J)w_r<=(4/3)N4^(-J)<=1/(12(L+1)).

L4819 bounds the original mass by log(4)(S_J+10/3)+N4^(-J). Substituting S_J<=T_N+1 proves the claimed complete mass inequality. The cut has one paid final scale row and one paid pair of source endpoints.

For the bounded converse, L4816 gives an original-target trial with cost at most (2K+2p+2)2^(-r) in V_(j,r). Enlarging to Vhat can only reduce it. L4819's pointwise error is at most 2*2^(-r)+4*4^(-r)<=6*2^(-r), giving the stated bound on w_r. The same argument retains the bounded signed and quinary controls.

None of these identities supplies a bound on T_N independent of N for an unbounded H2 history. All depend on one fixed original source for their eventual application.
