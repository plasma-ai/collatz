---
name: theory/g1_tower/L3734_source_dilation_balance/evidence
desc: Exact source identities, mixed moments, two independent endpoint expansions, opposite heat-sign certificates and complete depth-return products.
tags: []
sources: []
created: 2026-10-28T02:16:32Z
updated: 2026-10-28T02:16:32Z
---

# theory/g1_tower/L3734_source_dilation_balance/evidence

[[theory/g1_tower/L3734_source_dilation_balance/_index|..]]

[[theory/g1_tower/L3734_source_dilation_balance/evidence/main.py|main.py]]: ...

***

From the repository root run
`uv run --no-sync python -O wiki/theory/g1_tower/L3734_source_dilation_balance/evidence/main.py`.
The default and `--quick` run the same finite checks, using Python integers,
rationals and the repository Checker. No input depends on private storage.
The program writes nothing, uses less than 256 MiB, and normally finishes
within a minute. Failure exits nonzero even under Python optimization.

The 189 source cases use three maps (3,1),(3,-1),(5,1), nine explicit
sources and seven cuts. Mixed fourth moments use D=3,8,16,32,60.
Endpoint coefficients through order four are computed in two bases at
sources 6 and 7, cut five. The fixed heat witnesses are (6,5) and (7,10)
at t=1/1000000, with rational Taylor-remainder bounds. Depth tests use
D=8,16,32,60,128,256 and all rows through the next odd state.

These are finite algebra and witness checks. They do not prove an
infinite H1 estimate, a physical-coupling sign, or the analytic balance
by quadrature; those identities have the owning mathematical proof.
