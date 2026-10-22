---
name: research/g2_divergence/carry_four_gap_reduction_l566/routes/global_carry_interface/nonlocal_deep_supply/return_controls
desc: |
  Complete forward-tail power censuses on ten positive 11010 controls,
  all six retained signed mechanical parents, and the exact L886 range
  distinguish an actual nonlocal return from a change of address or ceiling.
tags: []
sources: []
created: 2026-10-21T07:28:24Z
updated: 2026-10-21T07:28:24Z
---

# research/g2_divergence/carry_four_gap_reduction_l566/routes/global_carry_interface/nonlocal_deep_supply/return_controls

The operation tested in the
[[research/g2_divergence/carry_four_gap_reduction_l566/routes/global_carry_interface/nonlocal_deep_supply/_index|nonlocal
sketch]] seeks an actual square w^2 after an old event, at its literal
time lag B=|w|, with nonzero lift (x_t-x_(t+B))/2^B. These are exact
author computations by Plasma AI. None is a divergent-orbit example.

## Complete positive-tail controls

For r congruent to 1 modulo 4, the positive integer

\[
 n_r=\frac{23+32^r}{5}
\]

has the actual prefix (11010)^r, lift 1 and its first disagreement
at time 5r. The following table records complete future searches,
starting at that time, for every square of nonzero absolute lift at
most 1. All listed orbits reach 1.

| r | First time at 1 | Proved period ceiling for a nonzero square | Largest later positive-weight period found |
|---|---|---|---|
| 1 | 10 | 4 | none |
| 5 | 107 | 23 | 4 |
| 9 | 268 | 43 | 4 |
| 13 | 288 | 63 | 4 |
| 17 | 403 | 83 | 4 |
| 25 | 703 | 123 | 4 |
| 33 | 719 | 163 | none |
| 65 | 1808 | 323 | 4 |
| 129 | 3296 | 643 | 4 |
| 201 | 5940 | 1003 | 4 |

This is not a search cut off at an arbitrary period. Let X be the
maximum of the complete orbit up to its first 1. It includes the
subsequent cycle maximum 2. For a nonzero integer square lift,

\[
 2^B\le |x_t-x_{t+B}|<X,
\]

so B<=floor(log_2 X). The alternating tail at 1 has only even-period
squares, with lift zero. Extending that known tail by twice the period
ceiling covers every square starting before cycle entry and crossing
it. A suffix-match enumeration checks all starts and all remaining
periods. Its 25 nonzero square events are retained in
[[research/g2_divergence/carry_four_gap_reduction_l566/routes/global_carry_interface/nonlocal_deep_supply/evidence/_index|the
evidence]], including their times, signed lifts, weights and values.

At r=33 the only such later square is 00 at time 717, starting at
4, of period 1 and lift 1. In particular, **waiting arbitrarily long
does not renew a positive-weight two-copy event at the same ceiling**, even
on this positive actual orbit with a long maximal old power.

The square census alone says nothing about small lifts of higher
powers: keeping only the first two copies of an actual v^s multiplies
its lift by 2^((s-2)B). At x=31, for example, 1^5 has lift -1
but its first two copies have lift -8.

Higher powers are therefore censused separately, with no repetition
cutoff assumed. For a nonzero s-copy lift y, s>=2,

\[
 x_t-x_{t+B}=2^{(s-1)B}y,
 \qquad (s-1)B\le\lfloor\log_2X\rfloor.
\]

In particular sB is at most twice the same period ceiling, so the
extended actual trace covers every possible span. If q is the lift
of the first two copies, a later-copy lift can equal +/-1 only if
|q|=2^e, B divides e and s=2+e/B. The checker tests that the actual
word continues for those s copies and independently recomputes its
affine lift. There are exactly 51 such repeated powers over the ten
controls, with all event rows retained.

For r=33, the complete higher-power census consists only of 0^s,
at x=2^s and time 719-s, for s=2,...,15. Thus this control has
**no later positive-weight actual power with at least two copies and
nonzero absolute lift at most 1**, of any period or repetition. This
is a finite-complete assertion about its entire actual forward orbit,
not an inference from the square census. Single-copy events are not
covered by this period reduction.

The scope is exact: this refutes an unconditional repeated-power renewal recipe on
positive controls. It does not refute a theorem using Div or global
NT, or a theorem deriving a different ceiling C(n,V). It does not
prove that a fixed divergent orbit lacks growing events. Any such
theorem must use additional hypotheses where this control fails them.
In particular, the fixed-divergent-orbit unbounded-repetition complement
remains open despite this complete finite control.

## Both conductor signs and every retained parent context

The smaller positive-conductor controls in
[[research/g2_divergence/carry_four_gap_reduction_l566/routes/global_carry_interface/physical_event_renewal/_index|physical
renewal]] use (11010)^r, r=2,...,8, with all 1<=y<=12 making
(23+2^(5r)y)/5 integral: 17 old events. The normalized full-carry
inequality in
[[research/g2_divergence/carry_four_gap_reduction_l566/routes/global_carry_interface/nonlocal_deep_supply/forward_carry|the
forward-carry attempt]] is checked at every specified actual
separator and replacement period for these 17 events.
The argument also retains the unrestricted positive family: maximality
only restricts v_2(y), and adding a suitable multiple of 10 to an odd
admissible y makes |y| arbitrarily large.

For the signed canonical mechanical word with (A,K)=(19,12),
c=1568693 and delta=-7153, retain all six controls from
[[theory/g2_divergence/L885_signed_lift_parent_continuation/_index|L885's
parent-context evidence]]. Their positive starts are exactly
(c+2^(19r)y)/delta.

| r | y | First disagreement offset after 19r | Next left parent | Next right parent | First time at 1 |
|---|---|---|---|---|---|
| 1111 | -1 | 0 | no | no | 123962 |
| 752 | -2 | 1 | no | no | 82723 |
| 662 | -64 | 6 | no | no | 74927 |
| 303 | -128 | 7 | no | yes | 33726 |
| 931 | -1024 | 10 | no | no | 101095 |
| 572 | -2048 | 11 | yes | no | 62999 |

Literal iteration checks the repeated prefix, first mismatch and actual
parent continuation for each row. It also checks the full tail to 1,
and the same normalized bridge inequality. Their original physical
addresses (r-1)19+1 all exceed the short window [0,21]; no order
reduction is used. These fixed parents are controls on renewal and
sign conventions, not a growing-parent application of L887 or an
effective onset for L925.

## The large local-height fence

The actual control for
[[theory/g2_divergence/L886_mechanical_power_renewal_height/_index|L886]]
has A=1054, K=665, r=3, halo 131 and proposed replacement ceiling
C=1. It satisfies the near-critical band and the exact inequality

\[
 E=\lfloor A/2\rfloor-9-2(131)\ge0,
 \qquad 2^E\ge2160(1+1)[3(A+131)]^{15}.
\]

Its 3424-step segment includes both halos. The retained L886 census
has 26627 contained squares, every one with absolute lift greater
than 1. The new driver reconstructs the actual old event and checks
its exact range certificate. The old power's own lift is also greater
than 1: it is outside L925's two-bounded-lift hypothesis at C=1.
Further, repetition three is not a justified effective onset for that
claim's qualitative large-repetition statement.

Thus the two results have different hypotheses. The local fence
invalidates a renewal that stays in its range. L925 constrains a
nonlocal bridge only when both endpoint lifts are bounded. Neither
provides a later event. A proposed operation must prove a departure
from the forbidden local range, preserve its actual signed lift and
address, and supply its own common cofinality.
