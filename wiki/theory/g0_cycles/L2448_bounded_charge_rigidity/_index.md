---
name: theory/g0_cycles/L2448_bounded_charge_rigidity
desc: "A bounded integer charge alphabet forces every equal-total source block to coincide, including specified nonconstant P/J/Q run patterns."
tags: []
sources: []
id: L2448
statement: |
  Let U_0,...,U_h be positive exponent words of common length k
  and sum a, with b=2^a>c=3^k. Write N(U_j)=n+e q_j, where
  n,e,q_j are integers and e is nonzero. Suppose
  max_j q_j-min_j q_j<b. For t>=2 put
  S_t=sum_(i=0)^(t-1)b^i c^(t-1-i), and suppose gcd(e,S_t)=1.
  Any ordinary integer fixed point of a t-block concatenation
  forces all its chosen blocks to be identical. In particular,
  no mixed concatenation closes. With P=12, J=21, Q=122, this
  applies uniformly in t to the alphabet of all arrangements of
  r copies of P and s copies of Q, with at most one P replaced
  by J, whenever b=8^r32^s>9^r27^s and
  (24/5)(9^r-8^r)(32^s-27^s)+32^s9^(r-1)<b.
  The latter conditions hold for r=1 and every s>=1, for r=2
  and 2<=s<=6, and for r=s=3.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T17:02:28Z
updated: 2026-12-09T08:08:24Z
---

# theory/g0_cycles/L2448_bounded_charge_rigidity

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2448_bounded_charge_rigidity/_proof|_proof]]: Conductor divisibility and reduction modulo the dyadic block scale force constant bounded digits.

[[theory/g0_cycles/L2448_bounded_charge_rigidity/evidence/_index|evidence/]]: Exact complete charge alphabets, mixed short concatenations, unbounded-parameter samples and ordinary comparison cycles.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) uses
the conductor of one complete ordinary source and a finite digit
interval. Its block count is unbounded. The displayed applications
allow several different defect charges and unequal individual P/Q
run lengths inside and across block boundaries.

This strengthens the two-charge argument of
[[theory/g0_cycles/L2447_equal_total_mixture_exclusion/_index|the
equal-total mixture exclusion]]. It does not supply an equal-total
partition or the required width for an arbitrary source. The
[[research/g0_cycles/integral_return_folding/coupled_cycles|whole-source
folding problem]] remains open.

Run the exact finite evidence from the repository root:

```sh
uv run --no-sync python -O wiki/theory/g0_cycles/L2448_bounded_charge_rigidity/evidence/main.py
```

## Roadmap

The stated bounded-charge rigidity theorem is closed at author standing (tier 0; no independent review or Lean formalization). Supplying equal-total partitions and width control for arbitrary ordinary sources in [[research/g0_cycles/integral_return_folding/coupled_cycles|the whole-source folding problem]] remains open.
