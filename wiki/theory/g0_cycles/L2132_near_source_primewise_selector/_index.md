---
name: theory/g0_cycles/L2132_near_source_primewise_selector
desc: "Ordinary sum, local integer-like bounds and separately soluble prime congruences do not supply one integral half target."
tags: []
sources: []
id: L2132
statement: |
  Let w be a primitive positive rational 3x+1 cycle word of length 2t
  and total 2a with 3^t<2^a<4^t, reduced value denominator d>1,
  D=2^a-3^t, M=2^a+3^t, gcd(d,D)=1 and d dividing M. Use its
  normalized S,U,H,alpha and c_i=3^(t-1-i)*2^sum_(j<i)alpha_j.
  Suppose H is nonconstant, every source value is at least one,
  every S_i is ordinary, |U_i|>=1 (and >=2 when H_i=0), and the
  number of indices 0<=i<t with U_i*U_(i+1)<0 is odd. At each
  such crossing require 3|U_i|+1<2^H_i and alpha_i<H_i.
  Suppose further that for every prime power p^b exactly dividing D
  there is a closed integer q with 0<=q_i<=H_i,
  alpha_i+q_(i+1)-q_i>=1 and p^b dividing N(q)=sum_i c_i*2^q_i.
  Then one such closed admissible q has D dividing N(q).
status: refuted
tier: 0
depends_on: [L2123]
created: 2026-10-27T03:11:31Z
updated: 2026-10-27T03:11:31Z
---

# theory/g0_cycles/L2132_near_source_primewise_selector

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2132_near_source_primewise_selector/_refutation|_refutation]]: A complete denominator-1753 witness satisfies the local screen and both prime tests, while an exact minimum bound excludes its entire unit half cell.

***

The [refutation](_refutation.md) uses one exact denominator-1753
word. Its half cell is empty by a six-step minimum bound, while
each prime divisor of D=295 has legal strip solutions. Full ordinary
unit U is not among the hypotheses and fails in the witness.

**Dependency role.** [[theory/g0_cycles/L2123_dyadic_strip_target_consumer/_index|L2123]]
turns a closed admissible q with D dividing N(q) into a positive
ordinary literal target. The minimum argument excludes every target
in this cell, not just a selected correction family.

**Standing.** Author-recorded refutation, tier 0. It refutes this
screen, including its extra primewise-solubility premise. It does
not refute a theorem using ordinary S and U from one unit source,
or an arithmetic compatibility argument using that missing premise.

From the repository root, the exact checks run with

```sh
uv run --no-sync python wiki/research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/evidence/main.py
```

## Roadmap

The stated implication is refuted. The
[[research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/near_sources|near-source analysis]]
records the precise missing coordinate and the scope of the finite
controls. A joint legal-word selection theorem with ordinary unit U
remains open; CRT alone supplies no such compatibility theorem.
