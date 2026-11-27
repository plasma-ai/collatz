---
name: theory/g1_tower/L10768_floor_safe_prefix_strip_obstruction
desc: |
  All independently selectable floor-safe prefix strips fail at sufficiently large native depth.
tags: []
sources: []
id: L10768
statement: |
  Let d>=65536, h>=1, Q=3^d, N>=t>=1, rho=N/t and B=floor(rho)-h>=0. There is no positive integer toll +1 cycle whose prefixes, after a rotation, are a_i=ceil(rho*i)+e_i with e_0=e_t=0 and 0<=e_i<=B. More generally, for a positive rational toll +1 cycle put W=span(a_i-rho*i), epsilon=N-t*log2(Q) and R=max(m_i)/min(m_i). Then |log2(R)-W|<=epsilon and R<=2^(2W). Every native integer cycle with d>=2048 therefore has W>d^2/(1440 ln(2) ln(d)).
status: proved
tier: 0
depends_on: [L10762, L10767]
created: 2026-10-28T21:43:06Z
updated: 2026-10-28T21:43:06Z
---

# theory/g1_tower/L10768_floor_safe_prefix_strip_obstruction

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L10768_floor_safe_prefix_strip_obstruction/_proof|_proof]]: Author proof of L10768, with integrality and control scope explicit.

***

## Statement

Let d>=65536, h>=1, Q=3^d, N>=t>=1, rho=N/t and B=floor(rho)-h>=0. There is no positive integer toll +1 cycle whose prefixes, after a rotation, are a_i=ceil(rho*i)+e_i with e_0=e_t=0 and 0<=e_i<=B. More generally, for a positive rational toll +1 cycle put W=span(a_i-rho*i), epsilon=N-t*log2(Q) and R=max(m_i)/min(m_i). Then |log2(R)-W|<=epsilon and R<=2^(2W). Every native integer cycle with d>=2048 therefore has W>d^2/(1440 ln(2) ln(d)).

This excludes the maximal strip that preserves the floor under independent prefix choices. The replacement must coordinate changes over long intervals to obtain superlinear discrepancy.

**Dependency roles.** [[theory/g1_tower/L10762_unit_toll_exact_closure/_index|L10762 supplies rotated rational periodic numerators]]; [[theory/g1_tower/L10767_integer_cycle_bank_spread/_index|L10767 supplies the integer lower bound on logarithmic bank spread]].

**Standing.** Proved, tier 0: an author-recorded argument, with deterministic exact counterexample checks. No independent whole-statement examination or Lean verification is claimed.

**How to verify.** Read [_proof.md](_proof.md), then run from the repository root `uv run --no-sync python wiki/research/spine_potential/g1_tower_kill_l527/periodic_structure/evidence/main.py`. The shared evidence page states its finite coverage; the computations do not certify the all-parameter theorem.

## Roadmap

The stated proof has no remaining mathematical gap. [[research/spine_potential/g1_tower_kill_l527/periodic_structure/_index|The periodic-construction sketch]] records the broader open supplier and the exact scope of this result.
