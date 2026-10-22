---
name: research/g2_divergence/carry_four_gap_reduction_l566/routes/global_carry_interface/actual_power_inventory
desc: |
  Open fixed-orbit DEEP inventory through actual primitive powers.
  Bounded-lift one-copy mechanical events have an effective length
  ceiling. A padded-run word and positive finite completions reject
  a depth-only supplier; cofinal integer-orbit supply remains open.
tags: []
sources: []
research_state: candidate
review_status: unreviewed
created: 2026-10-20T23:51:08Z
updated: 2026-10-20T23:51:08Z
---

# research/g2_divergence/carry_four_gap_reduction_l566/routes/global_carry_interface/actual_power_inventory

[[research/g2_divergence/carry_four_gap_reduction_l566/routes/global_carry_interface/_index|..]]

[[research/g2_divergence/carry_four_gap_reduction_l566/routes/global_carry_interface/actual_power_inventory/evidence/_index|evidence/]]: Exact finite tests of the padded-run word, all-factor slope fence,
and positive integer completions with certified global pd times.
No fixed-orbit recurrence or DEEP forcing check is asserted.

***

## Target and the event restriction

Fix one positive integer `n` and one `V` satisfying `Div`, `H2_V`,
global `NT`, and unbounded odd depth, with the predicates of the
[[research/g2_divergence/carry_four_gap_reduction_l566/routes/global_carry_interface/_index|global
CARRY sketch]]. The target is a cofinal inventory usable by its forcing
joint. Existence of actual events comes before their sign, three-power
shift, physical address, and same-window floor. None of those obligations
is discharged by membership in a full conductor coset.

For an actual prefix `w^r` starting at `x`, write `A=|w|`,
`K=|w|_1`, `c=c_w`, and `delta=2^A-3^K`. Its integer lift obeys

\[
 y=\frac{\delta x-c}{2^{rA}}
   =\frac{x-T^A(x)}{2^{(r-1)A}}.                    \tag{E}
\]

Thus `r=1` is a bounded additive return when `|y|<=C`, whereas
`r>=2` is an actual power with a different normalization. On a divergent
orbit the lift is nonzero and every finite stretch has distinct values.

[[theory/g2_divergence/L883_bounded_lift_mechanical_powers/_index|L883]]
closes the one-copy option for growing canonical mechanical cells. At
author tier 0, using the tier-1 L328 irrationality-measure import, it proves:

- If `w=v^k`, `k>=2`, and `1<=|y|<=C`, then `A<=2 log_2 C`.
- If `r=1` and `3^K>2^A`, then `K<=6C` and `A<12C`.
- If `r=1` and `3^K<2^A`, then
  `2^floor((A-1)/2)<6480 A^14(A+C)+3A`.
- For any actual word with at least two copies and nonzero lift,
  `sign(y)=sign(delta)`, without a mechanical hypothesis.

The last inequality gives an effective ceiling on `A` for fixed `C`.
Consequently a growing-cell bounded-lift inventory, if supplied, eventually
consists of genuine powers of primitive mechanical words. Regrouping a
short word into a long parent cannot supply it. This is a necessary event
restriction; it does not prove the existence of even one eligible event.
For the remaining power events, the global transport's sign of the
positive representative is consequently `-sign(delta)*sigma`. This
fixes the lift-sign contribution once the actual word and parent are
chosen. It supplies neither that choice nor its shift or address.

## A proposed supplier and its missing arithmetic step

The proposed selector starts at a shallow pd checkpoint, takes a later
deep record, and searches the actual intervening word for a mechanical
power with growing primitive period. It would then choose the first such
power and its maximum actual repetition. Its first obligation is that
the search succeeds cofinally on the fixed orbit. Neither the choice of
the first occurrence nor maximality establishes that obligation.

There is a full-infinite-word test for any proof using only depth geometry
and odd-count bookkeeping. Concatenate the blocks

\[
 B_j=(1110)^{2j}\,1^{j+3}0,\qquad j\ge1.             \tag{W}
\]

Let `p_j` be the beginning of `B_j` and `a_j=p_j+8j` the beginning
of its exceptional run. Word-depth means the number of consecutive ones
remaining at a position, and zero at a zero. Then:

1. Every `p_j` is a full-future word-pd time of depth three. Padding
   runs have depth at most three. For every later exceptional run,
   `a_k-p_j>=8k`, and
   `3(k+3)-2(a_k-p_j)<=9-13k<=9`. Inside that run the same
   pd score decreases by five per step. This covers the whole future.
2. The exceptional depths `j+3` are unbounded.
3. Zeros are at least four positions apart, so every length-`N` interval
   has `O>=3N/4-1` ones. Thus `3^O/2^N>=(27/16)^(N/4)/3`,
   which tends to infinity uniformly over its starting position. This
   proves global word-NT as well as cofinal bounded-depth pd times.
4. Every factor of length `A>12` has `K>2A/3`, hence `A/K<3/2`.
   There are no large factors, mechanical or otherwise, from a family
   with `A/K` tending to `log_2 3>3/2`. Powers containing such factors
   are absent too.

This rejects a supplier derived solely from those word properties. It
does **not** refute the fixed-positive-integer forcing joint. The unique
2-adic realization of (W) is not classified here. Following prescribed
affine branches from an arbitrary real seed does not check integrality
or the actual parity guards, and gives no positive Collatz orbit.

## Positive finite completions of the same test

The gap persists beyond a formal finite parity word. Let
`v_N=B_1...B_N`. Its length and weight are

\[
 R_N=(9N^2+17N)/2,\qquad O_N=(7N^2+13N)/2.
\]

Put `M_N=R_N+3O_N=15N^2+28N`, let `c_N` be its carry, and define

\[
 n_N=\bigl[-c_N(3^{O_N})^{-1}\bigr]_{2^{M_N}}.       \tag{P}
\]

Here brackets denote the least nonnegative residue. The word ends in zero.
The finite-completion theorem
[[theory/g1_tower/L829_finite_pd_profile_completion/_index|L829, tier 0]],
whose elementary proof is an author input, gives a positive integer
`n_N` with actual prefix `v_N 0^(3O_N)`. Its endpoint `q` satisfies
`1<=q<=3^O_N`; every pd decision through the original prefix is
determined by the prefix's finite depth profile.

In particular, each `p_j`, `j<=N`, is a genuine pd time for the entire
future of this actual positive orbit, with depth three. Its exceptional
runs have depths `j+3`. The first `R_N` actual steps still contain no
factor of length greater than twelve with `A/K>=3/2`. These are exact
finite positive controls with global pd certificates at the named times.

They are different initial integers: at time `R_N`, the completion of
`v_N` has parity zero, while every longer prescribed prefix starts the
next block with one. No member is asserted to satisfy `Div`, global
`NT`, cofinal `H2`, or unbounded depth. Nothing excludes eligible
mechanical factors after the prescribed prefix. Varying `N` cannot be
substituted for recurrence on one fixed integer orbit.

**Post-mortem.** The selector's supplied depth inequalities only price
the distance to a deep record. They impose no balance on the intervening
word. Even positivity plus global pd at arbitrarily many selected finite
checkpoints does not supply the missing fixed-orbit recurrence. The
symbolic supplier is rejected; the universal integer-orbit joint remains
open. More finite scans on this construction would not resolve that
distinction. A replacement must use integer realization along one whole
orbit at a specific step beyond these completion certificates.

## Why the one-copy collision does not close the power case

L883 combines a polynomial height bound for a bounded additive return
with `L+2` available starts and at most `L+1` mechanical factors of
length `L`. Equal actual factors give a difference divisible by `2^L`;
distinctness then contradicts the height bound for large `A`.

For a primitive word of length `A`, its `A` cyclic factors of
length `A-1` are all distinct. Indeed, equality of two such factors, and
equality of the total weight, force equality of the missing last bits.
Two full rotations would coincide, contradicting primitiveness. The
same distinctness holds at all lengths at least `A-1`.

In `w^r`, `r>=2`, take `L=(r-1)A`. The `A+1` available starts
have exactly one duplicated phase, at zero and `A`. Its congruence is
precisely (E). It gives no additional divisibility beyond the lift already
defined. Increasing the tested length to `L+h`, `1<=h<=A`, leaves
only `A-h+1<=A` starts, all in different phases. Pigeonhole counting
therefore supplies no higher-precision collision.

The contracting height estimate also changes. For a canonical mechanical
word with `s=3^K/2^A<1`, `gamma=c/2^A`, equation (E) gives

\[
 (1-s)x=\gamma+2^{(r-1)A}y.                        \tag{H}
\]

Here `A>=2` and `0<gamma<=3A/2<2^A<=2^((r-1)A)`.
Positivity and a nonzero integer lift force `y>=1`, and then
`x>2^((r-1)A)`. The old polynomial height estimate has acquired
exactly the exponential scale of the available collision.

The positive controls `w=11010`, `r=1 mod 4`,

\[
 x=(23+32^r)/5,\qquad y=1,
 \qquad T^{5r}(x)=(23+27^r)/5
\]

show why total repeated length cannot replace primitive parent length.
The endpoint is even, so the repetition is exactly maximal. The example
`r=201` has total length 1005 and parent length five. Regarding the
whole prefix as one copy multiplies its lift by the geometric factor in
L883(a); it does not preserve the lift bound.

**Post-mortem.** Reusing the one-copy factor count on a power yields
the defining lift identity, and regrouping copies changes the bounded
quantity. This rejects that extension, not all overlap arguments or
large primitive powers. An overlap attack needs a separately supplied
actual overlap with extra arithmetic information; no such supply follows
from the factor count here.

## Exact remaining obligation and standing

The [[research/g2_divergence/carry_four_gap_reduction_l566/routes/global_carry_interface/physical_event_renewal/_index|physical-event
renewal map]] tests whether a supplied long power could produce a
different actual square in a short covered window. L886 excludes local
extraction of any replacement period with a fixed lift ceiling, at
author tier 0. First-exit surgery and the stated quotient reanchoring
also fail at their recorded scopes. None of these conclusions supplies
the original powers or rules out nonlocal renewal on the fixed orbit.

The bounded-return and nonprimitive cases, and the sign after two copies,
are closed at author tier 0.
No cofinal supplier of large primitive mechanical powers on the fixed
integer orbit has been obtained. Even a supplier of powers alone would
still owe the common event-independent lift bound and an arithmetic
consumer for those same events. The parent, three-power shift,
determined lift sign and unreduced interior address must agree.
[[theory/g2_divergence/L884_source_sensitive_inverse_window_floor/_index|L884,
tier 0]], supplies a growing floor for the stated near-critical
canonical one- and two-copy events on `[0,A+2]`, not for every long
power. [[theory/g2_divergence/L885_signed_lift_parent_continuation/_index|L885,
tier 0]], instead consumes events at arbitrary repetition count with
the stated adjacent-parent context. Neither result supplies an actual
common cofinal family with one lift bound. No such supply is inferred
from the controls or from L883.

The temporal alternative still owes its simultaneous bounded lifts,
bounded bridge defect and growing parent coordinates. It cannot supply
this inventory by changing consumers. The SAT recurrence remains a
separate open link; the whole-L528 composition still carries the stated
CT qualification involving L683.

The deductions and finite controls here are author work by Plasma AI,
not an independent examination. L829 is consumed at tier 0. L883's
contracting estimate uses the tier-1 L328 import, whose published source
proof is not rederived here. No literature-wide novelty is claimed for
the word test or the finite-collision mechanism. The
[[research/g2_divergence/carry_four_gap_reduction_l566/routes/global_carry_interface/actual_power_inventory/evidence/_index|exact
evidence]] checks their finite specializations and positive completions;
it proves no divergent-orbit event supply.
