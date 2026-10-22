---
name: theory/g0_cycles/L119_hercher_ladder_stall/evidence
desc: |
  Machine evidence for L119: the re-authored Hercher ladder in exact
  arithmetic -- calibration gate (the seven printed rounds exact with
  floor/typo sensitivities), the m = 92 stall at 2^71 - 1 with the
  strategy-independent certificate, the ceiling enclosure and
  semiconvergent rung anatomy, the by-product fixpoints, the floor
  ladder with the sharp 2^74 - 1 exclusion, and the Cor-24 line-3
  defective-print certificate. Exact arithmetic only.
tags: []
sources: []
created: 2026-07-23T17:40:00Z
updated: 2026-10-22T06:00:53Z
---

# theory/g0_cycles/L119_hercher_ladder_stall/evidence

[[theory/g0_cycles/L119_hercher_ladder_stall/_index|..]]

[[theory/g0_cycles/L119_hercher_ladder_stall/evidence/main.py|main.py]]: ...

***

`main.py` re-authors the entire ladder (Theorem 21's width, Lemma
22's least-denominator step both paper-faithfully and by an
independent Stern-Brocot walk asserted to agree, the SdW entry and
ceiling bands) in exact rational arithmetic -- int/Fraction only,
certified atanh-series enclosures for ln 2 / ln 3, two-sided dyadic
2^v enclosures for the sharp floor rows, every rounding outward --
and checks every constant of the claim. By default: 68 checks, about
3-5 s, including the one-bit floor brackets m = 92..100 and the
method-true two-sided transition pair. `--quick`: 56 checks, about
1-2 s, without them. Exit 0 = green; deterministic.
