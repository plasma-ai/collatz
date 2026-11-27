---
name: theory/g0_cycles/L2461_two_interior_cycle_exclusion/evidence
desc: "Deterministic exact evidence for the stated domain, with no cached-success premise."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T03:14:42Z
---

# theory/g0_cycles/L2461_two_interior_cycle_exclusion/evidence

[[theory/g0_cycles/L2461_two_interior_cycle_exclusion/_index|..]]

[[theory/g0_cycles/L2461_two_interior_cycle_exclusion/evidence/main.py|main.py]]: ...

***

Run from the repository root:

```sh
uv run --no-sync python -O wiki/theory/g0_cycles/L2461_two_interior_cycle_exclusion/evidence/main.py
```

Default and `--quick` have identical declared scope. Checks every positive count cell with S<=43690 by adjacent integer bracketing, every six-parameter presentation with K<=197, both literal numerator coordinates, the exact counterexamples, 576 ordinary segment examples, and all four native comparison cycles. The proof supplies the infinite reduction. Allow about ten seconds and 256 MiB.

Required inputs are explicit integers, source words and ranges in the
driver and its helpers. Arithmetic acceptance uses integers and
Fractions. The shared calculus lives at
`wiki/research/g0_cycles/integral_return_folding/evidence/util/closure_calculus.py`;
the driver resolves every helper from the repository tree. It uses the
shared Checker, remains active under optimized Python, and writes no
cached evidence. The exact checks do not confer independent review of
the mathematical reduction or of the stated dependencies.
