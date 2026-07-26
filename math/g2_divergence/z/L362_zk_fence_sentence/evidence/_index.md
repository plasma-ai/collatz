---
name: g2_divergence/z/L362_zk_fence_sentence/evidence
desc: |
  Machine evidence for L362: the twin conjugation sweep, the affine
  sign datum as a formal coefficient identity over all length-12
  words, exact mechanical-word generation at seven rational
  intercepts with the bracket and cap inequalities in big integers,
  minimal twin realizers with the 3z cap and the 2.9658 ratio pin,
  the D1 boundary discrepancy pattern, an aperiodicity guard, and
  three negative controls. Exact integers only; exit 0 = green.
tags: []
sources: []
created: 2026-07-24T01:53:06Z
updated: 2026-07-24T05:14:54Z
---

# g2_divergence/z/L362_zk_fence_sentence/evidence

[[g2_divergence/z/L362_zk_fence_sentence/_index|..]]

[[g2_divergence/z/L362_zk_fence_sentence/evidence/main.py|main.py]]: The minus
side and the word combinatorics: the conjugation lemma on swept seeds, the sign
datum as a formal affine-coefficient identity over all 4096 length-12 words,
exact power-compare generation of the W_gamma prefixes at seven rational
intercepts with the mechanical bracket and cap, the twin cap on bit-forced
minimal realizers (k = 400/800) with the 2.9658 extremal-ratio pin, the D1
boundary discrepancy, the zero-orbit density and aperiodicity guard, and three
negative controls. `--quick` ~0.2 s, full ~0.4 s.

[[g2_divergence/z/L362_zk_fence_sentence/evidence/verify/_index|verify/]]:
Second-route check for L362 from the fresh-context adversarial round: an
independent 2-adic lifting engine computes minimal twin realizers at the seven
evidence intercepts (length 800) and 40 fresh intercepts, hunting a cap
violation z_i >= 3z -- held everywhere (max ratio 2.8656; the 2.9658 pin
re-derived at gamma = 99/100); the conjugation identity swept on [-10^4, 10^4];
B(u) >= 0 over all 2^14 length-14 words; D1 at exact irrational intercepts. Exit
0 = all attacks survived.

***

***

Run `python main.py --quick` (or full, no flag); exit 0 = green.
Design notes and the ratio-pin provenance live in the module docstring.
