---
name: theory/g2_divergence/L4887_bounded_lag_formal_carry_controls/evidence/assets
title: "Finite controller and ordinary prefix inputs"
desc: "Literal rows of the residue certificate and exact ordinary sources with their paired words."
tags: []
sources: []
created: 2026-10-28T05:50:00Z
updated: 2026-10-28T05:50:00Z
---

# Finite controller and ordinary prefix inputs

***

`controller.json` contains all 3072 rows, each in the order
initial lag, carry residue modulo 512, input weight, output word,
input word, final lag, rational forcing. The checker validates coverage
and every field, rather than trusting a recorded success.

`ordinary_prefixes.json` records the least ordinary sources for the
twelve- and eighteen-step prefixes, both complete finite words, the
source increment and first disagreement of the smaller source with
the proposed extension. The checker reconstructs the sources and
their full convergent futures. Numerical summary fields do not stand
in for those replays.
