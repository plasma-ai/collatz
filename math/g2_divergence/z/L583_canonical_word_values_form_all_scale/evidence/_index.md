---
name: g2_divergence/z/L583_canonical_word_values_form_all_scale/evidence
desc: |
  Machine evidence for L583, four exact legs: the CF ladder as a
  certificate chain with Lemma P and both min-over-phase endpoints
  at all seven supercritical rungs, the exact ceiling points with
  the (3,2) brick and its scope condition, the intercept-uniform
  occurrence/value-bound checks at guarded precision, and Corollary
  U's defect-tolerant pigeonhole on twelve deterministic seeded
  placement samples. Standard library only; any failed leg exits
  the aggregate runner nonzero.
tags: []
sources: []
created: 2026-07-30T01:25:00Z
updated: 2026-08-05T05:57:59Z
---

# g2_divergence/z/L583_canonical_word_values_form_all_scale/evidence

[[g2_divergence/z/L583_canonical_word_values_form_all_scale/_index|..]]

[[g2_divergence/z/L583_canonical_word_values_form_all_scale/evidence/ceiling_exact_points.py|ceiling_exact_points.py]]: ...

[[g2_divergence/z/L583_canonical_word_values_form_all_scale/evidence/defect_tolerant.py|defect_tolerant.py]]: ...

[[g2_divergence/z/L583_canonical_word_values_form_all_scale/evidence/intercept_uniform.py|intercept_uniform.py]]: ...

[[g2_divergence/z/L583_canonical_word_values_form_all_scale/evidence/main.py|main.py]]: ...

`output/`: machine-written battery output (`results.json`), regenerated
on every run of evidence/main.py. Regenerate-on-demand, untracked;
carries zero evidentiary weight -- verify by re-running.

[[g2_divergence/z/L583_canonical_word_values_form_all_scale/evidence/plateau_all_rungs.py|plateau_all_rungs.py]]: ...

[[g2_divergence/z/L583_canonical_word_values_form_all_scale/evidence/verify/_index|verify/]]: L583's independent verification lane, adopted from the sealed
six-lot cycle at pin a2bc488a: the lot-(a) verdict record and its
two legs — independent_exact.py, the disjoint Stern-Brocot
recomputation that reproduces the entering points 67/490/24737, and
mutation_gate.py, the executed mutation showing the page's exact
entering-point evidence is printed but not exit-determining.

***

Run from the repo root:

```sh
python3 math/g2_divergence/z/L583_canonical_word_values_form_all_scale/evidence/main.py
```

Four legs, run in order by `main.py`; any failure exits nonzero;
runtime ≈ 8 minutes (leg 2's largest check takes an integer square
root of a 478243-bit integer):

1. `plateau_all_rungs.py` — the CF ladder re-derived as a certificate
   chain (alternation by exact power comparison, determinant,
   positive-integer recursion), Lemma P and both endpoints at all
   seven supercritical rungs with the minimum over ALL phases swept
   exhaustively, Lemma D+ in exact rationals, the anchors
   208/11849/24739, the (3,2) brick and its exact scope condition,
   Theorem C's B_safe ≥ h'−2.
2. `ceiling_exact_points.py` — the exact kernel-safe ceiling points
   including the third and fourth (37633/125758 at (50508,31867),
   62888/302010 at (176251,111202)), decided by exact integer
   inequalities on both sides of each boundary.
3. `intercept_uniform.py` — Theorem U's occurrence input at six
   intercepts × three rungs (β at guarded 140-digit precision, every
   floor comparison asserted > 1e−60 from an integer), the value
   bound x_t ≤ 3x_0 + t + 1 on 2-adically constructed realizers, and
   the entering-value ceilings 67/490/24737 — PRINTED, not gated: the
   leg's pass predicate is `fires and b_max >= hp - 4`, which never
   compares `b_max` against the three filed constants and still passes
   when all three are altered, so this leg is non-exit-determining for
   the exact entering points (no leg in the battery machine-gates
   them). The leg searches
   through `Lambda+N` letters and gates occurrence start `<=Lambda`; the
   length-`Lambda` universal containment is imported from L346, not
   machine-enumerated here.
4. `defect_tolerant.py` — twelve deterministic seeded placement samples
   for Corollary U′ plus constructed defect-injected windows at rung
   (84,53). The universal pigeonhole inequality is proved on the claim page,
   not by exhaustive enumeration in this driver.

All arithmetic is exact integers except leg 3's guarded `decimal`
bracket for β, which decides no letter within its guard margin.
