---
name: research/g0_cycles/dyadic_hole_lifting/unit_selection/block_completion/parity_sources/canonical_gaps/content_tails/global_tails/evidence
desc: "Complete optimization-safe exact replay of literal sources, prime cylinders, amplitude losses, global responses and the support-local counterexample."
tags: []
sources: []
created: 2026-10-27T23:10:00Z
updated: 2026-10-27T23:12:53Z
---

# research/g0_cycles/dyadic_hole_lifting/unit_selection/block_completion/parity_sources/canonical_gaps/content_tails/global_tails/evidence

[[research/g0_cycles/dyadic_hole_lifting/unit_selection/block_completion/parity_sources/canonical_gaps/content_tails/global_tails/_index|..]]

[[research/g0_cycles/dyadic_hole_lifting/unit_selection/block_completion/parity_sources/canonical_gaps/content_tails/global_tails/evidence/main.py|main.py]]: ...

***

Run from the repository root:

```sh
uv run --no-sync python wiki/research/g0_cycles/dyadic_hole_lifting/unit_selection/block_completion/parity_sources/canonical_gaps/content_tails/global_tails/evidence/main.py
```

The default is the complete declared finite check; there is no reduced quick mode. Typical runtime is under two minutes on a workstation. It uses the repository Python environment and gmpy2, executes every leg under Python optimization, and exits nonzero on any failed obligation. All mathematical decisions use exact integers or rationals; printed logarithms are descriptive. Large periods retain only required source states. Every product is regenerated into ignored evidence/output; none is read as a cached success certificate.

The literal input words are the existing parity_sources/evidence/assets/word_K_input.json files for K=15601, inputs 1,5,29, and K=190537, inputs 1,5. Retained recipes are the existing parent content_tails/evidence/assets/recipes.json. Paths resolve from the ordinary repository tree. The additional witnesses are specified directly by labels, coefficients and block modifications in the retained code; no private input is needed.

The checked domains are:

- All canonical forms in the K=15601 input-1 height windows [17,23], [120,126], [600,606]: 26908, 74351, 82304 distinct nonzero forms, with the declared nearest and mixed selections.
- 1364 short words of lengths one through five and exponents one through four, with bounded three-term constant searches: 156 zero-leading forms and 144 nonzero constants. Two complete peak-reference checks cover 31202 rows and retain a counterexample to the stronger offset bound 16.
- 5085 canonical forms and 15133 active cuts, including shifted exceptions; the four noncanonical (17,-81,64) controls with binary contents 54,102,198,390; and canonical widths 64,256,512 with full binary contents 32,128,256.
- A 64-completion binary internal cylinder with atom counts 16,4,1 at 6,12,18 bits, and a 16-completion ternary cylinder retaining the partial-digit limitation.
- Whole-response profiles for 35 selected gaps and five shared-top families of 2419,2419,3780,3840,3780 forms. Eight selected coins give 256 exact affine sums, tested against ten complete closure rebuilds.
- All 4096 subsets of each of four twelve-unit expansions. Each has exactly one zero-subsum-free residual with the original total; the two largest examples exactly violate the four-log-period bound. All four are nonclose. Their matched-top decompositions are checked exactly, below the deliberately conservative analytic height threshold.
- The full product-cylinder certificate of L8565: 35 support-local forms, 4081 free blocks, probability 2^-72, the short rational gap enclosure, and the strict pair on labels 16,20 outside the support. Fixed residue cylinders plus exact real extrema justify all completions; this is not enumeration of all completions.
- Every one of the 1691 retained gaps and its support count, totaling 8076 cuts. The replay checks actual branches, canonical membership, maximum-height amplitude inequalities and the complete peak constant; every global response profile has zero usable coins. It does not rerun the older cut-specific trimming algorithm.
- The literal 3x-1 cycles (5,7) and (17,25,37,55,41,61,91), and the 5x+1 cycles (13,33,83) and (17,43,27).

The entry point checks coverage as well as each leg's exit status. The mathematical reduction for the product cylinder is in L8565; the other infinite statements are author proofs, not consequences of these finite scans. This evidence proves no S-unit theorem, probability limit, eventual numerical cutoff or Collatz cycle exclusion. It grants no independent tier.
