---
name: theory/g0_cycles/L1145_canonical_window_transfer
desc: "Canonical quarter-window runs are exact bounded integer parity cylinders, including their coupled adjacent-residue counts."
tags: []
sources: []
id: L1145
statement: |
  Let w have length N>=3, weight K>=1 and 2^N>3^K. Put B=2^(N-2)
  and let r_i be the canonical residues of its rotated rational
  shortcut points modulo 2^N. For 1<=k<=N, the condition
  r_0,...,r_(k-1)<B is equivalent to the existence of an integer
  0<=a<B whose first N parities are w, whose first k states are
  below B, and whose next k-1 parities repeat the first k-1.
  This a is unique. For v=w followed by w[:k-1], L=N+k-1,
  a_v=[-rho(v)3^(-wt(v))]_(2^L), and
  C_v=max(0,min_(0<=j<k) ceil((2^j B-rho(v[:j]))/3^wt(v[:j]))),
  the exact cylinder count is 1[a_v<C_v].
status: proved
tier: 0
depends_on: []
created: 2026-10-24T00:00:00Z
updated: 2026-10-24T18:50:08Z
---

# theory/g0_cycles/L1145_canonical_window_transfer

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L1145_canonical_window_transfer/_proof|_proof]]: Canonical quarter-window runs are exact bounded integer parity cylinders, including their coupled adjacent-residue counts.

[[theory/g0_cycles/L1145_canonical_window_transfer/evidence/_index|evidence/]]: Exact executable checks for L1145, with finite coverage and limitations.

***

**Standing.** Author-recorded proof, tier 0.
No independent mathematical review or Lean warrant is claimed.
The exact argument is in [_proof.md](_proof.md).



## Evidence

The checker compares cylinders with actual trajectories for N<=12 and recomputes all 2^25 starting integers for the seven retained (27,17) run counts, in bounded NumPy chunks. Full execution normally takes under a few minutes; --quick omits the large correlation computation and reports that omission.
Run from the repository root:

```sh
uv run --no-sync python wiki/theory/g0_cycles/L1145_canonical_window_transfer/evidence/main.py
```

## Roadmap

The proposition's proof is complete at author standing.
[[research/g0_cycles/phase_sensitive_cycle_counting/_index|The phase-sensitive cycle argument identifies the remaining
uniform exclusion problem and the scope of this result]].
