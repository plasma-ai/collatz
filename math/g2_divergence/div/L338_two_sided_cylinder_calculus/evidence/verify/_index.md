---
name: g2_divergence/div/L338_two_sided_cylinder_calculus/evidence/verify
desc: |
  Second-route check for L338 from the fresh-context adversarial
  round, five legs: Theorem F on 144,936 slip-region instances
  (adversarial 2^a d - 1 forms + random 60-bit odds), Lemma R
  re-run at mechanism level (the proof's own arc construction at
  j = 10..22), the Lemma T congruence on every non-trivial
  same-word group, the L** grouping, and the j = 46
  first-exceedance witness independently confirmed.
  Exit 0 = all attacks survived.
tags: []
sources: []
created: 2026-07-24T05:10:00Z
updated: 2026-07-24T04:55:40Z
---

# g2_divergence/div/L338_two_sided_cylinder_calculus/evidence/verify

[[g2_divergence/div/L338_two_sided_cylinder_calculus/evidence/_index|..]]

[[g2_divergence/div/L338_two_sided_cylinder_calculus/evidence/verify/main.py|main.py]]:
stresses Theorem F exactly in the proof-slip region (where the filed
chain drops an Ms factor at the even-step split) on adversarial
x = 2^a d - 1 forms, all-odd giants 2^a - 1, and random 60-bit odds
at s <= 5, n <= 60, decided by exact bit-length bracketing with a
big-integer fallback. Lemma R is re-run at mechanism level -- the
proof's own longest-arc construction with its spacing inequality and
an in-arc odd of dwell >= m + 1, not the census -- same-word groups
at dwell >= L**(j) are checked singleton with repetition exhibited
below the threshold, and the j = 46 first-exceedance witness
71106568281083 is confirmed independently.

***

**Provenance.** `main.py` was written by the fresh-context verifier of the div
rows band during this claim's adversarial verification round,
delivered as a complete self-contained script and committed here
verbatim (the verifier-worktree path shim dropped where present,
the only edit; no flags parsed -- `--quick` is accepted and
ignored).

**What it adds.** the slip-region battery directly stresses the repaired Case-2
display chain; the mechanism-level Lemma R leg re-runs the proof's
own construction rather than the census; and the j = 46 witness is
confirmed outside the filed evidence's range.

**Runtime.** ~1 s.
