---
name: research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/weighted_completion/normalization
title: Residue normalization and the selected class
desc: "Prime-tick, fixed-level, adaptive and first-failure constructions, with their precise integrality requirements, countercontrols and remaining height gap."
tags: []
sources: []
created: 2026-10-26T16:25:00Z
updated: 2026-10-31T20:26:15Z
---

# Residue normalization and the selected class

***

The [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/weighted_completion/_index|whole-L528 sketch]]
requires a nonzero complete primitive image on one fixed positive seed.
There are exact ways to improve alignment, remove available ternary
content, and recover algebraic selectors. None by itself estimates the
height of a vector in the selected class. All results below are at author
standing; no whole-pillar proof or independent verification is claimed.

## Standing of the construction

| Link | Standing | Exact scope or missing input |
| --- | --- | --- |
| Align arbitrary actual profiles | Proved, L4350 | No equal-profile extraction needed; raw row entries can be exponential |
| Backward prime divisibility | Proved, L4355 | Requires an integral past, not only an integral endpoint |
| Aperiodicity gives raw backward unit defects | False formally, L4356 | Gaps 0/2 make every raw row rank one modulo three |
| Bounded shallow depth bounds hidden prime levels | False formally, L4356 | Depth-two pd stages hide any prescribed number of ternary levels |
| Fixed residue levels preserve cofinal forward selectors | Proved, L4357 | No height estimate and no automatic preservation under added backward equations |
| Dividing the same represented form improves its primitive pair | False, L4357 | Matched adjacent levels give exactly the same primitive pair |
| Levels O(t)-b preserve nonzero values | False, L4357 | For each fixed b all quotients eventually vanish |
| Archimedean residue levels give flat full weights and sublinear spread | Proved, L13250 | Uses one integer seed and divergence; digits retain original residues |
| Adaptive quotient parity supplies cofinal selectors | Proved under divergence, L13250; false for orbits reaching 1, L4358 | Perturbed rotation argument, with no selected-height bound |
| Small normalized rows and cofinal selectors give subexponential selected height | False, L4359 | V from seed one forces H>=2^(m-1) |
| Source-zero firing creates useful primitive surplus | False, L4360 (stale) | Primitive constant is +1 or -1 |
| The first-failure triangle estimate preserves earlier zero-column precision | False, L4360 (stale) | Its surplus lower bound is nonpositive and contains no j |
| Original +1 arithmetic and original H2 control the full selected image | Open | No estimate coupling the two coefficients to the original pd envelope |

## Backward arithmetic and why a unit row can disappear

At an odd position followed by g even positions, in z=x+1 coordinates,

```text
3z_start=2^(g+1)z_end-(2^(g+1)-2).
```

[[theory/g2_divergence/L4355_prime_tick_integral_transport/_index|L4355 aligns these backward odd ticks by powers of two]].
The first k zero defects give `3^k | N_0`; m forward zero defects
give `2^m | N_0`, and an odd next forward defect gives nonzero
evaluation. In the complete original-seed affine pair the backward
factor `3^k` divides both coefficients. It is one odd-content gain,
not two independent precision bonuses.

Ordinary past integrality is essential. The formal seed x=-1/3 maps
to zero in one odd step. Its endpoint z=1 is integral and has zero
backward defect, while its predecessor z=2/3 is not 3-integral.
No divisibility of that endpoint by three follows.

An aperiodic tape made from `1^4 00` and `1^5 00` is formally
expanding and has cofinal pd block starts of depth at most five.
Its even gaps are zero or two, so all raw gamma deposits vanish
modulo three. At odd endpoints every raw row has the form
`(0,...,0,1)` modulo three. Dividing the integral odd-position values
by three exposes the aperiodic 0/2 gap marker and repairs algebraic
selection in this class.

[[theory/g2_divergence/L4356_hidden_prime_levels_bounded_pd/_index|L4356 makes the required division depth arbitrarily large while the shallow bound stays two]].
For a>=1 put G=2*3^(a-1); stages contain five or six blocks
`1^d 0^G`, with `d=floor((2s+6)/3)` at elapsed s. The exact
deposit valuation is `v_3(2^(G+1)-2)=a`. For a=3 the six depths
are 2,15,37,74,135,237. Each complete stage expands and its start
is pd at depth two. The construction is a formal obstruction; no
infinite positive integer realizes it here.

## Fixed levels, matched forms and the adaptive metric

At any fixed a after O(t)>=a, the original prefix computes the least
residue `r_t=E_t 2^(-t) mod 3^a`. Subtracting it and dividing by
`3^a` is legal for every integer realization of that prefix. The
full source weight is

```text
omega_t^a=[P_t+|E_t-2^t r_t|]/(3^a 2^t).
```

Numerically small quotient values are not a substitute for this full
coefficient weight. The finite-state decoder in
[[theory/g2_divergence/L4357_residue_quotient_selectors/_index|L4357 proves aperiodicity and cofinal forward selectors at every fixed level]].
The same result identifies two traps. Matching a form across adjacent
levels just scales its complete source pair by three; it gives no
primitive improvement. Taking `a_t=O(t)-b` for fixed b eventually
sets every quotient to zero, even under a divergence hypothesis.

[[theory/g2_divergence/L13250_divergent_adaptive_residue_normalization/_index|L13250 chooses the level from the positive tape weight instead]]:

```text
w_t=(P_t+E_t)/2^t,
a_t=floor(log_3 w_t),
u_t=(z_t-(E_t 2^(-t) mod 3^a_t))/3^a_t.
```

This has `1<=u_t<3z_0` and full source weights less than four.
The modified count is `O'_t=ceil(t log_3 2-Q_t)`, where Q is
nondecreasing and its increments tend to zero under divergence.
Consequently its alignment spread is sublinear in the endpoint span,
uniformly over every later window. Under divergence a perturbed
irrational rotation of the mantissa proves that u_t mod 2 is aperiodic
and has cofinal algebraic selectors. The new digits can be negative and
are not the literal deposits of the original Collatz branches.

The constant-multiplier control
[[theory/g2_divergence/L4359_flat_weight_selected_height_obstruction/_index|L4359 satisfies all these normalized features with alignment spread at most two]].
From seed one its quotients belong to {1,2}; every selected nonzero
value of precision m forces coefficient norm at least `2^(m-1)`.
It also has cofinal depth-one pd times for the numerical depths of
the normalized values. Keeping the original pd condition, rather
than replacing it by this new depth, is therefore essential.

## First-failure images

For a fixed relation let `F_s(Z)=q^(T+s)N_s(Z)=A_s Z+B_s` be its
complete shifted source polynomial. If it vanishes at the original
seed and delta_j is its first nonzero defect, then

```text
F_(j+1)=p^Omega_(j+1)F_0+q^(T+j)delta_j,
gcd(A_(j+1),B_(j+1))
  =gcd(p^Omega_(j+1)A_0,q^(T+j)delta_j).
```

[[theory/g2_divergence/L4360_first_failed_shift_primitive_content/_index|L4360 retains this entire image and all its content]].
If the starting polynomial is identically zero, every first-failure
precision bit is content. A nonzero seed-zero polynomial retains a
source direction which can cancel against the new deposit. The basic
triangle inequality discards this cancellation and gives a nonpositive
surplus lower bound independent of j. That failure is not an upper
bound on the actual surplus.

The finite witnesses include both kinds of zero for Collatz seed
837799, V seed one, quinary seed seven and the full-digit seed-four
map. Every source-zero first failure has primitive surplus zero.
Some nonzero seed-zero Collatz examples have positive actual surplus,
so retaining the full coefficient pair can strictly improve the triangle
bound. This observation is a first test of the information to retain;
it gives no growth theorem. The next question is whether the original
residue/branch coupling and original pd envelope force favorable
cancellation along increasing selected scales. Consecutive failed shifts
and matched interlevel corrections are explicit comparison objects.
The V control must continue to reject every map-independent inference.

## Other tested routes and their limits

The global log telescope of a divergent shortcut orbit gives
`liminf O(t)/t>=log_3 2`, because the average of `log(1+1/(3x_t))`
tends to zero. It supplies neither a near-critical bound on every
local window nor an upper odd-density restriction. Counting admissible
words or exceptional density does not exclude one fixed integer seed.

Restricting the start bank to original shallow pd times preserves the
alignment identity. It does not preserve consecutive-start Hankel
normal orders by a proved theorem, and the pd inequality gives no
bound on the gaps between returns. The different
[[theory/g2_divergence/L4364_arbitrary_return_source_selector/_index|arbitrary-return construction gives nonzero-source circuits and cofinal odd shifted values]];
it leaves their full primitive height open and does not assert the
shifted endpoints are pd. The
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/weighted_completion/return_images|complete return-image analysis]]
keeps that distinction, the exact inverse decoder, the unit-repetition
obstruction and finite weighted quotient costs. Neither a smaller bank
nor a rank observed in a finite example closes the selected-height gap.

There is a genuine but fixed small-coefficient lemma in the paired
coordinate `128y'=243y+115 epsilon`. Suppose a constant-column
relation has coefficient norm `sum|gamma_i|<128` and vanishes at a
legal integer seed. At the first possible firing, ordinary integrality
forces the binary defect to be a multiple of 128, while its absolute
value is less than 128. It must be zero. Induction gives an infinite
linear recurrence on the binary tape, hence eventual periodicity.
On an aperiodic legal chain such a nontrivial relation is therefore
nonzero. This does not give a supplier with that fixed norm at cofinal
orders. Formal iid binary columns almost surely exclude every fixed
norm on widths O(m): the number of coefficient choices is polynomial
in m at fixed norm, while the probability of m imposed nontrivial
binary equations is at most `2^(-m)`, by exposing the last nonzero
coefficient sequentially. Grouping columns does not enlarge the
automatic-height range: the threshold involves
`115/((243/128)^L-1)`, which decreases with L.

A realized zero at one column need not remain zero. For seed 27,
starts 0,1,2,3, gamma=(0,-11,7,0), and mu=21, the first defects
are 0,-54,-21. The first failure is even and a later one is odd.
The kernel of one evaluation is not an infinite Hankel kernel.
Likewise, in the coordinate `128v'=243v-9+epsilon`, the source filter
(243,-371,128) has complete pair
`(0,128^2(epsilon_1-epsilon_0))`: unequal bits give primitive
constant +1 or -1, and equal bits give the zero polynomial. Its
bounded innovations do not preserve primitive precision.

## Evidence and integrality

The [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/weighted_completion/evidence/_index|shared exact evidence]]
retains the integral vectors and reconstructs literal orbits, every
prefix, kernel membership, next defects, complete images and full gcds.
It also tests fixed-level decoders, interlevel correction identities,
formal hidden-level stages and rank collapse. No finite quinary test
is a proof of divergence. Signed positive cycles and the full-digit
seed-four zero line remain controls. The infinite normalization and
counterexample results rest on their written arguments.

## What vanishing drift does and does not imply

In z=x+1 coordinates let epsilon_t=x_t mod2 and use

    2z_(t+1)=3^epsilon_t z_t+1-epsilon_t,
    2^t z_t=3^O(t)z0+E_t,
    c_t=E_t/3^O(t)=sum_(j<t,epsilon_j=0)2^j/3^O(j),
    Q_t=log_3(1+c_t),
    log_3 w_t=O(t)-rho t+Q_t,
    k_t=O(t)-floor(log_3 w_t)=ceil(rho t-Q_t).

[[theory/g2_divergence/L13250_divergent_adaptive_residue_normalization/_index|The adaptive normalization]]
gives w_t tending to infinity under DIV and
Q_(t+1)-Q_t=log_3(1+(1-epsilon_t)/w_t) tending to zero.
Consequently Q_t=o(t) and k_t/t tends to rho. Neither finite c_infinity
nor O(t) asymptotic to rho t follows from those identities. Those stronger
assertions for an ordinary integer H2 orbit are unproved here.

The formal mechanical tape O(t)=floor(rho t) distinguishes the assertions:
lambda_t=3^O(t)/2^t lies in (1/3,1], and each even deposit increases c_t
by between one and three. There are linearly many even letters, so c_t
and w_t grow without bound while normalized drift vanishes. Conversely,
any formal 23/32 macro tape has O(7n)=5n and exponential raw multiplier
(243/128)^n, again with vanishing normalized drift. These are controls on
deductions from the identities, not infinite ordinary integer counterexamples.

For a finite horizon M>=t the exact useful tail is

    Xi_M=z0+c_M,
    tau_(t,M)=lambda_t(c_M-c_t)
      =sum_(t<=j<M,epsilon_j=0)2^(j-t)/3^(O(j)-O(t)),
    z_t+tau_(t,M)=lambda_t Xi_M.

An infinite version requires finite c_infinity. Deposits are even letters
in these coordinates: the single even step x0=2 has z0=3,c1=1, so
an odd-letter tail would already give the wrong identity.

No limit is needed for a finite source pullback. For integer gamma_i and
t_i<=T,

    2^T sum_i gamma_i z_(t_i)=a z0+b,
    a=sum_i gamma_i 3^O(t_i)2^(T-t_i),
    b=sum_i gamma_i E_(t_i)2^(T-t_i).

If a=0, the sum is a dyadic rational constant that is in Z_2 on legal
prefixes, hence is an ordinary integer. If a is nonzero, both coefficients
of the original-source form remain. This dichotomy does not prohibit a
linear supplier; selecting and pricing such forms is the open target link.

Vanishing normalized drift alone does not distinguish multiplier three
from five. For odd a>=3, Z=(a-2)x+1 gives 2Z'=aZ on odd steps and
2Z'=Z+1 on even steps. The ternary code bounds additionally use the
plateau inequality 2log_3(2)>1. In base five a lowest group 1,2,4 has
conditional parity counts (3,2),(1,4),(1,4),(3,2) at future arguments
1/8,3/8,5/8,7/8; the ternary constants cannot be transported unchanged.

The exact finite normalization controls and these quinary fibers are
recomputed by
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/weighted_completion/quantitative_banks/coherent_occupancy/actual_carriers/_index|the actual-carrier evidence entry point]].
