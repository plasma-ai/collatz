---
name: theory/g1_tower/L3732_complete_return_phase_reversal/evidence
desc: Exact colored convolutions and deterministic Arb root-grid certificates for the negative complete payments and positive return mass cost.
tags: []
sources: []
created: 2026-10-28T00:07:05Z
updated: 2026-10-28T00:20:35Z
---

# theory/g1_tower/L3732_complete_return_phase_reversal/evidence

[[theory/g1_tower/L3732_complete_return_phase_reversal/_index|..]]

[[theory/g1_tower/L3732_complete_return_phase_reversal/evidence/main.py|main.py]]: ...

***

Run from the repository root:

```sh
uv run --no-sync python -O wiki/theory/g1_tower/L3732_complete_return_phase_reversal/evidence/main.py
```

The exact input in `assets/returns.json` gives the original integer
sources, full states, cuts, approximation degrees, all grid orders and
outward bounds. The checker reconstructs the states, verifies every
frequency requirement, and recomputes all grid values and analytic
errors. Dependencies are the standard library, the repository `tools`
package and `python-flint`. All theorem checks remain active under
optimization. No cached output or scratch file is read.

Default coverage is 21 named checks, including exact colored moments,
the source-7 circuit, tested parity-cylinder instances, complete periodic
energies, both negative Haar payments and the source-9 mass increase.
The certificate arithmetic uses 96-bit Arb intervals. Expected runtime
is under two minutes on one CPU with less than 1 GiB. `--quick` omits
every Haar certificate and announces that reduced coverage.

The full replay reports `ALL CHECKS PASS (21 checks)`. Its interval
grid means for S are approximately -0.02340036781566985 at source
10 and -2.802364779621197e-6 at source 7. The respective analytic
errors are below 0.000282977 and 4.997522e-8. At source 9 the
mass-difference grid mean is approximately 0.1924364888717616,
with total Haar error below 0.096808443. The owning proof states
the reduction from these finite enclosures to the claimed integrals.

This is author evidence. The infinite identities, reduction and whole
claim have no independent verification or formal warrant. The finite
checks imply no all-level H1 estimate.
