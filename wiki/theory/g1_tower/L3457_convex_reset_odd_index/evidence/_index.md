---
name: theory/g1_tower/L3457_convex_reset_odd_index/evidence
desc: Explicit full coefficient basis, Casoratian, paid norms and a positive shortcut-T prefix realizing the odd index five.
tags: []
sources: []
created: 2026-10-27T11:51:44Z
updated: 2026-10-27T11:51:44Z
---

# theory/g1_tower/L3457_convex_reset_odd_index/evidence

[[theory/g1_tower/L3457_convex_reset_odd_index/_index|..]]

[[theory/g1_tower/L3457_convex_reset_odd_index/evidence/main.py|main.py]]: ...

***

The sparse polynomials and positive bank are in `assets/binary_prefix.json`.
The driver verifies the nonzero constraint minor, unit coordinate minor
through integral primitivity, full contact, exact Casoratian, common
precision and both paid output bounds. It also verifies each shortcut
letter and every original-prefix clock at the retained positive integer.
The binary prefix is regenerated from L3450's retained definition.

Run from the repository root:

```sh
uv run --no-sync python wiki/theory/g1_tower/L3457_convex_reset_odd_index/evidence/main.py
```

These are author checks, not an independent verification. The default run
takes a few seconds for this finite collection on the development machine.
The `--quick` option runs the same finite checks. The driver writes no
success cache and returns a nonzero exit status on a failed check, including
under Python optimization.
