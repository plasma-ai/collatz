---
name: g2_divergence/zeta/L268_chi_completeness_rotation/evidence
desc: |
  Machine evidence for L268: the rotation identity exhaustively on
  small shapes with a corrupted-R probe, the fresh reduced-depth
  census from the divisibility criterion alone with every hit
  re-verified by exact orbit simulation, an independent odd-x cycle
  sweep, the load-bearing sector probe, and the bridge to
  tools.realizer.
tags: []
sources: []
created: 2026-07-23T22:29:01Z
updated: 2026-07-24T03:42:02Z
---

# g2_divergence/zeta/L268_chi_completeness_rotation/evidence

[[g2_divergence/zeta/L268_chi_completeness_rotation/_index|..]]

[[g2_divergence/zeta/L268_chi_completeness_rotation/evidence/main.py|main.py]]:
Exact integer legs: the rotation identity on all words with r <= 5, E <= 14 plus
a corrupted-R falsifiability probe; fresh census enumeration from the part-(a)
criterion at reduced depth (quick r <= 10/8/6, full r <= 14/12/8 for
c = -1/+1/+5) asserted equal as word sets to the pinned atom powers/rotations,
every hit re-verified by exact orbit simulation; an independent odd-x orbit
sweep whose found cycles must obey the criterion; the wrong-sector probe at
c = +1, W = (1); and the tools.realizer bridge on every atom; exit 0 iff all
checks pass.

[[g2_divergence/zeta/L268_chi_completeness_rotation/evidence/verify/_index|verify/]]:
Second-route check for L268 from the fresh-context adversarial round: a fresh-c
harness at eleven moduli the primary never touches (composite and 3-divisible c
included), depths scaled to the widening E-window, covering 59 hit-rotations on
gcd(|c|, |d|) > 1 cells -- forward realization of every hit by exact simulation,
necklace closure with all rotation-value laws, a criterion-free converse sweep,
and a sweep-miss leg. Exit 0 = survives.

***

`main.py` (exact integer arithmetic, deterministic, exit 0 = green;
`--quick` ~0.7 s, full ~3.5 s) re-derives the census freshly at
reduced depth from the divisibility criterion -- no data files, no
orbit ever run to decide -- then re-verifies every hit by exact
orbit simulation and cross-examines the criterion against an
independent orbit sweep. The certified full-depth pins (r <= 26
twins: 73 and 26 words; r <= 8 control: 28 words) are recorded as
constants in the script and reproduced exactly at the overlapping
depths (the c = +5 control's 28-word pin is reproduced in full on
the non-quick path).
