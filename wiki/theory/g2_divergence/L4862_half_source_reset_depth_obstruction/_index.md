---
name: theory/g2_divergence/L4862_half_source_reset_depth_obstruction
title: Unbounded output depth after an originally paid unit reset
desc: Positive convergent originals keep full input depth fifteen and a long forward floor while their fixed half-sources have unbounded depth.
tags: []
sources: []
id: L4862
statement: |
  Let T be the positive shortcut map and D_n(t)=sup_(s>=0)
  (3v2(T^(t+s)(n)+1)-2s). For every q>=2 there are arbitrarily
  large positive ordinary odd n, with fixed h=(n-1)/2, such that
  T^11(n)=x, T^10(h)=x+1, D_n(0)=15, and D_h(0)>=9q-33.
  The actual n orbit stays at least n through time 11+3q, and n
  converges. Thus no uniform bound on D_h(0) follows from D_n(0),
  the paid reset anchor M=1 and an arbitrarily long displayed
  forward floor. This does not refute eventual sourcewise H2
  transport or a conclusion using full component minimality.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T14:20:00Z
updated: 2026-10-27T14:42:01Z
---

# Unbounded output depth after an originally paid unit reset

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4862_half_source_reset_depth_obstruction/_proof|_proof]]: Complete argument, hypotheses and limitations of the claim.

[[theory/g2_divergence/L4862_half_source_reset_depth_obstruction/evidence/_index|evidence/]]: Exact arithmetic checks and their finite mathematical scope.

***

**Standing.** Author-recorded, tier 0. The complete
[proof](_proof.md) establishes the stated conditional result or obstruction.
No independent examination, formal verification or whole-L528 proof is claimed.



## Roadmap

The [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/integer_orbit_operations/variable_gap_returns|actual-return sketch]] explains the
role of this result and retains the source-wide occurrence and terminal gaps.
The stated result is complete at author standing; it does not supply a
return sequence on an arbitrary hypothetical divergent H2 original.

## How to verify

From the repository root:

```sh
uv run --no-sync python -O wiki/theory/g2_divergence/L4862_half_source_reset_depth_obstruction/evidence/main.py
```

The [[theory/g2_divergence/L4862_half_source_reset_depth_obstruction/evidence/_index|evidence scope]] separates
exact finite checks from the universal deductions in the written proof.
