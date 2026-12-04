---
name: theory/models_computation/L12008_joint_initial_odd_obstruction
title: "An incoming odd-count obstruction at initial odd prefixes"
desc: "A native ternary shadow excludes every bounded incoming odd count at the actual initial odd prefixes; growing merger searches remain open."
tags: []
sources: []
id: "L12008"
statement: "Let D>=1 and n>1 be a positive integer with n=1 modulo 3^D. If its first j>=1 shortcut steps are odd, every actual halted incoming word from a positive a<n to T^j(n) has more than D+j odd letters, regardless of its total length. At j=0 every such word has more than D odd letters. Consequently no fixed finite table of literal earlier-source mergers covers all ternary units. Moreover n=258280327 has no smaller unit head with at most 18 odd letters to any of its first four endpoints j=0,1,2,3, as certified by the exhaustive all-length cutoff in the proof."
status: proved
tier: 0
depends_on: []
created: "2026-10-29T00:00:00Z"
updated: 2026-10-29T07:25:08Z
---

# An incoming odd-count obstruction at initial odd prefixes

[[theory/models_computation/_index|..]]

[[theory/models_computation/L12008_joint_initial_odd_obstruction/_proof|_proof]]: A native ternary shadow excludes every bounded incoming odd count at the actual initial odd prefixes; growing merger searches remain open.

***

**Statement.** Let D>=1 and n>1 be a positive integer with n=1 modulo 3^D. If its first j>=1 shortcut steps are odd, every actual halted incoming word from a positive a<n to T^j(n) has more than D+j odd letters, regardless of its total length. At j=0 every such word has more than D odd letters. Consequently no fixed finite table of literal earlier-source mergers covers all ternary units. Moreover n=258280327 has no smaller unit head with at most 18 odd letters to any of its first four endpoints j=0,1,2,3, as certified by the exhaustive all-length cutoff in the proof.

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) and exact
finite checks have no independent examination or Lean verification.
No global payment or proof of the Collatz conjecture is asserted.

**How to verify.** Read the proof and run from the repository root:

```sh
uv run --no-sync python wiki/research/models_computation/nonlinear_divisibility_reserves/source_ordered/evidence/main.py
```

The default check includes the complete declared finite base; `--quick`
omits that base and is not evidence for its coverage. Infinite conclusions
use the written arguments. All checks remain active under `python -O`.

## Roadmap

The stated result is closed at author standing. The
[[research/models_computation/nonlinear_divisibility_reserves/source_ordered/_index|source-ordered research sketch]]
retains the unbounded coverage, compatible payment and separate block gaps.
