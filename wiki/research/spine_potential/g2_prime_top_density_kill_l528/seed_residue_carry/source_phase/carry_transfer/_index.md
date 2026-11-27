---
name: research/spine_potential/g2_prime_top_density_kill_l528/seed_residue_carry/source_phase/carry_transfer
title: Actual carry transfer and fully priced companion supply
desc: Subunit absorption closes bounded-excess H2 transfer; exact branching components support paid finite companions but do not supply infinite occurrence.
tags: []
sources: []
created: 2026-10-28T08:29:00Z
updated: 2026-10-28T08:29:00Z
---

# Actual carry transfer and fully priced companion supply

[[research/spine_potential/g2_prime_top_density_kill_l528/seed_residue_carry/source_phase/_index|..]]

[[research/spine_potential/g2_prime_top_density_kill_l528/seed_residue_carry/source_phase/carry_transfer/evidence/_index|evidence/]]: Exact finite transition checks, fixed positive histories, source-height plateaus, all-length price comparisons and fully priced branching-component companions.

***

The target is
[[theory/spine_potential/L528_g2_prime_top_density_kill/_index|L528]],
excluding a divergent ordinary positive shortcut orbit with cofinal
bounded-depth present-dominated times, denoted H2. Complete arguments
and finite computations here are author-recorded, not independently
verified. Useful occurrence remains open.

## Complete conditional route

1. Assume a divergent-H2 positive source. The
   [[theory/g2_divergence/L4706_drop_charged_occupancy/_index|distinct-orbit occupancy bound]]
   gives finite positive Lambda and forward multiplier P tending to infinity.
   The [[theory/g2_divergence/L4721_positive_potential_minimum/_index|positive-potential minimum]]
   supplies an attained minimum n in the whole divergent-H2 class.
2. **Open supplier.** Construct an ordinary positive y=2^s0 n+K0 with
   actual persistent coupling y_j=2^s_j x_j+K_j, s_j,K_j>=0 and
   K_j<C*2^s_j. Construct an ordinary positive source m reaching y
   with its entire multiplier Q>2^s0. Require bounded s_j, or a
   merge, or another proved means of transferring H2. All choices
   and finite bounds may depend on the same original n.
3. [[theory/g2_divergence/L4725_persistent_carry_potential/_index|L4725 transports divergence and potential]],
   giving Lambda(y)=2^s0 Lambda(n).
4. [[theory/g2_divergence/L4726_actual_carry_h2/_index|L4726 transfers general H2 under bounded excess]].
   It also forces a merge if the original halving exponents a_j are
   unbounded, without bounding s. A source with unbounded shortcut
   depths can only merge under bounded-excess persistence.
5. The common tail from m to y preserves H2. Hence
   Lambda(m)=2^s0 Lambda(n)/Q<Lambda(n), contradicting minimality.

Step 2 is unknown. Step 4 is open only for persistent nonmerging
couplings with unbounded s, uniformly bounded original a, and
q=K/2^s in [1,C). General H2 has not been reduced to F={110,1110},
and taking the global minimum need not preserve F.

## Why the carry inequality closes the bounded-excess consumer

The exact equation is

$$q_{j+1}=\frac{3q_j-1+2^{-s_j}}{2^{a_j}}.$$

The proof of L4726 first uses integer K to show that q<1 is invariant
and is halved at every original a>=2. An ordinary positive source
cannot have an infinite all-a=1 tail. A persistent nonzero subunit
carry would also have to remain at least 1/6, forcing a contradiction.
Thus every nonmerging persistent pair has q>=1.

With s<=S, the variable r=q-1 increases on a=1 by at least the affine
rule r' >= (3/2)r+2^(-S-1). If q<C, every such run has length h with
(3/2)^h<1+2^S(C-1). Both histories therefore have globally bounded
depths unless they merge. The argument does not need an initial
global bound on the original depths. Without a bound on s, the same
subunit result still gives 2^a<3C on every nonmerging step.

This uses actual integer carries, not merely bounded displacement
between two odd clocks. The
[[research/spine_potential/g2_prime_top_density_kill_l528/seed_residue_carry/source_phase/persistence|formal clock countermodel]]
fails the small integer-carry guard and therefore does not contradict
the theorem. Both 3x-1 and 5x+1 fail subunit invariance on the actual
pair x=1,y=7,s=2,K=3: q changes from 3/4 to 3/2.

## Branching carry components do not force a periodic tape

Even at S=4,C=5 the exact nonzero carry graph has the two circuits

    (3,15) -> (3,19) -> (3,25) -> (3,17) -> (2,11) -> (3,15),
    (3,15) -> (3,19) -> (4,25) -> (3,15).

The original exponent words are U=(1,1,2,1,2) and V=(1,2,1), with
companion words (1,1,2,2,1) and (1,1,2). Their original maps are

$$U(x)=\frac{243x+251}{128},\qquad
V(x)=\frac{27x+23}{16}.$$

Both return to carry (3,15) and have prices 243/128 and 27/16.
Arbitrary nonperiodic choices of the two circuits give formal carry
paths. Thus finiteness of a carry graph alone does not force eventual
periodicity. No ordinary positive source realizing an infinite choice
sequence is supplied. If such a source does realize it, its companion
8n+15 remains coupled in s<=4,q<5 by the displayed transitions.

For completeness, admissible nonzero edges can be enumerated directly.
At (s,K), put N=3K-2^s+1. If N<0 no edge respects nonnegativity.
For N>0 and s'>0, the actual parity constraint gives e=v2(N) and
a=s'-s+e>=1. For s'=0 it gives e=s+a<v2(N). Equality of these two
valuations would make the actual companion exponent larger, violating
s'>=0. The zero merge is absorbing; the finite graph represents it
by one edge. This graph calculation is supplementary to L4726,
whose proof needs no classification of components.

## A fully priced finite supplier and its failure of persistence

At the initial state (s,K)=(3,15), a concrete useful tail exists when
n=-2 modulo 729:

$$y=8n+15,\qquad m=\frac{512n+295}{729},\qquad Q=\frac{729}{64}>8.$$

For positive odd n in this class, write n=729k-2 with odd positive k.
Then m=512k-1 is positive, odd and smaller than n. Its six successive
exponent-one steps reach y, so its full normalized gain is Q/8=729/512.

The evidence constructs one least positive CRT source for each of the
62 words of lengths one through five over {U,V}. The binary residue
enforces the exact finite exponent word and an odd final endpoint;
the ternary residue enforces n=-2 modulo 729. Each source, companion
and tail source is then fixed throughout its actual continuation.
All prescribed steps pass. There are five matched merges, 46
negative-carry boundaries and 11 negative-excess boundaries, with no
unresolved length cap. Fifty-three pairs leave s<=4,q<5 before their
continuations resolve; the longest valid coupled segment is 34 steps.
CRT here constructs finite examples, never an ordinary infinite source.

One successful paid certificate is

$$n=514176091,\qquad y=4113408743,\qquad m=361122303.$$

The prescribed word is VVVU. The histories from n and y merge after
19 matched odd steps at 278282473, with maximum s=4 and maximum
q=25/8. If their prices to this point are P_x,P_y, the matched clocks
give P_y=P_x/8. Thus the full price from m is
(729/64)P_y=(729/512)P_x, a genuine improvement over the original.

An exact failure is n=59047, y=472391, m=41471, with prescribed word U.
After seven valid matched transitions the state is s=9,K=25,
x=3941,y=2017817. The next numerator is
3K-2^s+1=-436, so persistent nonnegativity fails. A useful tail and
membership in the branching component for a finite prefix do not
force a persistent coupling.

The attempted repair of repeating the same all-one tail at later
component returns fails exactly. For integral endpoints,

$$U(x)+2=\frac{3(81x+169)}{128},\qquad
V(x)+2=\frac{27x+55}{16}.$$

Their ternary valuations are one and zero respectively, whereas the
tail requires 3^6 dividing x+2. Longer all-one tails cannot repair this
phase obstruction. In addition, a tail into 8x_j+15 at a later original
time must have Q>8P_j to improve the original source, not just Q>8.
Both the ternary phase and the entire original price must be retained.
Mixed tails remain outside this obstruction and are the live repair.

## The inverse-price formulation has whole-target strength

Every positive ordinary divergent orbit has finite Lambda by L4706.
Conversely, an orbit that does not tend to infinity repeats a state
and is eventually cyclic. A positive cycle has affine equation
x=Px+B with B>0, hence P<1; its normalized state x/P tends to infinity.
Thus finite Lambda characterizes divergence for positive 3x+1.
The positive signed cycle 5,7 has Lambda=0 and is not covered by this
positive ternary argument.

For any positive endpoint z, the greatest inverse price Q*(z) is
attained. A path of price Q>=1 begins at m<=z because z=Qm+B,
B>=0. Only finitely many such m exist. Each has a first visit to z,
if any; later visits insert a positive cycle of price below one.
The empty path supplies price one. This proves attainment, not a
general algorithm deciding which candidate sources reach z.

At the Lambda minimum n of a divergent common-tail component,
Q*(x_t)=P_t at every forward endpoint. Otherwise an ancestor with
Q>P_t would have strictly smaller Lambda in the same component.
Such a minimum retains H2 whenever the component does, because a
finite prefix does not change H2. Therefore the assertion
“no divergent-H2 source is price-geodesic in this sense” is
**equivalent to L528**, not a confirmed weaker keystone. An additional
exclusion of nonmerging real-potential coincidences is unnecessary
if this inverse-price assertion is proved.

At the end of an original odd run, writing its start as x+1=2^d u
gives endpoint z=3^d u-1. Its odd predecessor
(2z-1)/3=2*3^(d-1)u-1 is the original predecessor, not a new branch.
For F={110,1110}, every block endpoint is 1 modulo 3, so later block
starts have no odd predecessor at all. This refutes the sufficiency
of a designated fresh-odd junction mechanism, not L528.

The repair retains both entry branches. Source 1275 follows

    1275, 1913, 2870, 1435, 2153, 3230, 1615.

Source 447 first meets it at 2153 through even predecessor 4306,
while 1275 arrives from odd predecessor 1435. Their prices are
19683/4096 and 27/16, giving gain 729/256. At 1615 the prices are
59049/16384 and 81/64. This is a complete original-price certificate.

For original sources 1,3,27,39,1275, the initial prefixes with P>=1
contain respectively 2,4,59,8,15 endpoints. An improving ancestor
there has m<z/P. Replacing an even m by its odd part only improves
its price. All 638 odd sources at most 1276 are followed to first
repeat, with each cycle price checked below one. This covers every
improving inverse length at those endpoints. The first four originals
have no improving source there; 1275 first improves at t=4 as above.
These are scoped finite statements, not divergent-H2 counterexamples.

## Real-potential coincidence and long source-paid plateaus

When both limiting potentials are finite, put
sigma_j(x)=P_j Lambda(n)-x_j, and define sigma_j(y) with its own
price P'_j. Since P'_j=2^(s_j-s0)P_j, direct substitution gives

$$q_j=P_j(2^{-s_0}\Lambda(y)-\Lambda(n))
       +\sigma_j(x)-2^{-s_j}\sigma_j(y).$$

Bounded q and actual divergence imply the potential identity by
L4725. Conversely the identity gives bounded nonnegative q only if
the corresponding sigma-gap has that property and s>=0. A ratio
in the group generated by 2 and 3 alone is insufficient. Couplings
compose after their odd clocks are aligned: excesses add and the
normalized carries combine as q+2^(-s)q', bounded by C+C'. Common
tails are zero-carry couplings. Minimum Lambda is attained in such
a coupling closure by ordinary sublevel finiteness, but membership
in that closure alone need not preserve H2.

Finite residuals cannot decide exact limiting coincidence. The actual
family n=2^h-1, y=2^s(n+1)-1 has constant q=1-2^(-s) through the
first h-1 matched exponent-one steps. With Lambda_H the normalized
state after H such steps, for H<=h-1,

$$2^{-s}\Lambda_H(y)-\Lambda_H(n)
   =(1-2^{-s})(2/3)^H.$$

Multiplication by the original P_j yields
(1-2^(-s))(2/3)^(H-j), while the actual carry stays constant.
The evidence replays h=1,...,96 and s=1,...,6: 576 fixed-source pairs
and 27360 odd steps. The plateaus grow as the source varies, and
each is paid by log_2(n+1). This defeats a finite residual criterion
without a source-height bound, not a source-dependent rigidity theorem.

For unbounded s, the positive forcing 2^(-s-1) in the bounded-excess
proof has no uniform lower bound. The retained formal ray
K=5*2^s-1 on repeated F block 2 has bounded q and growing s; finite
positive realizers n=8^k-5 require 8^k dividing n+5 and cannot persist
at one positive source. Source-dependent switching remains unknown.

## Remaining link and next test

The mixed-tail supplier must use one original divergent-H2 source,
its exact ternary acceptance and its full cumulative price. It may
accept a merge or a bounded-excess persistent pair; neither is
forced by the 62 finite CRT examples. The useful finite mergers
show that this constructor has nonempty arithmetic acceptance.
The negative-carry example and the failed repeated all-one repair
show which conditions cannot be discarded.

A continuation should combine mixed inverse tails with the actual
carry phases at return boundaries and retain the threshold
Q>2^s0 P_j when restarting at original time j. The first tests are
the literal success and failure above, both entry orientations of
the 1275 certificate, and the two branching circuits. A larger raw
census, residue density, or a restatement of price-geodesicity would
not supply the missing infinite implication.
