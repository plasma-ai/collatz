---
name: theory/wall/wallb/d4_d5/L302_tao_mechanism/evidence
desc: |
  Machine evidence for L302: the one-odd-class identity behind the
  nu2 law by enumeration for all six (q, c), the exact geometric
  census at level 18 with all six tables identical, the conjugation
  identity at q in {3, 5, 9}, the drift-port signs by integer power
  comparison, and the exact E[a] = 2 partial-sum identity.
tags: []
sources: []
created: 2026-07-24T03:21:11Z
updated: 2026-09-09T07:37:27Z
---

# theory/wall/wallb/d4_d5/L302_tao_mechanism/evidence

[[theory/wall/wallb/d4_d5/L302_tao_mechanism/_index|..]]

[[theory/wall/wallb/d4_d5/L302_tao_mechanism/evidence/main.py|main.py]]: ...

[[theory/wall/wallb/d4_d5/L302_tao_mechanism/evidence/verify/_index|verify/]]: The retained earlier batch's subject-6 report on L302’s frozen reconstruction and
repointed supply; historical refuted-as-stated verdict and source
provenance, with no new verification or standing change.

***

`main.py` (exact integer/Fraction arithmetic, deterministic, exit 0 =
green; `--quick` ~0.1 s, full ~0.7 s) checks, in order: the
one-odd-class identity -- {odd n : v_2(q n + c) = i} is one odd class
mod 2^(i+1) with (q r + c) == 2^i mod 2^(i+1) -- by full enumeration
for all six (q, c) in {3, 5, 9} x {+-1} at i <= 10; the exact
geometric census (counts of a(n) = i over odd n in (0, 2^(A+2)) equal
2^(A+1-i)) with ALL SIX (q, c) tables identical, at the committed
level A = 18 in full mode (A = 12 quick), with the table written to
`output/nu2_census.md` (courtesy snapshot, zero evidentiary weight);
the conjugation identity v_2(q n - 1) = v_2(q(-n) + 1) at q in
{3, 5, 9} on odd n < 10^5 (10^4 quick); the drift-port signs
sign(L_q - 2) = sign(q - 4) by integer power comparison; and the
exact partial-sum identity sum_{i<=K} i 2^-i = 2 - (K + 2) 2^-K on
the ladder K <= 20 and at K = 60, behind E[a] = 2.

[[theory/wall/wallb/d4_d5/L302_tao_mechanism/evidence/verify/report|The retained report of the later batch verification records the assessment of the frozen M1–M5 reconstruction and its repointed supply]].
Its [[theory/wall/wallb/d4_d5/L302_tao_mechanism/evidence/verify/_index|verification home links the exact original report and source provenance]].
Retention does not lift the existing stale marker or extend the reported
assessment to the cited external paper.
