---
name: theory/models_computation/pair_trace/L1401_discounted_potential_obstruction
desc: "Exact positive integer returns exclude three specified families of discounted valuation potentials with uniform coercivity and bounded drift."
tags: []
sources: []
id: L1401
statement: |
  Fix 0<theta<1 and the shortcut 3x+1 map. With the adjacent-pair
  observables Q,L,F_X,F_Y,W_X,W_Y and primitive state s defined below,
  put Z=(L,F_X,F_Y). None of the following families admits constants
  c>0 and finite C_0,C_1 such that V_t>=c*d_t^2-C_0 and
  V_(t+1)-V_t<=C_1 for every positive integer adjacent start and every
  nonnegative time: (i) V=Q+Z^T M(s)Z+h(s).Z+G(s)+rho_X(s)W_X+
  rho_Y(s)W_Y, with arbitrary finite real symmetric M, finite real h,G,
  and nonnegative finite rho_X,rho_Y; (ii) V=Q+beta(s)L^2+
  lambda(s)(W_X+W_Y)+G(s), with arbitrary finite real beta,lambda,G;
  (iii) V=Q+beta L^2+2gL(F_X+F_Y)+lambda(W_X+W_Y), with constant
  real beta,g,lambda of either sign.
status: proved
tier: 0
depends_on: []
created: 2026-10-24T14:56:03Z
updated: 2026-11-26T21:53:56Z
---

# theory/models_computation/pair_trace/L1401_discounted_potential_obstruction

[[theory/models_computation/pair_trace/_index|..]]

[[theory/models_computation/pair_trace/L1401_discounted_potential_obstruction/_proof|_proof]]: Expanding returns, delayed poles and common odd segments impose incompatible coefficients on the three stated potential families.

[[theory/models_computation/pair_trace/L1401_discounted_potential_obstruction/evidence/_index|evidence/]]: Exact return, all-discount sign, positive shadow, valuation energy and cyclic-control certificates.

[[theory/models_computation/pair_trace/L1401_discounted_potential_obstruction/return_witnesses|return_witnesses]]: Discounted valuation limits, an expanding adjacent return, a finite all-discount sign certificate, and delayed poles at positive integer starts.

***

## Statement and conventions

Let T(x)=x/2 for even x and (3x+1)/2 for odd x. For a positive integer
n and t>=0, set X=T^t(n), Y=T^t(n+1), and
d=A_t(n)-A_t(n+1), where A_t counts the first t odd entries. Define

~~~text
a(x)=v_2(x+1), r=a(X)-a(Y), Q=(d+r)^2+r^2,
L=log((X+1)(Y+1)),
F_theta(x)=sum_(j>=0) theta^j a(T^j x),
W_theta(x)=sum_(j>=0) theta^j a(T^j x)^2,
F_X=F_theta(X), F_Y=F_theta(Y),
W_X=W_theta(X), W_Y=W_theta(Y).
~~~

All logarithms in L are natural. The discounted series are finite for every
positive integer without assuming convergence. The primitive state is
s=(d,I), where

~~~text
I=X-3^d Y       if d>=0,
I=3^(-d) X-Y   if d<0.
~~~

At every adjacent return with equal odd counts, s=s_0=(0,-1).

For each of the three families in the frontmatter statement, the assertion
is that no coefficient functions and constants satisfy both inequalities
simultaneously on all actual trajectories from positive adjacent starts.
The coefficients may grow without bound as s varies, but are finite at every
state. In family (i), M need not be positive semidefinite: only the two rho
coefficients have a sign restriction. In family (ii), lambda may have either
sign and depend on s. Family (iii) allows signed lambda and cross terms, but
its coefficients are constant across states.

## Standing and significance

Author-recorded proof, tier 0. [The proof](_proof.md) combines asymptotic
constraints from exact finite returns on ordinary positive integers.
[The witness derivations](return_witnesses.md) supply the affine return,
the discounted limits and an exact certificate valid for every theta in
(0,1). [Executable evidence](evidence/_index.md) recomputes the finite
trajectories and sign certificate with integer and rational arithmetic.
It does not independently verify the limiting arguments. No independent
review, formal verification or claim of priority is asserted.

Such a potential would yield d_H(n)^2=O_n(H), and hence would exclude the
least bad pair in the
[[research/spine_potential/adjacent_pair_trace/arithmetic_correction/_index|conditional whole-conjecture sketch]].
The theorem removes these concrete suppliers. It does not disprove the
conjecture or its fixed-annulus energy formulation.

State-dependent negative W coefficients together with cross terms, higher
degree or nonpolynomial dependence, coefficients using the full endpoints,
time-dependent discounts, and original-annulus amortization are outside
these statements. No useful bound for those classes is asserted.

## Roadmap

The three stated exclusions have author-recorded proofs. A further potential
must escape their hypotheses and still supply finite initial cost, uniform
coercivity and an actual payment for its changes. The linked research page
states first tests for the remaining approaches.
