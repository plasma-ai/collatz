---
name: research/g0_cycles/uniform_gcd_cycle_exclusion/additive_norm_representatives/evidence
desc: "Exact dyadic identities, resultants, complete finite selector failures and retained scalar and ideal witnesses."
tags: []
sources: []
created: 2026-10-25T00:42:30Z
updated: 2026-10-25T00:42:30Z
---

# research/g0_cycles/uniform_gcd_cycle_exclusion/additive_norm_representatives/evidence

[[research/g0_cycles/uniform_gcd_cycle_exclusion/additive_norm_representatives/_index|..]]

[[research/g0_cycles/uniform_gcd_cycle_exclusion/additive_norm_representatives/evidence/main.py|main.py]]: ...

[[research/g0_cycles/uniform_gcd_cycle_exclusion/additive_norm_representatives/evidence/produce.py|produce.py]]: ...

***

From the repository root, with the repository Python environment:

```sh
uv run --no-sync python wiki/research/g0_cycles/uniform_gcd_cycle_exclusion/additive_norm_representatives/evidence/main.py
```

The default run checks the full declared finite domain and takes seconds.
It uses `python-flint` rational polynomials and resultants, integer word
arithmetic, and `tools.Checker`. There are no floating-point comparisons or
optimization-sensitive assertions. Failures exit nonzero under ordinary or
optimized Python. No files are written by the evidence driver.

Coverage is the two original-order fixtures, the $(29,46)$ repeated-selector
failure, the $(8,13)$ mod-7 correction, the exact three temporal-run
divisor-product minima, and both finite witness families. Three-prefix
coverage is regenerated over all triples from $\{1,\ldots,40\}$:
2392 words are admissible, 2345 pass the raw norm, 12 more pass the stated
greedy binomial rule, and the remaining 35 all have retained signed triples.
The eight $G>1$ raw-failing temporal runs are likewise regenerated before
their certificates are checked. Actual signed and multiplier control cycles
are preserved.

The exact input files in `assets/` have these roles:

- `two_prefix.json` and `mixture.json` retain explicit formula witnesses,
  checked against the formulas and the original word polynomials.
- `temporal_runs.json` retains the three words and scalar residuals. Its
  claimed finite norm minima are recomputed by exhaustive strict norm
  descent through every product in the specified divisor set.
- `three_prefix.json` retains all 35 complete words and signed supports;
  the checker verifies both the family coverage and each full numerator.
- `ideal_witnesses.json` retains integer coefficient vectors discovered by
  a lattice heuristic and exact $hP+\beta g$ identities. The checker
  verifies membership and norms directly; it does not rely on the search
  heuristic or on cached success.

The driver does not prove a uniform selector, principality, or L526. The
universal ideal statement is the symbolic proof of L1122. L1123 has its own
elementary proof and exact instance checker. The source-qualified calibration
uses L1060's separate evidence and external-input qualification; it is not
reproved by these finite additive tests.

The optional `produce.py` is a bounded discovery search for primitive
rational words meeting the trace condition $q\mid K$. For its original
prime window use `--mode prime`, and for odd forcing $q_0<3000$ use
`--mode broad`. It writes only to ignored `output/`. Both searches cap
trajectories below 160 bits and at 500000 steps per forcing; the respective
odd start windows are below 10001 and 5001. An empty output is not a
nonexistence theorem. These exploratory searches are outside the evidence
driver's declared finite certificate coverage.
