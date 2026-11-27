---
name: research/g0_cycles/dyadic_hole_lifting/unit_selection/evidence
desc: "Exact replay of block compression, canonical reachability, formal modules, closing-zero repairs, unit descent and the finite global-selection first tests."
tags: []
sources: []
created: 2026-10-27T01:40:00Z
updated: 2026-10-27T02:21:20Z
---

# research/g0_cycles/dyadic_hole_lifting/unit_selection/evidence

[[research/g0_cycles/dyadic_hole_lifting/unit_selection/_index|..]]

[[research/g0_cycles/dyadic_hole_lifting/unit_selection/evidence/main.py|main.py]]: ...

***

From the repository root run:

```
uv run --no-sync python -O wiki/research/g0_cycles/dyadic_hole_lifting/unit_selection/evidence/main.py
```

The default runs all eleven sections. It uses exact Python integers and
Fractions, the standard library and `tools.Checker`; allow two minutes and
4 GiB. It reads the run-length words in
`wiki/theory/g0_cycles/L2289_global_lowbit_selector/evidence/assets/refuting_words.json`
and the explicit recipes in `util/`, resolving paths from the files.
It writes nothing and depends on no cached output, private state or
external service. Failed obligations fail even under optimized Python.

`--section NAME` explicitly narrows the replay to one section; there is
no implicit quick mode. The default checks:

| Section | Checked mathematical coverage |
| --- | --- |
| `cross_block` | All W1/W2 constant blocks, larger-exponent examples, exact annular defects and corrections, four controls, and the 32 compressed segments of L2296's canonical path |
| `formal_quotient` | Held four-column bases, seven formal padding zeros, exact representatives and complete bounded neighborhoods of sizes 12740 and 25424 |
| `relative_basis` | Rank-three single-drop word and all 187 nonzero rank-four minors of the two-drop word, with actual relative bases |
| `unit_transitions` | The 1102 and 1985 specified target-directed canonical directions and exact unit ratios; no exhaustive unit-height claim |
| `arithmetic_checks` | Gcd identities, five comparison cycles, 44440 valuation triples, single-drop finite remainder and exact tail induction constants; not the external logarithmic theorem |
| `module_normal_form` | Lifted integer column operations, both affine coordinates, primitive content, rank cases and four integer controls |
| `cut_tests` | Cuts 0,1,2,3,4,5,12,25,305 on W1/W2 and all five cuts of the single-drop word |
| `closure_fibers` | Exact closing-zero recipes, four padding sizes, old-move failures and stronger raw unit moves |
| `unit_euclid` | Lifted terminal vectors and ideal minima, four controls, and the full subgroup modulo 73 for the fixed-increment counterexample |
| `annular_content` | All 1097 primitive positive rational cycles of periods 2..9 and minimum above one, up to cyclic rotation, including the six-state unequal-content witness |
| `unit_pair_supplier` | The same finite-period range, all pairs plus 524 specified triangles on each held large word, exact raw strict outputs and four integer controls |

The finite-period range enumerates every positive composition with
$3^K<2^E<4^K$ and retains literal primitive cycles with minimum above
one. There is no orbit-length cutoff or finite-height inference.
The large-word triangle subset is the union of all triples on indices
0 through 11 with all triangles using the fixed anchors of lowbits one
and two. It is not a search over all canonical triples.

The general claims are supported by their exposed proofs:
[[theory/g0_cycles/L2295_all_exponent_block_compression/_index|block compression]],
[[theory/g0_cycles/L2296_canonical_reachable_padding/_index|canonical reachability]],
[[theory/g0_cycles/L2297_lifted_formal_annular_module/_index|formal normalization]],
[[theory/g0_cycles/L2298_two_register_unit_descent/_index|unit descent]], and
[[theory/g0_cycles/L2299_annular_content_gap/_index|the content counterexample]].
The replay supplements those proofs and checks the stated exact witnesses.
It gives only finite first tests for
[[theory/g0_cycles/L2300_distinct_small_norm_supplier/_index|the uniform
selection assertion]], which its own evidence refutes. The entire closing-value-class repair follows from
the value identity on the owning page, not the four sampled padding sizes.
