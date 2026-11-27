---
name: research/spine_potential/g1_tower_kill_l527/adaptive_carry/repeated_reset_compression
desc: |
  Repeated affine resets give a fixed-term class exclusion; an exact
  primitive regrouping obstruction and restart tests delimit the H1 supplier.
tags: []
sources: []
created: 2026-10-26T05:36:04Z
updated: 2026-10-26T06:44:28Z
---

# research/spine_potential/g1_tower_kill_l527/adaptive_carry/repeated_reset_compression

***

The target is [[theory/spine_potential/L527_g1_tower_kill/_index|L527]],
with pd depths **tending to infinity**, not merely unbounded. The complete
root-aware supplier remains open. Exact repeated resets give a sufficient
class exclusion, while contiguous regrouping of the resulting signed
coordinates meets a proved obstruction on the three-phase test.

## Whole-target argument and standing

1. Suppose one positive integer realizes H1. The recurrent pd anchors and
   clearance reduction come from [[theory/g1_tower/L577_anchor_clearance_reduction/_index|L577]].
   [[theory/g1_tower/L601_tape_infinitude_form/_index|L601 identifies H1 with the positive-integer exclusion formulation]]:
   H1 implies unboundedness, a repeated value would imply periodicity, and
   an injective sequence of positive integers tends to infinity. Fix one
   anchor bank M for the entire tape.
2. [[theory/g1_tower/L1453_pd_exit_mass_uniformity/_index|L1453 gives more than 2/5 deep-run mass between late pd exits]].
   It does not assert a density at arbitrary cutoffs or that all run depths
   tend to infinity.
3. [[theory/g1_tower/L1452_fixed_term_run_concentration/_index|L1452 excludes fixed-term concentration]]
   at the threshold p=log_3(3/2), on Evertse's published fixed-term premise.
   It gives no uniform control of its error as the number of terms grows.
4. [[theory/g1_tower/L1455_growing_carry_image_index/_index|L1455 gives bounded index after the carry image reaches rank two]].
   Rank one is incompatible with actual integer H1. The index calculation
   itself is complete.
5. [GAP 1] Every residual integer H1 tape must supply cofinal valid bounds
   on that SAME M tending to infinity. The complete affine pair-or-root
   family is equivalent to positive-integer exclusion at L1455's scope;
   it still needs the arithmetic supplier. A bounded image index does not
   give the necessary lattice minimum or exclude the root M.
6. [GAP 2] Alternatively prove the actual-chain linear loss estimate U.
   [[research/spine_potential/g1_tower_kill_l527/linear_loss_strength/_index|The linear-loss argument proves U implies L527]]
   because 2/5 exceeds p. Whether L527 implies U remains unknown.
7. [[theory/g1_tower/L1451_affine_carry_certificates/_index|L1451 supplies the final root-aware contradiction]]:
   valid unbounded lower bounds cannot all hold for one finite integer M.

All new claims here are author-recorded. This is not a proof of L527.
The tool acting on the equivalent complete-supplier form is reduction of
the generated affine congruence lattice, with an exact admissible-root
check. A single vanishing form is not a lower bound: the orbit-seed-7
fixture remains Delta(s)=9(s-7)/4096. Its variable s is the original
orbit seed, whereas M denotes a bank.

[GAP 3] A primitive-gain supplier must use the actual endpoint, as
[[theory/g1_tower/L1463_actual_grouping_gain/_index|L1463's finite-realizer flexibility]]
shows. [GAP 4] The prescribed h=3 primitive margin
[[theory/g1_tower/L1467_three_phase_primitive_margin/_index|L1467 remains open]].
[GAP 5] Any special-tape determinant result still needs an orbit-selected
replacement for its periodic structure on arbitrary H1 tapes, including
shallow bursts. A negative lower estimate for a margin is not an upper
bound on that margin. Finite favorable or unfavorable values decide no
unboundedness assertion.

The fixed-family comparison is only

```
L527 => h=3 positive-integer exclusion <= h=3 seed irrationality <= L1467.
```

Neither converse needed to compare L1467 directly with L527 is established.
For a rational rho=a/b with b odd and a nonzero degree-r integer polynomial
P, the nonzero integer b^r P(a/b) gives
v2(P(rho))-log2||P||_1 <= r log2 max(|a|,b). Thus the unbounded
normalized margin would exclude all rational seeds, not just positive
integer ones. No strictly weaker keystone classification is asserted.

## Exact repetition supplies a restricted arithmetic bound

On the one-even-gap face the exit coordinate obeys

```
Y_next=(3^d/2^(d+1))(Y+1),
f_d(Y)=r_d(Y+c_d)-c_d, c_d=3^d/(3^d-2^(d+1)).
```

A base word u with depths at least 2 has the same affine form, with
1<c_u<=9. Its exact repeats introduce only their two endpoint powers.
[[theory/g1_tower/L3160_repeated_reset_compression/_index|L3160 proves the compressed budget]]:
for q repeated base words, actual initial exit Y>72, full depth D,
clock K and un-repeated description depth S,

```
K <= (1+eps)log2 Y + eps log2(3) D
     +(q+1+eps)log2(3) S + C(q,eps).
```

The positive leading coordinate survives removal of zero correction
subsums. Every outside-prime coefficient and fixed-point denominator is
charged. A selected segment with fixed q, depth fraction larger than p,
and S=o(total prefix depth) therefore excludes one integer realizer.
This handles every tape that repeats depth d exactly ceil(b^d) times,
for fixed b>1. For b=5/4, one plateau has fraction 1/5 and fails the
single-plateau comparison, but the last three have limiting fraction
61/125>3/8>p and the joint fixed-term estimate applies.

The [[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/finite_interval_compression|finite-interval periodic-approximation analysis]]
is a comparison: it treats constant-choice plateaus in a near-critical
variable-gap family. Its near-unit aggregate loses to a large numerator.
The present bound retains signed endpoint powers and explicitly charges
its fixed-point denominators. No novelty relative to all periodic
approximation methods is claimed.

## Literal compression does not cover H1

[GAP 6] H1 would have to supply the short descriptions used above, or an
arithmetic replacement of exact repetition. It gives neither g=1 nor
all depths at least 2. Even in this favorable face, the occurrence
assertion is false on the h=3 tape d_j=1+ceil(j/3).
[[theory/g1_tower/L1454_bounded_increment_cluster_obstruction/_index|L1454 verifies its positional H1 mechanism]].
A block with two distinct depths cannot repeat twice in a nondecreasing
stream: the repetition boundary would decrease. Each constant-depth
plateau has length three. Thus every literal repeated-block description
of a segment satisfies S>=F/3. A positive fraction F of total depth
cannot have S=o(total depth). This is a counterexample to positional
coverage, not an integer counterexample to L527.

## Adjacent cancellation and the regrouping barrier

For e>d, the fixed-point difference is

```
c_e-c_d = 3^d 2^(d+1) (2^(e-d)-3^(e-d))/(h_d h_e),
h_d=3^d-2^(d+1).
```

When e=d+1, its numerator has no prime outside {2,3}. Clearing
all denominators separately replicates them in every coordinate.
Using only their least common multiple does not repair the ungrouped
h=3 vector: with q plateaus and Delta=lcm(h_2,...,h_(q+1)),

```
product out(X_i)=Delta^(q+1)/product_(d=2)^(q+1) h_d^2 * out(Y+9).
```

The correction coefficients already have outside gcd one. If an outside
prime divided them all, backward telescoping would make it divide every
Delta c_d, contradicting a denominator with maximal valuation at that
prime. Adjacent h's are coprime and Delta>=h_q h_(q+1). Since
log2 h_d=d log2 3+log2(1-2(2/3)^d), with summable errors, the
outside-product logarithm is at least q^2 log2 3+O(1), already above
K~3q^2/2. Primitive 2- or 3-factors cannot change this outside cost.

[[theory/g1_tower/L3161_contiguous_grouping_obstruction/_index|L3161 proves the stronger regrouping obstruction]].
Internal poles cancel exactly; the coefficient gcd leaves only the lcm
of retained boundary h's. Even allowing every contiguous partition of
the corrections, with the original leading coordinate isolated, the
minimum primitive outside-product logarithm is asymptotic to
(3/2)log2(3)q^2, above the clock (3/2)q^2. The proof includes the
actual evaluation gcd, which divides the fixed out(Y+9). Increasing
term count, choosing a better contiguous partition, or improving only
Evertse's dimension constant does not repair this construction.

## Moving starts: exact price, still no supplier

Absorbing the leading term into a prefix replaces Y+9 by a restarted
bank plus c_d. Its common 2-power is charged exactly. Before a depth-d
plateau in an actual h=3 chain, with the following depth d+1 realized,

```
v2(Y_before+c_d)=4(d+1).
```

A grouping that leaves only the terminal correction loses the entire
clock. Other moving cuts retain an open arithmetic question: bound the
actual outside gcd and the restarted-bank outside part along cofinal
prefixes of the SAME integer. On any fixed finite prefix, CRT permits
both gain 1 and the full allowed carry-only gain. The identities cannot
choose which gain belongs to that fixed infinite orbit.

This is the precise failure of the attempted repair. Arbitrary signed
coordinate transformations, splitting compressed terms, and estimates
that retain dependence on the original integer lie outside the proved
barrier. Reopening requires an explicit construction in that complement,
with its root, precision and initial-height terms checked. The all-H1
return interface and U remain separate live suppliers; no theorem for
either follows from these finite identities.

The [[research/spine_potential/g1_tower_kill_l527/adaptive_carry/signed_reset_packets|signed
packet construction]] supplies such a scoped test. L3170 cancels all poles
by exact partial-fraction splitting while retaining the original Y. Its
binary one-packet-per-plateau sweeps still have outside cost asymptotic
to log2(3)*q^2, above K. Selectively splitting packets into smooth
monomials repairs that coefficient budget and preserves the full clock
on legal prefixes, but leaves a growing number of terms. The research
account states the exact missing quantitative S-unit estimate and
keeps its changing finite realizers separate from one fixed integer.

## Controls and consequence

The cyclic controls remain valid: 3x+1 depth 1, 3x-1 depth 2, and
5x+1 depth 2 with gap 3. The negative-sign leading factor may vanish;
the positive-sign theorem does not transfer that nonvanishing assertion.
The multiplier-5 height threshold and actual-state congruence must be
recomputed rather than borrowed from multiplier 3.

The compression branch excludes a genuine infinite class and its exact
coverage link is false on a residual H1 word. The adjacent-cancellation
repair is settled at its stated grouping scope. The remaining distance
to L527 is the cofinal one-integer arithmetic supplier, not the completed
index calculation or a finite table of seed lower bounds.
