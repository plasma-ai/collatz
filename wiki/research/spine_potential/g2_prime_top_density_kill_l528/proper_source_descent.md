---
name: research/spine_potential/g2_prime_top_density_kill_l528/proper_source_descent
title: Proper integer-height descent for the bounded-depth target
desc: A finite original-source consumer needs no real-completion premise; cheaper-source coverage and actual full-depth exits remain open.
tags: []
sources: []
created: 2026-10-27T09:50:00Z
updated: 2026-10-27T13:37:26Z
---

# Proper integer-height descent for the bounded-depth target

***

The target is no divergent positive shortcut Collatz orbit with cofinal
present-dominated times of bounded depth. This is
[[theory/spine_potential/L528_g2_prime_top_density_kill/_index|L528]]. The
argument below is an editable whole-target sketch: its consumer is proved,
while original-source coverage and full-depth exits are explicitly open.
The proper integer height avoids any real-completion premise in this
consumer. It is a different payment instrument from completion-minimum
descent, whose source constructions retain their own hypotheses.

## Proper height and a normalized hypothetical minimum

For T(x)=x/2 on even x and (3x+1)/2 on odd x, put z=x+1,
d(x)=v2(z), and D(x)=max_(s>=0)(3d(T^s x)-2s). The maximum is finite
because z(T^s x)<=(3/2)^s z and 27<32. A time is present-dominated (pd)
when D(x)=3d(x). By
[[theory/g2_divergence/L4506_depth_envelope_h2_transfer/_index|L4506's complete future-envelope criterion]],
H2 is equivalent to cofinally bounded D. Current depth alone is insufficient.

Define

```text
J(x)=2^d(x)*oddpart(x+1)^9=(x+1)^9/2^(8d(x)).
```

This is a positive integer with J(x)>=x+1. Its strict sublevels contain
finitely many positive integers. If the divergent H2 class is nonempty,
choose a member n minimizing J. The class is invariant under taking a
finite forward tail or adding a literal finite prefix.

The minimum is odd: for even n, J(n)=(n+1)^9 and
J(Tn)<=((n+2)/2)^9<J(n). It is pd: if
3(d(T^s n)-d(n))>2s, then s>0 and

```text
J(T^s n)/J(n)
 <= (3/2)^(9s)*2^(-8(d(T^s n)-d(n)))
 < (3^27/2^43)^(s/3) < 1,
3^27=7625597484987 < 8796093022208=2^43.
```

It is also 3 mod 4. If n=1 mod 4 and n>1, then T^2(n)<n;
stripping subsequent even steps reaches an odd y<n with d(y)>=1=d(n),
hence J(y)<J(n). The excluded n=1 is not divergent. Finally n is not
2 mod 3: in that class m=(2n-1)/3 is a positive odd predecessor and
J(m)/J(n)=2/3^9<1. These restrictions come from J itself. No completion
multiplier inequality is imported into this minimum.

## Two open inputs and the complete consumer

[GAP 1: cheaper original sources with growing outputs.] At this prescribed
minimum n, construct positive integers m_j and finite clocks r_j such that

```text
J(m_j)<J(n),       y_j=T^r_j(m_j) -> infinity.
```

Each entire word starts at its displayed m_j. A large intermediate state
cannot be renamed as a newly paid source.

[GAP 2: later full-depth exits on the same outputs.] Supply a finite W and
finite s_j>=0 for the same histories with

```text
D(T^(r_j+s_j)(m_j)) <= W.
```

No bounded delay, exit height comparison, or renewed payment is required.
The obligation is full future D, at cofinal clocks on the same output orbits.

The two inputs give a contradiction. The finite sublevel J(m)<J(n) leaves
one m on an infinite subsequence. Its selected values tend to infinity, so
the selected clocks tend to infinity and its orbit is unbounded. An ordinary
deterministic integer orbit visiting a finite set infinitely often repeats a
state, becomes eventually periodic and is bounded. Thus this orbit tends to
infinity. Its exit clocks are cofinal, so L4506 gives H2. It has J(m)<J(n),
contradicting minimality.

The unrestricted conjunction of these inputs on every hypothetical minimum
is equivalent to L528: it implies the contradiction, and L528 makes its
hypothesis empty. No strictly weaker keystone is claimed. Exact integer
height, original-source affine pullbacks, literal congruence guards and full
future-depth recognition act on this equivalent form. They test offered
certificates; cofinal coverage is the missing theorem.

The general height family J_p=2^d*oddpart(x+1)^p for every integer p>=9
and this finite-bank extraction are recorded in
[[theory/g2_divergence/L4523_depth_weighted_source_minimum/_index|L4523]].
The specialization above states the exact role of that result in this sketch;
it supplies the consumer, not its missing orbit construction.

## What a common-future donor supplies

One positive m with J(m)<J(n) and T^r(m)=T^s(n) supplies both open inputs
on that covered guard: the shared divergent H2 tail provides growing values
and cofinal bounded-D exits. The exact construction
[[theory/g2_divergence/L4904_three_divisible_proper_height_donor/_index|L4904]]
covers n=435 mod 648 with m=(256n+15)/81, a nine-step word to T(n),
and J(m)<J(n)/512. Its guard is compatible with pd depth 2, including
inputs divisible by 3.

For comparison, when n=3 mod 8 and n=4 mod 9 the donor
m=(16n-1)/9 follows OOOEE to T(n), with

```text
J(m)/J(n)=(2^28/3^18)*((n+1/2)/(n+1))^9 < 1.
```

This class also has the numerically smaller odd ancestor a=(8n-5)/9
following OOE to n. Thus this example does not add a new guard class to
ordinary smaller-ancestor coverage. The larger donor's identity alone is
not a universal coverage argument.

A second affine output illustrates the distinction between source payment
and H2 transfer. For n=71071 mod 497664, put m=(272n-419)/243.
Then d(n)=5, d(m)=6, m>n, and the exact word OOOOOOEOEOEEOOE gives

```text
T^15(m)=(4131n-1213)/2048,       J(m)<J(n)/64.
```

The progression of m is 17*2^15, fixing its entire parity word; the first
member and the affine formula check the word on the progression.
The inequality follows from (272/243)^9/256<1/64, since
272^9<4*243^9. This endpoint equals B(T^6 n), where

```text
T^6 n=(243n+211)/64,
B(x)=x+T(x)+T^2(x)-T^4(x)-T^5(x)=(17x-75)/32
```

on the stated guard. A theorem transferring an entire controlled depth-2/3
return language to this companion is not a theorem for arbitrary H2. The
present sketch uses only the literal paid finite output above. Its full
future exits still need GAP 2.

## Minimal hard families and failed repairs

If n+1=2^d, then J(n)=n+1, and every cheaper source satisfies m<n
because J(m)>=m+1. A construction allowing only larger donors cannot cover
this family. No held H2 theorem removes the family from the minimum problem.
The allowed construction must also find ordinary smaller donors, possibly
joining a much later input state.

If 3 divides n, every unshifted inverse branch from n consists only of
doublings: 2x-1 is never divisible by 3 along it. Moving first to
T(n)=(3n+1)/2 avoids this particular obstruction, but the whole source
price must then include that forward step. For n=3 mod 12 the new state is
5 mod 18. An inverse family tuned only to roots 1 mod 9 does not cover it.
The nine-step donor above changes the original payment to J and covers one
such class without asserting all-class acquisition.

The separate completion construction has exact
[[theory/g2_divergence/L4568_bounded_price_guard_obstruction/_index|finite-price guard obstructions]]
and [[theory/g2_divergence/L4569_guard_acquisition_unbounded_peaks/_index|an unbounded-peak ordinary repair]].
The latter tunes a new source; it does not solve acquisition at a prescribed
minimum. Source-dependent words must keep the original ternary residue.
The completion consumer in
[[theory/g2_divergence/L4563_staggered_completion_extraction/_index|L4563]]
and the J consumer above are separate sufficient mechanisms with distinct
payment hypotheses.

For exits, leaving a finite shadow is not automatically a bounded full-D
event. Ordinary controls have current output depth zero but full D equal to
46,94,190,382. An exit-price estimate conditional on exit existence does not
prove existence. The correct repair follows the actual residual state with
both binary precision and ternary legality until a full-envelope bound holds.
An independent L527 theorem could exclude H1 outputs only as an additional
premise; it is not silently used here.

## A tested profile change and its remaining price

[[theory/g2_divergence/L4525_negative_shadow_pullback_barrier/_index|L4525]]
rules out every inverse-word length within the original odd-step allowance
for the specified repeated-depth-two B targets. Its hypothesis is an actual
prefix `111110 (110)^(k+2) 11`; a J-cheaper source reaching
B(T^(6+3k)n) must use more than 5+2k odd steps. This is not a bounded
search result and does not exclude additional odd arithmetic or other
operations.

[[theory/g2_divergence/L4526_profile_change_source_pullbacks/_index|L4526's changed-profile construction]]
leaves that hypothesis. On the prefix `111110 (110)^k 1110 110 11`,
for 1<=k<=9, the integer

```text
m=17*3^(2k-1)*(27n+59)/2^(8+3k)-2
```

has depth 6, reaches B(T^(6+3k)n) by three odd steps and satisfies
J(m)<J(n), with no extra ternary guard. For 5<=k<=9 it is larger than
n. The whole output still needs the entire controlled depth-{2,3} future.
The same source formula fails at k=10; the exact ordinary witness is
n=17948509257119, m=34834138427455. A further profile or operation
change must pay that delay on the original source. Repeating the completed
inverse census would not supply this missing implication.

[[theory/g2_divergence/L4528_fixed_bank_exit_delay_obstruction/_index|L4528's affordable-bank controls]]
exclude a uniform prompt-exit inference even with a shallow original pd cut.
This does not obstruct the consumer here, which permits arbitrarily late
finite exits; it also does not establish their cofinal existence.

## Independent selected-height and analytic constructions

[[theory/g2_divergence/L1014_seed_certificate_characterization/_index|L1014's primitive fixed-seed consumer]]
instead requires nonzero forms with unbounded precision minus logarithmic
height at the same indices. The unrestricted supplier is again equivalent
to L528. The [[research/spine_potential/g2_prime_top_density_kill_l528/coarsening_phase_banks/_index|coarsening-phase construction]] completes the
scalar, signed-palette and chronological pulse tests. Its general covered
kernel and fixed smooth-pulse repairs have bounded quality. Genuine ternary
refinement, growing sourceful affine approximation, and actual chronological
uncovered-bank image growth retain separate open cost and occurrence inputs.

Moving raw return banks must retain both original coefficient rows, full
multiplicities and first nonzero firing. Saturation or content alone gives
no same-index height law. Weighted completion must couple span, level,
refinement, onset and complete row size; there is no charged reverse
conversion identifying it with the raw-bank model.

The fixed-source logarithmic-mass route needs control of actual mixed
correlations. Small quadrature error, endpoint forcing and unit graph energy
do not bound that mass. The terminal-power/P5 route needs same-root power
separation and an arbitrary-H2 bridge; finite Z_a lifts do not supply a
single infinite positive integer. The specific
[[theory/g2_divergence/L4903_thue_morse_depth_word_exclusion/_index|Thue-Morse depth-word exclusion]]
does not imply automaticity or cover arbitrary H2. None of these open inputs
is supplied by the proper-height consumer.

## Controls, integrality and standing

The pd-minimum step uses 3^27<2^43; replacing 3 by 5 destroys this
inequality. The proper-height extraction principle alone excludes no control
orbit, because it supplies neither a cheaper original source nor an exit.
For the signed ternary map the positive-carry monotonicity of the separate
completion route already fails on the cycle 5,7,10. The coarsening pulse
price argument uses positive original carry, which also fails in the signed
and quinary one-step controls. No conclusion rests on real convergence alone.

Ordinary integrality is used in proper finite sublevels, deterministic
recurrence, literal binary/ternary guards, and the nonzero fixed-integer
divisibility bound. A formal two-adic tape, rational shadow, density statement
or family of larger finite realizers does not provide these hypotheses.
All arguments and precise finite computations here remain author-recorded;
no whole-L528 proof or independent grade is claimed.

The next whole-target link is minimum-conditioned cheaper-source coverage,
including the ordinary-smaller power-of-two shifted family. A useful donor
must either join an actual forward tail or have a proved full-depth output
continuation. The separate selected-form construction needs a growing,
sourceful primitive gain on one actual H2 history. These are missing
mathematical inputs, not consequences of the finite evidence.


## Finite exits and original word changes

The [[research/spine_potential/g2_prime_top_density_kill_l528/original_source_selectors/_index|original-source selector analysis]] separates full-depth recognition from cofinal acquisition.
[[theory/g2_divergence/L4909_full_depth_envelope_certificates/_index|L4909 gives a finite whole-future cutoff and the exact even-head identity]].
[[theory/g2_divergence/L4910_nine_paid_companion_envelopes/_index|L4910 gives nine paid companions whose full envelopes all grow despite full input D equal to fifteen]].
The latter refutes that fixed palette rule, without assuming input divergence
or excluding every finite palette.

[[theory/g2_divergence/L4911_paid_binary_clearing_selectors/_index|L4911 produces a paid full-D-zero finite selector]], but every source in
its high-precision regime converges, by a complete finite cofactor check.
A lower-precision regime has growing cofactors and the same original price
bound; it still gives no divergence transfer or cofinal outputs at one
fixed original. Applying it at later states does not retain the original
source budget.

[[theory/g2_divergence/L4912_bounded_edit_common_future/_index|L4912 makes bounded parity-letter editing equivalent to an actual cheaper common future]].
It does not obstruct a common-future proof. A genuinely nonjoining
companion must instead allow unbounded edits while retaining its original
paid source. Neither finite envelope recognition nor unbounded cofactor
sizes supplies this continuation theorem.


## Joining restrictions for the stable source order

Put u(x)=oddpart(x+1) and J_p(x)=2^d(x)u(x)^p. The
[[theory/g2_divergence/L4532_stable_height_minimum/_index|stable source minimum]]
is a lexicographic minimum of (u,d) and minimizes every J_p for all
sufficiently large p. A result proved only by comparing J_9 must therefore
retain its dependence on p before being applied at that minimum.
The following literal joins do retain it.

* For n=435 mod648, the source in
  [[theory/g2_divergence/L4904_three_divisible_proper_height_donor/_index|L4904]]
  has depth five, against input depth two, and
  u(m)/u(n)<32/81. Consequently
  J_p(m)/J_p(n)<8*(32/81)^p<1 for every p>=9; the odd part itself decreases.
* For n=67 mod72, h=(8n-5)/9 follows the literal word 110 to n.
  Both depths are two and h<n, so every p>0 pays. Indeed
  (9h+5)/8=n, and the prescribed residue makes both initial odd
  steps and the final even step integral and literal.
* The original length-twenty cylinder n=1026719 mod2^20 in
  [[theory/g2_divergence/L4858_original_coalescent_descent/_index|L4858]]
  has h=(6561n+2817)/8192<n, equal depth five, and T^7(h)=T^20(n).
  Equal depth makes its price strict for every p>0.
* More generally, if an original n>1 begins the literal word 1^r00,
  r>=1, the same merger identity gives h=(n-1)/2>0 and
  T^(r+1)(h)=T^(r+2)(n). Since h+1=(n+1)/2, the odd parts are equal
  and d(h)=d(n)-1. Thus J_p(h)=J_p(n)/2 for every p.

Each common future transfers divergence and H2 without a separate
continuation hypothesis. Each therefore excludes its stated original
class from the stable minimum, if a divergent H2 class exists. A later
local occurrence still requires a new comparison with the original
source; these conclusions give no coverage of the remaining classes.
Their control behavior is exactly that of the literal ternary joins:
the signed cycles are not excluded, and the unchanged half-source merger
has a nonzero quinary residual. The height comparison uses positive
ordinary integers and adds no assertion about formal tapes.
