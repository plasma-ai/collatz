---
name: theory/g0_cycles/L8637_continuing_paired_fuel_packets
desc: "An ordinary continuing erasure has unbounded fuel cost; fifteen parameter classes have complete paid native tails."
id: "L8637"
statement: |
  In the paired native carry grammar and with U,Phi,Psi as in L8635,
  for every m>=0 set d=24m+8, n=4m+2, u=16m+9,
  L=(5*2^d-73)/17 and seed phases (O1,B).
  The native words left (1221)^n, right (1122)^n, followed by (1,2),
  are realizable by a positive ordinary pair with an ordinary native
  predecessor of exponents (1,2). Before that last row U=2*3^u;
  after it U*=3*(3^u-35)/2 at debt d-1 and phases (O2,T).
  That row has Phi increment
  -(1-lambda)-(1+lambda)*log2(1-35/3^u)-lambda*u*log2(3),
  unbounded below, while at least three further native rows exist.
  For m not congruent to 11 modulo16 every native continuation from
  this output terminates after at most four further rows, and Psi>0
  at every negative-carry state of the displayed prefix and all
  those continuations.
  No assertion covers arbitrary later mixed returns or all continuations
  in the residual class m=11 modulo16.
status: "proved"
depends_on: ["L8635"]
tier: 0
created: 2026-10-29T13:40:00Z
updated: 2026-12-09T08:08:24Z
---

# theory/g0_cycles/L8637_continuing_paired_fuel_packets

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L8637_continuing_paired_fuel_packets/_proof|_proof]]: An ordinary continuing erasure has unbounded fuel cost; fifteen parameter classes have complete paid native tails.

[[theory/g0_cycles/L8637_continuing_paired_fuel_packets/evidence/_index|evidence/]]: Exact replay of the stated L8637 domain.

***

**Standing.** Author-recorded proof, tier 0. The complete argument is in [_proof.md](_proof.md). No independent verification is claimed.

The proof uses [[theory/g0_cycles/L8635_ternary_free_paired_fuel/_index|L8635 for the exact fuel increment and the integer sign predicate]]. The family is constructed directly; no uniform confinement premise is used.

The [[research/g0_cycles/nonone_returns/fuel_packets/_index|fuel and complete-return argument]] states the route to the restricted ordinary-cycle exclusion and its remaining cumulative-price gap.

The [[theory/g0_cycles/L8641_closed_source_phase_admission/_index|ordinary source phase conditions]]
exclude this entire family from a closed paired source: its seed has no
two-row ordinary past. The finite ordinary paths and their fuel losses
remain valid, but they do not supply the source ancestry required by the
cycle-exclusion argument.

## How to verify

From the repository root:

```sh
uv run --no-sync python -O wiki/theory/g0_cycles/L8637_continuing_paired_fuel_packets/evidence/main.py
```

The [[research/g0_cycles/nonone_returns/fuel_packets/evidence/_index|shared evidence account]] gives exact domains, arithmetic and limitations. A successful finite replay confers no independent tier.

## Roadmap

The stated continuing-erasure fuel cost and paid-tail family are closed at author standing (tier 0; no independent review or Lean formalization). Paying arbitrary packet concatenations with closed ordinary source ancestry in [[research/g0_cycles/nonone_returns/fuel_packets/_index|the fuel-packets sketch]] remains open.
