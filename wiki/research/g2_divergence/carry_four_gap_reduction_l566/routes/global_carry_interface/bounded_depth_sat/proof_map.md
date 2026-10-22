---
name: research/g2_divergence/carry_four_gap_reduction_l566/routes/global_carry_interface/bounded_depth_sat/proof_map
desc: |
  Candidate proof chains for the whole bounded-depth SAT exclusion,
  with the critical and positive-growth cases separated, exact held
  inputs, deciding steps, failed constructions and remaining arithmetic.
  No listed chain proves SAT or claims a universally dead route.
tags: []
sources: []
created: 2026-10-21T02:13:55Z
updated: 2026-10-21T02:13:55Z
---

# research/g2_divergence/carry_four_gap_reduction_l566/routes/global_carry_interface/bounded_depth_sat/proof_map

The theorem being attempted is: **for every finite `B>=2`, no positive
integer shortcut orbit both tends to infinity and has depth at most
`B` at every future odd point.** A proposed proof chain is rejected
when its deciding implication fails on objects satisfying that
implication's stated inputs, or when its calculation leaves a named
unproved step. A symbolic or convergent control rejects only the
corresponding intermediate implication; it does not refute the
theorem about one divergent positive integer orbit. Finite-census
size is not a deciding criterion.

This map belongs to the
[[research/g2_divergence/carry_four_gap_reduction_l566/routes/global_carry_interface/bounded_depth_sat/_index|SAT
sketch]]. All construction and failure analysis here is
author-recorded by Plasma AI, tier 0. It maps the candidate proofs
actually developed here, not every possible proof of SAT.

## Common inputs and the case split

Fix one hypothetical integer orbit `z_t=T^t(n)`, and set
`g=liminf log_2(z_t)/t`.

1. [[theory/g2_divergence/L873_bounded_depth_sat_face_identification/_index|L873,
   tier 0]], identifies this whole class with the bounded-depth global
   CARRY branch: H2 and global NT are consequences, not extra
   restrictions to spend a second time.
2. [[theory/g2_divergence/L785_bounded_depth_survivor_bounds/_index|L785,
   tier 0]], supplies whole-survivor occupancy, finite reciprocal mass,
   and the scalar upper Cesaro bound. The
   [[research/g2_divergence/carry_four_gap_reduction_l566/routes/global_carry_interface/bounded_depth_sat/scalar_inputs|elementary
   re-derivation and patched F3]] give the exact signed ledger and its
   vanishing moving boundary. None is a positive-frequency return.
3. The [[research/g2_divergence/carry_four_gap_reduction_l566/routes/global_carry_interface/bounded_depth_sat/actual_configuration|future-minimum
   construction]], at author standing, gives cofinal actual pd bases
   with a uniform relative floor and sublinear shadow error. It applies
   in both cases `g=0` and `g>0`.
4. [[theory/g2_divergence/L876_linear_floor_bases_bounded_shadow/_index|L876,
   tier 0]], gives linear-floor bases of positive lower density and
   bounded shadow error when `g>0`. It supplies no positive-slope floor
   in the critical case `g=0`. No step below silently transfers its
   bounded error to that case, or to every time in the linear case.
5. [[theory/g2_divergence/L874_divergent_orbit_positional_sparsity/_index|L874,
   tier 0]], consumes positive upper Banach density of bounded zero
   count or carry defect on either growth case. It supplies no forcing.

## Candidate chains and their deciding steps

| Route | Proof chain and held links | Deciding step attempted | Outcome and exact remainder |
| --- | --- | --- | --- |
| Positional F2/F3, both cases | Common inputs -> actual floored configuration -> a positive-frequency bound on `E` or `Z` -> contradiction by L874, tier 0. | Couple leading and low-bit itinerary precision to force the visits, or use F3 to charge the simultaneous large-defect regime. | Leading/parity independence holds only for `k+m<=L`. The overlapping range is not ruled out. The tested phase-interval bound reduces to a word partial-sum bound after dropping the terminal shadow; finite integer realizers survive it. F3 remains signed. The infinite fixed-orbit forcing/DRS step is open. |
| Shadow rounding, linear case | `g>0` -> L876 bases with `r_u<=C_c` -> a sufficiently long consecutive interval of zero rounding defects -> integer pinning contradiction. | Charge nonzero rounding defects against the finite reciprocal mass so that an interval longer than `log_2(z_u+C_c+1/2)` must occur. | The exact defect telescope has signed weights tending to zero. The periodic rational `PPPQ` control has positive defect density and finite weighted mass. The required unweighted charge or long interval is not obtained. This is a conditional consumer, not a proved easier SAT route. |
| Critical growth | `g=0` plus the common inputs -> contradiction, or reduction to a positive-rate case already excluded. | Deduce positive logarithmic growth from the cap, summability and future floors. | The greedy `P/Q` band has quadratic product growth, summable reciprocals and cofinal future minima for its positive affine real realizations. It defeats the word/real-growth implication, not the critical integer-orbit exclusion. An argument using whole-orbit integrality in the critical case remains open. |
| Two completions, both cases | Common inputs -> the same series converges in the reals to `r_u>0` and two-adically to `-z_u` -> an equality of those values -> sign contradiction. | Force the equality by clearing the partial sums' denominators and using their two-adic divisibility. | The comparison is exactly `x_j>=1`; NT makes room for a large positive quotient. Eventual periodicity would give equality, but it is not supplied. A further rationality/periodicity argument is open; no identification of limits is assumed. |
| Inverse mass, both cases | Full survival -> capped predecessors stay in `S_B`; a divergent orbit with infinitely much disjoint ancestral reciprocal mass would contradict L785. | Amplify mass by inverse generations or by immediate side branches attached along the divergent orbit. | A maximal-depth root of residue 2 modulo 3 loses almost half its mass in one capped odd inverse generation; an unbounded convergent `S_2` family realizes the loss. Immediate attachments are summable. A lower bound on new disjoint mass specific to a divergent floored orbit is missing. |
| Unbounded positional potential, depth-two prototype | On `B=2`, the potential `log_2(x+5)+v_2(x+5)log_2(9/8)/3` is neutral on `P`; an upper budget for its refueling would contradict divergence. | Bound the number and size of refuels using the cap and product growth. | Refuels are exact returns to two specified residue classes, but the potential's balance does not bound them. Finite capped completions realize arbitrarily large refuels. No estimate on actual floored divergent orbits, or extension yielding every `B`, is established. |
| Parity repetition, both cases | Shared long parity factors give congruent values; pinning would contradict a repetition exceeding the actual value threshold. | Use the number of floored bases, or a complexity bound, to force that repetition. | In the linear case only linearly many eligible bases are supplied, while the capped positive-floor word family has exponentially many windows. A complexity lower bound is not an upper bound. In the critical case no sufficient estimate on earlier peak values or factor complexity is established here. No required repetition is proved. |

The [[research/g2_divergence/carry_four_gap_reduction_l566/routes/global_carry_interface/bounded_depth_sat/shadow_lattice_coupling|overlap
and rounding page]] proves the integer consumer and the exact signed
defect identity. The
[[research/g2_divergence/carry_four_gap_reduction_l566/routes/global_carry_interface/bounded_depth_sat/failed_constructions|post-mortems]]
give the other derivations, controls, failure points and reopening
conditions. [[theory/g2_divergence/L875_joint_prefix_survivor_completion/_index|L875,
tier 0]], rules out the specified universal bounded
phase correction and zero-count-only correction on all survivors;
it does not rule out an inequality restricted to the actual future
floor.

## What the remaining work would have to establish

The linear and critical cases have different available configurations.
For `g>0`, the unconsumed extra input is a frequent bounded *actual*
shadow at the L876 bases. A successful step must connect that fact to
integer positions or an unweighted charge; boundedness alone does
not yield a long interval of exact rounding. For `g=0`, reciprocal
summability and the relative floor allow subexponential escape at the
word/real level. A successful step must exclude the integer
realization of that behavior without silently assuming positive rate.

On either case, proving the required positive-frequency positional
return would compose with L874; proving the long zero-defect window
at its stated value threshold would compose with pinning; or a direct
DRS or inverse-mass contradiction could bypass those consumers.
No method on this map presently supplies any of these implications.
Merely naming one of them is not counted as a new proof sketch or as
progress on the hardest link.

The map preserves live possibilities: the overlapped range `k+m>L`
has not been excluded, and the symbolic controls do not settle the
effect of one fixed positive integer on an infinite tail. It also
records why repeating the tested interval bounds, weighted budgets,
or unconditioned counts would leave the same gap. No further route
with a proved gain in tractability is asserted here.

## Composition

An exclusion of **both** growth cases, for **every** finite depth
ceiling, would prove SAT. This would combine with a separate DEEP
exclusion to remove CARRY. Full L528 would still need CT removal
through L683 at tier 0 with its export obligations and L325(e) at
tier 1, or another CT argument. L577(E), tier 1, remains an anchor
interface only. None of those other branches is proved by this map,
and no temporal bridge from another route is consumed.
