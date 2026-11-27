---
name: theory/g1_tower/L3716_pair_collision_lifetimes/evidence
desc: Exact positive-pair parity comparisons, actual collision lifetimes and full source-flux norms with signed and quinary controls.
tags: []
sources: []
created: 2026-10-27T11:03:35Z
updated: 2026-10-27T11:03:35Z
---

# theory/g1_tower/L3716_pair_collision_lifetimes/evidence

[[theory/g1_tower/L3716_pair_collision_lifetimes/_index|..]]

[[theory/g1_tower/L3716_pair_collision_lifetimes/evidence/main.py|main.py]]: ...

***

From the repository root run:

```sh
uv run --no-sync python wiki/theory/g1_tower/L3716_pair_collision_lifetimes/evidence/main.py
```

The exact integer driver takes a few seconds and writes nothing. Both
default and `--quick` use the full inexpensive finite domain. The asset
`assets/witnesses.json` retains the actual source-27 pairs and the
nontrivial surviving chain, the signed and quinary closed-cycle norms,
and the declared finite-domain counts, all recomputed by the driver.

Source identities are checked at 2,400 actual prefixes. For each of
(3,+1), (3,-1), and (5,+1), the one-step lemma is checked at all
144,560 distinct positive pair comparisons with states at most 80 and
nonzero common difference of absolute value at most 40. Actual collision
lifetimes are checked in distinct prefixes from ternary sources 27, 703
and 65535, signed source 27, and quinary source 7. Each includes the
first failed step after the predicted lifetime. The proofs, not this
finite domain, establish the general statements. No H1 upper bound or
independent verification is claimed.
