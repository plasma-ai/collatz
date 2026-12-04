---
name: theory/models_computation/source_elimination/L10038_compact_return_rank_growth
desc: "Exact growing compact returns, finite original witnesses, and a nonexact periodic bound."
tags: []
sources: []
id: "L10038"
statement: "For the native 3x+1 shortcut, a positive integer pair z=3x+2 whose source has word W_h=EEE O^h E O EEEE, h>=3, has donor word E O EEEE O^(h-3) EEE OOO and returns without meeting to z'=3x'+2, where x'=a_h*(x+8)-1/64 and a_h=3^(h+1)/2^(h+9). If v2(x)=3 and v3(x/8+1)=0, then an odd endpoint has rho(x')=(3^(h-1)/2^(h+4))*rho(x)+7/16; an endpoint with v2(x')=3 has rho(x')=a_h*rho(x)+511/512. The retained L5511 originals realize these growing returns and two twelve-return sequences with no formal power-donor merger through their displayed endpoints. If an L5511 source has o_64=41,C_64=-9110606816232261355 and subsequently follows m copies of W_h for a fixed h>=13, then m<3*(1.1*10^9)*log(3)*log(A), using Yu (1999), Theorem 1. The fixed-h13 witness exits its periodic shadow at333 and meets an originally affordable power donor with d37 at403. These are local and finite statements, not a whole-bank nonpayment theorem or universal exit coverage."
status: proved
tier: 0
depends_on: ["L5511"]
created: "2026-10-29T17:30:00Z"
updated: 2026-10-29T17:43:18Z
---

# theory/models_computation/source_elimination/L10038_compact_return_rank_growth

[[theory/models_computation/source_elimination/_index|..]]

[[theory/models_computation/source_elimination/L10038_compact_return_rank_growth/_proof|_proof]]: Exact growing compact returns, finite original witnesses, and a nonexact periodic bound.

***

For the native 3x+1 shortcut, a positive integer pair z=3x+2 whose source has word W_h=EEE O^h E O EEEE, h>=3, has donor word E O EEEE O^(h-3) EEE OOO and returns without meeting to z'=3x'+2, where x'=a_h*(x+8)-1/64 and a_h=3^(h+1)/2^(h+9). If v2(x)=3 and v3(x/8+1)=0, then an odd endpoint has rho(x')=(3^(h-1)/2^(h+4))*rho(x)+7/16; an endpoint with v2(x')=3 has rho(x')=a_h*rho(x)+511/512. The retained L5511 originals realize these growing returns and two twelve-return sequences with no formal power-donor merger through their displayed endpoints. If an L5511 source has o_64=41,C_64=-9110606816232261355 and subsequently follows m copies of W_h for a fixed h>=13, then m<3*(1.1*10^9)*log(3)*log(A), using Yu (1999), Theorem 1. The fixed-h13 witness exits its periodic shadow at333 and meets an originally affordable power donor with d37 at403. These are local and finite statements, not a whole-bank nonpayment theorem or universal exit coverage.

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
