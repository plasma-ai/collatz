---
name: theory/g0_cycles/L2934_paired_count_transfer_component/evidence
desc: "Exact edges, uniform-generator checks, the S2 output, seven-residual failures and native controls."
tags: []
sources: []
created: 2026-10-27T20:14:54Z
updated: 2026-10-27T20:14:54Z
---

# theory/g0_cycles/L2934_paired_count_transfer_component/evidence

[[theory/g0_cycles/L2934_paired_count_transfer_component/_index|..]]

[[theory/g0_cycles/L2934_paired_count_transfer_component/evidence/main.py|main.py]]: ...

***

Run `main.py` from the repository root with `uv run --no-sync python -O`.
It reconstructs all edges from the eight declared states, checks every
affine identity, the stated generators, S2 and the rejected residual V7,
and all seven native controls. The finite checks do not certify ordinary
source coverage or independently review the symbolic proof. Expected
runtime is a few seconds.
