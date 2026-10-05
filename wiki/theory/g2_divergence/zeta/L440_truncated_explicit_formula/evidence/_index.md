---
name: theory/g2_divergence/zeta/L440_truncated_explicit_formula/evidence
desc: |
  Machine evidence for L440: the per-y identity exhaustively at
  modest depth, window counts and deep-range survivor sets over a
  full window both signs, the F-1 boundary witness, the +1 mirror
  check, and middle-range measurements clearly labeled as data.
tags: []
sources: []
created: 2026-07-23T22:56:00Z
updated: 2026-09-05T00:54:50Z
---

# theory/g2_divergence/zeta/L440_truncated_explicit_formula/evidence

[[theory/g2_divergence/zeta/L440_truncated_explicit_formula/_index|..]]

[[theory/g2_divergence/zeta/L440_truncated_explicit_formula/evidence/main.py|main.py]]: ...

[[theory/g2_divergence/zeta/L440_truncated_explicit_formula/evidence/verify/_index|verify/]]: Second-route check for L440 from the fresh-context adversarial
round: the per-y identity closed over ALL residues (A <= 6, three
cap choices including the boundary cap = A, both signs),
blind-range counts at small windows including the L = A edge, the
deep range checked against an independent orbit-closure cycle
finder consuming no census list, and an A > L corner survey
outside the claimed hypothesis (set equality held at every
surveyed corner). Exit 0 = all attacks survived.

***

`main.py` (exact integer arithmetic, deterministic, exit 0 = green;
~0.5 s `--quick` at window 2^12, ~12 s full at window 2^16): checks
the per-y identity as an exact multiset comparison over all 2^A
words, counts blind-range survivors against 2^{A+L-j}, compares the
deep-range survivor SET to the closure-verified cycle lists and its
count to N_d(A), re-measures the middle-range transient (data, not
a claim), witnesses the F-1 hypothesis boundary at (A, L) = (11, 7),
and runs a corrupted-C falsifiability probe.
