---
name: theory/models_computation/L5826_two_center_capture_obstruction/evidence
desc: "Complete terminal-count tables and literal ordinary capture at the two-center obstruction."
tags: []
sources: []
created: 2026-10-27T12:45:00Z
updated: 2026-10-27T13:12:19Z
---

# theory/models_computation/L5826_two_center_capture_obstruction/evidence

[[theory/models_computation/L5826_two_center_capture_obstruction/_index|..]]

[[theory/models_computation/L5826_two_center_capture_obstruction/evidence/main.py|main.py]]: ...

***

The entry point computes I(n) and every candidate I(m) for n=393213 and 13,
checking actual termination before using the count. It compares the complete
candidate tables with the necessary identities and replays the ordinary
certificate 393213 -> 265719 <- 354292. All required integers and ranges are
embedded; runtime is less than a second with exact arithmetic. The reduction
from arbitrary forward/head depth to these finite tables is in the proof.
