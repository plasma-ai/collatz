---
name: research/spine_potential/g2_prime_top_density_kill_l528/coarsening_phase_banks/calculations
title: "Scalar tests and exact finite coarsening images"
desc: Separate scalar parameters, nonscalar quotient identities and finite same-source height tests with their remaining chronological gaps.
tags: []
sources: []
created: 2026-10-27T09:50:00Z
updated: 2026-10-27T09:50:00Z
---

# Scalar tests and exact finite coarsening images

***

These are author-recorded calculations. They do not prove L528 or
identify this dictionary with a different raw-deposit cost. The scripts named
below live under `evidence/util/` and are all replayed by the
[[research/spine_potential/g2_prime_top_density_kill_l528/coarsening_phase_banks/evidence/_index|shared evidence entry point]].

## Separate-parameter scalar jump tests

Put g(x)=1/norm_3(x), where norm_3 puts a positive argument in [1,3), and
psi_R(x)=floor(R norm_3(x))/norm_3(x). Let X act by x -> 2x and Y by
x -> x/5. The jump calculation gives

```text
P_(3/2) = -1/2 + (3/4)X^-1 + (9/8)X^-2 + (9/16)X^-3,
psi_(3/2) = P_(3/2) g,
```

and

```text
P_2 = X + 1/2 + (3/4)X^-1 + (3/5)XY,
psi_2 = P_2 g.
```

For R=3/2 every cut is in one X-orbit. The primitive polynomial

```text
16 X^3 P_(3/2) = -8X^3 + 12X^2 + 18X + 9
```

is a nonunit. The two proposed reverse chains have symbols X^2 P_(3/2)
and Y^-1 P_(3/2), so both retain that whole factor.

For R=2 the two X-orbit components are

```text
P0 = X + 1/2 + 3/(4X),       P1 = 3X/5.
```

They are coprime over Q[X,X^-1], and P1 alone is a rational Laurent unit.
That does not give independently accessible tape channels. There is also an
integral distinction: after common clearing by 20, put

```text
F0 = 20X + 10 + 15X^-1,     F1 = 12X.
```

Then

```text
(6X^2+9X) F0
  - (10X^2+20X+15+11X^-1) F1 = 3.
```

Every integer in their ideal is divisible by 3: evaluate at X=1 modulo 3.
Thus (F0,F1) intersect Z in exactly 3Z. Rational coprimality must not be
reported as an integral inverse with target 1.

More fundamentally, scalar access supplies the whole P_2, not P0 and P1
separately. Its Y-width is one, so it is not a Laurent unit. Every translated
scalar channel is a monomial multiple of P_2, including the proposed third
reverse chain. Unique factorization of 2,3,5 ensures that these distinct jump
locations do not collapse in the multiplicative circle. Hence a finite scalar
inverse would require a Laurent identity Q P_2=1, which is impossible.

The identities can be checked without approximation: on each interval between
their finitely many cuts, multiplication by x makes both sides constant;
check one interior rational point and the right-continuous endpoint values.
`multijump_test.py` checks all such cells and endpoints among 240 exact rational
points. R=3/2 and R=2 are separate parameters, never two freely selectable
parameters of the same original source.

## A nonscalar inverse and its original-source cost

At R=2 write u=floor(2x), with x in [1,3). The two integer quotient
observables have symbols

```text
g(x) floor(u/3) = Q3 g,      Q3 = X - 1/2,
g(x) floor(u/4) = Q4 g,      Q4 = 3/(4X) - 1/2.
```

Now Q3+2XQ4=1 is an integral finite inverse. This escapes the scalar common
factor by changing the observable. A canonical actual orbit does not thereby
acquire parameter R=2. The fixed unmodified canonical recipe had no initial
zero banks in the eight complete calibration histories; that observation has
only its finite stated scope.

To make the parameter literal, let x_j=T^j(n), z_j=x_j+1, and define

```text
2*3^ell_j <= z_j < 6*3^ell_j,
O'_j = O_j - ell_j.
```

For positive integer z_j>=2, ell_j>=0 and
e_j=O'_j-O'_(j-1) belongs to {0,1}. Fix an adjacent initial pair t,t-1 with
e_t=0, ell>=0 and O'>=1. The naturally aligned row is

```text
J_s = floor(z_T/3^(ell_T+1))
      + 3^e_T floor(z_(T-1)/(4*3^ell_(T-1))) - 1,
T=t+s.
```

For an odd step the normalized phase rotation is exact. For an even step,
z_T=(z_(T-1)+1)/2. Direct threshold comparison shows that J_s is zero except
at these two exact events:

```text
J_s=-1: z_(T-1)=4*3^ell_T-1, z_T=2*3^ell_T;
J_s=+1: z_(T-1)=6*3^ell_T-1, z_T=3*3^ell_T.
```

Both events are necessary in the statement. A current-depth label alone is
not a full-D or pd claim. The e_t=0 condition is part of this two-event formula;
general initial profiles are handled by the complete row construction below.

Write the literal original prefix as

```text
2^j z_j = 3^O_j z0 + E_j,       z0=n+1.
```

Clear the additional denominator 4 at the ORIGINAL clock: M=T+2. Subtract
both actual quotient residues, not just their leading terms. The resulting
integer pair satisfies

```text
A_s z0+B_s = 2^M J_s,
A_s = 10*3^(O'_T-1).
```

At either nonzero event gcd(A_s,B_s)=2. If K_n(T)=z_T*2^T/3^O_T, then

```text
A_s/2^M = (5/6)*(z_T/3^ell_T)/K_n(T).
```

Consequently its primitive quality Q=2^nu/(|A*|+|B*|) is at most
3 K_n(T)/5. At the positive event the sharper bound is 2 K_n(T)/5.
At the negative event A>0 and B=-2^M-z0 A, so Q<1. A finite completion
kappa(n) bounds these quantities on an ordinary divergent source. Long zero
windows do not overcome that coefficient charge.

The actual tests use complete trajectories of 27,23547,837799,
1980976057694848447 and Z_a-1 for a=6,11,16,31, with
Z_a=7(3^(3a+2)-1)/22. All these finite calibrations reach 1. Their full pd
labels are obtained by backward propagation from the known terminal 1,2
cycle, not by truncating an unknown future.

## Arbitrary signed coarsenings

The [[research/spine_potential/g2_prime_top_density_kill_l528/coarsening_phase_banks/dictionary|complete dictionary]] defines every column,
negative-level numerator, original clock and residue. [[theory/g2_divergence/L4905_coarsening_primitive_quality_bound/_index|L4905 proves the uniform full-content bound]]

```text
Q<=3*K_n(T)*2^v2(J_s)*3^v3(J_s).
```

It applies to every finite palette and every signed integral coefficient
vector. It leaves genuine refinement and growing smooth targets outside its
unit-firing consequence. No raw-bank reverse cost is inferred.

## Exact image calculations and their limits

`multithreshold_test.py` takes saturated integer kernels of all preceding
literal rows. It maps the entire kernel into (J,A/scale), uses Hermite normal
form, and optimizes full primitive quality on the raw J=1 fibre with nonzero
source coefficient A. Pure constant directions have quality one and are
accounted for separately, not included in that optimum. The
least positive target fibre is also tested when 1 is unavailable.

For target J0, its source coordinate is K0+gK Z. The complete odd content is
gcd(A,D*oddpart(J0)). To optimize it, enumerate divisors of that known odd
integer, impose each divisibility congruence on K, and check the progression
neighbors of the kink A=D*2^M J0/z0 of the convex unnormalized height. This
exhausts the primitive-content optimum. The displayed coefficient lift need
not minimize raw coefficient cost, and no such optimality is asserted.

The final fixed-palette test has 809 banks on nine complete ordinary inputs,
including the four Z_a histories and two explicit positive-boundary fixtures.
There are 271 raw row-one images and 36 further least-target images. One
literal original-pd pair, n=1109431399, t=33, palette
{1,5,7,11,13,17,19}, kills rows 0 and1 and has at shift2

```text
(A,B)=(200270070,-30371060720), gcd=190190,
(A*,B*)=(1053,-159688),
A* z0+B*=17*2^36,       h=160741.
```

Its surplus is between 18 and 19 bits. The retained HNF lift has coefficient l1
7203507775511998888509536408343. This is a finite primitive image, not a
cheap conversion from the genuine raw dictionary and not a cofinal estimate.

`moving_threshold_test.py` chooses odd thresholds from actual even-step power
boundaries in the same original history, including a version which permits
the target boundary in the palette. All introduced ternary numerators are
charged. The 168 tests yield 33 displayed nonzero lifts: least targets
1,2,3 and6 occur. Twenty-nine lifts use negative levels. At n=1109431399,
t=33, m=16, a past-selected palette is

```text
{1,189985075,47496269,6679163,15028117}.
```

Its least target is 6 and a lift of l1 cost17 is retained, but its primitive
surplus is between -42 and -41 bits. The selected lift is not claimed to be the best
full-content image. Its odd decoder 713779487595473 illustrates exactly why
a raw smooth target is insufficient.

## Phase coverage, exceptional rows, and a tested remaining repair

For a fixed palette with nonnegative levels, normalize z_T to q in [2,6).
The ideal row is constant between the finitely many cuts obtained by
normalizing a and2a into that interval. Away from those cuts the actual row
equals the ideal row exactly. The only discrepancy is an even step landing
at one of the exact states

```text
z_T=2a*3^ell or z_T=3a*3^ell.
```

This exact-cut classification is not asserted for moving thresholds with
negative levels: their charged fractional thresholds can be crossed in a
one-unit interval. The common-source bound (H) still applies there.

For a fixed palette on a divergent source with finite completion,

```text
{log_3(z_T/2)} = {log_3(kappa(n)/2)-T log_3(2)+o(1)}.
```

Every sufficiently late block of a fixed finite length visits an interior
subinterval of every ideal cell: use irrational rotation density and then
the vanishing phase error. The length is finite, but the convergence onset
depends on the source and is not paid by this argument. Thus a sufficiently
long zero bank annihilates every ideal row; any later firing must use an
exceptional boundary row. In the actual finite test, 369 banks force the
entire ideal-row nullspace and 19 selected unit images lie in that nullspace.

There is a sharper finite algebraic observation, still a conjectured general
formula. For seven palettes of sizes1,2,3,7,7,13,15, all 192 exact interior
and even-boundary initial profiles have ideal Smith invariants

```text
1 repeated k+1 times, 2 repeated k-1 times,
```

and their one-dimensional ideal kernel is one pair identity. This is not yet
a universal Smith theorem in k or the threshold parameters. The general
rational rank and primitive pair-kernel statement is proved in
[[theory/g2_divergence/L4906_covered_phase_pair_kernel/_index|the general covered-phase kernel proof]], including initial even-boundary profiles; the Smith
formula remains conjectural. Exact multiplicative
rotation covers were also found at lengths16,128,128,512,256,512,512, using
max_gap^3 < minimum_cell_ratio. They do not provide the missing actual-source
phase-error onset.

The complete exceptional alphabet does permit higher smooth targets.
`boundary_torsion_test.py` exhausts formal constraint subsets, up to a rational
basis, for palettes {1}, {1,5}, {1,5,7}: respectively14,218,3301 subsets.
The last palette has minimal targets 4,6,8 and9 as well as1,2,3. In the
seven-column order (current1,current5,current7,previous1,previous5,previous7,
constant), one target-8 witness has coefficients

```text
gamma=(1,-12,3,0,-4,3,0).
```

It kills the ideal cells beginning at 3,10/3,14/3 and the even boundary rows
at 7/3 and3, and evaluates to-8 in the cell beginning at 5. The constraints
force c7=3 c1 and hence the firing -(3^2-1)c1. A target-9 witness is
(-2,-2,3,0,0,3,-1). These are exact incidence controls, not cofinally
realized ordinary bank histories.

Both coefficients were then tested on the original n=1109431399, t=33.
The target-8 vector fires immediately at shift1 with actual value-8, full
primitive pair (-7587,-1203470711240), precision38, odd decoder-35 and
surplus between -3 and -2 bits. It has not accumulated all the formal constraints.
The nominal target-9 vector first fires at the same shift with actual value-2,
not9; its surplus is between -7 and -6 bits. This is an explicit temporal obstruction
to promoting unordered row incidence to the selected actual supplier.

The uncovered-bank construction has the following precise obligations: construct nested boundary
incidence patterns with growing smooth target at one original integer,
respect their chronological first firing, and control the complete primitive
pair after the odd decoder. A chain suggested by c_next=3 c_previous and
terminal 3^r-1 has passed a small formal test. [[theory/g2_divergence/L4907_chronological_smooth_pulse_price/_index|the literal pulse calculation]] realizes
the two stated finite pulses chronologically and proves their uniform price
failure, then gives a source correction and its exact bounded completion
quality. The general nested chain has not passed the cofinal chronological
or full-height tests. The tested
J=6 actual construction shows that the boundary mechanism itself is available,
not that its smooth valuation or height gain grows.

## Controls and whole-target use

The unchanged ternary two-channel identity fails in base5 (the exact phase
test x=3 gives row2 rather than 1). More importantly, none of the height
bounds excludes a divergent5x+1 orbit: they block proposed suppliers. The
completion-minimum argument uses the positive ternary carry. For 3x-1 the
positive cycle5->7->10->5 has K_5(3)=16/3 < K_5(0)=6 in these coordinates;
the required monotonicity already fails.

Ordinary integrality enters the complete coefficient identities and the
fixed-seed consumer; the finite-source minimum and its extraction use it
again. Formal phase matrices and varying Z_a values do not provide one
ordinary divergent source. This note has not used bounded pd depth to force
the new boundary patterns. That is a missing input, not an implicit premise.

For the whole L528 sketch, the unrestricted same-index nonzero primitive
surplus supplier is equivalent to L528 by its consumer and vacuity. No weaker
K is claimed. The tools acting on its new boundary form are saturated integer
kernels, exact original-prefix images, chronological boundary equations and
prime-content accounting. The exact remaining link is a cofinal charged
boundary amplification theorem from actual H2, or a different supplier.

## General-kernel and chronological pressure tests

The finite checks accompanying [[theory/g2_divergence/L4906_covered_phase_pair_kernel/_index|the general kernel theorem]]
cover 354 exact initial profiles across eight palettes and 10092 exact
even-boundary rows. The firing counts are 354 negative units, 214 positive
units, 140 positive threes and 9384 zeros. They calibrate the proof; they
are not its all-parameter justification.

On eight complete ordinary trajectories, 688 initial-pair/palette choices
give 56926 actual banks. Both initial cuts are full pd. Of these, 42366
annihilate all ideal rows and 45 covered banks fire. Every covered firing
satisfies Q<=9K_n(T). Across all these banks the least positive targets are
1,2,3,6. One target-6 bank occurs at Z_6-1, start 137, shift 18 and palette
1,5,7,11,13,17,19. Its complete-content optimum has odd decoder 17017 and
surplus between -1 and 0 bits. This is a finite price failure, not a bound
on every possible uncovered bank.

The boundary-rich test uses all 240 positive sources a*3^ell-1 and
2a*3^ell-1 for a in (1,5,7) and 1<=ell<=40. Its 110818 chronological
banks again have least targets 1,2,3,6. Exhaustive proper subsets of the
ideal phase rows for the three tested palettes of widths 3,5,7 have only
targets 1,2. Neither finite observation gives a universal target bound.

For [[theory/g2_divergence/L4907_chronological_smooth_pulse_price/_index|the literal pulse family]] and
[[theory/g2_divergence/L4908_chronological_source_correction/_index|its original-source correction]], the test uses ell=2,...,8
and a=ell+2,ell+3, fourteen complete ordinary prefixes. At ell=7, the
arrival x=30616 has full D=0, making both selected cuts full pd. The two
prefixes have (a,b)=(9,1457),(10,27701). Their corrected surplus is between
11 and 12 bits; both uncorrected pulses have negative surplus. The huge
prefix is reconstructed by its exact affine identity, without storing a
long trajectory. Increasing surplus across varying sources does not supply
cofinal gain on one source.
