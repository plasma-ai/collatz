---
name: g2_divergence/c1/L36_child_count_identity/evidence/verify
desc: |
  Second-route check for L36, preserved from the fresh-context
  adversarial verification round: class vectors recomputed via a
  discrete-log position table instead of the r-step walk, r-edge
  engineered cutoffs at h <= 6 with u up to 10^50 both signs, u = 1 /
  T = 0 / T = 1 / cousin-h = 3 boundary probes, and the (IV)(a)
  partner mechanism pushed to K = 5..8. Exit 0 = all checks green.
tags: []
sources: []
created: 2026-07-24T01:45:00Z
updated: 2026-07-24T01:45:00Z
---

# g2_divergence/c1/L36_child_count_identity/evidence/verify

[[g2_divergence/c1/L36_child_count_identity/evidence/_index|..]]

[[g2_divergence/c1/L36_child_count_identity/evidence/verify/main.py|main.py]]:
four-leg attack harness re-implemented from the statement alone, with
dist_h computed via a cycle-position table (discrete log along the
sigma cycle) instead of the primary's r-step walk: engineered cutoffs
forcing r in {0, 1, 3^h - 1} exactly at h <= 6 with u swept to
10^50-scale both signs, an independent (II) recomputation for
pseudo-random u up to 10^12, degenerate boundary probes (u = 1
self-loop, T = 0, T = 1, cousin h = 3), and the (IV)(a) partner
mechanism pushed to K = 5..8. Exit 0 iff no discrepancy is found.

***

**Provenance.** `main.py` was written by the fresh-context verifier
of the C1 band during L36's adversarial verification round and is
committed verbatim (no quick gate was needed: the full run finishes
in ~2 s and the script tolerates the `--quick` flag). It is fully
independent of the primary
[[g2_divergence/c1/L36_child_count_identity/evidence/_index|evidence]]
harness: everything is re-implemented from the statement alone, with
dist_h computed via a cycle-position table (discrete log along the
sigma cycle) instead of the r-step walk the filed evidence uses.

**What it closes.** A engineers cutoffs x = v_{T-1} and v_{T-1} +- 1
that force r in {0, 1, 3^h - 1} exactly, h <= 6, u swept up to
10^18- and 10^50-scale, both signs -- the r-edges where the (II)
splitting could be off by one. B recomputes (II) via the position
table for deterministic pseudo-random u up to 10^12, h <= 5, both
signs. C probes the degenerate boundary: the u = 1 self-loop family,
the T = 0 region (all classes zero), T = 1 (L = eps), and the cousin
at h = 3 where the filed evidence stops at cousin h <= 2. D pushes
the (IV)(a) partner mechanism to K = 5..8, beyond the filed K <= 4.

**Running it.** `python3 main.py` (~2 s; `--quick` is the same run
-- no gate needed; exit 0 = green).
