---
name: theory/models_computation/source_elimination/L12436_nonpower_packet_payer/evidence
title: "A nonpower packet payer with its full canonical clock: evidence"
desc: "Exact arithmetic and reproducible witnesses for the stated mathematical scope."
tags: []
sources: []
created: 2026-10-29T20:21:45Z
updated: 2026-10-29T20:24:54Z
---

# A nonpower packet payer with its full canonical clock: evidence

[[theory/models_computation/source_elimination/L12436_nonpower_packet_payer/_index|..]]

[[theory/models_computation/source_elimination/L12436_nonpower_packet_payer/evidence/main.py|main.py]]: ...

***

`main.py` checks the full packet divisor and actual W0 parity, the
retained V in `assets/payer.json`, its affine constant, the exact original
price, the parameter residue and six distinct normalization examples. It
replays all four complete control cycles. The infinite guard follows from
the valuation proof; the finite checks alone are not a coverage theorem.

Shared exact routines live in
`wiki/research/models_computation/exact_invariants_and_burst_ranks/source_elimination/evidence/numerical_completion/util/`.
Only Python standard-library integer and rational arithmetic and the shared
`tools.Checker` harness are used. Run the command on the claim card from the
repository root; runtime is below one second. No output files are required,
and all checks remain active under `python -O`.
