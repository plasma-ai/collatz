---
name: research/models_computation/survival_sturmian_cocycle_l47/doors/hikawa_conventions/evidence
desc: |
  Exact finite checks of the strict-prefix dictionary, rotation witness,
  weight-to-crossing bijection, boundary counts, and crossing-tail identities.
  Full mode enumerates through length 14 and builds the DP through 320.
tags: []
sources: []
created: 2026-09-15T07:11:15Z
updated: 2026-09-15T07:11:15Z
---

# research/models_computation/survival_sturmian_cocycle_l47/doors/hikawa_conventions/evidence

[[research/models_computation/survival_sturmian_cocycle_l47/doors/hikawa_conventions/_index|..]]

[[research/models_computation/survival_sturmian_cocycle_l47/doors/hikawa_conventions/evidence/main.py|main.py]]: ...

***

Run from the repository root:

```sh
uv run --no-sync python collatz/research/models_computation/survival_sturmian_cocycle_l47/doors/hikawa_conventions/evidence/main.py
```

Expected runtime is seconds. Default mode checks all binary words through
length 14 against a direct length/weight DP, all positive-endpoint minimum
rotations through length 12, and the full joint DP through length 320.
The complete set-level crossing bijection is tested for weights 1 through 7;
complete weight totals and their boundary identities are checked through
weight 200. The finite tail identity is checked for every $1\le k<319$ with
terminal remainder retained at length 319. All arithmetic is exact.

`--quick` uses enumeration length 10, rotation length 9, and DP length 80.
Failure exits nonzero, including under Python optimization. No files are
downloaded or emitted. The checker includes the two surviving rotations of
1110, the empty-word exception, the boundary seed, and explicit small counts.

The [universal transfer argument](../weight_length_transfer.md) carries the
asymptotic implications. These finite checks do not establish the ballot
conjecture, a source version, page-image fidelity, or independent standing.
