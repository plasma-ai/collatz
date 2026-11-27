---
name: theory/models_computation/L5828_reserve_crossing_packets/evidence
desc: "Complete finite slope exclusions and guarded replays of rare reserve-crossing packet captures."
tags: []
sources: []
created: 2026-10-27T12:45:00Z
updated: 2026-10-27T13:12:19Z
---

# theory/models_computation/L5828_reserve_crossing_packets/evidence

[[theory/models_computation/L5828_reserve_crossing_packets/_index|..]]

[[theory/models_computation/L5828_reserve_crossing_packets/evidence/main.py|main.py]]: ...

***

The entry point reconstructs the two head images, exact exponent guards,
the 34-node and 69-node slope exclusions, and an independent unmerged tree
comparison over 3276 small residue/threshold inputs. It replays the actual
families at (q,r)=(12,816),(12,2274),(60,147),(60,13269), including forward
replay from both endpoints and complete residual minima before and after
one extra forced UV pair. The largest original has 39813 bits. All required
inputs are embedded in code; no discovery log or private file is read.
Runtime is seconds, using only exact arithmetic and the repository Checker.
The proof explains why the small residue exclusions imply the infinite
endpoint comparisons.
