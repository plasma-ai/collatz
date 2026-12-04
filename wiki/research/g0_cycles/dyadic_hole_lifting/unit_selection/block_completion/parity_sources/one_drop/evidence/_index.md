---
name: research/g0_cycles/dyadic_hole_lifting/unit_selection/block_completion/parity_sources/one_drop/evidence
desc: "Optimization-safe finite replay with retained literal inputs, exact counterexamples, cylinders and wrap-root tests."
tags: []
sources: []
created: "2026-10-28T02:12:39Z"
updated: 2026-10-28T02:12:39Z
---

# research/g0_cycles/dyadic_hole_lifting/unit_selection/block_completion/parity_sources/one_drop/evidence

[[research/g0_cycles/dyadic_hole_lifting/unit_selection/block_completion/parity_sources/one_drop/_index|..]]

[[research/g0_cycles/dyadic_hole_lifting/unit_selection/block_completion/parity_sources/one_drop/evidence/main.py|main.py]]: ...

***

Run from the repository root:

```sh
uv run --no-sync python wiki/research/g0_cycles/dyadic_hole_lifting/unit_selection/block_completion/parity_sources/one_drop/evidence/main.py
```

The entry point uses the shared Checker and runs every helper under Python optimization. A failed obligation raises explicitly; no check depends on bare assert. Every invocation rebuilds the sources and removes its prior result before reading a new output. Results and logs live only under ignored output/. The five words in assets/ supply every block position explicitly. The helpers reuse the literal affine and canonical definitions from the sibling parity_sources/evidence/util/ directory.

The default replay covers the following distinct mathematical checks:

| Leg | Scope |
| --- | --- |
| top_coefficients | Every coefficient pattern through width 160; 882822 divisor-pattern pairs across five literal words |
| gluing | 220887 local slope pieces and the explicit close gap reducing to the strict pair (110,124) |
| height_witness | Exact vectors, heights, actual units and sole shared label in the lower-height uniqueness counterexample |
| repunits | Complete proof reduction through length 63, regression through 512, and actual top-normalizer identities |
| identities | Five nonzero affine constants, three full cyclic responses, 4060 virtual-value checks and four native control cycles |
| cylinders and binary_reset | Four independent 64-completion domains; both prime directions and both internal reset cases |
| shifted_value | Rational logarithm enclosures, upper-convergent index 339, primitive period and the modular suffix giving v3(x3+1)=8 |
| wrap_polynomials | Whole affine identities and coefficient-content removal for 26496 crossing triples on two literal words |
| wrap_roots | 23260 positive affine local arcs, sampled realized heights, and unrestricted-weight counterexamples; no closed-cycle membership asserted |
| matched_top | 79540 literal forms, 73936 matched-top comparisons, 3028 separated-middle inequalities and 537964 lower pencils |
| projection | 7040 local remainders, 28160 norm identities and 2860 templates with nonunit pencil entries |

The finite repunit leg is part of [[theory/g0_cycles/L8571_repunit_quotient_classification/_index|the bounded exact classification proof]]. The shifted-value and height witnesses are exact counterexamples. Other finite domains test interfaces; absence of a finite witness proves no asymptotic statement. The local projection test does not assert the existence or impossibility of an exact zero lower pencil. The deliberately large asymptotic onsets in the tail lemmas are not exercised by period 15601.

The retained 175-digit shifted input specifies M-1 copies of 1113, then 3111 and k. Its suffix alone determines the required ternary residue. No cached success output or floating candidate-generation result is a premise. The source comparison, all remaining gaps and exact control interpretation are in [[research/g0_cycles/dyadic_hole_lifting/unit_selection/block_completion/parity_sources/one_drop/_index|the research sketch]].
