---
name: research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/unit_weighted_counts/inverse_digits
desc: "Exact inverse digits give a positive source weight, but local digit descent fails and the target-forcing identity remains open."
tags: []
sources: []
created: 2026-10-27T18:17:12Z
updated: 2026-10-27T18:17:12Z
---

# research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/unit_weighted_counts/inverse_digits

[[research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/unit_weighted_counts/_index|..]]

[[research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/unit_weighted_counts/inverse_digits/evidence/_index|evidence/]]: Exact rerunnable checks of inverse endpoint coding, local unit counterexamples, weighted full cells, pinned controls and declared finite ranges.

[[research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/unit_weighted_counts/inverse_digits/failed_repairs|failed_repairs]]: Exact ordinary-unit paths refute specific local digit descents; neither those paths nor relaxed size and character controls refute full unit closure.

[[research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/unit_weighted_counts/inverse_digits/quotient_controls|quotient_controls]]: Certified minimum enumeration separates zero canonical arrays from inverse additions and preserves the two-conductor unit gap.

***

The target is a shorter positive ordinary half target from a globally
least primitive positive literal-unit source in the nonconstant **absolute**
half-height even-even class. Write its primitive length and total as
$2t,2a$, with $3^t<2^a<4^t$. Even-even coverage, constant height,
and omitted parity classes are not supplied by this restricted argument.
No keystone classification or full cycle-exclusion result is asserted.

The [[research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/unit_weighted_counts/canonical_phase/_index|canonical-phase sketch]]
retains the complete end-to-end implication. Its actual source has
periodic $S$, antiperiodic $U$, full conductors $D=2^a-3^t$ and
$M=2^a+3^t$ on the **same** ordinary word, and both endpoint defects
$\epsilon=\delta=0$. L2843 puts that source on the zero-full-carry
face $\lambda=0$; it does not exclude this face.

## The argument and its remaining gap

1. [[theory/g0_cycles/L2846_exchanged_half_quotient_pinning/_index|L2846 pins the exchanged half quotients]]:
   with $q=2^h$, $l=qk+j$, $0\le j<q$, and
   $Dk+(2^a/q)j<3^t$. The point $k=j=0$ remains allowed.
   The [changed-forcing controls](quotient_controls.md) share the zero
   full carries and zero half quotients, but **not** all inverse additions.
   Consequently they do not exhaust the literal-unit phase information.
2. [[theory/g0_cycles/L2847_unit_inverse_digit_coding/_index|L2847 identifies the raw inverse digits with canonical endpoint digits]].
   For an ordinary unit full source, row $i$ is the ternary expansion
   of $(x_i-1)/2$. This uses full ordinary closure, not merely an
   admissible 2-adic itinerary or a rational cycle with ordinary sum.
3. The cyclic energy

   $$W(w)=\sum_{i=0}^{2t-1}\sum_{k=0}^{2t-1}
   (j_{i,k}-j_{i+t,k})^2$$

   is positive for every primitive full unit source, even when its
   full carries vanish. Thus a nonzero source contribution exists.
   **GAP:** prove an arithmetic identity forcing a nonzero contribution
   on a *different* legal periodic half-target set. Half swap preserves
   $W$, fixed words have $W=0$, and all its positive mass can be paired.
4. If such a legal periodic selector has numerator divisible by $D$,
   [[theory/g0_cycles/L2123_dyadic_strip_target_consumer/_index|L2123 supplies positivity and ordinary integrality]]
   and L2111 supplies primitive period dividing $t<2t$. Since $a<2t$,
   that cycle avoids one and is disjoint from the primitive full source.
   Global leastness gives the contradiction. No new consumer gap is claimed.

On globally least sources, the supplied-target assertion is equivalent
to absence of such a source. No strictly weaker status is established.
The local reversal assertion L2831 is stronger and remains open.

## Exact weighted cells

Let the ambient full set contain all ordinary rooted words of length
$2t$, total $2a$, including powers, for $3x+d$. The half set contains
all ordinary words of length $t$, total $a$. They are distinct counting
domains. Half swap fixes exactly $vv$, and those fixed words correspond
to the ordinary half set. In the primitive nonconstant-height source
subset the fixed locus is empty by definition, so it cannot be used
as a surrogate for that target set.

The raw inverse-digit energy is defined word by word also at changed
forcing; no equality with normalized value digits is assumed there.
Complete counts, reconstructed by the [minimum method](quotient_controls.md),
are:

| $(t,a)$ | $d$ | full rooted words | $\sum W$ | $\sum(1+W)$ | half/fixed words | energy after value-digit recoding |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| $(3,5)$ | 59 | 36 | 1164 | 1200 | 0 | 1368 |
| $(4,7)$ | 11 | 8 | 272 | 280 | 0 | 224 |
| $(8,15)$ | 67 | 16 | 1440 | 1456 | 0 | 2752 |
| $(12,23)$ | 191 | 24 | 6768 | 6792 | 0 | 5520 |

The literal-unit full and half cells at these four $(t,a)$ are empty.
This does not test the unknown implication from a hypothetical source.
The first row's 36 is an ambient count; only 30 of those rootings have
nonconstant absolute height. Recoded energy means the same sum of
squares on the trits of $(x_i-1)/2$ for the ordinary $3x+d$ values,
not on rational values divided by $d$.

The only fixed-term relation obtained is

$$\sum_{w\text{ ordinary full}}(1+W(w))
\equiv\#\{\text{ordinary half words}\}\pmod2.$$

Rotation invariance pairs every free orbit, and fixed words have energy
zero. The positive source energy does not make the right side nonzero.
An additional identity with genuine legal-word arithmetic is **unknown**.
Equivariance alone does not rule such an identity out.

The balanced two-conductor kernel makes the same obstruction explicit.
Let $\Delta=DM$, choose $\sigma=-1\pmod D$, $\sigma=1\pmod M$,
and let $n(r)$ count legal $t$-letter words of total $a$ with numerator
$r$ modulo $\Delta$. Unit full closure of a balanced pair with numerators
$B,C$ is exactly $C=\sigma B\pmod\Delta$: it retains both
$D\mid B+C$ and $M\mid B-C$. Its exact count is

$$\sum_{r\bmod\Delta} n(r)n(\sigma r).$$

The fixed residue classes satisfy $D\mid r$, while every nonfixed
pair contributes twice a product. Thus even this joint kernel does not
by symmetry alone force a nonempty $D$-zero target class. Nonzero-height
cuts also need coverage; the balanced formula does not replace them.

## Tested replacement steps

[[theory/g0_cycles/L2848_balanced_unit_gap_contraction/_index|L2848 refutes strict gap contraction]]
even on filtered positive ordinary unit paths with exact sum closure
and an empty complete half cell. The explicit pair
$445,581\to433,593$ has closing defect 148, so it is not a full source.
[[theory/g0_cycles/L2849_strict_separated_trit_potential/_index|L2849 refutes every strict separated positional trit potential]]
on that larger path domain, because the same pair preserves the unordered
trit pair at every position. The [tested repairs](failed_repairs.md)
retain order reversal, the two signs of three explicit digit interactions,
and the loss of the itinerary under a candidate trit swap.

The point at which these attempts fail is precise: ordinary unit paths
and exact sum closure still allow behavior incompatible with the proposed
local strict monotonicity. They leave open arguments that use the actual
closed cyclic seam, both conductors, or a different source-dependent
word construction. No claim that every correlated weight fails is made.

**Controls.** The raw coding transports to $3x-1$ and $5x+1$.
The actual tested native cycles have primitive totals $(2,3),(7,11)$
and $(2,5),(3,7),(3,7)$, respectively, outside the primitive even-even
source class. Repetition is imprimitive. The rational $(10,16)$ and
$(23,37)$ controls have ordinary $U$ but nonordinary $S$; assigning
them ordinary unit digit rows would discard the missing integrality.
L1077/L1078 retain their distinct padding scopes. Neither those controls
nor the changed-forcing cells refute the stated unit-source implication.

**Standing.** L2846 and L2847 are author-recorded proofs; L2848-L2850
are author-recorded auxiliary refutations, all tier 0. The restricted
supplier and L2831 remain open. The [evidence](evidence/_index.md)
provides exact finite checks and the witness arithmetic, not independent
review or an unbounded exclusion theorem.
