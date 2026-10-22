---
name: research/g2_divergence/carry_four_gap_reduction_l566/routes/global_carry_interface/linear_window_gcd
desc: |
  A qualitative gcd floor covers all physical addresses and three-shifts
  proportional to the Farey weight, including every rotated bounded
  repetition. Fixed-seed and future-record operations do not yet supply
  events; the unbounded-repetition and mechanical-avoiding cases remain.
tags: []
sources: []
research_state: candidate
review_status: unreviewed
created: 2026-10-21T05:17:07Z
updated: 2026-10-21T05:17:07Z
---

# research/g2_divergence/carry_four_gap_reduction_l566/routes/global_carry_interface/linear_window_gcd

[[research/g2_divergence/carry_four_gap_reduction_l566/routes/global_carry_interface/_index|..]]

[[research/g2_divergence/carry_four_gap_reduction_l566/routes/global_carry_interface/linear_window_gcd/orbit_supply|orbit_supply]]: Actual fixed-seed transport and nonlocal future-minimum selection:
exact identities preserve prefix carry and additive return gaps,
but neither operation supplies a uniform lift or mechanical inventory.

***

## Target and the link established

The target is the whole global CARRY face in the
[[research/g2_divergence/carry_four_gap_reduction_l566/routes/global_carry_interface/_index|combined
sketch]]: exclude every fixed positive shortcut orbit with Div,
H2_V for one finite V, and global NT. The bounded-depth SAT case
still needs its own exclusion. On DEEP, neither mechanical-event
supply nor an event-independent lift bound is known.

The arithmetic link held here is
[[theory/g2_divergence/L887_farey_source_linear_window_escape/_index|L887's
author-tier-0 linear-window escape]]. For positive unimodular
parents u=(A_u,K_u), v=(A_v,K_v) straddling alpha=log_2 3
in [1,2], put (A,K)=u+v, delta=2^A-3^K, D=|delta| and
p=2^(A_u)-3^(K_u). For fixed M,C, both signs and every
literal |j|,|kappa|<=M K, eventually

\[
 [s3^{K_u-1+\kappa}p^{-1}2^{-j}]_D>C.              \tag{1}
\]

The threshold is qualitative. This is neither an all-coset
minimum nor an effective certificate. It differs from the
[[research/g2_divergence/coset_minimum_reduction_l568/leads/number_wall_certificates/state_reopen/source_windows|explicit
short-window floor]]: that argument uses a 3-adic quotient and
retains an explicit value, while this one bounds a gcd directly
at the original address.

Suppose an actual event is w_a^r, where w_a is an arbitrary
binary rotation of the lower mechanical word w(A,K). If a
prefix of length a and weight k_a was rotated, its nonzero
integer lift and physical inverse address are

\[
 y={\delta x-S(w_a)\over2^{rA}},\qquad
 |y|=[s3^{K_u-1+k_a}p^{-1}2^{-j}]_D,
 \quad j=(r-1)A+1+a,\quad s=\operatorname{sign}(y),  \tag{2}
\]

provided |y|<D. For every fixed R, (1) applies simultaneously
to all r<=R and all rotations, with the center strictly inside
the actual three-point window [j-1,j+1]. The original right
anchor and window translate together by A_u. Thus one common
growing family satisfying 1<=|y|<=C(n,V) and r<=R(n,V)
would be impossible. Signs, phases, shifts and physical addresses
stay paired to the same events.

## Why the exceptional translates can be removed

The published input is
[[../library/levin_2019_gcd_vojta_blowups/_index|Levin 2019,
Theorem 3.2]], with S={infinity,2,3}. For a fixed small signed
y, use

\[
 (U,V,P,Q,W,Z)=(2^{A_u},3^{K_u},2^{A_v},3^{K_v},2^j,3^\kappa),
 \quad f=UP-VQ,\quad g=3yW(U-V)-VZ.                 \tag{3}
\]

The representative identity makes D divide g in Z[1/6], so
the gcd outside S has logarithm at least log D. L328's tier-1
measure gives log D=K log 3+O(log K). The total coordinate
height is O_M(K) on the stated box.

The four parent coordinates eventually avoid every fixed proper
translated subgroup: any character equation splits into two
integer linear equations in A_u,A_v and K_u,K_v; the errors
A_i-alpha K_i tend to zero, and irrationality plus determinant
-1 make every fixed character trivial. The six coordinates do
not have that escape property. For example j=A imposes W=UP.
Discarding this exception would invalidate the argument.

The decisive additional step is coprimality after restriction.
On any translated subtorus H projecting onto all four parent
coordinates, every irreducible component of f=0 projects onto
UP=VQ, hence contains a point with U=V. At that point g=-VZ
is nonzero. Therefore the restricted f and g remain coprime.
Apply the published gcd theorem on H, in monomial coordinates,
and repeat on its smaller exceptional translates. Dimension
strictly decreases. Eventually every remaining exception has
proper parent projection, where parent escape applies. The
[[theory/g2_divergence/L887_farey_source_linear_window_escape/_proof|proof]]
gives the coordinate-height and outside-S details; they are
essential, not a genericity assumption.

The source's Theorem 3.2 was checked on printed page 513; its
proof and definitions were read in the held transcription. The
source card remains claims-checked, and its external Subspace
Theorem and Laurent inputs are consumed as published. The
finite evidence checks transport and positive realizers, not
the source theorem or the limiting argument. No independent
warrant follows from this author work.

## What the argument leaves on an actual orbit

Assume only for this paragraph that a fixed Div/H2_V/NT orbit
has a common cofinal family of the eligible events (2), K
tending to infinity, with one nonzero lift bound. Then L887
proves r tends to infinity on that family. This is the precise
remaining repetition case, not a construction of the family.
An orbit without that inventory, an inventory with bounded K,
or an inventory without a common lift ceiling remains uncovered.

For canonical events, actual neighboring parent contexts are
still consumed at every r by
[[theory/g2_divergence/L885_signed_lift_parent_continuation/_index|L885]].
Its present statement is canonical; no arbitrary-rotation
version is silently supplied by L887. The canonical local halo
obstruction in
[[theory/g2_divergence/L886_mechanical_power_renewal_height/_index|L886]]
also retains its stated phase. Neither result gives common
cofinal occurrence. A later pd checkpoint alone does not
construct the next word or bound its lift.

The attempted
[[research/g2_divergence/carry_four_gap_reduction_l566/routes/global_carry_interface/linear_window_gcd/orbit_supply|fixed-seed
and future-record operations]] work on actual orbit objects.
Transport to the fixed seed retains an uncontrolled prefix
carry and gives only r=O(1+t/A), not a constant repetition
bound. Consecutive future minima give actual bounded-ratio
return blocks, but no bound on their additive gaps and no
mechanical coding. These attempts have not moved the hardest
event-supply link. Their exact broken steps and reopening
conditions are retained, rather than inferred from finite
positive controls.

## Unbounded addresses do not follow by changing variables

At the canonical center, fixing r turns the divisibility into
the four-coordinate polynomial

\[
 g_r=6y(UP)^{r-1}(U-V)-V.                            \tag{4}
\]

This gives a shorter proof for each fixed r. It cannot be
applied uniformly over growing r: its degree and exceptional
set vary. Introducing W=2^((r-1)A+1) in (3) makes the
polynomial fixed, but now H(X) is of order rK. The lower gcd
bound remains of order K. Choosing epsilon=1/r event by
event would also change the exceptions. A fixed-epsilon
estimate cannot close that comparison.

Reanchoring the same representative at A+1 trades the long
address for kappa=-(r-2)K. For bounded r this lies in a fixed
box and is covered by (1), although it is still a coordinate
identity, not a new event. For unbounded r it violates the
same linear-box hypothesis. The cost is explicit in either
coordinate system.

**Post-mortem.** The direct gcd operation succeeds for every
fixed linear box, including unrestricted rotation within a
period. Its extension to all repetition counts fails at the
height comparison, even after all subgroup exceptions are
handled. This is a limitation of this argument, not a proof
that an all-r theorem is false. A useful replacement must
derive extra actual-orbit information on the long address or
use an estimate with a proved different height dependence.
Repeating the same epsilon substitution changes no obligation.

## Live proof map

| Chain | Held mathematical link | Remaining deciding step |
| --- | --- | --- |
| Actual growing events with bounded repetition and lift imply contradiction | L887, every rotation, one literal interior window per event. | Derive such a common family on each fixed DEEP orbit, or cover its complement separately. |
| A supplied growing bounded-lift inventory has r tending to infinity | Direct consequence of L887. | Exclude these actual long events, or renew beyond the local obstruction while bounding the new lift. |
| Actual canonical neighboring parents imply a growing lift | L885 at every r. | Prove those contexts occur on a common cofinal event family. |
| Fixed initial seed controls the old event | Exact prefix-carry identity and orbit-height estimate. | A new bound on the actual prefix carry or time/period ratio; the present estimates give neither. |
| Nonlocal future minima give actual returns | Consecutive minima have bounded value ratios and an exact return lift. | Control additive gaps and word coding, and any intersection with H2 checkpoints. |
| No eligible mechanical inventory is known | No branch exclusion. | Discover a genuinely different actual-orbit mechanism or a direct DEEP argument. |
| Bounded-depth SAT | L785 and L873--L876 at author tier 0. | Positive-integer recurrence or exclusion for every finite depth bound in both growth cases. |

The arithmetic consumer is a proved link at author standing. It is
not the full CARRY conclusion. A fresh attack on the supplier may
construct a new operation before a mechanism is known; it should
test that operation's actual coding and event-independent bound
before enlarging any computation. The
[[research/g2_divergence/carry_four_gap_reduction_l566/routes/global_carry_interface/sat_rewriting_interface|positive-integer
rewriting comparison]] supplies a distinct SAT discovery route,
with its depth-two pilot and all-depth obligation separated.
