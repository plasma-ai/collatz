---
name: research/g0_cycles/global_large_reversal_returns/signed_sum_lattice/evidence
desc: "Exact local counterexamples, signed-sum rational controls, winding families and a complete forcing-59 ordinary lattice component."
tags: []
sources: []
created: 2026-10-26T20:00:00Z
updated: 2026-10-26T20:29:55Z
---

# research/g0_cycles/global_large_reversal_returns/signed_sum_lattice/evidence

[[research/g0_cycles/global_large_reversal_returns/signed_sum_lattice/_index|..]]

[[research/g0_cycles/global_large_reversal_returns/signed_sum_lattice/evidence/main.py|main.py]]: ...

***

Run from the repository root:

```sh
uv run --no-sync python wiki/research/g0_cycles/global_large_reversal_returns/signed_sum_lattice/evidence/main.py
```

The default is the complete declared suite, normally under one minute and
well below 4 GiB. It uses Python integers and `fractions.Fraction`, the
repository `tools.Checker`, and only the code and assets in this directory.
There is no quick subset, floating-point decision, external service, source
PDF, private path or cached success dependency. Every failed obligation
raises through an explicit guard and gives nonzero exit even with `python -O`.
No outputs are written beside inputs.

The mathematical owners are
[[research/g0_cycles/global_large_reversal_returns/signed_sum_lattice/_index|the complete signed-sum sketch]],
L2063's contracting-component reduction, L2064's fixed-winding divisor,
L2065's local counterexamples, L2066's letter bound and L2067's finite-residue
obstruction. Their proofs give the unbounded logical implications; this
program checks the following exact finite instances and certificates.

| Leg | Inputs and checked coverage | Limit |
|---|---|---|
| Local cost | Six full exponent arrays at $H=11,47$, each endpoint power $0,1,2$; difference and both ordinary trajectories, valuations, cone, exact cost inequality | Open blocks, no global reachability claim |
| Residue cycle | Word $(1,1,1,1,4)$, $U_0=1477/499$, separate local lifts modulo $2^{20}3^7$ | L2067's proof supplies arbitrary moduli |
| Height 31 | First 2435 normal steps, exact large-letter count, power comparisons for the pass and normal cycle | L2002's full classification is an external premise, not replayed here |
| Rational controls | All 41 block starts of two $H=37$ constructions; signed pairing, minimum edge, and all 17613 exact difference/clock steps of the alternating family | Nonintegral $U$; no counterexample to the integer target |
| Winding | Forcing-59 fixed word, samples $m=0,\ldots,4$, six cyclic winding patterns, complete lattice gap inequality | All-count conclusions use the displayed proofs |
| Literal controls | Nine actual $mx+d$ cycles, affine fixed points, primitive totals; both signs of local forcing-one reversal output | Coprime controls do not test the even-even scope bridge |
| Full component | Rebuild all 99 reachable forcing-59 vertices, find every component permitting odd reversal parity, verify all weight inequalities in the unique 36-vertex component, enumerate all 134250 bounded ordinary states and 44520 literal edges, find every cycle | One specified component at forcing 59 and height 2 |

`assets/local_cost_words.json` holds exact witness words obtained by inverse
normal-path searches. Their discovery paths and costs are not needed; the
checker uses exact forward replay. `assets/forcing59_weights.json` holds
the rational vertex weights and the finite results they support. The graph,
bounds, lattice states, transitions and cycles are recomputed; the retained
counts alone cannot make a run pass. The weights must cover exactly the
recomputed odd-return component and satisfy every edge inequality.

The whole-component result retains the integer cycle through 133. Its
large-positive and negative reversal edges are also checked explicitly.
The code proves no finite-reachability or gain-contraction theorem for
uncovered unit-forcing heights, and no general cycle exclusion. The checks
are author evidence, not independent review or tier promotion.
