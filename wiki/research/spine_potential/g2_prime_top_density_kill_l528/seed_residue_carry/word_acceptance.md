---
name: research/spine_potential/g2_prime_top_density_kill_l528/seed_residue_carry/word_acceptance
title: Word-dependent banks and original-source acceptance
desc: Exact carry banks, source-height acceptance sets and fully priced smaller ancestors, with the infinite source-phase and general shallow-return suppliers left explicit.
tags: []
sources: []
created: 2026-10-28T01:40:00Z
updated: 2026-10-28T04:31:12Z
---

# Word-dependent banks and original-source acceptance

The target is L528. Suppose n is the least positive divergent source
with cofinal bounded-depth pd times. A positive predecessor m<n of
any actual endpoint would have the same divergent tail and H2, giving
a contradiction. The supplier of that predecessor is open. The
[[theory/g2_divergence/L4714_fixed_odd_inverse_minimum/_index|fixed-odd-count obstruction]]
requires additional odd steps on prefixes built from F={110,1110}.
F is a test instance, not a proved reduction of arbitrary H2.

The [[theory/g2_divergence/L4715_word_carry_saturation/_index|word-dependent bank theorem]]
provides a finite automaton at each intermediate excess cap S and
certificates of saturation over every future F suffix. The
[[theory/g2_divergence/L4716_source_height_acceptance/_index|source-height theorem]]
then gives a finite set A(n,z,q) of all accepting extra tails with at
most q exponents greater than one, keeping strict descent below n
even when the F anchor is z. A bank state in that set supplies a fully
checkable smaller ancestor. No theorem forces such an intersection
on the hypothesized infinite orbit.

The [[research/spine_potential/g2_prime_top_density_kill_l528/seed_residue_carry/inverse_branches|canonical-branch construction]]
groups mandatory inverse steps and prices every actual branch. The
[[theory/g2_divergence/L4719_expanding_run_budget/_index|expanding-run bound]]
allows arbitrary intervening nonunit exponents at a fixed run count;
the [[theory/g2_divergence/L4720_inverse_height_envelope/_index|inverse-height envelope]]
then makes its entire finite radius decidable. This removes an
independent power cap and a global canonical-ray termination premise,
but does not supply acceptance for any run count. The
[[research/spine_potential/g2_prime_top_density_kill_l528/seed_residue_carry/first_entry|first-entry analysis]]
also distinguishes persistent smaller-ancestor membership from its
initial flux: independent endpoint statistics cannot substitute for
the same-source occurrence theorem.

## A word-dependent state changes the source cover

The universal intersection of the four two-block banks at cap 8 has
17 states and omits (s,K)=(4,17). Each of the three-block words 222,
223,232,233 supplies this state. For word 222, the inverse witness
(2,3,1,3,2,2) uses six odd steps and thirteen divisions by two,
compared with the original six and nine. It reaches 16n+17.
Seven further inverse exponents equal to one give

$$m=(2048n+117)/2187.$$

Integrality holds exactly at n=819 modulo 2187; for a positive integer
in that class, strict descent follows from 139n>117. The binary word 222
requires n=507 modulo 512. Their least positive joint source is 753147,
giving m=705279.

A source separating this construction from the universal finite cover is

$$n=619468888059,\qquad w=2223222,\qquad
x_{22}=2119231573150,\qquad m=580097065727.$$

This n lies outside every cylinder in the universal cap 8 cover with
at most twelve extra odd steps and slope below one. It satisfies the
word condition n=3741691 modulo 2^22 and the extra-tail congruence above.
The complete inverse exponents from the endpoint are

$$ (2,1,2,1,2,1,2,1,1,2,3,1,3,2,2,1,1,1,1,1,1,1). $$

They use 22 odd steps and 33 divisions by two, compared with 15 and 22
on the original path. Thus the true extra cost is seven odd steps and
eleven divisions. The exact affine slope and constant are 2048/2187
and 117/2187. No change of source is hidden in this comparison.

Under the same finite extra-tail restrictions, the word-specific bank
covers 269530/531441 ternary classes, versus 268710/531441 for the
universal bank. These are sufficient congruence covers with positivity
thresholds 88 and 3 respectively; they are not infinite exhaustion
claims. The displayed new certificate itself has threshold 1.

## Saturation does not imply useful acceptance

At S=8 the full reachable closure has 163 states. For actual sources
16324603,1644539,188629308582567, the lower bank equals its upper
closure image after seven blocks, with 61,61,52 states respectively.
The theorem certifies that no future F suffix adds a state within
this same cap. A longer observation alone would not establish this.

There is no universal saturation horizon at S=7: the words 3^k omit
a reachable fixed state(7,219) for every k>=5, while appending 2322
exposes it. For a retained positive source the necessary condition
16^k divides 11n+19 bounds this particular repetition. It does not
settle all recurrent components or the acceptance condition.

The all-one accepting lists at n=39,16324603,188629308582567 lie
in the backwards-closed component {(1,3),(1,5),(2,5)}, unreachable
from zero at every cap. Increasing S cannot repair that tail shape.
For n=16324603 the complete source-cylinder enumeration through
q<=3 arbitrary nonunit exponents has 582473 nodes, with counts
23,2294,54467,525689 by exact q. Its only candidates are the two
unreachable all-one tails through(1,3). This proves the bounded-q
failure over all F banks, not failure for larger q or an infinite
divergence claim about that finite history.

## A mixed tail repairs an all-one failure

For n=188629308582567 the actual first two blocks are 32 and their
equal-count bank contains(1,1), giving 2n+1. Append inverse exponents
(2,1,1,2,2,1,1). The resulting source is

$$m=(2048n-2163)/2187=176640523080519<n.$$

The complete endpoint-to-m path has twelve odd steps and eighteen
divisions by two, compared with the original five and seven. The
extra tail has three nonunit exponents; its seven odd steps and ten
divisions combine with the bank's one extra division to give the
full extra costs seven and eleven. The all-one impossibility does
not obstruct this exact certificate. No optimality of its nonunit
count is asserted.

## Retaining an initial non-F prefix

If the F anchor follows an actual prefix from original n, keep
z=(p_h n+B_h)/2^h, with p_h=3^u. A bank state gives 2^s z+K.
For an extra inverse tail I(y)=(2^E y-D)/3^r, its original-source
value is

$$m=\frac{2^{E+s}(p_hn+B_h)+2^h(2^EK-D)}{2^h3^r}.$$

If the F segment has k odd steps and L divisions, the complete
alternate path uses k+r and L+s+E. Compared with the whole original
history, its extra costs are r-u and s+E-h. The test is m<n, not
merely m<z. The source-height bound still begins at n-1.

For n=31, the initial shortcut run 11111 is outside F. At h=3 the
anchor is 107, with p_h=27,B_h=19. It starts block 2 to endpoint 121.
The local inverse predecessor 71 is below 107 but above 31, so it is
rejected. A complete q<=1 acceptance search has 22 source cylinders
and finds m=27 through extra tail(1,1,1,2,1). The full inverse path
from 121 is(2,1,1,1,1,2,1). The original tuple is
(p,B,L,k)=(243,211,6,5), whereas the alternate path uses seven odd
steps and nine divisions. Its exact original-source map is
m=(8n-5)/9, with extra costs two odd steps and three divisions.

This pays the initial-prefix comparison. It does not assert that
every H2 trajectory has an eventual F suffix.

## Open supplier and controls

The live question is whether the growing acceptance sets A(n,z,q)
must meet the word-dependent bank at some actual eligible history,
for some finite q. H2 controls depths on the original orbit; no
proved implication bounds the nonunit steps on a different smaller
source's forward orbit. A source-only promise with q<=3 fails on
the retained n=16324603 history. This is not a counterexample under
the full infinite divergence-plus-H2 hypothesis.

The exact inequalities use ordinary positive integers throughout.
The signed fixed point 1 has (3-2)x-1=0 and survives the height
argument, as does the cycle 5,7,10. The quinary height bound changes
to log_2 5; finite-tail acceptance is not a quinary exclusion.

All numerical claims and complete histories are regenerated by the
[[research/spine_potential/g2_prime_top_density_kill_l528/seed_residue_carry/evidence/_index|common evidence entry point]].
These are author-recorded finite constructions. The
[[research/spine_potential/g2_prime_top_density_kill_l528/seed_residue_carry/integer_directions|primitive-form supplier]]
and the inverse supplier both remain open. Equivalence to the target
under a hypothetical counterexample is not an impossibility theorem
for either construction.
