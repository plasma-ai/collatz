---
name: theory/g1_tower/L3583_monotone_high_price_phase/evidence
desc: Deterministic integer reconstruction, global pd certificates, and exhaustive high-price maxima for two retained CRT witnesses.
tags: []
sources: []
created: 2026-10-26T20:00:00Z
updated: 2026-10-26T20:07:17Z
---

# theory/g1_tower/L3583_monotone_high_price_phase/evidence

[[theory/g1_tower/L3583_monotone_high_price_phase/_index|..]]

[[theory/g1_tower/L3583_monotone_high_price_phase/evidence/main.py|main.py]]: ...

***

From the repository root, run:

```sh
uv run --no-sync python wiki/theory/g1_tower/L3583_monotone_high_price_phase/evidence/main.py
```

The entry point uses exact Python integers and fractions, the repository's
Checker, and `util/arithmetic.py`. The required inputs in
`assets/witnesses.json` specify the two CRT parameter tuples, their exact
high-price maxima scaled by 100, least maximizing exponents, tail cutoffs,
and pd witnesses. They are mathematical fixtures reconstructed by the
checker, not cached success output. No large integer or machine-local file
must be recovered from an earlier run.

Full mode checks the actual incoming integer prefix, both exits, all pd
points through the second anchor using a certified future maximum, and
the claimed signed-residual lower bounds. It recomputes every high-price
maximum with the decreasing tail bound proved in the refutation. The
non-pd control is required to fail its pd test with the displayed later
depth. Finite window and subtraction checks exercise the binary convention
but do not prove the general transport theorem.

The optional `--quick` retains the complete monotonicity counterexample
and rejected control while omitting the larger signed-loss witness.
Neither mode computes or certifies a low-price supremum. All failure
guards remain active under `python -O`; a failure returns nonzero.
The checker writes no files. Runtime is ordinarily under a minute for
full mode and a few seconds for quick mode.

**Verification standing.** Author evidence. The reduction from finite
checks to global pd and high-price statements is the written
[refutation](../_refutation.md); it has not been independently reviewed.
No finite check supplies an H1 theorem or a general low-price bound.
