---
name: theory/spine_potential/L8977_merger_source_band_summability
desc: "The full source-band cost of diagonal and new norm-defect futures is an open sufficient Green estimate."
tags: []
sources: []
id: L8977
statement: |
  For p=7/5 and the fixed v, form Cstar_K from L8976 using the complete
  source band v 1_(B_K), with every actual diagonal and norm-defect future retained.
  There exist constants C<infinity and delta>0 such that
  Cstar_K<=C*2^(-delta*K) for every integer K>=0.
status: open
depends_on: [L8976]
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T19:30:36Z
---

# theory/spine_potential/L8977_merger_source_band_summability

[[theory/spine_potential/_index|..]]

***

**Standing.** Open. No proof of the uniform estimate is recorded.

**Dependency roles.** [[theory/spine_potential/L8976_complete_merger_renewal/_index|L8976 defines the full costs and proves their sufficient consumer]].

**Significance.** The [[research/spine_potential/late_source_green/window_mergers/_index|size-window and merger sketch]] explains the role of this statement in the fixed-source Green problem. L529 remains open.

**How to verify.** Read the stated argument and the [[research/spine_potential/late_source_green/window_mergers/evidence/_index|exact and diagnostic evidence scope]]. From the repository root run:

```sh
uv run --no-sync python wiki/research/spine_potential/late_source_green/window_mergers/evidence/main.py
```

The finite checks establish neither an infinite source-band bound nor an independent tier.

## Roadmap

The uniform estimate remains open; the linked research sketch states its two unpaid terms and completed first tests.
