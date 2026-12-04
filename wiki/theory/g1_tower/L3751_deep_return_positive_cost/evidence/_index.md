---
name: theory/g1_tower/L3751_deep_return_positive_cost/evidence
desc: Exact replay of a single nine-anchor integer orbit, its global domination checks, and the timed-pair fourth moments.
tags: []
sources: []
created: 2026-10-28T17:43:02Z
updated: 2026-12-04T04:00:12Z
---

# theory/g1_tower/L3751_deep_return_positive_cost/evidence

[[theory/g1_tower/L3751_deep_return_positive_cost/_index|..]]

[[theory/g1_tower/L3751_deep_return_positive_cost/evidence/main.py|main.py]]: ...

***

Run `uv run --no-sync python wiki/theory/g1_tower/L3751_deep_return_positive_cost/evidence/main.py`.
The entry point uses the standard library and the shared checker, reads the
integer fixture in `assets/source.json`, and writes nothing. It requires
less than a minute and modest memory; default and `--quick` checks agree.
Python `-O` retains every check.

The orbit is recomputed through its first repetition, so global domination
does not rely on a truncated future. The fourth moments are recomputed by
ordered integer pair sums. Cached diagnostic output is not evidence.
The analytic lower bound and its scope are in the owning proof.

`assets/README.md` describes the files in `assets/`.
