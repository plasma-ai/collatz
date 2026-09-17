---
name: research/spine_potential/g2_prime_top_density_kill_l528/leads/tube_cap_refinement/evidence
desc: |
  Exact read-back verification of both tube certificates: main.py runs
  verify_certificate.py on the L=155 count and
  verify_deep_certificate.py on the L=300 count (integer power
  comparisons only, including A_155^5 < 2^620, A_300^10000 < 2^2358300
  and 3^3419 < 2^5419), then one content mutation per certificate on a
  scratch copy, each required to fail. The DP generator
  tube_certificate.py rides as the reproduction path. Exit 0 = green.
tags: []
sources: []
status: open
created: 2026-07-30T19:29:52Z
updated: 2026-09-05T00:54:50Z
---

# research/spine_potential/g2_prime_top_density_kill_l528/leads/tube_cap_refinement/evidence

[[research/spine_potential/g2_prime_top_density_kill_l528/leads/tube_cap_refinement/_index|..]]

[[research/spine_potential/g2_prime_top_density_kill_l528/leads/tube_cap_refinement/evidence/main.py|main.py]]: ...

***

`main.py` (no arguments, exits 0 = green): runs the two read-back
verifiers under `util/` on the staged certificate payloads
(`util/result_155.json`, `util/result_300.json`), then perturbs each
payload's legal-word count by +2 on a scratch copy and requires the
verifier to exit nonzero. Every load-bearing comparison in the verifiers
is an exact integer power comparison; decimals appear only in report
strings. `util/tube_certificate.py` is the deep generator that
reproduces both counts from scratch (recorded runtimes: 22.3 s at
L=155, 159.5 s at L=300, byte-identical reproduction at L=300); it is
the reproduction path, not part of the driver's run.
