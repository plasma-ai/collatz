---
name: theory/g0_cycles/L587_single_seam_shell_all_magnitudes/evidence/cover
desc: The claim-wide exact driver for L587 -- main.py exhausts every absolute cyclic seam (wrap included) and both signs at each tested level, checks L372's imports and the two-step ladder identity, decides Lemma 2's collapse against directly rebuilt words, fires Lemma 5's two-shift certificate at every magnitude to the reported boundary, and confirms the mu >= 2 vacuity fact; exact integer arithmetic, exit 0 iff all checks pass.
tags: []
sources: []
created: 2026-07-29T19:48:53Z
updated: 2026-09-05T01:00:21Z
---

# theory/g0_cycles/L587_single_seam_shell_all_magnitudes/evidence/cover

[[theory/g0_cycles/L587_single_seam_shell_all_magnitudes/evidence/_index|..]]

[[theory/g0_cycles/L587_single_seam_shell_all_magnitudes/evidence/cover/main.py|main.py]]: ...

***

The certificate-cover leg of L587's evidence. main.py is self-contained
and stdlib-only: it exhausts every seam and sign at each tested level,
verifies the imports and ladder identity, decides the Lemma 2 collapse
exactly against rebuilt words, and fires the Lemma 5 two-shift
certificate at every magnitude up to the reported boundary. It does not
certify the infinite Cond+ tail.
