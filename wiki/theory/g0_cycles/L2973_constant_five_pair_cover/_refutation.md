---
name: theory/g0_cycles/L2973_constant_five_pair_cover/_refutation
desc: "The constant-five all-pair cover is false on primitive positive rational unit sources with gap-free totals."
tags: []
sources: []
created: 2026-10-28T04:00:00Z
updated: 2026-10-28T04:00:00Z
---

# theory/g0_cycles/L2973_constant_five_pair_cover/_refutation

***

**Verification record.** Complete author-recorded refutation of the stated supplier with exact author evidence; no independent tier is claimed.

The two complete words `large_words["1"]` and `large_words["3"]` in the retained input file have (A,K)=(24727,15601). Exact affine closure reconstructs every shortcut numerator N_i and D=2^A-3^K. Both are positive, minimum-rooted, above 33 and primitive: all shortcut labels are distinct. The finite record scan certifies these totals are gap-free.

All pairs are exhausted by the complete joint valuation tree in the [[research/g0_cycles/cyclic_lag_minors/selected_contexts/local_certificates|local certificate argument]]. At each pair's exact valuation class, real-adjacent labels give a no-larger normalized gap. Exhausting classes to singletons removes any fixed-precision omission. The driver checks the exact winning core is greater than 5D in both cases. The approximate minima are 5.2578035294342795 and 5.906290683709882, at shortcut phases (24238,24157) and (2,24678), with valuations (4,11) and (12,1). Thus even the weaker assertion that some pair has norm below five fails.

The complete mixed-window families L=1,2,3 also fail on these two words. That is a declared finite extension, not the claim refuted here. Paid balanced forms and growing residue contexts do succeed. The counterexamples are rational, not ordinary; they do not refute L526 or every source-conditioned pair selector.

The [[research/g0_cycles/cyclic_lag_minors/selected_contexts/evidence/_index|portable driver]] reconstructs the stated finite inputs, native controls and clearing costs from the tree.
