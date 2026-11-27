---
name: theory/g0_cycles/L1147_two_adic_tail_identity
desc: "The negative integer cone forces the two natural dyadic and ternary residues of every shortcut word to have identical normalized tails."
tags: []
sources: []
id: L1147
statement: |
  Let w be any binary word of length N>=1 and weight K>=1,
  M=2^N, Y=3^K, D=M-Y and rho its shortcut numerator.
  Set r=[-rho Y^(-1)]_M and s=[rho M^(-1)]_Y.
  Then rho=M s-Y r. For x=rho/D, consequently
  (x-r)/M=(x-s)/Y=(s-r)/D. Both signs of D are allowed.
status: proved
tier: 0
depends_on: []
created: 2026-10-24T00:00:00Z
updated: 2026-10-24T18:50:08Z
---

# theory/g0_cycles/L1147_two_adic_tail_identity

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L1147_two_adic_tail_identity/_proof|_proof]]: The negative integer cone forces the two natural dyadic and ternary residues of every shortcut word to have identical normalized tails.

[[theory/g0_cycles/L1147_two_adic_tail_identity/evidence/_index|evidence/]]: Exact executable checks for L1147, with finite coverage and limitations.

***

**Standing.** Author-recorded proof, tier 0.
No independent mathematical review or Lean warrant is claimed.
The exact argument is in [_proof.md](_proof.md).



## Evidence

The checker covers all 8178 nonzero binary words through N=12, replaying each negative-integer branch sequence and the exact residue identity. Runtime is normally seconds.
Run from the repository root:

```sh
uv run --no-sync python wiki/theory/g0_cycles/L1147_two_adic_tail_identity/evidence/main.py
```

## Roadmap

The proposition's proof is complete at author standing.
[[research/g0_cycles/phase_sensitive_cycle_counting/_index|The phase-sensitive cycle argument identifies the remaining
uniform exclusion problem and the scope of this result]].
