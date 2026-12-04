---
name: theory/g0_cycles/L8591_single_gap_decoding
desc: "Exact single-gap response, joint block decoding and valid fiber invariance."
tags: []
sources: []
id: "L8591"
statement: "For a fixed integer coefficient vector on a literal mixed one-drop cycle, conditioning the types and complementary word gives the integer single-gap identity DT=A*gamma+B. Each free four-step block is distinguished modulo 2^(S+4) and 3^d; a joint target atom has conditional mass at most 4 to the negative number of blocks in the union of the two decoded windows. Sufficient fiber-invariance cutoffs are v2(DT)<v2(A)+S_min+1 and v3(DT)<v3(A)+d_min-3. Fixed physical windows of m remaining independent type positions average this mass to (5/8)^m. Original height recipes cost at most three values per displayed label on a fixed gap fiber; this does not count actual normalizer branches."
status: "proved"
tier: 0
depends_on: ["L8581"]
created: "2026-10-28T07:09:56Z"
updated: 2026-10-28T07:11:11Z
---

# theory/g0_cycles/L8591_single_gap_decoding

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L8591_single_gap_decoding/_proof|_proof]]: Exact single-gap response, joint block decoding and valid fiber invariance.

***

For a fixed integer coefficient vector on a literal mixed one-drop cycle, conditioning the types and complementary word gives the integer single-gap identity DT=A*gamma+B. Each free four-step block is distinguished modulo 2^(S+4) and 3^d; a joint target atom has conditional mass at most 4 to the negative number of blocks in the union of the two decoded windows. Sufficient fiber-invariance cutoffs are v2(DT)<v2(A)+S_min+1 and v3(DT)<v3(A)+d_min-3. Fixed physical windows of m remaining independent type positions average this mass to (5/8)^m. Original height recipes cost at most three values per displayed label on a fixed gap fiber; this does not count actual normalizer branches.

[[theory/g0_cycles/L8591_single_gap_decoding/_proof|The full argument]] retains every constant and exception.
Standing: author-recorded, tier 0. No independent verification or integer-cycle
exclusion is asserted.

## Roadmap

[[theory/g0_cycles/L8581_mixed_one_drop_sources/_index|L8581 supplies the literal source law and deterministic height geometry]].

[[research/g0_cycles/dyadic_hole_lifting/unit_selection/block_completion/parity_sources/one_drop/mixed_drop/single_gap/_index|The supplier sketch]] states the unproved coverage and close-gap
inputs. [[research/g0_cycles/dyadic_hole_lifting/unit_selection/block_completion/parity_sources/one_drop/mixed_drop/single_gap/evidence/_index|The exact replay]] checks finite algebra and
witnesses, not probability limits or uniform onsets.
