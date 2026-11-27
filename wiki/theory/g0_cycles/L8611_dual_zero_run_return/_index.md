---
name: theory/g0_cycles/L8611_dual_zero_run_return
desc: "An actual source zero run supplies an unbounded ternary divisor and an exact next non-one return."
tags: []
sources: []
id: L8611
statement: |
  Use paired source boundaries x=18w+1 and label maps
  2^(s+4)w'=3^(s+2)w+d_s, with d=(0,1,5), and require the initial
  w to be a positive integer. Let a,c>=1.
  If one positive ordinary source follows 0^a 2^3 0^6 2 0^c,
  followed by label one or two, then the native target starting at
  34w_initial+3 has the explicit prefix in the proof and ends at
  Y=17w_final/9^c. Here 9^c divides the actual integer w_final and
  w_final/9^c is odd. The source prefix has counts
  (2a+28+2c,4a+48+4c), and the target has counts
  (2a+28,4a+49+4c). Its final exponent is 2+4c.
  At the next source-one block its next non-one chunk is (e), where
  e=v2(51w_final+9^c); at the next source-two block it is (1,e),
  where e=v2(153w_final+5*9^c)-1. The exact residue domains and
  internal-cut updates are given in the proof. These identities
  exchange dyadic and ternary clock debt and retain integrality from
  one ordinary source. They do not close a cyclic target or establish
  descent for an arbitrary closed paired source.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T23:56:00Z
updated: 2026-10-28T00:07:39Z
---

# theory/g0_cycles/L8611_dual_zero_run_return

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L8611_dual_zero_run_return/_proof|_proof]]: Exact zero absorption, native endpoint integrality, next-event domains and the remaining clock debt.

[[theory/g0_cycles/L8611_dual_zero_run_return/evidence/_index|evidence/]]: Exact affine identities, ordinary source cylinders, induced returns, a clock obstruction and native controls.

***

**Standing.** Author-recorded proof and exact executable evidence, tier 0.
The statement concerns an ordinary source segment, not an ordinary cycle
counterexample or a universal selector.

The construction extends the literal return mechanism in
[[theory/g0_cycles/L8610_seventeen_zero_run_descent/_index|the slope-seventeen descent]]
past a zero-to-two seam. It gives the
[non-one return argument](../../../research/g0_cycles/nonone_returns/_index.md)
a second unbounded family: a source zero run supplies its own power of
three in the target denominator. No separate choice of a ternary residue
is used. The next event retains its internal source position.

The proof also gives an exact failure of the proposed all-one repayment:
the state with c=1 cannot return to the original chart through any
nonempty source-one run. This does not obstruct repayment through later
mixed source blocks.

## How to verify

```sh
uv run --no-sync python -O wiki/theory/g0_cycles/L8611_dual_zero_run_return/evidence/main.py
```

## Roadmap

The displayed prefix and its next event are complete. Selecting a return
that closes both clocks and the intercept on one ordinary closed source
remains open. Open-prefix integrality does not supply that missing closure.
