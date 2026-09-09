---
name: library/borda_2023_reciprocals_fractional_parts/theorem_3
title: "Theorem 3 and the count bound in its proof"
desc: |
  Theorem 3 (page 3): for irrational alpha, c > 0, K >= 0 and
  q_K <= N < q_{K+1}, the sum of 1/||n alpha|| over n <= N with
  ||n alpha|| >= c/N is 2N log N + O((a_{K+1}^{1/2} + log s_{K+1}) N);
  inside its proof (page 4): |{1 <= n <= N : ||n alpha|| <= t}| <=
  4 q_{K+1} t + 1, by best approximation and pigeonhole.
tags: []
sources: []
created: 2026-09-09T18:12:46Z
updated: 2026-09-09T18:12:46Z
---

# Theorem 3 and the count bound in its proof

[[library/borda_2023_reciprocals_fractional_parts/_index|Source digest]]

## Statement

Setting (§ 2, page 3): for the rest of the paper α is an irrational
number with continued fraction α = [a_0; a_1, a_2, …] and convergents
p_k/q_k = [a_0; a_1, a_2, …, a_k]; s_K = Σ_{k=1}^{K} a_k; ‖·‖ is the
distance to the nearest integer; in error terms
log x := log max{e, x} (footnote, page 1).

Theorem 3 (page 3). Let c > 0 be an arbitrary constant. For any K ≥ 0
and q_K ≤ N < q_{K+1},

    Σ_{n=1, ‖nα‖≥c/N}^{N} 1/‖nα‖
      = 2N log N + O((a_{K+1}^{1/2} + log s_{K+1}) N).

If in addition 4(c a_{K+1})^{1/2} q_K ≤ N, then

    Σ_{n=1, ‖nα‖≥c/N}^{N} 1/‖nα‖ ≥ 2N log N + q_{K+1} − O((log s_{K+1}) N).

The implied constants depend only on c.

The count bound (page 4, inside the proof, in the estimate of the
integral over [c/N, R/N]), quoted as printed: "For any 1 ≤ n < n′ ≤ N
we have 1 ≤ n′ − n < q_{K+1}, hence by the best rational approximation
property of continued fraction convergents,
‖n′α − nα‖ ≥ ‖q_K α‖ ≥ 1/(2q_{K+1}). The pigeonhole principle thus shows
that

    |{1 ≤ n ≤ N : ‖nα‖ ≤ t}| ≤ 4q_{K+1} t + 1,"

followed by (7), the bound ≪ q_{K+1} log R for the integral over that
range.

## Proof and use

**Read status: claims checked; proof not verified.** The statement and
the quoted passage were read on the page images of pages 3–4 of the
arXiv PDF (SHA-256 `b2120ab4…`, identified on the source digest). The
proof (pages 3–5) splits the integral representation (3) of the sum over
[c/N, R/N], [R/N, 1/2] and [1/2, ∞) with R = (s_K + N/q_K)/8 + c, uses a
classical discrepancy estimate on the middle range and the count bound
with a q_K-divisibility split on the first; it was read for structure
only. At the point of the quoted passage the proof has assumed N > 4c;
the two quoted sentences use only α irrational and N < q_{K+1}.

Use.
[[research/g1_tower/shared_break_ledger_l428/routes/burst_energy_floor/_index|burst_energy_floor]]
quotes the passage verbatim as the published carrier of its cumulative
burst-energy floor, adding the standing hypotheses "any irrational α,
any K ≥ 0, q_K ≤ N < q_{K+1}" and pinning this file's SHA-256; its two
following lines — the k-th smallest ‖nα‖ over n ≤ X is at least
(k − 1)/(4q_{K+1}), so N distinct depths D_n ≤ X carry
Σ F(D_n) ≥ ln 2 · N(N − 1)/(8 q_{K+1}) — are the route's own
rearrangement, not the paper's. Cautions: the bound counts
1 ≤ n ≤ N and is uniform in t; it is a proof step, not a numbered
statement, so it carries no label to cite beyond "page 4, proof of
Theorem 3"; and the journal pagination differs from the arXiv pages
used here.
