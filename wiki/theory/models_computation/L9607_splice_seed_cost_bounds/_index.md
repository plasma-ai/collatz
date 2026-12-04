---
name: theory/models_computation/L9607_splice_seed_cost_bounds
title: "L9607: seed-shift costs and long-target exclusion"
desc: "Integer endpoint spacing bounds positive seed shifts; sufficiently long targets force every terminating representative above the source cap."
tags: []
sources: []
id: L9607
statement: "For an ordinary positive-offset 3x+d signed splice with source maximum M and strictly smaller target maximum M', write the arc data as in L9606, and let p',k' be the displayed target length and odd count. Then h is a nonzero integer and q,a<=M-1. If an ordinary positive prefix U:y->c has t=(Z-y)/Q>=1, then Q,A<=M'-1, p'<=floor(log2(M-1))+floor(log2(M'-1))<2log2(M), and 3^k'<M^2. If instead the target has least period p_T>2floor(log2(M-1)) and does not contain 1, every positive ordinary representative of U reaching 1 has y>=Z+Q>M and t<=-1, for every splice and every displayed repetition. For a nonterminal unit source of displayed type (p,k), the qualified size premise of L9583 further implies p'<p for k>=2048 and k'<k for k>=4096 whenever t>=1. No statement here supplies an output."
status: proved
tier: 0
depends_on: [L9606, L9583]
created: 2026-10-29T02:15:00Z
updated: 2026-10-29T02:34:52Z
---

# L9607: seed-shift costs and long-target exclusion

[[theory/models_computation/_index|..]]

[[theory/models_computation/L9607_splice_seed_cost_bounds/_proof|_proof]]: Endpoint spacing, parity cylinders and an explicitly qualified unit size estimate give the stated word and seed costs.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) distinguishes
elementary integer-spacing bounds from the two asymptotic unit corollaries.
Only the latter consume
[[theory/models_computation/L9583_positive_unit_word_size_bounds/_index|L9583]],
including its explicit qualification on the published-source input L328.
That premise is neither re-derived nor upgraded here.

Arbitrary terminating endpoints, an uncapped tail to 1 and repeated target
displays do not escape the positive-t bounds. Signed t avoids that
hypothesis. The
[[theory/models_computation/L9609_native_signed_splice_cost/_index|offset-149 certificate]]
tests the long-target case and gives exact symbolic signed representatives.

The shared
[[research/models_computation/finite_binary_carry_surgery/whole_word_selection/preterminal_splices/signed_selection/evidence/_index|executable evidence]]
checks the integer tail bases and the full native certificate. It does not
verify the imported effective measure or prove unit-source selection.

## Roadmap

The stated costs and qualified asymptotic corollaries are proved as author
work. The unrestricted signed supplier remains the open problem in the
[[research/models_computation/finite_binary_carry_surgery/whole_word_selection/preterminal_splices/signed_selection/_index|selection argument]].
