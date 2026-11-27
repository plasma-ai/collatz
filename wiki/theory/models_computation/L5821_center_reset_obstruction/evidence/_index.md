---
name: theory/models_computation/L5821_center_reset_obstruction/evidence
desc: Complete integer trajectories check the additive obstruction and the unrestricted certificate it does not exclude.
tags: []
sources: []
created: 2026-10-27T09:40:00Z
updated: 2026-10-27T09:40:00Z
---

# theory/models_computation/L5821_center_reset_obstruction/evidence

[[theory/models_computation/L5821_center_reset_obstruction/_index|..]]

[[theory/models_computation/L5821_center_reset_obstruction/evidence/main.py|main.py]]: Complete finite orbit counts, exact candidate endpoints and native control trajectories.

***

Run from the repository root:

```sh
uv run --no-sync python wiki/theory/models_computation/L5821_center_reset_obstruction/evidence/main.py
```

The entry point uses exact integers, checks every named orbit through its
first zero, and rejects any unresolved or nonterminal trajectory. It also
replays the explicit word for $13$, the $135135$ certificate, and the native
control basins. There are no external inputs. Runtime is seconds. The
all-depth exclusion follows from the written additive identity, not from
a bound on the search depth.
