---
name: theory/g2_divergence/L12998_bounded_defect_h2_controls/evidence
title: "Bounded-defect control checks"
desc: "Exact block maps, prefix expansion, modular lifts and two ordinary forward replays, with an ancillary bounded-bank counterexample."
tags: []
sources: []
created: 2026-10-30T00:00:00Z
updated: 2026-10-30T07:15:36Z
---

# Bounded-defect control checks

[[theory/g2_divergence/L12998_bounded_defect_h2_controls/_index|..]]

[[theory/g2_divergence/L12998_bounded_defect_h2_controls/evidence/main.py|main.py]]: ...

***

Run from the repository root:

```sh
uv run --no-sync python -O wiki/theory/g2_divergence/L12998_bounded_defect_h2_controls/evidence/main.py
```

Default and `--quick` run the same complete check in a few seconds.
Dependencies are the standard library and `tools.Checker`. Explicit
exception guards remain active under `python -O`. All arithmetic is
integer or `Fraction` arithmetic; no external assets are needed.

The tested words are A,B,AB,ABBA,A^8. The checker recomputes every
prefix slope and center-five block defect, lifts the discrete logarithm
modulo successive powers of3, and checks the exact endpoint congruence
and positivity. A and B have h=1122 and8412 and receive full forward
integer replay. Larger exponent cases retain their exact symbolic source
formula and congruence; the proof, not an infeasible expansion into bits,
justifies their parity word and eventual halving tail.

An ancillary check enumerates the free rational bodies on the positive
cycle1,2 for C_a=C_v=c=1,C_J=1/4,eta=0. The initial value1 is
paid, but no distinct comparison is paid: at X=1 there is no pair;
at X=2 the minimum eligible complete price is1/2. This checks the
counterexample to a boundedness-implies-supply converse in
[[research/spine_potential/g2_prime_top_density_kill_l528/source_divisor_exchange/carry_price_forcing|the forcing analysis]].

The driver writes only to ignored `output/`. These finite controls and
the formal infinite construction establish no divergent ordinary source.
