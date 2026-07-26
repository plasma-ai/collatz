---
name: g2_divergence/div/L329_inblock_dwell_rigidity/evidence
desc: |
  Machine evidence for L329: exhaustive dichotomy and exclusion
  sweeps on full blocks, W-recurrence vs brute enumeration, Lemma T
  bijectivity, the run-count law on the four reference orbits,
  exact-rational delta and hover certificates, and the dwell census
  fence. Exact integer/Fraction arithmetic; exit 0 = green.
tags: []
sources: []
created: 2026-07-23T23:41:07Z
updated: 2026-07-24T04:31:10Z
---

# g2_divergence/div/L329_inblock_dwell_rigidity/evidence

[[g2_divergence/div/L329_inblock_dwell_rigidity/_index|..]]

[[g2_divergence/div/L329_inblock_dwell_rigidity/evidence/main.py|main.py]]: Ten-leg
exact verifier (int/Fraction only, ~0.2 s full): the letter dichotomy and the
no-11 / no-222 exclusions exhaustively on full blocks j = 2..12, the
complement identity to j = 60, the word count W by brute enumeration vs DP
with its recurrence and (4/3)^m bound, Lemma T's parity-vector bijection to
N = 11, the run-count law on the four reference orbits, the exact-rational
suppression and hover certificates (including 2^79 < 3^50), the L*(j) census
two ways, and the dwell-census fence datum for every odd x < 2^17.

[[g2_divergence/div/L329_inblock_dwell_rigidity/evidence/verify/_index|verify/]]:
Second-route check for L329 from the fresh-context adversarial round: a broad
in-vivo sweep (~5000 orbits) verifying the run-count law per-orbit and the sharp
pin CROSS-ORBIT (entries of different orbits sharing a (j, word) class agree mod
2^{E(word)} exact), a constructive Lemma T inverse at N = 25 (bit-lift
reconstruction on 300 parity vectors), and the fence (f) greedy
realizer-interval mechanism run for 300 letters at j = 12 and j = 20. Exit
0 = all attacks survived.

***

Run `python3 main.py --quick` for the fast pass; full mode extends
the sweeps and reproduces the j = 12..16 dwell-census fence exactly.
