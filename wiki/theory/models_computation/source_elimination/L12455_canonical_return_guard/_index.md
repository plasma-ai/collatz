---
name: theory/models_computation/source_elimination/L12455_canonical_return_guard
title: "A priced ordinary guard after the canonical cycle return"
desc: "A unique deep ternary class pays after the canonical return; complete fixed-source lift cutoffs retain the distinction between an inhabited guard and pointwise selection."
tags: []
sources: []
id: L12455
statement: >-
  For every ordinary packet parameter j of L12433, let H=64(2^N-1)/81, r0=774840977 and q0=1549681954. Then H is canonical and exceeds the original rank R. There is exactly one residue class of j modulo 3^(q0-20) for which 3^q0 divides 2^r0(H-1)+1. Every nonnegative ordinary member of this class has a positive even native endpoint Qraw=2^q0[2^r0(H-1)+1]/3^q0<R. If v=v3(Qraw) and Q=(2/3)^v Qraw, then Q is canonical, Q<R and T^34(R-1)=T^(2324522935+v)(Q-1). This is an inhabited ordinary guard, not a selector for a prescribed parameter.
status: proved
tier: 0
depends_on: [L12433, L12446]
created: 2026-10-30T05:40:00Z
updated: 2026-10-30T05:56:15Z
---

# A priced ordinary guard after the canonical cycle return

[[theory/models_computation/source_elimination/_index|..]]

[[theory/models_computation/source_elimination/L12455_canonical_return_guard/_proof|_proof]]: A unique deep ternary class pays after the canonical return; complete fixed-source lift cutoffs retain the distinction between an inhabited guard and pointwise selection.

[[theory/models_computation/source_elimination/L12455_canonical_return_guard/evidence/_index|evidence/]]: Replays the numerical donor family, 204 cycle-return mergers, four half-return words, all-clock one-wait cutoffs on five specified sources, finite prefixes of the positive guard, and the complete u=4 coupled-clock cutoffs at the unchanged source. The billion-trit guard is proved by an exact finite-level isometry, not materialized or inferred from its short prefixes.

***

## Standing and scope

Author-recorded proof, tier 0. No independent adversarial review or formal
verification is claimed. The prescribed-source selector and the full
Collatz conjecture remain open.

**Dependency roles.** [[theory/models_computation/source_elimination/L12433_exit_coalescence_payer/_index|L12433]] supplies the original packet and its low-cut clock. The return, guard isometry, full price and normalization are derived in the proof. [[theory/models_computation/source_elimination/L12446_coupled_wait_geometry/_index|L12446 supplies the safe total-clock bound and the contracting exponent coordinate]] for the supporting coupled-clock exclusion. Its necessary price is derived directly, consistently with L12447.

## Roadmap

The stated proposition has no open proof obligation. The
[[research/models_computation/exact_invariants_and_burst_ranks/source_elimination/carry_and_clock_selection|carry and clock selection argument]]
places it in the complete merger sketch and states the ordinary input
still missing from that sketch.

## How to verify

Read the [proof](_proof.md) and run from the repository root:

```sh
uv run --no-sync python -O wiki/theory/models_computation/source_elimination/L12455_canonical_return_guard/evidence/main.py
```

Replays the numerical donor family, 204 cycle-return mergers, four half-return words, all-clock one-wait cutoffs on five specified sources, finite prefixes of the positive guard, and the complete u=4 coupled-clock cutoffs at the unchanged source. The billion-trit guard is proved by an exact finite-level isometry, not materialized or inferred from its short prefixes. A successful run confers no independent verification tier.
