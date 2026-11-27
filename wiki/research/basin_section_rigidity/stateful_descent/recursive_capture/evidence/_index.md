---
name: research/basin_section_rigidity/stateful_descent/recursive_capture/evidence
desc: "Exact author checks, guarded reset cylinders and literal counterexamples for recursive capture."
tags: []
sources: []
created: 2026-10-28T01:47:14Z
updated: 2026-10-28T01:47:14Z
---

# research/basin_section_rigidity/stateful_descent/recursive_capture/evidence

[[research/basin_section_rigidity/stateful_descent/recursive_capture/_index|..]]

[[research/basin_section_rigidity/stateful_descent/recursive_capture/evidence/main.py|main.py]]: ...

***

Run from the repository root:

```sh
uv run --no-sync python wiki/research/basin_section_rigidity/stateful_descent/recursive_capture/evidence/main.py
```

The default runs every section using exact integers and fractions. Typical
runtime is seconds to a few minutes. The `--section` option selects a named
subset; `--quick` does not reduce this owner's coverage. No external input,
network, Lean build or convergence oracle is required. Checks remain active
under optimized Python. Execution supplies author evidence, not independent
verification or a universal convergence theorem.

The section names are `packets`, `runs`, `family`, `single`, `guards`,
`resets`, `mixed`, `rough` and `controls`. Claim entry points select their
own section. The [[research/basin_section_rigidity/stateful_descent/recursive_capture/finite_domains|finite-domain record]]
states each tested domain and its mathematical limits.

`assets/height_component.json` is the exact component witness for the height
obstruction. `assets/reset_cover_16.json` and `assets/reset_cover_20.json`
retain the actual words, guards and sufficient exponent thresholds found
by the fixed-tail decoder. The checker regenerates every cylinder and
replays each rule at an actual integer in its class. These are input
witnesses, not cached success summaries. The reset helper consumes the
retained decoder at the sibling `shadow_grammar/exact_cofactors/head_compiler`
evidence owner, corresponding to L5843.

The mixed-point negative census includes every no-adjacent-u word through
length 20 and its initial query. A node cap, an incomplete smaller orbit,
or an unhandled negative branch fails execution; none is treated as a
negative answer. The native basins are literally completed before their
minima are compared.
