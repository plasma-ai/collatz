---
name: research/g0_cycles/nonlinear_supported_generation/cross_ratios/evidence
desc: "Exact native source lists and cross-ratio recipes, ordinary-path character witness and mixed-junction support failure."
tags: []
sources: []
created: 2026-10-28T13:33:06Z
updated: 2026-10-28T13:33:06Z
---

# research/g0_cycles/nonlinear_supported_generation/cross_ratios/evidence

[[research/g0_cycles/nonlinear_supported_generation/cross_ratios/_index|..]]

[[research/g0_cycles/nonlinear_supported_generation/cross_ratios/evidence/main.py|main.py]]: ...

***

Run from the repository root:

    uv run --no-sync python -O wiki/research/g0_cycles/nonlinear_supported_generation/cross_ratios/evidence/main.py

The default and `--quick` both replay every retained witness in under a
second, using Python exact integers and fractions and the repository
`Checker`. All obligations survive optimization. No external algebra
system, private path, prior output or discovery script is required.

`assets/recipes.json` contains the exact original native cyclic states,
ordered accepted operation inputs and target cycles. These are finite
witness inputs, not cached verdicts. The checker validates every source
edge before deriving its frozen support, then checks the literal
cross-ratio, primitive integer input, input and output support, dyadic
and multiplier characters, endpoint operations and cyclic target
occupation. It recomputes both conductors and the ordinary normalization.

The ordinary path is defined constructively by start 2639 and stopping
at first 5. The replay checks the specified quartet, new row 37->7 and
the parity dual v37+v107 on all source radicands. It also checks the
accepted 715 path's unpaid continuation at 227. The native Legendre
escape is separately checked at 629 modulo 313.

Positive fixed 1, M5 and both multiplier-five control cycles are
validated; the negative ordinary conjugate of M5 is checked exactly.
The 32 constant-exponent evaluations supplement the all-exponent proof,
not replace it. The offset-59 input checks the coupled triple replacement,
its mixed-junction representation, strict minimum descent and every
unpaid target prime. These witnesses support
[[theory/g0_cycles/nonlinear_supported_generation/L9107_accepted_cross_ratio_packets/_index|L9107]]
and [[theory/g0_cycles/nonlinear_supported_generation/L9108_junction_charge_and_exchange/_index|L9108]].

The replay does not claim exhaustive cross-ratio closure, an unbounded
supported-neighbor inventory, the conditional L2921 estimate, independent
verification, or the missing ordinary cyclic-source theorem. The output
under `output/` is disposable; rerunning the checks is the evidence.
