---
name: theory/g0_cycles/L8643_unbounded_mixed_ordinary_pasts
desc: "Ordinary finite ancestry can have unbounded mixed debt decrease while retaining the same forward first-one interface."
id: "L8643"
statement: |
  For every N>=1 there are m>=1 and a positive ordinary pair at the
  B,B crossing seed e=24m+3,L=(3*2^e-143)/17 having a native paired past
  of 3N left twos and N right R1=122 blocks, with backward debt decrease N.
  The compulsory endpoint phase condition is exactly
  v3(50*2^e-553)>=3N+r_N, with r_N=1 for odd N and 2 for even N;
  it defines one class modulo 3^(3N+r_N-2). These classes meet m=70 mod 128.
  On that intersection one same positive ordinary height v can satisfy
  the surviving t=1 first-one interface of L8639 and this finite past.
  Thus neither finite local incompatibility nor a constant absolute bound
  on ordinary finite backward debt decrease holds. The explicit joint
  witness m326,v211545 has the four pre-seed rows and asynchronous
  forward cuts detailed in the proof. No ordinary closed source is constructed.
status: "proved"
depends_on: [L8641, L8639]
tier: 0
created: 2026-10-29T15:50:00Z
updated: 2026-10-29T16:13:43Z
---

# theory/g0_cycles/L8643_unbounded_mixed_ordinary_pasts

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L8643_unbounded_mixed_ordinary_pasts/_proof|_proof]]: Ordinary finite ancestry can have unbounded mixed debt decrease while retaining the same forward first-one interface.

[[theory/g0_cycles/L8643_unbounded_mixed_ordinary_pasts/evidence/_index|evidence/]]: Exact replay of the stated finite scope of L8643.

***

**Standing.** Author-recorded proof, tier 0. The complete argument is in [_proof.md](_proof.md). No independent review or formal verification is claimed.

The [[research/g0_cycles/nonone_returns/source_ancestry/_index|source-conditioned ancestry argument]] states the target, the consumer and the remaining gap.

**Dependency roles.** [[theory/g0_cycles/L8641_closed_source_phase_admission/_index|L8641]] supplies the ordinary phase admission conditions; [[theory/g0_cycles/L8639_next_paired_interface_half_classes/_index|L8639]] supplies the actual surviving asynchronous first-one interface.

## How to verify

From the repository root:

```sh
uv run --no-sync python -O wiki/theory/g0_cycles/L8643_unbounded_mixed_ordinary_pasts/evidence/main.py
```

The [[research/g0_cycles/nonone_returns/source_ancestry/evidence/_index|evidence account]] states the exact domain, arithmetic, runtime and limitations. Finite replays do not prove a uniform closed-source bound.

## Roadmap

The stated result is proved at author scope. The source-conditioned cumulative bound for arbitrary mixed returns remains open in the linked research argument.
