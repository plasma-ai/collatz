---
name: research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/literal_span_separation/binary_border_loss
title: A large border loss without a new common valuation
desc: |
  An exact binary contact border loses more than the factor 2q while
  the minimum denominator valuation stays zero. Both entire integer
  lattices have bases of height at most four. This refutes that
  valuation-charge induction, not the uniform literal supplier.
tags: []
sources: []
created: 2026-10-21T00:00:00Z
updated: 2026-10-21T00:00:00Z
---

# A large border loss without a new common valuation

This author-recorded control by Plasma AI tests a specific repair of
the failed one-contact factor in the
[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/affordable_lattice_width/_index|complete
span construction]]. The repair proposed that a loss larger than the
factor 2q must introduce a new common power of z, so that only a
bounded number of such losses would need special treatment.

For a nonzero denominator space V define
v(V)=min{ord_z Q:(P,Q) in V, Q!=0}. The precise tested
implication was

```text
v(V_new)=v(V_old)  ==>  kappa_new >= (2q)kappa_old,
```

when one actual binary coefficient is appended at fixed degree cap
and both spaces are the complete affordable contact spaces. It is false.

## The complete binary witness

Use L=7, q=128/729, H=4, and the transition word
00100100111, giving

```text
c=(1,1,1,2,2,2,4,4,4,8,16,32).
```

Compare contact 11 on the first eleven coefficients with contact 12
on all twelve. The new cap is L=floor(5*12/8). The evaluation
point is the actual d=6 value. These are finite algebra controls,
not the asymptotic logarithmic-window parameters.

The [retained fixture](evidence/assets/fixtures.json) gives full
integer bases with respectively five and four rows. Every coordinate
of every numerator and denominator is at most four in absolute value.
The checker verifies all contact coefficients, the exact tail-matrix
ranks, and a square denominator minor of determinant plus or minus one.
That minor gives an integer right inverse. Hence each basis is saturated
and spans the entire integer kernel; since every basis row is already
under H, both displayed real spaces equal their full affordable spans.
This is not a failure of a selected pair.

Both bases have a denominator with constant coefficient one. Thus
v(V_old)=v(V_new)=0. Nevertheless their exact squared widths satisfy

```text
kappa_old^2 =
  1018480563812904961598940680270329906330970896
  /908630094750179367816427748847636855991448133,
kappa_new^2 =
  404607145342117595738705883749240602490432
  /4731804056041456043117771808336948506100813,
kappa_new^2/kappa_old^2 =
  2467514738687892645005164738557411191100510732
  /32345851477522347753637785711799673900171995331
  < (256/729)^2.
```

The exact orthogonal-loss formula is still valid. If p is the old
evaluation projection and g the projection of the new contact
functional into the old space, then

```text
kappa_new^2=kappa_old^2-(p dot g)^2/(g dot g).
```

The new functional removes a direction with substantial evaluation
energy even though a valuation-zero direction survives. An unchanged
minimum valuation does not identify that energy.

## Post-mortem and scope

The proposed repair fails at its asserted implication, not at an
implementation or height bound. The bases are cheap, saturated, and
at the same cap. Tracking only the first nonzero coordinate discards
the angle of the surviving directions. A constant inferred from that
valuation cannot replace the missing projected-loss calculation.

This does not refute a different universal factor, a bound on total
losses, the weakened exponential threshold, or a paid replacement.
It is also not an infinite counterfamily. The new space has two
independent evaluated pairs: the
[projected-error test](projected_error.md) separates every common
literal value there. That is an algebraic property of this finite
control, not an assertion that its small parameters satisfy the
asymptotic small-integer contradiction.

The next attempt should use the full projected pair and its exact
collinearity test. Only the collinear branch needs a scalar error
bound or a paid new direction. If a loss induction is used inside
that branch, it must control its actual projected energy and every
change of affordable prefix. The minimum valuation alone is not
such a control. All statements here remain author-recorded.
