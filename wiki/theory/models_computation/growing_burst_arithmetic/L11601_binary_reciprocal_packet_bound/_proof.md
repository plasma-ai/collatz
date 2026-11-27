---
name: theory/models_computation/growing_burst_arithmetic/L11601_binary_reciprocal_packet_bound/_proof
title: "Proof of L11601"
desc: "Complete author argument at the displayed scope."
tags: []
sources: []
created: 2026-10-29T09:07:23Z
updated: 2026-10-29T09:07:23Z
---

# Proof of L11601

***

The reciprocal recurrence is

    a_0=1,  a_n=-sum_(i=1)^n f_i*a_(n-i).

It proves integrality. Let P_n be the sum of positive coefficients through n, and Q_n the sum of the absolute values of negative coefficients through n. A positive new coefficient is at most Q_(n-1); a negative coefficient has absolute value at most P_(n-1). If the old totals, sorted decreasingly, are (u,v), the new sorted totals are componentwise at most (u+v,u). Starting at(1,0), induction bounds them at time n by (Fib_(n+1),Fib_n). The new coefficient has absolute value at most the larger previous total, Fib_n.

For F=1+X/(1-X^2), the reciprocal is (1-X^2)/(1+X-X^2), whose coefficients have absolute values Fib_n for n>=1. This proves sharpness within the binary hypothesis. Summing the Fibonacci generating series gives

    1+sum_(n>=1) Fib_n*theta^n
      =(1-theta^2)/(1-theta-theta^2)

in the displayed range. Outside it the finite sum remains valid, and the extremal example excludes a uniform infinite bound. Its finite logarithmic rate is max(0,log2(phi*theta)), phi=(1+sqrt(5))/2, with a polynomial factor at equality.

For the packet equations, choose the initial coordinates a_0,...,a_(d-1) successively to be the d unit vectors and propagate

    a_(t+d)=-sum_(h<d)c_h*a_(t+h).

Append the free unit coordinates with indices L+d,...,N. Every initial and free coordinate is an arbitrary integer, and the leading recurrence coefficient is1. These rows therefore form an integral basis, with no unrecorded index.

The generating denominator of a propagated row is C(X)=1+c_(d-1)X+...+c_0*X^d. For the initial unit at h, its numerator is the truncation below degree d of X^h*C(X), of weighted norm at most theta^h/(1-theta). Multiplication of series is submultiplicative for the weighted absolute norm. The reciprocal bound therefore gives

    H_theta(a) <= (1-theta^2)/((1-theta)*(1-theta-theta^2))
                =(1+theta)/(1-theta-theta^2).

Only coefficients through N are needed, so replacing the infinite reciprocal sum by its finite bound proves the last assertion. Free unit rows obey it as well.

The packet equations have no additional right boundary. For a general binary window with first and last nonzero positions h,k, extending a outside[0,N] by zero gives

    sum_(r=0)^(k-h) e_(k-r)*a_(N+1-k+t+r)=0,  0<=t<L.

The same unit propagation now has prescribed zeros beyond N. When h<L these give L-h terminal equations on its initial coordinates. The theorem does not bound the integer lattice cut out by those terminal equations.
