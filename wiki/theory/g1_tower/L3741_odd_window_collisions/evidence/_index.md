---
name: theory/g1_tower/L3741_odd_window_collisions/evidence
desc: Exact same-word and combined-word checks on 240 nested complete integer cuts, including signed and quinary controls.
tags: []
sources: []
created: 2026-10-28T08:09:37Z
updated: 2026-10-28T08:09:37Z
---

# theory/g1_tower/L3741_odd_window_collisions/evidence

[[theory/g1_tower/L3741_odd_window_collisions/_index|..]]

[[theory/g1_tower/L3741_odd_window_collisions/evidence/main.py|main.py]]: ...

***

Run `uv run --no-sync python -O wiki/theory/g1_tower/L3741_odd_window_collisions/evidence/main.py`.
Default and `--quick` perform the same checks. Only the standard library
and the shared `tools` package are required; the checker writes nothing.
Allow a minute and less than 1 GiB of memory.

The entry point reconstructs the five literal sources and all 240 nested
complete cuts through their first visit to 1. It checks word injectivity,
the quadratic run share, expanding collision partners and the exact
combined-word height equation at every collision. The source-7 positive
contracting displacement, source-199 mixed-word collision, signed and
quinary finite controls, and full periodic multiplier norms are included.
The samples are finite and are not independent draws or an H1 certificate.
The analytic conclusions belong to the
[[theory/g1_tower/L3741_odd_window_collisions/_proof|proof]].
