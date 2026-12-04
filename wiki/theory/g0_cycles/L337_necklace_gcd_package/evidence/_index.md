---
name: theory/g0_cycles/L337_necklace_gcd_package/evidence
desc: |
  Machine evidence for L337, exact integers throughout: the
  standard-word ladder from an exact log2 3 enclosure (level 43 =
  the corner integer), the bilinear laws and continuant recursion
  against direct word evaluation, the N2 closed form exactly to
  j = 13 and mod primes to the corner level, the convention rider,
  N5 and N5-general at all 78 pairs, N6 instances with the
  gcd(D_4, D_11) = 23 and 929-sharpness legs, and
  exhaustive-rotation conductor maximality at small levels.
tags: []
sources: []
created: 2026-07-24T11:50:04Z
updated: 2026-12-04T02:12:50Z
---

# theory/g0_cycles/L337_necklace_gcd_package/evidence

[[theory/g0_cycles/L337_necklace_gcd_package/_index|..]]

[[theory/g0_cycles/L337_necklace_gcd_package/evidence/main.py|main.py]]: ...

***

From the repository root, run `uv run --no-sync python wiki/theory/g0_cycles/L337_necklace_gcd_package/evidence/main.py --quick` for the trimmed pass (19 checks) or
`uv run --no-sync python wiki/theory/g0_cycles/L337_necklace_gcd_package/evidence/main.py` for the full run (more mod-p ladder primes, more
random pairs, and the j <= 8 exhaustive rotation sweep); ~30 s in
either mode. Exact integer arithmetic throughout — the only
real-number object is the exact rational enclosure of log2 3 that
certifies the ladder's partial quotients.
