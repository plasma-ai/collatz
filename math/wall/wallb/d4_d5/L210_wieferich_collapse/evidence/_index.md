---
name: wall/wallb/d4_d5/L210_wieferich_collapse/evidence
desc: |
  Machine evidence for L210: Wieferich property and order stalls by
  divisor descent, W2/W3 integer legs, -1 membership decided twice
  (cyclic test + full-period scan), the r = 1 sign conditional at
  all four faces including the empty (3511, 1, -1), Theorem W
  direct depth-2 scans, the full W4 sweep with every letter target
  verified by pow, the three committed witnesses
  congruence-certified, and the Lemma B consistency leg.
tags: []
sources: []
created: 2026-07-24T03:22:19Z
updated: 2026-07-24T03:22:19Z
---

# wall/wallb/d4_d5/L210_wieferich_collapse/evidence

[[wall/wallb/d4_d5/L210_wieferich_collapse/_index|..]]

[[wall/wallb/d4_d5/L210_wieferich_collapse/evidence/main.py|main.py]]: Exact
integer probes at the two known Wieferich primes 1093 and 3511: the
Wieferich property and W1 order stalls by divisor descent, the
W2/W3 integer legs, -1 membership decided twice (cyclic test and
full-period scan), the r = 1 sign conditional at all four faces
including the empty (3511, 1, -1), Theorem W's direct depth-2
blocking scans, the W4 level-2 sweep with every letter target
verified by modular exponentiation, the three committed witnesses
congruence-certified, and the Lemma B consistency legs. ~0.1 s.

***

`main.py` is self-contained: orders by divisor descent, every
membership decided by a cyclic-order test AND a group-theory-free
full-period scan, every sweep candidate re-verified by direct
modular exponentiation (no linearity trusted in any decision), and
the three committed witnesses (e_1 = 200246592, 417672710,
19148594400) asserted exactly and congruence-certified -- the
FENCE is loud: these exceed any literal replay cap, so the
certificates are integrality plus letter-target congruences, not
replays. Exact integer arithmetic only, deterministic, exit 0 =
green. `--quick` samples the sweep's letter targets 1-in-8 and
shortens the linearity cross-check to 300 k; default full realizes
and verifies all d targets (364 and 1755 per sign) with 2000-k
linearity.

Runtimes (this machine): ~0.07 s `--quick`, ~0.08 s default full.
