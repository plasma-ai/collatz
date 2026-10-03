---
name: theory/g0_cycles/L576_uniform_area2_exclusion/evidence/verify
desc: |
  Independent harness and verification report (refutation-failed: the repaired dossier survived a
  four-leg disjoint attack -- finite ground truth, W2S surface, margin
  splice, tail interlocks -- with three non-load-bearing findings
  disclosed); every leg carries a planted flipping control.
tags: []
sources: []
created: 2026-07-30T09:45:00Z
updated: 2026-09-05T00:54:50Z
---

# theory/g0_cycles/L576_uniform_area2_exclusion/evidence/verify

[[theory/g0_cycles/L576_uniform_area2_exclusion/evidence/_index|..]]

[[theory/g0_cycles/L576_uniform_area2_exclusion/evidence/verify/README|README]]: Rerun instructions for the four independent L576 verifier legs -- finite_ground_truth.py, margin_splice.py, tail_interlocks.py, and w2s_surface.py, written from the frozen statement and definitions, importing neither author implementation; every verdict uses exact integers or Fractions, never floating point.

[[theory/g0_cycles/L576_uniform_area2_exclusion/evidence/verify/finite_ground_truth.py|finite_ground_truth.py]]: ...

[[theory/g0_cycles/L576_uniform_area2_exclusion/evidence/verify/margin_splice.py|margin_splice.py]]: ...

[[theory/g0_cycles/L576_uniform_area2_exclusion/evidence/verify/report|report]]: Independent verification report for the area-2 shell assessment (L587 and L576, plus the W2S implementation sweep), judged from a pinned commit by verifier-owned harness legs -- pre-adjudication refutation-failed verdicts with recorded reproducibility discrepancies; no tier change is made.

[[theory/g0_cycles/L576_uniform_area2_exclusion/evidence/verify/tail_interlocks.py|tail_interlocks.py]]: ...

[[theory/g0_cycles/L576_uniform_area2_exclusion/evidence/verify/w2s_surface.py|w2s_surface.py]]: ...

***

Four-leg harness by the independent reviewer.
The report records its frozen subject, mathematical assessment, and
verdict-flipping controls. It is the verifier's document, edited in
place under convention 9, keeping its subject revision, paths, scope,
dates and verdict and naming the verifier by role. Current standing
belongs to the claim's verification record.

On 2026-10-02 `w2s_surface.py` was converted to read the three
implementation programs from the tree by path; it exited 0 on that tree, and
the conversion is not a rerun of the verification. The running check is the
claim's
`collatz/theory/g0_cycles/L576_uniform_area2_exclusion/evidence/main.py`,
which passes.
