---
name: research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/integer_orbit_operations/evidence
title: "Exact evidence for integer orbit operations"
desc: "Reconstruct the graph and exhaustive reductions, replay literal positive histories, and check the selected-height calibration."
tags: []
sources: []
created: 2026-10-26T14:49:48Z
updated: 2026-10-26T14:57:14Z
---

# Exact evidence for integer orbit operations

[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/integer_orbit_operations/_index|..]]

[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/integer_orbit_operations/evidence/main.py|main.py]]: ...

***

Run the full check from the repository root:

~~~sh
uv run --no-sync python wiki/research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/integer_orbit_operations/evidence/main.py
~~~

The same command with `python -O` retains every mathematical check.
The declared environment is the repository's locked Python environment,
including python-flint. Computation uses exact integers and rational
numbers; reported logarithms only describe finite height measurements.
The expected full runtime is under two minutes and memory below 2 GiB.
No external solver answer is used.

The required input `assets/filter_graph.json` gives the exact polynomial,
the sixteen-state graph, two return paths and a second-filter failure path.
Each run checks this input against its defining polynomial and literal
parity identities. It is a mathematical witness, not a stored success.
All other finite inputs are explicit in the utilities and regenerated
deterministically. Disposable output goes only to ignored `output/`.

The entry point runs these groups:

- The 78-state endpoint-independence automaton, its eventual reachable-set
  period, and the exact 23 exceptional spans. Exact rational enumeration
  eliminates all endpoint-sign cases on those spans. This is the finite
  computational part of L4298's written all-degree reduction.
- Four long positive finite lifts for the contracting paired filter,
  its literal second-iteration failure and signed/quinary controls.
- All 256 depth words of length eight and four length-64 P5 words,
  with original-source formulas, literal output and depth-five bound.
- All 48 rational candidates in L4295, each iterated exactly to a
  nonzero preperiod; the written signed-cycle argument reduces every
  fixed batch size to these inputs.
- All 180 independent deposit assignments in L4296 and 243 positive
  literal histories checking its seven time-shift formulas and guards.
- Full future-depth state sizes zero through three, the adjacent-depth
  formulas for depths one through twelve, and quinary/signed controls.
  These are explicitly finite tests, not a classification of all memory.
- The two eighteen-edge affine cocycle systems of L4299. All binary
  edge outputs are exhausted by exact subset sums and every resulting
  solution is substituted into all rows. The counts and contraction
  ranges are checked afresh.
- Four interpolated dyadic filters and the exact interval-valued
  contraction that loses binary output.
- The 1,804 admitted deterministic normal-order/prime cases of the
  modular selector, with literal positive lifts, full prefix pullback,
  complete gcd and exact determinant inequalities. This finite
  calibration does not give an asymptotic selected-height estimate.

The written proofs supply the infinite implications and the exact scope
of each reduction. Replaying these author checks does not award an
independent verification tier and does not prove L528.
