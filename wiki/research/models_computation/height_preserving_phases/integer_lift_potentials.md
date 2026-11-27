---
name: research/models_computation/height_preserving_phases/integer_lift_potentials
title: "Arithmetic lifts and the actual prefix law"
desc: "The integer-lift potential and its tested repairs fail; the full prefix recurrence still needs a global entropy or phase estimate."
tags: []
sources: []
created: 2026-10-25T00:40:01Z
updated: 2026-10-25T00:40:01Z
---

# Arithmetic lifts and the actual prefix law

***

The target is the sufficient positive-kernel exponential estimate EO in
[[research/models_computation/height_preserving_phases/weighted_restarts|the weighted-restart argument]].
It would imply the joint Fourier hypothesis H. A route from H to the
whole Collatz conjecture still needs the distinct predecessor-density
and exponent interfaces. Necessity of EO for H is not established.

The proposed arithmetic potential sums every ordinary integer lift,

    E_q(r)=sum_(k in Z) 2^(tau*v2(r+kq))/|r+kq|^sigma,
    sigma>1, 0<tau<sigma, q=3^N.

It retains arithmetic distinctions between noncentral lifts, rather
than postulating a continuous function of centered depth and size.
[[theory/models_computation/L1005_integer_lift_potential_obstruction/_index|L1005]]
proves its convergence and uniform bound. Its exact positive transfer
identity, however, introduces nine old-conductor classes. A genuine
fixed-probability path can arrive at a short representative from a
different old class. Dropping those eight classes would change the
operator whose bound is needed.

Every nonzero power of E, with any fixed conductor factor and block
length, has unbounded all-state row ratios. The reciprocal uses a
different genuine forced path, never a concatenation of the two paths.
A geometric sum over all remaining conductors restores the classes but
spends its complete initial exponential budget. Inverting that completed
sum also fails: decaying weights produce an unbounded row ratio; constant
or growing weights leave only a uniform conductor exponent, exhausted
by the original-law coherent corridor. Finite positive sums of direct
completions are included, but arbitrary mixtures of inverse completions
and signed combinations are not classified.

These tests close the specified construction and its stated repairs.
Changing their fixed powers or block length cannot supply a new estimate.
They leave the actual reached-law problem open.

## Exact remaining operator

Fix the original primitive xi. Set F_0(0)=1, F_0(h)=0 otherwise, and
N_j=n-2j+2. The full unnormalized reached mass obeys

    F_j(h)=phi_(N_j)(center_(3^N_j)(xi*2^(1-h)))
           *sum_(b>=2) (b-1)2^(-b) F_(j-1)(h-b).

Its sum Z_j=sum_h F_j(h) is the actual positive path expectation.
For terminal time J let h_j(h) be the exact future survival factor.
The terminal-conditioned prefix law is proportional to F_j(h)h_j(h),
not merely F_j(h). Its entropy chain rule is

    D(Q_J||P)=D((Q_J)_prefix||P_prefix)
      +E_(Q_J)_prefix D((Q_J)_tail|prefix || P_tail).

**[GAP H-W]** No estimate here charges the additional lift classes
against this actual joint law with a positive linear information cost.
Normalizing F_j and discarding its lost mass does not prove such an
estimate. Retaining the actual complex Pascal amplitudes is a different
possible mechanism; it too needs a concrete contraction. Neither the
recurrence nor the entropy identity alone supplies that missing bound.
The surviving target is EO, not a confirmed strictly weaker keystone.

All objects above are finite frequencies and finite-word probabilities.
No infinite orbit of one positive integer is selected. The mathematical
standing is author-recorded throughout, and H and C remain open.
