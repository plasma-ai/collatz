---
name: theory/g0_cycles/L720_finite_depth_three_corner_band/evidence
desc: |
  Run the canonical depth-three finite construction, complete witness
  comparison, separate recount and bounded direct checks for L720.
tags: []
sources: []
created: 2026-09-13T06:20:00Z
updated: 2026-09-13T12:23:03Z
---

# theory/g0_cycles/L720_finite_depth_three_corner_band/evidence

[[theory/g0_cycles/L720_finite_depth_three_corner_band/_index|..]]

[[theory/g0_cycles/L720_finite_depth_three_corner_band/evidence/main.py|main.py]]: ...

***

[main.py](main.py) delegates to the exact
[[research/g0_cycles/corner_slice_2e58_l369/doors/full_window/leads/finite_band_depth3/evidence/_index|retained depth-three construction and witness checks]].
The code and gzip witness have one canonical home there; this entry does
not duplicate them or alter their mathematical checks. The default run
rebuilds the complete finite partition, compares every witness record,
performs a separate bounded recount, checks the uniform threshold and
local identity, evaluates five one-million-phase blocks and walks both
endpoints of every occupied third-level firing leaf.

The global count is established by congruence exhaustion and exact integer
occupancies. The direct evaluations supplement that reduction; they are
not a whole-band census. The separately printed Haar comparison supplies
no premise of L720 and retains L620's provisional standing.

Run from the repository root:

```sh
uv run --no-sync python collatz/theory/g0_cycles/L720_finite_depth_three_corner_band/evidence/main.py
```

All arguments are forwarded unchanged. `--quick` reduces direct blocks
and endpoint walks while retaining the full exact partition and recount.
Each documented `--quick --control NAME` command must reject. Object-limit
interruption or SIGTERM exits 2 and preserves explicit partial supports,
known nonfirings and unclassified occupancy; it never reports the complete
theorem. See the retained evidence page for exact controls, witness identity
and partial-output options. Saved command output is not evidence replay.
