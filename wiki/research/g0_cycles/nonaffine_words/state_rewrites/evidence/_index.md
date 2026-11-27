---
name: research/g0_cycles/nonaffine_words/state_rewrites/evidence
desc: "Exact block and orbit checks, finite state paths, terminal anchor controls and complete bounded conductor-supplier cells."
tags: []
sources: []
created: 2026-10-28T20:12:26Z
updated: 2026-10-28T23:10:10Z
---

# research/g0_cycles/nonaffine_words/state_rewrites/evidence

[[research/g0_cycles/nonaffine_words/state_rewrites/_index|..]]

[[research/g0_cycles/nonaffine_words/state_rewrites/evidence/main.py|main.py]]: ...

***

From the repository root run:

```sh
uv run --no-sync python -O wiki/research/g0_cycles/nonaffine_words/state_rewrites/evidence/main.py
```

Full and `--quick` perform the same checks, normally in less than one
minute. The arithmetic uses exact integers and `fractions.Fraction`,
the Python standard library and the repository's `Checker` and
`evidence_parser`. Failed obligations raise or return a nonzero exit
even under `python -O`. The entry point writes no outputs.

The blocks and family parameters are exact inputs in `util/` and
`main.py`. `assets/splice_paths.json` holds sixteen explicit paired
word paths; `assets/few_cut.json` holds the period-26 cut witness;
`assets/supplier_cells.json` specifies the complete finite domain and
expected conductor antichains, all recomputed from words rather than
trusted as certificates. The inputs are reproducible mathematical
witnesses from exact carry searches, not success logs.

The checked clauses are:

- Full carries, every literal rational/native phase, conductor equality,
  inverses, primitive periods and the proved lower bounds for eight
  odd mixed examples of each dictionary, through 503 blocks.
- Coprime odd actual periods and strict maximum decrease for the six
  power-of-two block counts 8,16,32,64,128,256.
- All four proposed anchors at all phases of the terminal prime,
  alpha and 3x+5 words; peak-rule tests on the specified mixed and
  coprime families.
- All words and all distinct E-linked pairs in the fifteen cells with
  3<=t<=14 and 3^t<2^R<(10/3)^t; all 705432 words in the beta
  countercontrol at (12,23).
- The few-cut and three-piece witnesses, literal named controls,
  empty changed-forcing shorter cells, multiplier-five defects, and
  complete reachability in the retained 198-state graph.

The written proofs of
[[theory/g0_cycles/L2817_weighted_trace_admission/_index|L2817]],
[[theory/g0_cycles/L2818_chain_free_state_descent/_index|L2818]],
[[theory/g0_cycles/L2819_coprime_state_maximum_descent/_index|L2819]] and
[[theory/g0_cycles/L2820_equal_clock_state_descent/_index|L2820]]
give their infinite statements. These finite checks are author evidence,
not independent verification. They do not prove
[[theory/g0_cycles/L2821_size_conductor_supplier/_index|L2821's refuted universal supplier]],
ordinary source coverage or L526. The
[[research/g0_cycles/nonaffine_words/state_rewrites/failures|failure account]]
states the scope of every countercontrol.
