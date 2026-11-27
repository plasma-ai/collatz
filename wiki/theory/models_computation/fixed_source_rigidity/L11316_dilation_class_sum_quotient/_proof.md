---
name: theory/models_computation/fixed_source_rigidity/L11316_dilation_class_sum_quotient/_proof
title: "Proof of L11316"
desc: "Complete author argument for the exact class-sum quotient of two dilations."
tags: []
sources: []
created: "2026-10-30T00:45:26Z"
updated: "2026-10-30T00:45:26Z"
---

# Proof of L11316

***

**Standing.** Author-recorded, without independent review.

Let D B=B(z^q)-B(z^p) on `z C[[z]]`, with coprime integers p>q>1.
Each n>=1 has a unique representation n=d p^a q^b, where d is divisible
by neither full p nor full q. This remains true when p and q are composite;
partial prime powers may remain in d. Partition positive exponents into

    C_(d,t)={d p^a q^(t-a): 0<=a<=t}.

On a class with t>=1, the monomial of B at d p^a q^(t-1-a) contributes
one at vertex a and minus one at vertex a+1. This is the incidence
matrix of a finite path. Consequently H=D B holds exactly when the
coefficients of H sum to zero on every class, including singleton t=0.
In that case the coefficient of B on the a-th edge is the partial sum
of the H coefficients at vertices 0,...,a. This constructs B uniquely
coefficient by coefficient. No convergence assumption is needed.

There are infinitely many disjoint classes. Their coefficient-sum
functionals are independent, so eliminating B does not give a quotient
of bounded arithmetic dimension. It gives one condition for every class.

For the finite branch series of [[theory/models_computation/fixed_source_rigidity/L11314_fixed_source_branch_flow/_index|the fixed-source flow equation]],

    z^(s+1)-z DA_L=DB_L+z^(y_L+1).

The class sums of the left side vanish except for a single value 1 in
the terminal exponent's class. Elimination retains the whole terminal
obligation. For example the 9/8 path 391,440,495,557 has word 101
and complete carry 8^3*557-9^3*391=145=5*29. No unit endpoint or
bounded-term arithmetic theorem is supplied by grouping.
