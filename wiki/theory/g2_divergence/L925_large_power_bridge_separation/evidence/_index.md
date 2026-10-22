---
name: theory/g2_divergence/L925_large_power_bridge_separation/evidence
desc: |
  Exact finite checks of the nonvanishing-subsums predicate, sharp
  separator carry bound, mechanical rotations and actual signed bridges.
  The qualitative S-unit estimate and asymptotic threshold are not computed.
tags: []
sources: []
created: 2026-10-21T07:05:00Z
updated: 2026-10-21T07:32:54Z
---

# theory/g2_divergence/L925_large_power_bridge_separation/evidence

[[theory/g2_divergence/L925_large_power_bridge_separation/_index|..]]

[[theory/g2_divergence/L925_large_power_bridge_separation/evidence/main.py|main.py]]: ...

***

Run `uv run --no-sync python wiki/theory/g2_divergence/L925_large_power_bridge_separation/evidence/main.py`
from the repository root. The driver uses exact integer arithmetic, stdlib
and the repository Checker, writes no files, and normally takes seconds.
The default and `--quick` domains agree.

The signed arithmetic grid has C in {1,3,5}, A in 1..3, B in 1..4
with 2^B>C, K,N in 0..2, r in 1..3, s in 2..3, 0<=J<=L<=2,
and every pair of nonzero lifts in [-C,C]. It contains 314928 tuples.
All 15 nonempty subsums and the strict valuation ladder are checked.
Two exact boundary controls show why s>=2 and the strict 2^B>C
condition cannot simply be omitted from that argument.

Every binary bridge of length 0..10 is checked against its fixed-weight
maximum, with equality tested on the maximizing word. Every cyclic
rotation of every mechanical word with 1<=K<=A<=32 is checked for
the prefix discrepancy and carry estimate used in the proof: 11440
rotations, with repeated rotations counted by their specified phase.

The actual-bridge grid uses all 14 binary periods of lengths 1..3,
each repetition r in 1..3 and s in 2..3, and all 15 separators of
length 0..3. Each of the 17640 concatenations is realized from its
exact inverse parity residue modulo its full binary length. Literal
iteration checks the whole word, both signed lifts, all three terms of
the bridge defect, and the stated height bounds. These are separate
positive finite realizers, not one divergent orbit. Zero lifts and
out-of-range bounds are retained as excluded source cases.

The evidence checks finite identities and the source hypothesis supplied
by the valuation argument. It neither verifies Evertse's theorem nor
computes kappa or Q(C,eta), and makes no assertion of event supply,
H2, NT, or infinite common cofinality.
