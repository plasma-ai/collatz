---
name: theory/g0_cycles/shifted_gcd/L10122_common_coast_binary_exclusions/evidence
title: "Evidence"
desc: "Exact mechanical-word defects, two-run identities and exponential-tail constants."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T13:49:34Z
---

# Evidence

[[theory/g0_cycles/shifted_gcd/L10122_common_coast_binary_exclusions/_index|..]]

[[theory/g0_cycles/shifted_gcd/L10122_common_coast_binary_exclusions/evidence/main.py|main.py]]: ...

***

Run `uv run --no-sync python wiki/theory/g0_cycles/shifted_gcd/L10122_common_coast_binary_exclusions/evidence/main.py`
from the repository root. Both modes run the full finite checks, in a few
seconds, using standard-library integer arithmetic and the repository Checker.
No files are written.

Coverage: all 1965 coprime-count mechanical words through length 80;
commutators at five explicit coast pairs; two-run gcd identities at
(r,n)=(3,2),(4,3),(5,9),(7,12),(500,1001); and every exact base and
ratio comparison used in the qualified tails. The script also retains
the coprime-count nonmechanical word 00011 with gcd seven. The written
proof, with its explicit L328 qualification, supplies arbitrary length.
