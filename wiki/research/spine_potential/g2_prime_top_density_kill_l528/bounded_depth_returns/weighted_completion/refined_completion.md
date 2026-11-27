---
name: research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/weighted_completion/refined_completion
title: Refined completion and the original-level gap
desc: "Actual-pd finite interpolation and critical tuning, exact refinement costs, local delay barriers and complete finite image optima isolate the remaining original-integer height input."
tags: []
sources: []
created: 2026-10-27T02:37:52Z
updated: 2026-10-31T22:10:48Z
---

# Refined completion and the original-level gap

[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/weighted_completion/_index|..]]

***

The target remains
[[theory/spine_potential/L528_g2_prime_top_density_kill/_index|L528]],
for arbitrary return gaps and interior depths on one fixed positive
integer orbit. The conditional refined construction in
[[theory/g2_divergence/L4376_refined_pd_unit_completion/_index|L4376]]
supplies actual original-pd unit completion in both depth branches.
It reaches critical primitive height only. The original-integer
selected-height input is still open, and no proof or refutation of
the target is claimed. All results here have author standing.
L4362, L4367, L4376, L4377 and L4381 are stale through
[[theory/g2_divergence/L4358_adaptive_residue_normalization/_index|L4358, which is refuted as stated]].

## The end-to-end implication and its missing input

1. Assume a divergent positive integer shortcut orbit with cofinal
   bounded-depth pd times. Keep its original depths and all prefix
   residues. The exact decoder in
   [[theory/g2_divergence/L4362_adaptive_inverse_admissibility/_index|L4362]]
   preserves that information.
2. Assume finite c_infinity explicitly. An application importing
   [[theory/spine_potential/L683_garcia_tal_floor/_index|L683's reciprocal-sum assertion]]
   keeps its existing qualifications; no new examination of that premise
   is supplied here. Set C=1+c_infinity, xi=z_0+c_infinity, R=xi/C.
3. [[theory/g2_divergence/L4367_clean_pd_bank_extraction/_index|L4367's upper pd density]]
   gives a positive absolutely continuous phase submeasure. For each
   fixed order, L4376 uses a finite common refinement to realize a
   whole local interpolation template on actual original pd starts.
   Full support of the canonical phase distribution is unnecessary.
4. The local two-prime jump matrix gives first value one with at most
   four columns and coefficient norm four. Adding a homogeneous pair
   tunes the source with at most six columns and a norm bounded
   independently of order. Complete content gives surplus tending
   to log_2 z_0. Individual column weights may grow with refinement.
5. **Open input:** use the original integer branch/residue restrictions
   to force level-matched recurrence with sufficient occupancy, or
   select a different full image on growing-span banks whose primitive
   height contradicts the fixed-seed consumer. Fixed-order extraction
   gives no bound on refinement versus the original levels.
6. For nonzero integer evaluation of a primitive pair,
   2^nu<=|a z_0+b|<=z_0(|a|+|b|). A proved supercritical or unbounded
   supplier under H2 would contradict the orbit. This elementary
   consumer is not a counterexample to a conditional supplier argument.

The unrestricted sufficient supplier in step 5 is equivalent to the
whole target by this consumer and vacuity. No strictly weaker keystone
classification is asserted. Canonical bounded-depth coverage remains
open; the refined family bypasses it, with explicit extra costs.

## Exact refinement and cost transfer

For canonical ell_t,r_t,u_t,O'_t, lower by fixed h with ell_t>=h:

```text
r^-_t=z_t mod 3^(ell_t-h),
d_t=(r_t-r^-_t)/3^(ell_t-h) in {0,...,3^h-1},
u^-_t=3^h u_t+d_t,   O^-_t=O'_t+h.
```

All modified-clock increments and alignment factors are unchanged.
For a complete shifted pair, constant column mu and latest start T,

```text
A^-_s=3^h A_s,
B^-_s=3^h B_s+2^(T+s)[D_s-(3^h-1)mu],
D_s=sum gamma_i lambda_i(s)d_(t_i+s).
```

The full column weight obeys w^-_t<=3^h w_t+d_t. Under the
canonical w_t<4 bound it is less than 5*3^h-1. At h=2 this is
44, and |D_s|<=24H when lambda_i<=3. The shifted correction remains
part of every image. This is an enlarged family with a charged map,
not an identification of canonical or raw costs. The full source and
constant are still computed from one original seed.

On actual Collatz seed 27, starts (37,43,46), gamma=(-257,689,-432)
and mu=3, the two-level correction at shift zero is 315. These are
globally pd starts on the completed orbit. The exact tests keep all
46 shifted images across Collatz, V, quinary and full-digit controls.

## Global inverse failure and its local replacement

[[theory/g2_divergence/L4378_phase_jump_common_factor/_index|L4378 computes the complete R=2 jump symbol]]:

```text
psi_2=[1/2+X+(3/4)X^(-1)+(3/5)XY]g,
X: shift log_3 2,   Y: shift -log_3 5.
```

The base-5/3 chain has the same factor multiplied by Y^(-1).
Its positive Y-width forbids a finite global Laurent inverse. This
does not forbid finite sampled-row targets. The singleton class k=5
at R=2 gives N zero rows and first value three at total coefficient
and constant cost at most 6N+3. Tested costs at N=2,8,19,32,65,128
are 15,47,105,175,353,687. Source can tend to zero, or an equal-cell
annihilator can change it by order one at additional linear cost.
Every R>=4 has a singleton class; lowering two levels makes 9R>9.
L4376's local microperiod construction then avoids the need for full
canonical phase coverage altogether.

A bounded-variation average along a convergent denominator q<=N has
error O((H+|mu|)/q). More explicitly, N zero aligned rows imply

```text
|mu_R sum gamma_i x_i+mu gbar|
    <=4[3H Var(psi_R)+(4/3)|mu|]/q,
mu_R=integral_0^1 psi_R(theta) dtheta,   gbar=2/(3 ln 3).
```

Divide the aligned row equation by H_s to get translates of psi_R
weighted by gamma_i x_i and the constant term mu g(s rho). Compare
the q rotation points with the equally spaced points of a convergent
p/q. Each displacement is below 1/q; interval discrepancy is at most
4/q. Integration against the variation measure, x_i<3 and circle
variation Var(g)=4/3 gives the displayed bound. The integral of psi_R
is 1/ln 3 at R=6/5 and
19/(10 ln 3) at R=2; the corresponding normalized source pins are
-2/3 and -20/57. Inferring a limiting pin requires a vanishing error,
or a justified normalized version. H comparable to N with q<=N does
not meet that condition. The singleton constructions refute a pin
for every linear-cost completion, not the averaging inequality.

## Level-relative extraction and its exact obstructions

If all initial refined quotients equal U and all residual levels are
in {0,...,A}, the possible ordinary states lie in

```text
{3^a U+r : 0<=a<=A, 0<=r<3^a},
```

whose size is at most (3^(A+1)-1)/2. More distinct times force a
repeated state and contradict divergence. No such occupancy supplier
is proved. A common fixed refinement h chosen before late sampling
does not bound ell_t-h.

[[theory/g2_divergence/L4377_residual_level_source_cost/_index|L4377 gives the exact tail, delay and finite cost restrictions]].
At residual a, real-shadow agreement requires r_t+f_t<3^a, where
f_t=alpha_t(c_infinity-c_t). At an even original step f_t>1, so
residual zero is never clean. Equal refined quotients at common h
force a delay q>h log_2 3+log_2 R. If both residuals are bounded
by A, their odd count over that delay differs from q log_3 2 by
less than A+1. Thus increasingly fine level-matched repeats require
increasingly long near-critical intervals.

The formal word (110)^infinity has depths 2,1,0, pd density 2/3,
c_infinity=4 and a smooth positive phase submeasure. Its levels
grow with positive drift, and every fixed residual band has eventually
singleton quotient occupancy. This refutes the phase/formal-H2
inference. Positive integer seeds x_0=8^N-5 realize exactly N such
blocks before the specified continuation fails; they are different
seeds, not an infinite integer counterexample.

Literal finite first tests give the following largest occupancies:

| Orbit sample | A=0 | A=1 | A=2 | A=4 |
| --- | ---: | ---: | ---: | ---: |
| Collatz 27 | 1 | 2 | 2 | 3 |
| Collatz 837799 | 1 | 2 | 2 | 3 |
| Collatz 1980976057694848447, first 399 steps | 1 | 1 | 1 | 1 |
| V seed 1 | 1 | 2 | 3 | 5 |
| Quinary seed 7 | 1 | 1 | 1 | 2 |

Collatz pd labels are global because the complete orbits terminate;
control-map labels use finite suffixes. On the large climb, finite
endpoint shadows are clean at residuals 0,1,2,4 on respectively
73/198, 93/195, 127/194 and 145/180 eligible pd starts. These use
c_399, not an asserted infinite limit. The tests support no favorable
occupancy estimate on the hypothetical divergent integer class.

## Separate refinements and whole-image optimization

Choose h_i=ell_(t_i)-a separately and hold each h_i fixed through
its column. Available residual levels retain bounded innovations
2u^-_(i,s+1)-3^e_(i,s)u^-_(i,s) in [-2,3]. In the ideal sector,
however, y_i=k_i+v_i gives the extra integer row

```text
sum gamma_i floor(n_s y_i)=n_s sum gamma_i k_i
                             +sum gamma_i floor(n_s v_i).
```

Zero coefficient sum does not cancel the independent periods. The
n=(4,6,3) witness in L4377 changes a unit target (0,0,1) to
(4,6,4) when just one period increases by one.

For starts in [b,n] with span B and a common residual a, L4377's
finite source bound is

```text
H >= (z_0+c_n)alpha_b/[2^B max_i(f_(i,n)+r_i)]
  >= z_b/[2^B(2^B+3^a-2)]
```

whenever initial value is zero and source is nonzero. Fixed span,
bounded residuals and bounded coefficients therefore cannot persist
on later divergent banks. The full source at shift m also retains
3^d, d=O(b)-a+Omega, yielding 2^sigma<=2^(n+m)|J|/3^d.
For unit value a near-critical full image needs span at least
log_2 z_b-O(1). Wider banks remain outside the useful bound.

Eighteen retained banks use m=2,4,8 and a=2,4 on the large Collatz
climb, V seed one and quinary seed seven. Every vector cancels the
coefficient-sum row and the first m value rows. Source-zero firings
reduce to a primitive constant with zero precision. Every nonzero
source vector satisfies the exact finite cost bound.

The entire image lattice in coordinates (J,A_m/3^d) is computed by
HNF, not inferred from a reduced basis. If its rows are (1,K_0) and
(0,g), all unit-value sources are 3^d(K_0+g Z). Their exact
full-content ratio is

```text
2^T/(|A_m|+|2^T-z_0 A_m|),   T=n+m.
```

The denominator is convex and minimized over real A_m at 2^T/z_0.
Checking the adjacent lattice points, with the closest nonzero
alternatives when necessary, gives the exact unit-image optimum.
Integral coefficient lifts are retained. Their charged cost is an
attained upper bound, not a proved minimum lifting cost.

For all six Collatz banks the reduced image is Z^2. At residual
a=2 the following diagnostic logarithms are rounded:

| m | Active span of best sampled source vector | Sharp local coefficient floor, bits | Best sampled basis surplus | Exact unit-image optimum, bits |
| --- | ---: | ---: | ---: | ---: |
| 2 | 24 | 89.94 | -88.85 | -89.136 |
| 4 | 76 | 33.52 | -34.79 | -37.832 |
| 8 | 236 | -156.73 | -6.12 | 60.780917 |

The wide optimum approaches log_2 z_0; its displayed HNF lift has
charged cost exceeding 6600 bits. At a=4 the three unit optima are
approximately -85.966,-33.492,60.780917, with over 4700 bits in
the wide lift. Quinary wide banks also approach their own seed ceiling.
One V bank has target multiplier two rather than one. No reduced
basis surplus is called an optimum.

When the image is Z^2, the full pairs are precisely

```text
(3^d K, 2^T J-z_0 3^d K),   J,K in Z.
```

This is ordinary dyadic prefix reconstruction with extra ternary
source divisibility. Removing the odd restriction recovers the ordinary
prefix lattice. It gives neither a cheap lift nor a selected-height
contradiction. Every reported primitive image already divides its
entire gcd.

## Formal repeat statistics do not bound weighted precision

There is also a precise formal limitation on a repeat-only argument.
For iid bits with p in (rho,1), the event

```text
bit_t=0 and d_(t+e)<=floor(2e/3) for every e>=1
```

makes t a formal depth-zero pd time. Its decreasing constituent events
are positively associated. For a finite product measure, prove this
by conditioning on the last coordinate and inducting; both conditional
means are monotone in that coordinate. Finite intersections and then
a decreasing limit give probability at least

```text
(1-p) product_(e>=1)[1-p^(floor(2e/3)+1)] > 0.
```

The shift ergodic theorem supplies positive frequency. For two distinct
starts, matching a length-l word, even with overlap, imposes l
successively forced bits, each of conditional probability at most
p_*=max(p,1-p). A union bound over n^2 pairs followed by
Borel--Cantelli on dyadic n gives longest repeats O(log n).
This limits repetition arguments on formal tapes only. General linear
combinations can annihilate many rows without repeated columns, and
no fixed positive integer realization is supplied.

## Controls and next mathematical input

The retained exact controls distinguish six-row determinant four from
augmented lattice index two for the word 101000. Rank-31 and the three
cyclic target-order fixtures retain their stated scope. Full-digit seed
four remains on its zero line with first defect -256; the filter
(243,-371,128) annihilates the source and leaves primitive (0,1)
with zero precision. Signed positive cycles refute unconditional
source-to-firing claims. Quinary refinement and near-critical images
show that the local constructions alone are not a ternary exclusion.

The next input must use the original integer decoder and pd envelope
to control either level-matched near-critical occupancy or the integer
period row and both primitive coefficients on spans comparable to
log z_b or larger. The wider-span repair has passed its finite first
test and is not refuted; its all-H2 selected-height estimate is unproved.
A larger basis census, phase density alone, or an uncharged prefix
lift would not supply that estimate.

[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/weighted_completion/evidence/_index|The evidence contract specifies exact inputs, complete finite domains and limits]].
The mathematical proofs are in L4376-L4378; the finite computations
confer no independent tier.

[[theory/g2_divergence/L4381_refined_source_span_price/_index|L4381 gives a fixed-support projective refinement price]].
[[theory/g2_divergence/L4382_sparse_period_compression_failure/_index|L4382 checks the full integer period in sparse completion and source optimization]].
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/weighted_completion/selected_cosets|The source-coset sketch keeps the period through local carry preconditioning and identifies the open sourceful selected-height estimate]].
