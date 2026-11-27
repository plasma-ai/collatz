---
name: theory/g0_cycles/L8619_bounded_clock_periodicity
desc: "A bounded synchronous odd-count discrepancy with a contracting periodic source forces eventual ordinary periodicity at the same count slope."
tags: []
sources: []
id: L8619
statement: |
  Let T(n)=(3n+1)/2 for odd n and T(n)=n/2 for even n. Let X be a positive periodic T-orbit of period A with K odd steps and mu=3^K/2^A<1. Let Y be a positive integer T-orbit. If c_t=N_Y(0,t)-N_X(0,t) has finite oscillation B, then, with H=3^(K+B), Y_t <= H mu^floor(t/A) Y_0 + HA/(2(1-mu)) for every t>=0. The orbit Y is eventually periodic; its primitive counts satisfy (Kprime,Aprime)=lambda(K,A), where lambda is a positive integer multiple of 1/gcd(K,A). If A<2K, its limit cycle is nontrivial.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T07:00:00Z
updated: 2026-10-28T07:23:11Z
---

# theory/g0_cycles/L8619_bounded_clock_periodicity

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L8619_bounded_clock_periodicity/_proof|_proof]]: A bounded synchronous odd-count discrepancy with a contracting periodic source forces eventual ordinary periodicity at the same count slope.

[[theory/g0_cycles/L8619_bounded_clock_periodicity/evidence/_index|evidence/]]: Exact author checks for L8619, with its finite scope separated from the uniform question.

***

**Standing.** Author-recorded proof, tier 0. The bound retains the initial
value. It is a conditional consumer, not a construction of a bounded-clock
target. The [[research/g0_cycles/nonone_returns/clock_consumers|clock and lap-ratio account]]
states the additional strictness and minimal-rank obligations.

The proof is in [_proof.md](_proof.md). Integrality is used when boundedness
is converted to a finite state set. On a fixed rational lattice the same
estimate gives a rational limit cycle; ordinary minimality does not apply.

## How to verify

Read the proof. The evidence entry point replays the related rational
clock and next-event fixtures; finite checks do not prove the bound.

```sh
uv run --no-sync python -O wiki/theory/g0_cycles/L8619_bounded_clock_periodicity/evidence/main.py
```

## Roadmap

The conditional theorem is complete at author standing. Constructing a
strict ordinary target with bounded clock and controlled primitive lap
ratio remains open in the linked research account.
