---
name: theory/g1_tower/L3726_independent_block_character_norms/evidence
desc: Ordinary integer prefixes reconstruct prime-valuation matrices, exact ranks, nonzero minors and deep-return coprimality witnesses.
tags: []
sources: []
created: 2026-10-27T20:08:25Z
updated: 2026-10-27T20:08:25Z
---

# theory/g1_tower/L3726_independent_block_character_norms/evidence

[[theory/g1_tower/L3726_independent_block_character_norms/_index|..]]

[[theory/g1_tower/L3726_independent_block_character_norms/evidence/main.py|main.py]]: ...

***

From the repository root run:

```sh
uv run --no-sync python wiki/theory/g1_tower/L3726_independent_block_character_norms/evidence/main.py
```

Allow ten seconds, one thread and 1 GiB. Default and `--quick` have
identical coverage. The driver writes no files and uses
`tools.Checker`, active under `python -O`.

For every retained source and cut, the driver reconstructs the
integer orbit, parity-block starts, positive marks and rational
generators. It verifies primality of every coordinate prime and
complete factorization of every generator. Rational Gaussian
elimination computes rank and each retained minor. Every listed
relation is checked against the whole valuation matrix.

The nine source cuts include the two full-rank source-65535 examples
with determinants 1 and -1, and deficient source-9 and source-27
examples. The symbolic family is checked at every odd d from 3
through 63: its whole parity word, all three marks, coprimality and
nonbranch prime factors. The [proof](../_proof.md) establishes the
infinite family and equality at all polynomial degrees; these finite
rank checks do not replace that proof or provide independent review.
