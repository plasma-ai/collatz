---
name: research/spine_potential/g2_prime_top_density_kill_l528/orbit_resolvent_trace/hardy_multiplier/interpolation
title: Complete finite multiplier interpolation
desc: Exact graph overlaps define the full positive quadratic problem, a complete fixed-horizon support exhaustion, and an omitted-coordinate counterexample on source 21.
tags: []
sources: []
created: 2026-10-26T18:20:00Z
updated: 2026-10-26T18:20:00Z
---

# Complete finite multiplier interpolation

These author-derived constructions serve the
[[research/spine_potential/g2_prime_top_density_kill_l528/orbit_resolvent_trace/hardy_multiplier/_index|fixed-source
Hardy sketch]]. None gives a uniform estimate as N grows.

## Full translation component

For the prefix of one orbit define, for integer k,d of either sign,

$$
R_N(k,d)=\#\{(i,j):j-i=k,\ x_j-x_i=d,\ 0\leq i,j<N\}.
$$

On coefficient space ell2(N_0^2) the energy operator is

$$
A_N=I+M_{F_N}^*M_{F_N},\qquad
(A_N)_{z,w}={\bf1}_{z=w}+R_N(z-w).
\tag{1}
$$

It is bounded and A_N>=I. Its minimum under h_(0,0)=1 is

$$
E_N=\frac1{\langle A_N^{-1}e_0,e_0\rangle}.
\tag{2}
$$

Indeed equality in Cauchy-Schwarz for the A_N inner product gives
the minimizer A_N^(-1)e_0 divided by its constant coefficient.
The infimum over polynomials equals this value by density. Thus
uniformly bounded E_N permits polynomial choices with a uniformly
bounded energy, as required in L4405.

Join nonnegative lattice points whose difference has nonzero R_N.
Each component is a reducing block of A_N; the minimizer in (2)
uses only the origin component. This locally finite graph has finite
breadth-first exhaustions. Finite-support vectors in those
exhaustions are dense in its ell2 space. Boundedness of A_N then
proves convergence of the finite minima to E_N for each fixed N.
Greedy batches are useful finite extensions; they are not asserted
to be fair exhaustions.

For a finite fit satisfying the selected free normal equations,
let r be its residual half-gradient on all remaining free
coordinates. It has finite support. For every free perturbation v,

$$
\langle A_N(h+v),h+v\rangle
 \geq E_{\rm fit}+2\operatorname{Re}\langle r,v\rangle+\|v\|^2.
$$

Completing the square gives

$$
\max(2,E_{\rm fit}-\|r\|^2)\leq E_N\leq E_{\rm fit}.
\tag{3}
$$

The elementary lower bound two uses the fixed h constant and the
norm of the time-zero product h_0(u)u^n. Floating evaluations of
(3) are diagnostics, not interval-certified enclosures.

## A direct-coordinate pruning failure on one complete orbit

For n=21,N=8 the states are 21,32,16,8,4,2,1,2. Its only
nonnegative, nonzero direct-intersection coordinates are
(1,11),(1,1),(2,0). Their exact minimum is attained at

$$
h=1-\frac{s u^{11}}9-\frac{s u}{10}-\frac{s^2}{10},
\qquad E_{\rm fit}=\frac{391}{45}.
$$

At the omitted coordinate (0,12), the half-gradient is -19/90.
The diagonal energy coefficient is N+1=9. Adding
(19/810)u^12 without changing the existing coefficients therefore
decreases the energy by exactly

$$
\frac{(-19/90)^2}{9}=\frac{361}{72900}.
$$

Every claim here is rational coefficient algebra. The source is an
ordinary complete basin orbit with H2, so this failure cannot be
attributed to a formal parity surrogate. The repair is the full
component (1), not a claim that one more coordinate always suffices.

Five batches of up to sixteen new residual directions at N=8 lower
the tested minima for sources 21,3,27, the signed cycle starting
at 5, the quinary prefix starting at 7, and the translation and
doubling graphs. The
[[research/spine_potential/g2_prime_top_density_kill_l528/orbit_resolvent_trace/hardy_multiplier/evidence/_index|evidence
recomputes every coefficient and full product]]. These finite
improvements do not establish any bound uniform in N.

## The extra coefficient-l1 constraint is unnecessary and costly

Let Rmax_N=max_(k>0,d>=0) R_N(k,d). If sum_z|h_z|<=M and
h_(0,0)=1, pairing hF_N with F_N and using ||F_N||^2=N gives

$$
\|hF_N\|^2\geq\frac{[N-(M-1)Rmax_N]_+^2}{N}.
\tag{4}
$$

There are no nontrivial time-zero overlaps. All negative time or
value shifts of h are forbidden by analyticity, which leaves
precisely the counts in Rmax_N. On x_t=2^t this maximum is one,
so fixed M cannot yield bounded numerator energy. That is a graph
control, not a Collatz counterexample. The source 27 has Rmax=2
at N=32 and Rmax=57 at N=128 after entering its eventual cycle.
Short growth prefixes cannot decide the fixed-source question.

The Hardy criterion L4404 removes the coefficient-l1 requirement:
square-summability of both functions suffices. Equation (4) records
the cost of that stronger attempted normalization, not an obstruction
to the current quadratic problem.

## Finite-time and integral multipliers cannot supply the hard case

For distinct x_t, a time-only nonzero h(s) satisfies

$$
\|[s^t]\,(hF)\|_{H^2(u)}^2=\sum_{k\leq t}|h_k|^2.
$$

Hence hF cannot be in H^2(D^2). More generally suppose
h=sum_(k<=q)s^k h_k(u), each h_k in H^2(D), and the actual
shortcut orbit diverges. Remove an initial time power and choose
a nonzero coefficient c=[u^m]h_0. The coefficient at u^(x_t+m)
in the time coefficient of degree t of hF is

$$
c+\sum_{1\leq k\leq q}
 [u^{x_t-x_{t-k}+m}]h_k.
$$

Each summand tends to zero by L4405's fixed-lag separation:
negative indices vanish and positive indices escape to infinity,
where square-summable coefficients tend to zero. The displayed
coefficient tends to c, contradicting the necessary decay of
the time-coefficient norms of a Hardy function.

An integer-coefficient Hardy function on the bidisk is a polynomial,
since each nonzero coefficient contributes at least one to its
squared norm. Thus a successful multiplier in the hypothetical
divergent case must have nonintegral coefficients and infinitely
many time degrees. Neither obstruction classifies that larger class.

## The exact 110 product fails its required norm

At a 110 branch starting from x,

$$
T^3(x)=\frac{9x+5}{8}=x+\Delta,\qquad
\Delta=\frac{x+5}{8}\in\mathbb Z_{>0}.
$$

The product of J factors 1-s^3u^Delta has H-infinity norm 2^J:
the upper bound is the triangle inequality and the matching boundary
value is at u=1,s^3=-1. Normalizing by this norm loses the
constant coefficient.

A divergent ternary orbit has infinitely many 110 occurrences.
Its logarithmic increment identity and x_t -> infinity give
lower asymptotic odd density at least log(2)/log(3)>1/2.
It cannot end in an infinite odd run, which would make a positive
integer congruent to -1 modulo every power of two. If only finitely
many odd runs had length at least two, the eventual odd density
would be at most one half. Every longer odd run ends in 110.

The corresponding Delta are distinct and tend to infinity. The
infinite product converges on compact sub-bidisks, but its s^3
coefficient is -sum u^Delta and has infinite Hardy norm.
Exact finite seeds 8^r-5 realize (110)^r with
Delta_j=9^j*8^(r-j-1). Their finite source-dependent costs do not
by themselves contradict a uniform-in-time bound for one fixed n.
The infinite coefficient, rather than those finite costs, is the
failure of this particular product.
