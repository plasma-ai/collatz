---
name: borda_2023_reciprocals_fractional_parts
title: "Borda (2023): remarks on sums of reciprocals of fractional parts"
desc: |
  Borda (2023; Acta Arith. 212 (2024)): precise asymptotics for the sums
  of 1/||n alpha|| and 1/(n ||n alpha||) up to N for general irrationals
  through continued fractions; the corpus consumes two proof steps: the
  pigeonhole count |{n <= N : ||n alpha|| <= t}| <= 4 q_{K+1} t + 1 for
  q_K <= N < q_{K+1} (page 4) and the Legendre step q_k | n whenever
  ||n alpha|| < 1/(2n) with q_k <= n < q_{k+1} (page 6).
tags: []
sources: []
license: CC-BY-4.0
created: 2026-09-09T18:12:46Z
updated: 2026-10-07T10:57:54Z
---

# Borda (2023): remarks on sums of reciprocals of fractional parts

[[_index|..]]

[[borda_2023_reciprocals_fractional_parts/borda_2023_reciprocals_fractional_parts.pdf|borda_2023_reciprocals_fractional_parts.pdf]]: ...

[[borda_2023_reciprocals_fractional_parts/theorem_3|theorem_3]]: Theorem 3 (page 3): for irrational alpha, c > 0, K >= 0 and
q_K <= N < q_{K+1}, the sum of 1/||n alpha|| over n <= N with
||n alpha|| >= c/N is 2N log N + O((a_{K+1}^{1/2} + log s_{K+1}) N);
inside its proof (page 4): |{1 <= n <= N : ||n alpha|| <= t}| <=
4 q_{K+1} t + 1, by best approximation and pigeonhole.

[[borda_2023_reciprocals_fractional_parts/theorem_4|theorem_4]]: Theorem 4 (page 5): for irrational alpha, K >= 0 and q_K <= N < q_{K+1},
the sum of 1/(n ||n alpha||) up to N equals (log N)^2 plus (pi^2/6) s_K
plus a_{K+1} sum_{j <= N/q_K} 1/j^2 plus an error O(sum_{k <= K+1}
a_k^{1/2} log a_k + (log s_{K+1}) log N); inside its proof (page 6):
for q_k <= n < q_{k+1}, ||n alpha|| < 1/(2n) implies q_k | n, by
Legendre's theorem.

***

## Source and access

Bence Borda, *Remarks on sums of reciprocals of fractional parts*,
[arXiv:2305.07394v1](https://arxiv.org/abs/2305.07394) [math.NT], 12 May 2023,
13 pages, the only version. The arXiv record gives the journal reference Acta
Arithmetica **212** (2024), 373–389, DOI
[10.4064/aa230512-1-1](https://doi.org/10.4064/aa230512-1-1), which Crossref
confirms (title, journal, volume, pages, year); the journal version was not
inspected, and page numbers below refer to the arXiv PDF. Inspected copy:
`https://arxiv.org/pdf/2305.07394v1`. Held as
[borda_2023_reciprocals_fractional_parts.pdf](borda_2023_reciprocals_fractional_parts.pdf):
193,288 bytes. The arXiv record for v1 states the Creative Commons Attribution
4.0 license (https://creativecommons.org/licenses/by/4.0/). Its stamp reads
"arXiv:2305.07394v1 [math.NT] 12 May 2023". The copy carries no printed usage
notice.

## Digest and reading status

The paper studies the Diophantine sums Σ_{n=1}^{N} 1/‖nα‖ and
Σ_{n=1}^{N} 1/(n‖nα‖) (1), ‖·‖ the distance to the nearest integer,
removing the constant-factor gap left by Beresnevich–Haynes–Velani.
Theorem 1 (page 2): for badly approximable α the sums are
2N log N + O(N) and (log N)² + O(log N). Theorem 2 (page 2): for c > 0
and a positive nondecreasing φ on (0, ∞), for almost every α, with the
cutoff ‖nα‖ ≥ c/N in the first sum, the error terms are
O(N φ(log N)^{1/2}) and O(φ(log N) + log N log log N) whenever
Σ 1/φ(k) < ∞, and when the series diverges the sets of N on which the
sums are at least 2N log N + N φ(log N)^{1/2}, respectively
(log N)² + φ(log N), have upper asymptotic density 1 for almost every
α; the footnote sets log x := log max{e, x} in every error
term. § 2 (page 3) fixes α irrational with continued fraction
[a_0; a_1, a_2, …], convergents p_k/q_k and s_K = Σ_{k=1}^{K} a_k,
citing Khinchin's *Continued Fractions* (reference [26]) for the theory.
[[borda_2023_reciprocals_fractional_parts/theorem_3|Theorem 3]]
(page 3): for any c > 0, K ≥ 0 and q_K ≤ N < q_{K+1},
Σ_{n≤N, ‖nα‖≥c/N} 1/‖nα‖ = 2N log N + O((a_{K+1}^{1/2} + log s_{K+1})N),
and if also 4(c a_{K+1})^{1/2} q_K ≤ N the sum is at least
2N log N + q_{K+1} − O((log s_{K+1})N), the implied constants depending
only on c. Its proof (pages 3–5) writes the sum as an integral of the
counting function |{1 ≤ n ≤ N : c/N ≤ ‖nα‖ ≤ t}| (3) and treats three
ranges of t; in the range [c/N, R/N] it uses the count bound that the
corpus quotes (page 4): for 1 ≤ n < n′ ≤ N, 1 ≤ n′ − n < q_{K+1}, so by
the best rational approximation property of convergents
‖n′α − nα‖ ≥ ‖q_K α‖ ≥ 1/(2q_{K+1}), and the pigeonhole principle gives
|{1 ≤ n ≤ N : ‖nα‖ ≤ t}| ≤ 4q_{K+1} t + 1.
[[borda_2023_reciprocals_fractional_parts/theorem_4|Theorem 4]]
(page 5): for K ≥ 0 and q_K ≤ N < q_{K+1},
Σ_{n=1}^{N} 1/(n‖nα‖) = (log N)² + (π²/6) s_K +
a_{K+1} Σ_{1≤j≤N/q_K} 1/j² + O(Σ_{k=1}^{K+1} a_k^{1/2} log a_k +
(log s_{K+1}) log N), with a universal implied constant. Its proof
(pages 6–7) opens with the Legendre step the corpus quotes: for
0 ≤ k ≤ K and q_k ≤ n < q_{k+1}, if ‖nα‖ < 1/(2n) then by Legendre's
theorem [26, p. 30] q_k | n. § 3 (pages 10–12) carries the results to
fractional parts (Theorem 5), to shifts ‖nα + β‖ for badly approximable
α (Theorem 6) and to badly approximable vectors (Theorem 7). Nothing
beyond the two quoted steps is consumed.

The corpus consumes the paper once, on a research route at tier 0, and
consumes proof steps rather than theorems.
[[../wiki/research/g1_tower/shared_break_ledger_l428/routes/burst_energy_floor/_index|burst_energy_floor]]
quotes the page-4 count bound verbatim as the "published carrier" of its
cumulative floor: rearranging, the k-th smallest of ‖nα‖ over n ≤ X is
at least (k − 1)/(4q_{K+1}), whence its display
Σ_{n≤N} F(D_n) ≥ ln 2 · N(N − 1)/(8 q_{K+1}) for any N distinct depths
below the certified continued-fraction horizon of log₂ 3 — the two
lines after the quotation are the route's; and it quotes the page-6
Legendre step ("If ‖nα‖ < 1/(2n), then … we have q_k | n") as its
Legendre rigidity, the R → Z_2 bridge placing every sub-Legendre-cheap
depth on a convergent-denominator progression. Both quotations agree
with the print word for word, the second eliding the citation
"by Legendre's theorem [26, p. 30]". Cautions for that use: the count
bound is a step inside the proof of Theorem 3 under its standing
hypotheses (α irrational, q_K ≤ N < q_{K+1}; the proof has also assumed
N > 4c at that point, which the two quoted sentences do not use), and
the Legendre step is a step inside the proof of Theorem 4 with k the
index of the window q_k ≤ n < q_{k+1}. On the shelf the paper sits
beside
[[beresnevich_leong_2017_inhomogeneous_shifted/_index|Beresnevich–Leong (2017)]],
the route's shifted-target carrier. No claim consumes it.

**Read status: claims checked.** Theorems 3 and 4 and the two consumed
proof passages were read clause by clause on the page images of pages
3–6; § 1, § 3 and the reference list were read in the text layer.
No proof is verified; the journal version was not inspected.

## Extracted results

- [[borda_2023_reciprocals_fractional_parts/theorem_3|Theorem 3 and the count bound in its proof]].
- [[borda_2023_reciprocals_fractional_parts/theorem_4|Theorem 4 and the Legendre step in its proof]].
