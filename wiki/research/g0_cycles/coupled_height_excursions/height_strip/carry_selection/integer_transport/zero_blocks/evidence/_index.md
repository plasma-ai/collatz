---
name: research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/integer_transport/zero_blocks/evidence
desc: "Exact replay of the height divisor, local carry transfer, crossing failure and proximity counterexample."
tags: []
sources: []
created: 2026-10-28T02:53:09Z
updated: 2026-12-04T04:00:12Z
---

# research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/integer_transport/zero_blocks/evidence

[[research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/integer_transport/zero_blocks/_index|..]]

[[research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/integer_transport/zero_blocks/evidence/checks.py|checks.py]]: ...

[[research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/integer_transport/zero_blocks/evidence/graph_checks.py|graph_checks.py]]: ...

[[research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/integer_transport/zero_blocks/evidence/main.py|main.py]]: ...

[[research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/integer_transport/zero_blocks/evidence/zero_checks.py|zero_checks.py]]: ...

***

Run from the repository root:

```sh
uv run --no-sync python -O wiki/research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/integer_transport/zero_blocks/evidence/main.py
```

The entry point uses Python integers and exact fractions. It needs the
repository tools package and the enclosing integer-transport model and
assets. Inputs resolve from this directory, without private paths,
network, Lean, cached output or external files. Runtime is normally
seconds. The optional quick flag runs the same finite scope.

It reconstructs the thirteen native conductor controls, all 2538 retained
source rows, the explicit no-return word and two mixed-height rational
words; verifies both exact product identities, the height divisors,
eighteen native zero blocks and the ordinary comparison cycles; closes
the reachable two-height graphs at H=3,...,10; and replays all 107
accepted targets in five small strips, including 49 target zero blocks.
The finite graphs have respectively 4,3,37,18,167,135,431,518 vertices
and no antipodal return. This is coverage only of those declared alphabets.
The mixed-height inputs are witnesses, not coverage of their graphs.

The retained local inputs include both actual crossing edges, all source
inverse valuations, the positive S reset of an expanding return,
a nonzero transported remainder, a remainder created by the next edge,
two complete local attainability sets and the L1078 control. Two bridge
substitutions check the quantitative special case of L2106, without
claiming fresh coverage. Every failed obligation exits nonzero under
Python optimization. The shared Checker reports the checks; passing
this entry point is author evidence, not independent verification.

The exact words, starting values and additional bridge path are in
`assets/controls.json`. Other named controls retain their single canonical
inputs in the enclosing `evidence/assets/` directory. The pure helpers
`checks.py`, `zero_checks.py` and `graph_checks.py` compute the stated
quantities; no discovery transcript or cached result is read.

There is no assertion of a universal half-target supplier, arbitrary-source
coverage or a closed positive ordinary counterexample.

`assets/README.md` describes the files in `assets/`.
