---
name: theory/g0_cycles/literal_compensation/L10634_coprime_buffered_descent
desc: "Compatible expanding and exponent-two packets give literal same-count descent, including coprime primitive totals."
tags: []
sources: []
id: L10634
statement: |
  For odd b>0 let L_e(x)=(3x+b)/2^e, with word composition in listed
  order. Put C=(3,1), P=(1,3,4,1,1,1), P'=(2,1,1,1,1,2,2,2),
  E_n=P(2,1)^n(1,1,1), F_n=P'(1,2)^n(2),
  G_n=(4,2^n,1,1), and H_n=(3,2^(n+1),1), for n>=0; powers inside
  words mean repetition. If the original primitive exponent word of
  one positive odd integer 3x+b cycle cyclically concatenates C,E_n,G_n
  with at least one E_n or G_n, replacing E_n by F_n and G_n by H_n
  gives a positive odd integer literal closed cycle with the same
  presented counts and strictly smaller maximum. Its primitive period
  is at most the source's, and for b=1 it is nontrivial. Packet
  boundaries are related by T_b(x)=(2x+11b)/9. Each E_n entry expresses
  T_b as a signed affine combination of four actual source phases with
  coefficients (-388,199,189,144)/144. Every nontrivial ordinary source
  satisfying the hypothesis contains an E_n. This grammar also contains
  primitive positive rational unit-forcing cycles with coprime counts
  and arbitrarily large minimum; any fixed G_n can be required to occur.
status: proved
tier: 0
depends_on: []
created: 2026-10-29T13:59:38Z
updated: 2026-10-29T13:59:38Z
---

# theory/g0_cycles/literal_compensation/L10634_coprime_buffered_descent

[[theory/g0_cycles/literal_compensation/_index|..]]

[[theory/g0_cycles/literal_compensation/L10634_coprime_buffered_descent/_proof|_proof]]: Seven exact interfaces, complete integer admission, strict maximum descent and coprime rational families for L10634.

***

The hypothesis is a decomposition of the full original primitive word.
Repeating a source to obtain a decomposition is not allowed. A rational
cycle at unit forcing and its integer realization at native forcing are
fixtures, not ordinary cycles.

The [proof](_proof.md) supplies seven affine interfaces, every target edge,
the cyclic seam, ordinary admission and the strict maximum comparison.
Its two interior charts permit arbitrary runs of their respective words.

## Standing and evidence

Author-recorded tier 0, without independent review. The
[[research/g0_cycles/higher_support_literal_descent/coprime_packets/evidence/_index|exact evidence]]
reconstructs the interfaces, two native witnesses, two high rational
witnesses, finite mixed words and controls. From the repository root run
`uv run --no-sync python -O wiki/research/g0_cycles/higher_support_literal_descent/coprime_packets/evidence/main.py`.
The universal parameter and concatenation claims use the proof, not an
extrapolation of the finite checks.

## Roadmap

The statement has no open clause. The
[[research/g0_cycles/higher_support_literal_descent/coprime_packets/_index|ordinary-source coverage problem]]
remains open: this grammar misses every source word over {1,2} and does
not imply L526 without a further supplier.
