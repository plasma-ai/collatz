---
name: theory/g0_cycles/L8708_height_independent_matched_supplier
desc: "L8708: A complete rational source survives every opposite-pair empty-path or forbidden-zero test."
id: L8708
statement: >-
  For every positive rational two-sheet unit physical cycle of an odd nonempty R_B padding word, with k=4N+sum a_i, e=8N+sum a_i, D=2^e-3^k>0, G=(C+D)/258, v_43(G)=v_43(D)-1, minimum greater than five and 2k distinct values, there are cuts (i,j,i+k,j+k), 0<=i<j<k, and a choice of one of their four actual connecting segments such that the necessary endpoint lattice of L8706 intersected with that segment is empty, or the actual partition sum H is zero while zero is absent from the section's affine image. The endpoint constraints are exactly odd integrality, the actual incoming residue modulo three, the actual opposite matching and divisibility of all four actual endpoint differences by their segment contents. Ordinary integrality of the complete source is not a premise.
status: refuted
tier: 0
depends_on: [L8706]
created: 2026-10-29T03:20:48Z
updated: 2026-10-29T03:20:48Z
---

# theory/g0_cycles/L8708_height_independent_matched_supplier

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L8708_height_independent_matched_supplier/_refutation|_refutation]]: Complete source reconstruction and denominator coprimality defeat every specified height-independent rectangle test.

***

The [refutation](_refutation.md) reconstructs a complete 61-return
source with 834 distinct physical values and minimum between 160 and
161. Every one of its 86,736 opposite-pair rectangles survives both
specified height-independent tests, for every choice of connecting path.

**Standing.** Author-recorded exact computed refutation, tier 0.
No independent review is claimed.

**Scope.** This refutes the stated rational supplier. It does not refute
an ordinary-source-only supplier, arbitrary arity, simultaneous retention
of several paths, or L526. A strict height window can still exclude this
word as an ordinary source.

## How to verify

Read the refutation and run the
[[research/g0_cycles/shared_integer_values/adaptive_grouped_returns/arithmetic_closure/matched_paths/evidence/_index|full exact replay]].
All rectangle contents and exact zeros are recomputed from the complete
word; no search log or stored success table is an input.

## Roadmap

The [[theory/g0_cycles/L8709_matched_height_cover_supplier/_index|closure-height repair]]
passes its finite first test on this same word. Its uniform coverage
bound remains open.
