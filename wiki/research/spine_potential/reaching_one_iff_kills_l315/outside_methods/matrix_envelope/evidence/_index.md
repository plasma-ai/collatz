---
name: research/spine_potential/reaching_one_iff_kills_l315/outside_methods/matrix_envelope/evidence
desc: |
  Exact replay of the mixed-representation envelope and an actual
  selected pd return where it increases. Infinite tail scores are
  bounded by the witnessed entry into the trivial cycle.
tags: []
sources: []
created: 2026-10-20T13:12:00Z
updated: 2026-10-20T13:22:03Z
---

# research/spine_potential/reaching_one_iff_kills_l315/outside_methods/matrix_envelope/evidence

[[research/spine_potential/reaching_one_iff_kills_l315/outside_methods/matrix_envelope/_index|..]]

[[research/spine_potential/reaching_one_iff_kills_l315/outside_methods/matrix_envelope/evidence/main.py|main.py]]: ...

***

From the repository root:

```sh
uv run --no-sync python wiki/research/spine_potential/reaching_one_iff_kills_l315/outside_methods/matrix_envelope/evidence/main.py
```

Default and `--quick` have the same small coverage, taking a few
seconds. The standard-library integer implementation and shared
evidence harness write no files.

The driver enumerates all mixed binary-ternary representations
for `1<=n<=128` and checks their coordinatewise maxima against
the recurrence. It reconstructs the retained seed's shortcut
orbit to `1`, after which scores decrease periodically. This
certifies its infinite pd predicate and selected return without
an arbitrary lookahead truncation. The orbit guard is
exit-determining if exhausted.

The exact envelope values `922` and `3966` show the proposed
decrease fails at this depth-seven return. The
[[research/spine_potential/reaching_one_iff_kills_l315/outside_methods/matrix_envelope/_index|written size bounds and terminal-completion proof]]
cover every depth cutoff. The finite diagnostic does not test
H1 or certify any external termination proof.
