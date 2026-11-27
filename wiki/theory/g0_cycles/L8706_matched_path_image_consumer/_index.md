---
name: theory/g0_cycles/L8706_matched_path_image_consumer
desc: "L8706: Actual endpoint congruences and a literal connecting path give an exact affine image and conditional strict exclusion."
id: L8706
statement: >-
  On one positive odd integer cycle of z -> (3z+c)/2^f with positive odd c and f>=1, take four cyclically ordered actual endpoints E=(X,Y,alpha X+beta c,gamma Y+delta c), with dyadic rational matching coefficients and nonzero alpha,gamma. For each of the four actual segments put g_P=gcd(C_P(c),2^s-3^r) and H=sum_P(E_next-E_current)/g_P. The endpoint integrality, oddness, actual incoming residue modulo three and content-divisibility conditions define an effectively computable affine integer lattice. Its intersection with the actual first path 2^s Y-3^r X=C_P(c) is empty or an effectively computable affine integer line. The image of H on that line is h_0+d_H Z with integral h_0,d_H. An empty line excludes the source. A value outside this image is impossible. When the image contains a nonzero element, a value of magnitude less than its least nonzero magnitude is impossible unless it is an allowed zero; the constant image {0} supplies no strict window. For a closed cycle of odd period 2k, exponent sum 2e and minimum M, M<c*k*2^e/[3(2^e-3^k)]. After rotation to a least phase, a union of these strict image windows covering every possible odd minimum 5<=M below this bound excludes an ordinary source of minimum at least five.
status: proved
tier: 0
depends_on: [L8698, L8702]
created: 2026-10-29T03:20:48Z
updated: 2026-10-29T03:20:48Z
---

# theory/g0_cycles/L8706_matched_path_image_consumer

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L8706_matched_path_image_consumer/_proof|_proof]]: Complete affine congruence intersection, a literal path section and the closure-height consumer.

***

The [proof](_proof.md) constructs the complete necessary lattice and its
literal path section. The image belongs to the same fixed cyclic partition
sum; arbitrary combinations of unrelated orbit values are not used.

**Standing.** Author-recorded, tier 0. The consumers are conditional.
They do not assert that suitable cuts or a height cover always exist.

## How to verify

Read the proof and run the
[[research/g0_cycles/shared_integer_values/adaptive_grouped_returns/arithmetic_closure/matched_paths/evidence/_index|exact replay]],
which checks complete source words, direct finite lattice enumeration,
the height cover and the full-forcing controls.

## Roadmap

The [[theory/g0_cycles/L8709_matched_height_cover_supplier/_index|uniform height-cover supplier]]
remains open. Exact zeros can persist on a literal path, as
[[theory/g0_cycles/L8707_matched_run_zero_classification/_index|the run-zero classification]]
shows.
