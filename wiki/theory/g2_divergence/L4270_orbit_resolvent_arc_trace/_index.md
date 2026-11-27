---
name: theory/g2_divergence/L4270_orbit_resolvent_arc_trace
title: A mixed boundary trace criterion for one integer orbit
desc: The integer-exponent orbit resolvent has a locally bounded quadratic time trace at the parity boundary exactly when its positive orbit is bounded.
tags: []
sources: []
id: L4270
statement: |
  Let a >= 3 be odd, c in {-1,1}, T(x)=x/2 for even x and
  T(x)=(a*x+c)/2 for odd x, and n be one fixed positive integer.
  Put x_t=T^t(n) and F_n(s,u)=sum_(t>=0) s^t u^(x_t) on the
  open bidisk. Then F_n=u^n+s*L_(a,c)F_n, where L_(a,c)u^m=u^T(m).
  The orbit (x_t) is bounded if and only if there is a nonempty open
  time-circle arc I for which
  sup_(0<rho<1,0<r<1) integral_I |F_n(rho*exp(i*theta),-r)|^2
  dtheta/(2*pi) is finite.
status: proved
tier: 0
depends_on: []
created: 2026-10-26T07:10:52Z
updated: 2026-10-26T07:10:52Z
---

# A mixed boundary trace criterion for one integer orbit

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4270_orbit_resolvent_arc_trace/_proof|_proof]]: A coefficient resolvent identity, a local quadratic reflection argument, and the fixed-integer periodicity step.

***

**Standing.** Author-recorded proof, tier 0. This is a criterion, not an
estimate establishing boundedness. No independent examination or Lean
warrant is claimed.

The [proof](_proof.md) derives the operator identity and a local quadratic
version of right-limit reflection. Its finite-alphabet consequence is the
analytic step behind the criterion. Breuer–Simon is the source of the
right-limit method; the precise weaker consequence used here is re-derived,
so the source's stronger local-integrability theorem is not an assumed
premise.

**Area frame.** [[theory/g2_divergence/_index|The divergence area distinguishes
pointwise criteria from estimates that would exclude an orbit]].
[[research/spine_potential/g2_prime_top_density_kill_l528/orbit_resolvent_trace/_index|The
orbit-resolvent route records the open H2-to-trace estimate and its controls]].
The trace criterion applies to all the displayed maps; obtaining its
hypothesis from the 3x+1 shallow-return condition is separate mathematics.

**How to verify.** Read the proof. The
[[research/spine_potential/g2_prime_top_density_kill_l528/orbit_resolvent_trace/evidence/_index|shared
finite evidence checks the root selector and resolvent identities on the
three specified controls]]. It does not replace the analytic proof.

## Roadmap

The criterion is complete at author standing. The trace estimate for one
fixed positive 3x+1 seed with H2 remains open; restricted to that class it is
equivalent to L528, not a proved weaker keystone.
