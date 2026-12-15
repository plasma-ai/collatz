---
name: theory/wall/smooth_flow/L13887_zero_infimum_of_the_connection_modulus
desc: |
  The connection modulus on the negative unit interval has
  infimum zero for polynomial deformations preserving all integer
  values and slopes. The bound decreases geometrically in degree.
tags: []
sources: []
id: L13887
statement: |
  Put f_C=x+1/4-((2x+1)/4)cos(pi x), f_h=f_C+h sin^2(pi x).
  On [-1,0] call a real analytic map admissible if it fixes the
  endpoints with slopes 3/2 at -1 and 1/2 at 0, has positive
  derivative throughout and exceeds the identity inside. Write
  s_0,s_1 for its normalized Koenigs clocks and E=s_0-s_1.
  For some C>0, rho>1 and every large n, a polynomial h of
  degree at most n with coefficients in 2^(-n) Z in the basis
  T_j(2x+1) gives an admissible f_h with osc(E)<=C rho^(-n).
  The modulus has infimum zero over these deformations. For fixed
  admissible g, the sum of the two sup norms of the clock changes
  from g to admissible f is O_g(D) if D is sufficiently small,
  where D=sup_{-1<x<0}|f(x)-g(x)|/(x^2(1+x)^2).
  [map: shortcut via Chamberland's extension]
status: proved
tier: 0
depends_on: []
created: 2026-12-15T07:14:40Z
updated: 2026-12-15T07:15:39Z
---

# theory/wall/smooth_flow/L13887_zero_infimum_of_the_connection_modulus

[[theory/wall/smooth_flow/_index|..]]

[[theory/wall/smooth_flow/L13887_zero_infimum_of_the_connection_modulus/_proof|_proof]]: Sum the error of a clock over both halves of an orbit.
Approximate the time-one map of a cubic vector field by
polynomial deformations with dyadic coefficients.

***

**The connection modulus can be made arbitrarily small while every integer value and slope stays fixed.**

## Statement

Use Chamberland's extension of the shortcut map,
$$
 f_C(x)=x+\frac14-\frac{2x+1}{4}\cos(\pi x),\qquad
 f_h(x)=f_C(x)+h(x)\sin^2(\pi x).
$$
Call a real analytic map $f$ on $[-1,0]$ admissible if it fixes
both endpoints with derivatives $3/2$ at $-1$ and $1/2$ at zero,
has positive derivative throughout and satisfies $f(x)>x$ inside.
Write $s_{0,f},s_{1,f}$ for its two normalized Koenigs clocks and
$E_f=s_{0,f}-s_{1,f}$ on $(-1,0)$. Write
$\operatorname{osc} E=\sup E-\inf E$.

There are $C>0$ and $\rho>1$ such that for every sufficiently
large integer $n$ there is a polynomial
$$
 h_n(x)=\sum_{j=0}^n a_{n,j}T_j(2x+1),\qquad a_{n,j}\in 2^{-n}\mathbb Z,
$$
where $T_j$ is the Chebyshev polynomial of the first kind,
with $f_{h_n}$ admissible and
$\operatorname{osc} E_{f_{h_n}}\le C\rho^{-n}$. In particular the
infimum is zero even over polynomials with dyadic coefficients,
and hence also over entire multipliers real on the real axis.

More generally, fix an admissible $g$ and put $w(x)=(-x)(1+x)$.
For every admissible $f$ with
$D=\sup_{-1<x<0}|f(x)-g(x)|/w(x)^2$ sufficiently small,
$$
 \|s_{0,f}-s_{0,g}\|_\infty+\|s_{1,f}-s_{1,g}\|_\infty
 \le C_g D.
$$

## What it says

The factor $\sin^2(\pi x)$ has a double zero at every integer.
All these analytic maps therefore agree there in both value and
first derivative. Their connection moduli approach zero at a
geometric rate.

## What it does not give

The proof does not give an entire multiplier attaining zero.
It gives no lower bound on the rate and no conclusion about
convergence of positive integer orbits.

## What was on file and what is new

[[theory/wall/smooth_flow/L177_flow_embedding_criterion/_index|L177]]
relates constancy of the clock difference to embedding in a flow.
[[theory/wall/smooth_flow/L178_stage2_annihilation_test/_index|L178]]
certifies one explicit quadratic deformation. The weighted
continuity estimate here answers its
[[research/wall/smooth_flow/stage2_annihilation_test_l178/doors/continuity_lemma_strengthening/_index|infimum question]]
without a sequence of numerical certificates.

## Standing

Tier 0. The proof constructs the endpoint clocks and gives the
approximation estimate directly. The numerical bound in L178
is independent of this argument.

## How to verify

Check normalization at both endpoints. The derivative of each
reference clock is bounded by a constant times $1/w$ on the
whole open interval. Sum the errors before taking the supremum.
Check positivity and the derivative of each polynomial deformation
on the closed interval.

## Roadmap

The [[theory/wall/smooth_flow/L13887_zero_infimum_of_the_connection_modulus/_proof|proof]]
first bounds changes of both clocks. It then approximates an
analytic reference map with constant clock difference. Whether
any entire multiplier attains the infimum remains open here.
