---
name: theory/models_computation/L12016_power_family_retracing
title: "Power-family descent and infinite loop retracing"
desc: "Two original-clock descent domains and a uniform one-return cost coexist with unbounded second-run retracing failures."
tags: []
sources: []
id: "L12016"
statement: "For halted shortcut T and n=2*3^D+1 with integer D>=1 and D=1 mod 4, D=1 mod 16 descends by word 1110100 in seven steps and D=9 mod 32 by 11101010 in eight. Put z=T^4(n), K=v2(z+1), E=3^K(z+1)/2^K-1, b=v2(E), h=bitlen(n). Then 4+K+b<=3h+6<=2h^2. For each K>=2 the exponent progression 81^R=2^(K+3)v_0-31 mod 2^(K+5), D=4R-3>0, v_0=1 for odd K and 3 for even K, is nonempty and has this exact K, b=1, and B(E/2)=z>n for the one-loop head B of L12012; no B-head below n occurs through time K+5. Later endpoints and other incoming heads are not excluded."
status: proved
tier: 0
depends_on: [L12009, L12012]
created: "2026-10-29T00:00:00Z"
updated: 2026-10-29T11:15:59Z
---

# Power-family descent and infinite loop retracing

[[theory/models_computation/_index|..]]

[[theory/models_computation/L12016_power_family_retracing/_proof|_proof]]: Exact binary guards, source-height bounds and a same-exponent construction prove the stated domains.

***

**Statement.** For halted shortcut T and n=2*3^D+1 with integer D>=1 and D=1 mod 4, D=1 mod 16 descends by word 1110100 in seven steps and D=9 mod 32 by 11101010 in eight. Put z=T^4(n), K=v2(z+1), E=3^K(z+1)/2^K-1, b=v2(E), h=bitlen(n). Then 4+K+b<=3h+6<=2h^2. For each K>=2 the exponent progression 81^R=2^(K+3)v_0-31 mod 2^(K+5), D=4R-3>0, v_0=1 for odd K and 3 for even K, is nonempty and has this exact K, b=1, and B(E/2)=z>n for the one-loop head B of L12012; no B-head below n occurs through time K+5. Later endpoints and other incoming heads are not excluded.

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) supplies the
infinite domains and exact original-clock bound; no independent review or
Lean check is claimed.

**Dependency roles.** [[theory/models_computation/L12009_incoming_odd_root_coordinates/_index|L12009 defines the actual unit root A]].
[[theory/models_computation/L12012_growing_loop_heads/_index|L12012 defines the nonlinear one-loop head B]].
The claim excludes only the stated early payment, not growing compatible coverage.

**How to verify.** From the repository root, run the shared exact replay:

```sh
uv run --no-sync python wiki/research/models_computation/nonlinear_divisibility_reserves/source_ordered/continuation_accounting/evidence/main.py
```

Its full and quick modes have the same finite scope, under one minute,
with Python integers and Fraction; checks survive python -O. The
[research account](../../../research/models_computation/nonlinear_divisibility_reserves/source_ordered/continuation_accounting/original_clock.md) keeps the
literal later repairs and the remaining all-input gap.

## Roadmap

The stated partial result is closed at author standing. Uniform aggregate
cost and smaller-original-source coverage through unbounded later
interleavings remain open; this result is not a global rank.
