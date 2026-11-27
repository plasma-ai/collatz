---
name: theory/g1_tower/L3608_toll_record_dictionary/evidence
desc: Exact finite toll, maximal-record, structural-visibility and shifted-reset checks on retained positive-integer controls.
tags: []
sources: []
created: 2026-10-27T00:51:48Z
updated: 2026-10-27T00:51:48Z
---

# theory/g1_tower/L3608_toll_record_dictionary/evidence

[[theory/g1_tower/L3608_toll_record_dictionary/_index|..]]

[[theory/g1_tower/L3608_toll_record_dictionary/evidence/main.py|main.py]]: ...

***

Run from the repository root:

```sh
uv run --no-sync python wiki/theory/g1_tower/L3608_toll_record_dictionary/evidence/main.py
```

The default is the complete deterministic check, normally a few seconds.
It uses Python integer and Fraction arithmetic and the repository Checker.
The depth-512 fixture is reconstructed by the tracked evidence in
`wiki/research/spine_potential/g1_tower_kill_l527/gap_energy/evidence/main.py`,
which verifies its complete positive orbit and global pd anchors. The CRT
integer is constructed from the congruences in this entry point and its
complete terminating orbit is checked too.

Coverage is 9600 identities at deterministic sampled finite prefixes,
45 complete adjacent pd stretches with nonzero intervening odd count,
all 19 designated records from the deep fixture, the two unreduced
structural records of the L3601 family, and the reset-index calculation
used by L3607. The small orbit from 36 checks that a segment can fail to
be an exact endpoint record. A scalar example checks that the reset
identity is compatible with genuine descent. The shared research controls
also check the repeated odd part on seed 83 and the first three stages of
the formal H1 word whose original real series converges while its proposed
moving-tail zero-block bound fails.

All failures raise or make Checker return nonzero, including under
`python -O`. No randomness enters the retained controls; the additional
sample uses a fixed generator seed. The program writes no result files.
These are finite checks; the universal statements are the written proofs.
