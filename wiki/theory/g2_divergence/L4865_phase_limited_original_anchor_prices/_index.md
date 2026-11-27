---
name: theory/g2_divergence/L4865_phase_limited_original_anchor_prices
title: "Original anchor prices on fixed expanding-phase histories"
desc: "Complete plus-two exits and conditional sublinear anchor prices retain every original prefix and expose the ineffective finite exceptions."
tags: []
sources: []
id: L4865
statement: |
  For actual positive pairs X=3^bY+2 with b>=3 and
  v2(Y)=2q+s, s in {0,1}, the first departure consists of q paired
  01/00 loops, then 1/1 if s=0 and 00/01 if s=1. It gives
  X'=3^aY'+(kappa-3^a)/2, with (a,kappa)=(b+q,7) or
  (b+q-1,1), respectively.
  Assume the imported theorem and fixed-phase budget of L4864. Fix an
  ordinary odd n>=3, h=(n-1)/2 and their actual clocks t+1,t.
  If their entire input prefix is in a fixed finite expanding-phase class
  with fixed connecting words, a=s_n(t+1)-s_h(t)>0, and
  c=T^t(h)-T^(t+1)(n)/3^a is in (0,1), then its first positive
  integer anchor M satisfies M<n for all sufficiently large original n,
  uniformly in the repeat counts. For each fixed q>=29 this also holds
  at the terminal centers of the complete guards
  1^r011000 U_q^k E C^u 111 1^s 001 1^v0 and
  1^r011000 U_q^k E C^u 111 1^s 0001 (01)^v[1 or 00],
  where r>=2, k,u,s,v>=0, E=000111110, C=110,
  U_q=EC^q0101000. The respective upper price exponents are 3/4
  and 21/40. Constants depend on the fixed words and are ineffective;
  no statement about all finite exceptions or unrestricted histories is made.
status: proved
tier: 0
depends_on: [L4859, L4860, L4864]
created: 2026-10-27T17:10:00Z
updated: 2026-10-27T17:16:24Z
---

# Original anchor prices on fixed expanding-phase histories

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4865_phase_limited_original_anchor_prices/_proof|_proof]]: Complete argument, hypotheses and limitations.

[[theory/g2_divergence/L4865_phase_limited_original_anchor_prices/evidence/_index|evidence/]]: Re-runnable exact finite checks, with their mathematical scope and limitations.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md)
establishes the stated implication at its explicit hypotheses. No independent
examination, formal verification or proof of L528 is claimed.

**Dependency roles.**
[[theory/g2_divergence/L4859_half_source_paid_anchors/_index|L4859]]
supplies positive rational clearing and anchor-height bounds.
[[theory/g2_divergence/L4860_half_source_return_mergers/_index|L4860]]
supplies the actual paired guards and return identities.
[[theory/g2_divergence/L4864_fixed_expanding_phase_budget/_index|L4864]]
supplies the original phase budget, conditional on its published imported input.

## Roadmap

The stated result is complete at author standing. The
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/integer_orbit_operations/variable_gap_returns|source-preserving sketch]] retains the separate original-price,
actual-occurrence and terminal obligations. Its hardest open supplier is not
claimed to be strictly weaker than L528.

## How to verify

Read the complete statement and [proof](_proof.md), including the controls
and the limits of its application.

From the repository root:

```sh
uv run --no-sync python -O wiki/theory/g2_divergence/L4865_phase_limited_original_anchor_prices/evidence/main.py
```

The [[theory/g2_divergence/L4865_phase_limited_original_anchor_prices/evidence/_index|evidence scope]] states the finite domains
and the infinite assertions that computation does not establish.
