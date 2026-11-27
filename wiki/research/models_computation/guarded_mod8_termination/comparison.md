---
name: research/models_computation/guarded_mod8_termination/comparison
desc: "Nonnegative detour comparison and the live-rule invariant for natural rule removal."
tags: []
sources: []
created: 2026-10-24T11:22:40Z
updated: 2026-10-24T15:06:57Z
---

# research/models_computation/guarded_mod8_termination/comparison

## 3. What transfers to the arctic comparison

The own derivation in [[theory/models_computation/guarded_mod8/L1201_sparse_arctic_rule_removal_obstruction/_index|the sparse arctic proof]] transfers to these blocks.
Here are the inputs and their replacements, rather than a claim that all
constants of the old family remain valid.

- Minimal ideals, sparse minimum rates, and upper/lower value comparisons
  concern arbitrary digit automata and do not depend on the parity blocks.
- The nonzero swap constant above is sufficient for the L2 calculation.
  Its odd part c is absorbed into the odd units omega_j. Since a_Y-a_X=2,
  the random early W-count multiplier is still 9^(-Y_e). Block lengths
  8 and 11 are replaced by the fixed lengths m_X,m_Y; choose the fixed
  late tail longer if necessary to put every swap valuation in range.
  The contraction (79/100)^I and the mixing of the early count are unchanged.
- Window frequencies therefore hold for this pair with different finite
  constants. They again supply an arbitrarily long fixed prefix containing
  any specified finite binary configuration word.
- Both blocks now expand individually. Their minimum log multiplier is
  positive, so the endpoint gains delta*k bits for some delta>0 with no
  count concentration needed for expansion. The length bound is
  O(max(m_X,m_Y)*k), not the old 50k bound.
- All three B rules occur a positive linear number of times. Use sufficiently
  long all-Y runs and the irrational rotation a_Y log_2 3 in the mantissa
  argument. The targeted D copy occurs at least once per block.
- Match at least seven endpoint low bits. Every point, including the endpoint,
  then has its next seven parities in an X/Y concatenation and lies outside
  E4. The small-value argument compares only such positive finite segments.

Thus an arctic stage weak on A, B and all 50 live D copies cannot strictly
remove any B or any live D copy. This sharpens the seven-copy invariant of
the exact arctic proof. It is still a theorem about B/D stages with A
retained, and nonnegative scalar max-plus values; it does not cover a
change to another termination processor.

## 4. Natural comparison and the stage invariant

[[theory/models_computation/guarded_mod8/L1205_natural_live_label_small_value_comparison/_index|The natural comparison]]
is proved at author-recorded standing for the base pair and all 50 live-copy
pairs. Its proof counts detours between marker-containing sojourns, including
killed and transient paths. Nonnegative coefficient tensors make vanishing
of a coefficient an exact absence statement. Fixed packets with a uniformly
positive conditional chance of containing the marker give exponential
avoidance tails in the Terras digits. Reachable configurations are minimized
by degree and then coefficient. Expansion contradicts weak descent unless
one configuration has exact constant value.

The constant configuration is realized by a positive fraction of free words
for each sufficiently long chosen parity word. The witnesses start prime
to 3, match their low digits, and remain outside E4. Thus masking does not
make the comparison vacuous. A polynomial upper bound alone would not
give this conclusion; the full path-count comparison is needed.

[[theory/models_computation/guarded_mod8/L1207_natural_live_rule_removal_obstruction/_index|The natural rule-removal obstruction]]
now gives the induction. Initially A, all B and the 50 live D copies are
present. At a stage preserving them, mask the canonical value by the
complement of E4 and by primality to 3. L1204 supplies guarded weak descent
for the mask, L1202 supplies its internal 0/1 products, and L1205 provides
a finite segment on which the original starting value is smaller than the
number of uses of any proposed B or live D target. Contextual unit decrease
at those uses contradicts nonnegativity of the ending value.

The same construction covers A deletion when strictness is sound at
internal occurrences: a nine-bit pattern forces each of the 96 labelled
carry rules in the first odd sweep, and typical free words contain each
pattern linearly often. A typical free word also realizes the constant
configuration. Consequently only forced-hit D copies can be removed by
these stages, preserving the invariant for every later stage. Weakly
monotone left-boundary interpretations do not automatically permit internal
strict deletion; the precise scalar unit-drop hypothesis is explicit in L1207.

The reduced-map counterexample still blocks any unqualified transfer of
growth after arbitrary earlier processors. The E4 invariant supplies the
particular repair proved here, not a theorem about every residual system.
All these arguments are author-recorded. They exclude the specified natural
and arctic scalar mechanisms; the termination target remains open.
