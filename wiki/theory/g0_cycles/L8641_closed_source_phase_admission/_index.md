---
name: theory/g0_cycles/L8641_closed_source_phase_admission
desc: "Ordinary source phases exclude a continuing-loss family and impose an exact ternary cover on another crossing family."
id: "L8641"
statement: |
  For the native unit 3x+1 map, let B,O1,O2,T be the phases of the cyclic
  grammar R_s=(1^s,2,2), s=0,1,2. On an ordinary closed paired source the
  value at these phases is respectively 1 mod 9, 2 mod 27, 44 mod 81, 1 mod 3.
  Consequently, for an actual paired state Y=2^d X+L with d>=0,
  3^min(r_p,r_q) divides U=h_p*2^d-h_q-17L, where
  h=(73,101,143,103) and r=(2,3,4,1).
  For every m>=0 the crossing seed d=24m+8,
  L=(5*2^d-73)/17, phases O1,B, has exactly one integral inverse carry row
  and no second one; no pair with this state can occur on an ordinary
  closed paired source.
  For e=24m+3, m>=1, L=(3*2^e-143)/17, phases B,B, the necessary
  second-predecessor phase classes are the nine rows of the proof;
  their union covers 34 of the 81 m classes modulo 81, so the other 47
  classes cannot occur on such a source. No sufficiency or full source
  exclusion is asserted.
status: "proved"
depends_on: []
tier: 0
created: 2026-10-29T15:50:00Z
updated: 2026-10-29T16:13:43Z
---

# theory/g0_cycles/L8641_closed_source_phase_admission

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L8641_closed_source_phase_admission/_proof|_proof]]: Ordinary source phases exclude a continuing-loss family and impose an exact ternary cover on another crossing family.

[[theory/g0_cycles/L8641_closed_source_phase_admission/evidence/_index|evidence/]]: Exact replay of the stated finite scope of L8641.

***

**Standing.** Author-recorded proof, tier 0. The complete argument is in [_proof.md](_proof.md). No independent review or formal verification is claimed.

The [[research/g0_cycles/nonone_returns/source_ancestry/_index|source-conditioned ancestry argument]] states the target, the consumer and the remaining gap.

## How to verify

From the repository root:

```sh
uv run --no-sync python -O wiki/theory/g0_cycles/L8641_closed_source_phase_admission/evidence/main.py
```

The [[research/g0_cycles/nonone_returns/source_ancestry/evidence/_index|evidence account]] states the exact domain, arithmetic, runtime and limitations. Finite replays do not prove a uniform closed-source bound.

## Roadmap

The stated result is proved at author scope. The source-conditioned cumulative bound for arbitrary mixed returns remains open in the linked research argument.
