---
name: theory/g0_cycles/L1142_shortcut_carry_automaton
desc: "A local carry recurrence reads the bits of a rational shortcut cycle and vanishes exactly at bounded nonnegative integer closure."
tags: []
sources: []
id: L1142
statement: |
  Let w be a cyclic binary word of length N, weight K>=1, and
  D=2^N-3^K>0. Let x_i=rho(rot_i w)/D, and let
  (Lz)_i=2z_(i+1)-3^(w_i)z_i. Starting c^(0)=w, set
  c_i^(h+1)=(c_i^(h)+3^(w_i)[c_i^(h)]_2
                -2[c_(i+1)^(h)]_2)/2.
  Then c^(h)=(w-L a^(h))/2^h, where a_i^(h)=x_i mod 2^h
  is the least residue. Even sites lie in {-1,0}, odd sites in
  {-1,0,1,2}, and [c_i^(h)]_2 is bit h of x_i.
  The vector c^(h) vanishes exactly when every x_i is an integer
  in [0,2^h); c^(N) is the canonical carry vector modulo 2^N.
status: proved
tier: 0
depends_on: []
created: 2026-10-24T00:00:00Z
updated: 2026-10-24T18:50:08Z
---

# theory/g0_cycles/L1142_shortcut_carry_automaton

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L1142_shortcut_carry_automaton/_proof|_proof]]: A local carry recurrence reads the bits of a rational shortcut cycle and vanishes exactly at bounded nonnegative integer closure.

[[theory/g0_cycles/L1142_shortcut_carry_automaton/evidence/_index|evidence/]]: Exact executable checks for L1142, with finite coverage and limitations.

***

**Standing.** Author-recorded proof, tier 0.
No independent mathematical review or Lean warrant is claimed.
The exact argument is in [_proof.md](_proof.md).

The automaton is an exact representation of integrality; it supplies no exclusion of primitive zero-carry words.

## Evidence

The checker covers every positive-conductor word with K>=1 and N<=12, checking every level through N+1. The universal statement rests on the displayed proof, not this finite domain. Runtime is normally seconds.
Run from the repository root:

```sh
uv run --no-sync python wiki/theory/g0_cycles/L1142_shortcut_carry_automaton/evidence/main.py
```

## Roadmap

The proposition's proof is complete at author standing.
[[research/g0_cycles/phase_sensitive_cycle_counting/_index|The phase-sensitive cycle argument identifies the remaining
uniform exclusion problem and the scope of this result]].
