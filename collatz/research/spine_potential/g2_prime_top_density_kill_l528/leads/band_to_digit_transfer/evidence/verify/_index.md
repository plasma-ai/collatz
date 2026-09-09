---
name: research/spine_potential/g2_prime_top_density_kill_l528/leads/band_to_digit_transfer/evidence/verify
desc: |
  The retained six-lot pool5 report: exact original archive, reversibly
  path-bracketed readable copy, and verbatim lots 1–4 for this lead,
  with pointers to the L571 record and L302 reconstruction lots.
tags: []
sources: []
created: 2026-09-09T06:16:54Z
updated: 2026-09-09T07:37:27Z
---

# research/spine_potential/g2_prime_top_density_kill_l528/leads/band_to_digit_transfer/evidence/verify

[[research/spine_potential/g2_prime_top_density_kill_l528/leads/band_to_digit_transfer/evidence/_index|..]]

[[research/spine_potential/g2_prime_top_density_kill_l528/leads/band_to_digit_transfer/evidence/verify/report|report]]: Historical lots 1–4 of the pool5 report on band-to-digit transfer
sections A, B, D and E′, reproduced verbatim with source, shared
sections, attribution, and the original mixed verdicts.

***

The six-lot report of the verification vehicle
`main.collatz.g2p.verify_g2p_pool5` is retained here because its first four
subjects are sections A, B, D and E′ of the band-to-digit transfer lead.
[[research/spine_potential/g2_prime_top_density_kill_l528/leads/band_to_digit_transfer/evidence/verify/report|The retained lots 1–4 page preserves their full historical assessment]];
[[theory/wall/wallb/d4_d5/L571_affine_collapse_repair/evidence/verify/pool5_report|lot 5 concerns L571’s grading/adoption record only]];
[[theory/wall/wallb/d4_d5/L302_tao_mechanism/evidence/verify/report|lot 6 concerns L302’s frozen reconstruction and repointed supply]].

**Preserved original.** The source is commit `048ffdbd4cd8258dc8860dc482dab6ecab552be3`
(2026-07-30), blob `036eef2d02c2d85e74ba765bb658e0808158d589`,
file `report/report.md` inside the `main.collatz.g2p.verify_g2p_pool5` node
estate under the runtime root `.fractal/`. It was a tracked runtime record at
that commit. Commit `c38df5acb4c6030d2f47bd8c6b657f8bbabbbcb2` (2026-09-04)
removed the runtime records and ignored the path. The original contains
58,833 bytes and 1,258 lines; its SHA-256 is
`e1332f924c16f063d86f90de74e24c2adc6ff03c1c6d2f3b7a74f95170f91012`.

The [gzip archive](assets/verify_g2p_pool5_report_048ffdbd.md.gz), made with
`gzip -n`, decompresses to those exact bytes. The
[readable copy](assets/verify_g2p_pool5_report_048ffdbd.md) has exactly two
mechanical substitutions: after `.fractal/`, the node name
`main.collatz.g2p.verify_g2p_pool3` is enclosed in angle brackets on original
lines 17–18 (two occurrences), and `main.collatz.g2p.verify_g2p_pool5` is
likewise bracketed on lines 89, 97, 105, 113, 121 and 129 (six occurrences).
Thus the readable forms are `.fractal/<main.collatz.g2p.verify_g2p_pool3>`
and `.fractal/<main.collatz.g2p.verify_g2p_pool5>`. Removing only those inserted
brackets reverses the transformation byte for byte. All eight substitutions
are within the shared subject block and Harness index; no lot section is
changed. [SHA256SUMS](assets/SHA256SUMS) records the readable and compressed
file hashes and the uncompressed original hash.

The shared subject block (lines 1–28), Independence (29–79), and Harness
index (80–136) remain in the full retained report. The lot pages reproduce
original lines 137–947, 949–1094 and 1096–1258 verbatim, respectively.
Their historical paths and commands identify the frozen inputs and reported
runs; this report-text recovery does not adopt or rerun the verifier
harnesses or recover author scratch outputs. Retention makes no new
mathematical finding and changes no tier or warrant. In particular, lot 5
moves no L571 tier, and lot 6 does not lift L302’s stale marker.
