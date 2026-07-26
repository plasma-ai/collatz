---
name: wall/foundations/L30_golden_mean_conjugacy/evidence
desc: |
  Machine evidence for L30: the level-k Terras bijection
  (exhaustive through k = 14), the substitution round trip and
  golden-mean parsing counted against Fibonacci, the itinerary
  identity pi = psi o Q with the no-11 certificate, the
  preimage-count shadow mod 2^k, the exact-Fraction Markov ledger
  with the nonatomicity bound, and the Haar defect counts.
tags: []
sources: []
created: 2026-07-23T20:14:14Z
updated: 2026-07-23T20:14:14Z
---

# wall/foundations/L30_golden_mean_conjugacy/evidence

[[wall/foundations/L30_golden_mean_conjugacy/_index|..]]

[[wall/foundations/L30_golden_mean_conjugacy/evidence/main.py|main.py]]:
Exact verifier (exit 0 = green, ~0.15 s --quick, ~0.8 s full): the
level-k Terras bijection exhaustively through k = 14 with prefixes probed
at offsets through 2^100, the substitution round trip and golden-mean
parsing counted against Fibonacci F(L+2), the itinerary identity
pi = psi o Q with the no-11 certificate on exhaustive plus large
starters, the preimage-count shadow exhaustive mod 2^k, the
exact-Fraction Markov ledger with the nonatomicity bound
mu[w] <= (1/2)^floor(m/2), and the Haar defect (3/2 on even balls, 1/2
on odd) by exhaustive counting. Integers and Fractions only.

***

`main.py` (exact integer and Fraction arithmetic, deterministic,
exit 0 = green; `--quick` ~0.15 s, full ~0.8 s) checks, in order: the
Terras core of (ii), exhaustively at every level k <= 14 (residues
mod 2^k biject onto length-k T-parity words; prefixes depend only on
the residue, probed with offsets through 2^100; quick k <= 10); the
substitution round trip of (iii) (psi injective with
parse(psi(t)) = t over all inputs of length <= 14, and every
golden-mean word of length <= 22 parses uniquely, with the word
counts matching Fibonacci F(L+2) as a completeness certificate; quick
14 -> 10, 22 -> 16); the itinerary identity pi = psi o Q with the
no-11 certificate on n <= 10^4 exhaustive plus large starters through
2^100 + 27 at 64 T-steps each (quick: 10^3, 32 steps); the
preimage-count shadow of (i)/(iv), exhaustive mod 2^k for k <= 12
(quick 8); the exact-Fraction Markov ledger of (v) on all admissible
cylinders of length <= 16 (stationarity, total mass 1, shift
invariance, mu[1] = 1/3, mu[11] = 0, the nonatomicity bound
mu[w] <= (1/2)^floor(m/2); quick 12); and the Haar defect of (v) by
exhaustive counting (preimage share 3/2 on every even ball, 1/2 on
every odd ball, at ball level j = 6 counted mod 2^10; quick j = 4).
The infinite-level homeomorphy statements are warranted by the proof;
the checks pin every finite shadow they stand on.
