---
name: research/g0_cycles/nonaffine_words/state_rewrites
desc: "State-dependent word rewrites with complete conductor preservation and original-rank descent; ordinary-source coverage remains open."
tags: []
sources: []
created: 2026-10-28T20:12:26Z
updated: 2026-10-28T23:34:10Z
---

# research/g0_cycles/nonaffine_words/state_rewrites

[[research/g0_cycles/nonaffine_words/_index|..]]

[[research/g0_cycles/nonaffine_words/state_rewrites/evidence/_index|evidence/]]: Exact block and orbit checks, finite state paths, terminal anchor controls and complete bounded conductor-supplier cells.

[[research/g0_cycles/nonaffine_words/state_rewrites/failures|failures]]: Exact failures of unchanged-anchor normalization, extra-cut supply, finite state splicing, and four-map source selection.

***

The target is exclusion of every positive nontrivial ordinary Collatz
cycle. Fix its least hypothetical source by the original lexicographic
rank (actual primitive odd period K, odd maximum M). For its exponent
word w, full ordinary admission is D(w)|C(w), with
D(w)=2^A-3^K>0. Every phase is an odd integer at least 3, and
log2(3)<A/K<2. No parity of K,A, balance, or equal-half cut is assumed.

## End-to-end sketch

1. Choose the least source and its complete literal orbit as above.
2. If it has an equal-count half decomposition w=uv, write counts
   (t,R) and D=2^R-3^t, E=2^R+3^t. Its full admission is precisely
   D|C(u)+C(v) and E|C(u)-C(v).
3. A t-letter word f with total R and D|C(f) would be a positive
   nonconstant ordinary target with actual period at most t<K.
4. **Open half-source supplier:** the two source cancellations have
   not been shown to force such a word. The
   [[theory/g0_cycles/L2821_size_conductor_supplier/_index|forcing-uniform conductor supplier is refuted]]
   by a size-compatible native source at forcing 125. Its ordinary
   q=1 instance remains open; the native strengthening cannot be used
   as a premise.
5. **Open remaining-source supplier:** without an equal-count half cut,
   choose a positive nonconstant ordinary target of lower original
   (K,M), or exclude that source. The exact constructions below cover
   particular languages, including coprime counts, but do not cover
   every hypothetical source.
6. A target supplied in either case contradicts leastness. This final
   implication is held; steps 4 and 5 are open.

The unrestricted supplier on hypothetical least countercycles is
equivalent to the target: it excludes such a source, and the target makes
the source domain empty. No strictly weaker keystone is claimed.

## What the state constructions establish

[[theory/g0_cycles/L2817_weighted_trace_admission/_index|Weighted trace admission]]
gives an exact forward map and decorated inverse, full prime-power
conductor equality, and literal integer closure when the new carry is
an actual shorter word. The output word remains a required input.

[[theory/g0_cycles/L2820_equal_clock_state_descent/_index|Equal-clock state exchanges]]
supply both carry membership and plus-factor cancellation on an explicit
grammar. Mixing contracting and expanding blocks gives primitive sources
of arbitrarily large normalized minimum. Their boundary difference is
six, so the common-prefix less-than-two spacing obstruction does not
apply.

[[theory/g0_cycles/L2818_chain_free_state_descent/_index|Unequal-clock exchanges]]
give period descent even when no rotation has an equal-clock half cut.
The simplest source has period 16, conductor 1631 and unit minimum
6865/1631>3; its target has period 8 and the same conductor.
The primitive mixed family has unbounded minimum and period.

[[theory/g0_cycles/L2819_coprime_state_maximum_descent/_index|Even exchange lists]]
give a different rank decrease: the target has the same actual period
and a smaller maximum. Their infinite family includes odd periods and
coprime counts, with unbounded normalized minimum. This extends the
consumer beyond divisible source counts; recognition remains open.

All these implications preserve the complete integer orbit and its
forcing on their accepted language. At forcing 1 they would preserve
ordinary integrality. The displayed rational/native examples all have
conductor greater than 1. Positivity, large minimum, or cancellation of
one determinant factor cannot replace the missing ordinary condition.

The [[research/g0_cycles/nonaffine_words/state_rewrites/failures|failure record]]
gives exact anchor, cut, cyclotomic and selector obstructions and their
repairs. The [[research/g0_cycles/nonaffine_words/state_rewrites/evidence/_index|executable evidence]]
retains the words and finite domains required to replay the controls.
All new results are author-recorded; L526 remains open.

The [[research/g0_cycles/nonaffine_words/source_constraints/_index|source-constraint account]]
sharpens this gap. The native half-period supplier remains false even
when the target clock is unrestricted. Its flexible smaller-period
repair is tested but open. Under the explicit logarithmic hypothesis in
[[theory/g0_cycles/L2824_balanced_state_exclusion/_index|L2824]], the three
specified balanced families are all nonordinary; arbitrary block orders
are not excluded. [[theory/g0_cycles/L2826_nonanalytic_state_bridge/_index|Power
state maps]] remove an analytic return-density restriction once both
cycles are supplied, while leaving target selection unresolved.
