---
name: theory/g0_cycles/L8644_mixed_ancestry_packet_prices
desc: "Original-debt bounds pay repeated mixed inverse blocks and one unbounded-precision switch."
id: "L8644"
statement: |
  At the original B,B seed e=24m+3,m>=1,Q=2^e,L=(3Q-143)/17,
  let R1=122 and R2=1122. An ordinary native inverse path with left all
  twos and right N R1 blocks
  has N<=floor((e+5)/4). With right N R2 blocks it has N<=floor(e/6).
  With one R1 block followed backward by N R2 blocks it has
  N<=floor((e+3)/6). In all three cases no complete or partial final block
  can bring the debt to zero. For every N>=1 the switched packet's
  endpoint phase condition v3(160Q-749)>=4N+4 defines a nonempty m class,
  compatible with the same t=1 dyadic forward interface. On it
  v3(50Q-553)=6, whereas the new motif numerator
  -700(160Q-749)/27 has valuation at least 4N+1.
  Thus the price pays an unbounded precision refill from the original e;
  no arbitrary-switch or general-source cumulative price is asserted.
status: "proved"
depends_on: [L8641, L8643]
tier: 0
created: 2026-10-29T15:50:00Z
updated: 2026-10-29T16:13:43Z
---

# theory/g0_cycles/L8644_mixed_ancestry_packet_prices

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L8644_mixed_ancestry_packet_prices/_proof|_proof]]: Original-debt bounds pay repeated mixed inverse blocks and one unbounded-precision switch.

[[theory/g0_cycles/L8644_mixed_ancestry_packet_prices/evidence/_index|evidence/]]: Exact replay of the stated finite scope of L8644.

***

**Standing.** Author-recorded proof, tier 0. The complete argument is in [_proof.md](_proof.md). No independent review or formal verification is claimed.

The [[research/g0_cycles/nonone_returns/source_ancestry/_index|source-conditioned ancestry argument]] states the target, the consumer and the remaining gap.

**Dependency roles.** [[theory/g0_cycles/L8641_closed_source_phase_admission/_index|L8641]] supplies the ordinary phase admission conditions; [[theory/g0_cycles/L8643_unbounded_mixed_ordinary_pasts/_index|L8643]] supplies the simultaneous finite ordinary lifts.

## How to verify

From the repository root:

```sh
uv run --no-sync python -O wiki/theory/g0_cycles/L8644_mixed_ancestry_packet_prices/evidence/main.py
```

The [[research/g0_cycles/nonone_returns/source_ancestry/evidence/_index|evidence account]] states the exact domain, arithmetic, runtime and limitations. Finite replays do not prove a uniform closed-source bound.

## Roadmap

The stated result is proved at author scope. The source-conditioned cumulative bound for arbitrary mixed returns remains open in the linked research argument.
