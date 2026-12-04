---
name: research/spine_potential/g2_prime_top_density_kill_l528/leads/post_floor_residual/source_conditioned_inverse_join/source_reduction/ceiling_escape
desc: "Three exact positive-integer block exclusions are restricted ceiling-orbit escape problems; rational-base normality would imply them but remains conjectural."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T20:08:58Z
---

# research/spine_potential/g2_prime_top_density_kill_l528/leads/post_floor_residual/source_conditioned_inverse_join/source_reduction/ceiling_escape

For coprime p>q define F(z)=ceil(pz/q), with rounding digit
d=qF(z)-pz in {0,...,q-1}. Each row below is an exact equivalence:
a positive integer has an infinite original block itinerary if and only
if a positive integer ceiling orbit stays in the displayed digit set.

| Original blocks | p/q | Integral coordinate | Permitted digits | Permitted residues modulo q |
| --- | --- | --- | --- | --- |
| 1101110,1110110 | 243/128 | z=y+2 | 57,21 | 93,41 |
| 110,101 | 9/8 | z=(y+5)/2 | 0,1 | 0,7 |
| 11110111000,11110110100 | 2187/2048 | z=(y+17)/128 | 0,1 | 0,221 |

The block carries are respectively (287,251), (5,7), and (2363,2491).
Substitution proves qz'=pz+d. In the second row the original source is
odd. In the third row both original source residues, 2031 and 1647
modulo 2048, are 111 modulo 128. Thus every coordinate is integral
on an infinite original itinerary. A finite test retains the next block's
entrance condition when needed.

Conversely the least positive permitted z is at least 41, 7, or 221,
respectively. The recovered y=z-2, 2z-5, or 128z-17 is positive.
The affine equations and complete residue guards force the original parity
blocks at every step. These are integer equivalences, not comparisons of
densities or unrestricted real digit sequences.

Every infinite itinerary in the table has geometric growth and bounded
odd runs. Therefore it belongs to the full residual described in the
[source-reduction sketch](_index.md). Each exclusion is necessary for a
universal no-divergence or corresponding residual exclusion. **All three
positive-integer exclusions remain open here.** The smaller sources of
[[theory/models_computation/pair_trace/L6074_guarded_source_shadows/_index|L6074]]
exclude two languages only at global residual minima, not at every source.

## Conditional connection to a recognized conjecture

Andrieu, Eliahou and Vivion's *A Normality Conjecture on Rational Base
Number Systems*, [arXiv:2510.11723v2](https://arxiv.org/html/2510.11723v2),
Conjectures 1.2 and 1.6, propose normality of positive-seed minimal words
and residue equidistribution of positive ceiling orbits. Either respective
base instance would imply escape in its row above. No reverse implication
is established. The source is a preprint; these conjectures are not imported
as proved premises. The HTML statements, Lemma 3.1, Remark 3.3 and section
3.3 were read; no PDF fidelity audit is asserted.

The elementary link can be derived directly. A positive integer has a finite
rational-base expansion by successive division of qn by p. Appending a
digit a changes its value z to (pz+a)/q. The smallest nonnegative legal
digit is (-pz) modulo q, precisely the ceiling digit. Hence an orbit in
any of the displayed proper digit sets omits symbols of its minimal word
and cannot be normal. Equidistribution already modulo q would also force
escape from the displayed proper residue set. Neither implication requires
using the preprint's claimed equivalence theorem as a premise.

Section 3.3, Question 3.12 of that source places these instances in a
general restricted-ceiling termination question attributed there to
Dubickas and Mossinghoff, *Lower bounds for Z-numbers* (2009).
That historical attribution is at the read source's scope; no independent
reading of the 2009 print or implication involving Mahler's original 3/2
half-window problem is claimed. No implication from the three exclusions
to full rational-base normality or to the full Collatz conjecture is proved.

## First tests and prices

The GE identities are replayed over all words through eight blocks, with
3586 block transitions and all 128 residue classes checked. The compressed
coordinate h=(y-31)/36 is checked on 392 continuing transitions. The
two other coordinates each have 1284 finite transition checks. The
eleven-step smaller actual shadow also has 1284 replays.

For the 9/8 coordinate, the complete one-block fixed-affine copy list is
2z-5, 3z-7, 5z-5. None has a smaller leading coefficient than the
original 2. A phase gain when 101 appears early is not a universal rule:
finite positive realizers can postpone that block arbitrarily far. The
eleven-step one-block screen gives 1710 maps, including z-34; this is
not an all-chunk classification.

The price of each row is a fixed-positive-integer missing-digit escape
theorem at its rational base, or an actual guarded reduction that closes
on a class containing that language. Merely calling normality a sufficient
input does not pay that price.

The unchanged plus coordinates fail the controls. For 3x-1 the 110
cycle at 5 gives digit -5 in the proposed 9/8 coordinate, while the
eleven-step cycle at 17 has a nonintegral coordinate. For 5x+1 an actual
source 361 with three 110 blocks gives digit 2889, and an actual source
4379707045 with three eleven-step blocks fails coordinate integrality. The GE sign change
gives negative, not minimal nonnegative, rounding digits. Thus the same
formulas do not accidentally exclude those control orbits.
