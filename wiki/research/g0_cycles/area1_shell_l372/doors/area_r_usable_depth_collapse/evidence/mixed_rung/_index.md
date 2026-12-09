---
name: research/g0_cycles/area1_shell_l372/doors/area_r_usable_depth_collapse/evidence/mixed_rung
desc: |
  Exact-integer evidence for Theorem M21-X (the mixed 2+1 rung).
  census.py: CF-certified ladder, both census conventions through
  j = 13, exact divisibility, four planted controls.
  per_site_certificate.py: per-site frame classification and exact
  size bound at all 146,008 letter-valid sites. independent_audit.py:
  perturbed-word rebuild at j <= 8 sharing no code with census.py.
  kill_tests.py: bar item 7's five mechanical kill tests. All stdlib,
  deterministic, exit 0 iff all checks pass.
tags: []
sources: []
created: 2026-07-30T13:12:38Z
updated: 2026-12-09T06:58:27Z
---

# research/g0_cycles/area1_shell_l372/doors/area_r_usable_depth_collapse/evidence/mixed_rung

[[research/g0_cycles/area1_shell_l372/doors/area_r_usable_depth_collapse/evidence/_index|..]]

[[research/g0_cycles/area1_shell_l372/doors/area_r_usable_depth_collapse/evidence/mixed_rung/census.py|census.py]]: ...

[[research/g0_cycles/area1_shell_l372/doors/area_r_usable_depth_collapse/evidence/mixed_rung/independent_audit.py|independent_audit.py]]: ...

[[research/g0_cycles/area1_shell_l372/doors/area_r_usable_depth_collapse/evidence/mixed_rung/kill_tests.py|kill_tests.py]]: ...

[[research/g0_cycles/area1_shell_l372/doors/area_r_usable_depth_collapse/evidence/mixed_rung/per_site_certificate.py|per_site_certificate.py]]: ...

***

Evidence for Theorem M21-X, the door's mixed 2+1 rung. census.py is the
instrument of record (CF-certified ladder, both census conventions,
planted controls); per_site_certificate.py certifies every letter-valid
site; independent_audit.py rebuilds the j <= 8 census sharing no code
with census.py; kill_tests.py runs bar item 7's five mechanical kill
tests against the recorded artifacts.

The Python scripts in this subdirectory are archived research probes with
no standalone `main.py` or `# evidence: entry` declaration and are not
invoked by the parent `evidence/main.py` or `collatz evidence`.
