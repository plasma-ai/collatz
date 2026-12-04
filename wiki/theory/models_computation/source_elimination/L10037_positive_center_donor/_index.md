---
name: theory/models_computation/source_elimination/L10037_positive_center_donor
desc: "A cheaper canonical head above the raw original and its exact positive terminal."
tags: []
sources: []
id: "L10037"
statement: "Let j>=0 be an integer, A=121033243190+125524238436*j, N=3(A-2)/2, M=N+36, n=(2^M+17*2^30)/3^23-5 and R=n+1. For the native shortcut T, m=n+2 has a=v3(m+1)>=1 and positive canonical head Q-1, where Q=(R+2)*(2/3)^a<R. Its native terminal is T^M(m)=3^B+1 with B=M/2-7=N/2+11, reached from Q-1 at clock M+a, and 3^B+1<R. With H=(A-42)/4, the trajectories of 3^A-10 and 3^B+1 do not meet at any pair of relative clocks t,s in [0,H]. This does not exclude earlier entrance meetings or longer clocks."
status: proved
tier: 0
depends_on: ["L5511"]
created: "2026-10-29T17:30:00Z"
updated: 2026-10-29T17:43:18Z
---

# theory/models_computation/source_elimination/L10037_positive_center_donor

[[theory/models_computation/source_elimination/_index|..]]

[[theory/models_computation/source_elimination/L10037_positive_center_donor/_proof|_proof]]: A cheaper canonical head above the raw original and its exact positive terminal.

***

Let j>=0 be an integer, A=121033243190+125524238436*j, N=3(A-2)/2, M=N+36, n=(2^M+17*2^30)/3^23-5 and R=n+1. For the native shortcut T, m=n+2 has a=v3(m+1)>=1 and positive canonical head Q-1, where Q=(R+2)*(2/3)^a<R. Its native terminal is T^M(m)=3^B+1 with B=M/2-7=N/2+11, reached from Q-1 at clock M+a, and 3^B+1<R. With H=(A-42)/4, the trajectories of 3^A-10 and 3^B+1 do not meet at any pair of relative clocks t,s in [0,H]. This does not exclude earlier entrance meetings or longer clocks.

The [_proof](_proof.md) gives the argument. Standing is author-recorded,
tier0; no independent review or kernel construction is claimed.

**Dependency role.** [[theory/models_computation/source_elimination/L5511_terminal_companion_switch/_index|L5511 supplies the positive original family and its native terminal entrance]].

**Research use.** [[research/models_computation/recursive_source_guards/changing_centers/continuation/coupling/compact_returns/_index|Compact returns and exact separation]]
keeps the full original-price coverage problem and the remaining gaps.

## How to verify

Read the proof and run from the repository root:

```sh
uv run --no-sync python wiki/research/models_computation/recursive_source_guards/changing_centers/continuation/coupling/compact_returns/evidence/main.py
```

[[research/models_computation/recursive_source_guards/changing_centers/continuation/coupling/compact_returns/evidence/_index|The evidence contract]] states the finite scope,
arithmetic model, inputs and limitations.

## Roadmap

The stated local result is closed at author scope. Universal original-price
payment remains open in the linked research sketch.
