---
name: g2_divergence/z/L583_canonical_word_values_form_all_scale/evidence
desc: |
  Machine evidence for L583 (the remint of L584's surviving core), four exact legs: the CF ladder as a
  certificate chain with Lemma P and both min-over-phase endpoints
  at all seven supercritical rungs, the exact ceiling points with
  the (3,2) brick and its scope condition, the intercept-uniform
  occurrence/value-bound checks at guarded precision, and Corollary
  U's defect-tolerant pigeonhole by complete enumeration. Standard
  library only; exit 0 = green.
tags: []
sources: []
created: 2026-07-30T01:25:00Z
updated: 2026-07-30T22:06:04Z
---

# g2_divergence/z/L583_canonical_word_values_form_all_scale/evidence

[[g2_divergence/z/L583_canonical_word_values_form_all_scale/_index|..]]

[[g2_divergence/z/L583_canonical_word_values_form_all_scale/evidence/ceiling_exact_points.py|ceiling_exact_points.py]]: ...

[[g2_divergence/z/L583_canonical_word_values_form_all_scale/evidence/defect_tolerant.py|defect_tolerant.py]]: ...

[[g2_divergence/z/L583_canonical_word_values_form_all_scale/evidence/intercept_uniform.py|intercept_uniform.py]]: ...

[[g2_divergence/z/L583_canonical_word_values_form_all_scale/evidence/main.py|main.py]]: ...

[[g2_divergence/z/L583_canonical_word_values_form_all_scale/evidence/out/_index|out/]]: Machine-written battery output (results.json), regenerated on
every run of evidence/main.py. Committed for inspection only;
carries zero evidentiary weight -- verify by re-running.

[[g2_divergence/z/L583_canonical_word_values_form_all_scale/evidence/plateau_all_rungs.py|plateau_all_rungs.py]]: ...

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
   the end-to-end entering-value points 67/490/24737.
4. `defect_tolerant.py` — Corollary U′'s pigeonhole by complete
   enumeration of defect placements plus constructed defect-injected
   windows at rung (84,53).

All arithmetic is exact integers except leg 3's guarded `decimal`
bracket for β, which decides no letter within its guard margin.
