---
name: theory/g0_cycles/L1144_balanced_phase_split_certificates
desc: "Short-word phase transfers exclude primitive integer closure at (16,10) and (27,17), while retaining the full conductor."
tags: []
sources: []
id: L1144
statement: |
  For P_(n,k)(X)=sum_w X^rho(w), over binary words of length n and
  weight k, P_(n+1,k)(X)=P_(n,k)(X)+X^(2^n)P_(n,k-1)(X^3).
  If Q=2^n+3^k and rho is injective modulo Q on such short words,
  every length-2n weight-2k word whose numerator is divisible by Q
  is a square up to rotation. This applies at (n,k)=(8,5).
  At (N,K)=(27,17), every word has a (13,8)/(14,9) cyclic split,
  and the coupled short-polynomial transfer has no term of
  exponent zero modulo D=5077565. Consequently no primitive
  shortcut 3x+1 integer cycle has type (16,10) or (27,17).
status: proved
tier: 0
depends_on: []
created: 2026-10-24T00:00:00Z
updated: 2026-10-24T18:50:08Z
---

# theory/g0_cycles/L1144_balanced_phase_split_certificates

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L1144_balanced_phase_split_certificates/_proof|_proof]]: Short-word phase transfers exclude primitive integer closure at (16,10) and (27,17), while retaining the full conductor.

[[theory/g0_cycles/L1144_balanced_phase_split_certificates/evidence/_index|evidence/]]: Exact executable checks for L1144, with finite coverage and limitations.

***

**Standing.** Author-recorded proof, tier 0.
No independent mathematical review or Lean warrant is claimed.
The exact argument is in [_proof.md](_proof.md).



## Evidence

The checker regenerates the 56-term modular support, the coupled five-coefficient lift, and the literal positive, negative, multiplier-three and multiplier-five controls. Exact assets are small certificate data, not cached success. Runtime is normally seconds.
Run from the repository root:

```sh
uv run --no-sync python wiki/theory/g0_cycles/L1144_balanced_phase_split_certificates/evidence/main.py
```

## Roadmap

The proposition's proof is complete at author standing.
[[research/g0_cycles/phase_sensitive_cycle_counting/_index|The phase-sensitive cycle argument identifies the remaining
uniform exclusion problem and the scope of this result]].
