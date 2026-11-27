---
name: research/models_computation/native_offset_descent/global_peak
title: "Global peaks and native cut states"
desc: "Conditional P/Q and R/Q cycle descent, an unbounded rational reverse family and the remaining ordinary-source coverage problem."
tags: []
sources: []
created: 2026-10-28T06:46:00Z
updated: 2026-10-28T10:45:22Z
---

# Global peaks and native cut states

[[research/models_computation/native_offset_descent/_index|..]]

[[research/models_computation/native_offset_descent/global_peak/evidence/_index|evidence/]]: Exact affine certificates, complete production bounds, native integer paths, rational calibrations and bounded scope counterexamples.

[[research/models_computation/native_offset_descent/global_peak/limits|limits]]: Exact carry escape, rational floor obstructions, one-state denominator loss and the native-state repair, with every scope separated from ordinary-source coverage.

***

A cyclic block transformation can lower the whole maximum even when a
particular replacement block increases its charge. Two exact constructions
make this possible. Both take a supplied positive ordinary cyclic cover to
one ordinary nonterminal cycle; neither supplies a cover for every ordinary
source.

| Source language | Native cut map | Target words | Complete-height result |
|---|---|---|---|
| $P=(1,1,1,1,4)$, $Q=(1,1,2,2,1,2,2)$ | $u\mapsto2u-3$ | $P\mapsto W=(1,2,1,3,1)$, $Q\mapsto G=(1,2,3,1,2,1,1)$ | [[theory/models_computation/L9687_global_peak_pq_descent/_index|L9687 gives strict global descent]], although Q-to-G increases its local charge. |
| $R=(1,2,2)$ and Q | $H_Q(u)=(4187u+12995)/2048$, $H_R(u)=(4187u+9511)/3888$ | QQ, QR, RR, RQ transitions use T, I, J, K | [[theory/models_computation/L9689_binary_native_state_descent/_index|L9689 gives strict descent for every cyclic ordering and run length]]. |

The four target words for the second row are
$T=(2,1,2,2,1,2,1)$, $I=(3,1)$, $J=(2,2,1)$ and
$K=(2,1,1,2,2,1,2,1)$. Thus $Q^kR^j$ becomes
$T^{k-1}IJ^{j-1}K$ for arbitrary positive k and j. The two states use
the outgoing source cylinder and an incoming native suffix to make the
cut label a positive odd integer. Their changes in odd-step count and
exponent sum telescope around the cycle. This includes covers for which
the [[research/models_computation/native_offset_descent/global_peak/limits|one-state denominator condition fails]].

## The remaining implication

1. Choose a hypothetical nonterminal ordinary cycle of globally least
   complete maximum $M=\max_i(3x_i+1)$. Every label is greater than one,
   so $3^n<2^E<4^n$.
2. **Open:** select a compatible cyclic native cover, or a complementary
   source-integral construction, for this arbitrary source. The offset
   dictionaries and the P/Q and R/Q languages are sufficient domains;
   their union is not proved exhaustive.
3. On a covered domain, the exact block identities and ordinary residue
   bounds supply a positive ordinary target. Each stated constructor
   preserves n and E, so $E<2n$ excludes a terminal target. Complete
   production envelopes give a maximum strictly below M.
4. This contradicts minimality. The universal descent supplier is
   equivalent to exclusion of nonterminal ordinary cycles: the converse
   is vacuous. It is not a strictly weaker keystone. Exclusion of divergent
   orbits is a separate question.

There is also no theorem that the target of either construction remains in
its source language. A smaller target suffices only after the source was
chosen globally least among all hypothetical countercycles.

## What supplies a possible extension

For source edge a and target edge b between cut states $H_i,H_j$, solve

$$
F_bH_i=H_jF_a.
$$

Use incoming suffix congruences together with outgoing cylinders to show
that each $H_i$ maps every admissible ordinary cut to a positive odd
integer. Allow changes in n and E that are differences of state
potentials, so their sums vanish on a closed cover. Charge each target
phase to a proved global source peak, using the position of the source
edge in its run. The full R/Q construction is an exact first test of this
mechanism, including its integrality and height obligations. A general
source-forced state selection or a complementary exclusion remains the
next open link.

The [[research/models_computation/native_offset_descent/inverse_covers/_index|closed inverse-cover construction]]
adds complete parametric word rules whose forward direction increases
whole height. Its inverse supplies strict descent on the literal image
language, provided the decoded cut is integral. One fixed pair of states
also accepts mixed run lengths 2,3,4. This enlarges the sufficient
languages while keeping source coverage and inverse arithmetic explicit.

The arithmetic branch remains available in parallel.
[[theory/models_computation/L9683_exceptional_native_order_criteria/_index|L9683 gives the exact exceptional divisor tests]], and
[[theory/models_computation/L9690_odd_order_valuation_filter/_index|L9690 rules out odd order unless $v_2(n)>v_2(E)$]].
Neither criterion forces an ordinary source into an exceptional case or
proves that its target numerator decodes.

## Scope and controls

The reverse W/G-to-P/Q construction has an
[[theory/models_computation/L9688_unbounded_partner_height_increase/_index|unbounded-minimum rational family with strictly increasing whole height]].
Every fixed number of nonterminal cylinder-floor inequalities eventually
holds at every phase of this family. These inequalities therefore cannot
replace the integer hypothesis. An R/Q rational example below its required
height floor also increases height. Neither is an ordinary countercycle.

The [[research/models_computation/native_offset_descent/global_peak/limits|failure record]]
states the exact failed assertions, their witnesses, and which stronger
questions remain open. The
[[research/models_computation/native_offset_descent/global_peak/evidence/_index|re-runnable evidence]]
checks all intermediate productions and native valuations. At integer
inputs 95 and 1095 the relevant first valuations are one for $3x+1$,
two for $5x+1$, and two for $3x-1$. Thus neither control map shares
the stated source-cylinder proof. The
[[research/models_computation/native_offset_descent/evidence/_index|offset evidence]]
also retains the signed cycles, positive $5x+1$ cycles, terminal
repetitions and matched-width rational height controls.

All four claims here are author-recorded tier 0. There is no independent
or formal verification and no proof of the universal coverage implication.
