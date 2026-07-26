---
name: g2_divergence/b1/L9_bad_set_structure/evidence
desc: |
  Machine evidence for L9: exact C/T orbit interleaving (the bridge
  in its strongest form), the Syr bridge on odds, orbit-minimum
  agreement, forward-closure invariance, trivial-cycle exhibits,
  small-scale floor consistency, and the full (a)/(c)/(d) structure
  theory exercised on the inhabited 3n-1 cousin.
tags: []
sources: []
created: 2026-07-23T20:08:59Z
updated: 2026-07-23T21:54:54Z
---

# g2_divergence/b1/L9_bad_set_structure/evidence

[[g2_divergence/b1/L9_bad_set_structure/_index|..]]

[[g2_divergence/b1/L9_bad_set_structure/evidence/main.py|main.py]]: Deterministic
verifier (exit 0 = green; --quick ~0.2 s at N = 2000, full ~1.5 s at N =
20000): exact integer checks of the C/T bridge in its strongest interleaving
form with orbit-minimum agreement, the Syr bridge on odds, orbit-invariance of
the reaches-1 flag, the trivial cycles, small-scale floor consistency with the
cited verification, and the (a)/(c)/(d) structure theory on the inhabited 3n-1
cousin.

***

`main.py` (exact integer arithmetic, deterministic, exit 0 = green;
`--quick` ~0.2 s at N = 2000, full ~1.5 s at N = 20000) checks, in
order: the C/T bridge in its strongest form (the C-orbit cut at 1 is
EXACTLY the T-orbit with each odd value m immediately followed by
3m + 1 -- value-set containment, intermediate identification,
contains-1 agreement, and orbit-minimum agreement all follow); the Syr
bridge on odds (Syr-orbit = odd T-orbit values, in order); the trivial
cycles 1 -> 4 -> 2 -> 1 (C) and 1 -> 2 -> 1 (T); small-scale floor
consistency (every n <= N reaches 1 under C -- consistency with the
cited verification, never a re-run of it); and the (a)/(c)/(d)
structure theory on the 3n-1 cousin, where the bad-set analog is
genuinely inhabited: every orbit resolves, bad elements exist (5, 17
and their trees), the reaches-1 flag is orbit-invariant with both flag
values present, and every bad element is eventually periodic with a
cycle avoiding 1 that stays bad, attains its orbit minimum m, and
never dips below m from m onward.
