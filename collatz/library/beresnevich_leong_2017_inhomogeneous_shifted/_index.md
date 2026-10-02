---
name: library/beresnevich_leong_2017_inhomogeneous_shifted
title: "Beresnevich–Leong (2017): sums of reciprocals of {nα − γ}"
desc: |
  Beresnevich–Leong (2017, arXiv preprint): explicit upper bounds for
  the sums of 1/{n alpha - gamma} and 1/||n alpha - gamma|| over
  0 <= n <= N with the closest term removed, for every irrational alpha
  and real shift gamma, via the three distance theorem; Corollary 1 gives
  8N(log q_K + 1) + 4q_{K+1}(log(N/q_K) + 2) for q_K <= N < q_{K+1}.
tags: []
sources: []
license: reserved
created: 2026-09-09T18:11:45Z
updated: 2026-09-09T19:05:06Z
---

# Beresnevich–Leong (2017): sums of reciprocals of {nα − γ}

[[library/_index|..]]

[[library/beresnevich_leong_2017_inhomogeneous_shifted/beresnevich_leong_2017_inhomogeneous_shifted.pdf|beresnevich_leong_2017_inhomogeneous_shifted.pdf]]: ...

[[library/beresnevich_leong_2017_inhomogeneous_shifted/corollary_1|corollary_1]]: Corollary 1 (page 3): for irrational alpha with convergents p_k/q_k,
N in N, K the largest integer with q_K <= N, real gamma and n* the
index in [0, N] minimizing ||n alpha - gamma||, the sum of
1/||n alpha - gamma|| over 0 <= n <= N, n != n*, is at most
8N(log q_K + 1) + 4q_{K+1}(log(N/q_K) + 2).

***

## Source and access

Victor Beresnevich and Nicol Leong, *Sums of reciprocals and the three distance
theorem*, [arXiv:1712.03758v1](https://arxiv.org/abs/1712.03758) [math.NT], 11
December 2017, 15 pages, the only version; a footnote records EPSRC grant
EP/J018260/1. The arXiv record carries no journal reference and no DOI, and a
Crossref bibliographic query on the title and authors returned no matching
record, so no journal version is asserted here. Inspected copy: the arXiv PDF
(`https://arxiv.org/pdf/1712.03758v1`). Held as
[beresnevich_leong_2017_inhomogeneous_shifted.pdf](beresnevich_leong_2017_inhomogeneous_shifted.pdf):
192,982 bytes, SHA-256
`471c16d7c38811d85b1d88a33617be014b17c0a79c47ff7c43a88721db04ffa8`. The arXiv
record names arXiv's non-exclusive distribution license (arXiv:1712.03758),
every other right reserved. Its stamp reads "arXiv:1712.03758v1 [math.NT] 11 Dec
2017"; page numbers below refer to it. The copy carries no printed usage notice.

## Digest and reading status

Notation (page 1): [x], {x} = x − [x] and ‖x‖ are the integer part,
fractional part and distance to the nearest integer; α ∈ R is
irrational and γ ∈ R throughout. The object is

    T_N(α, γ) := Σ_{0≤n≤N, n≠n′} 1/{nα − γ}   (1),

where N ∈ N and n′ ∈ [0, N] is the (unique, α being irrational) integer
with {n′α − γ} = min_{0≤n≤N} {nα − γ} (2); the closest term is removed
because it cannot be bounded in terms of N and α. Page 2 fixes the
continued fraction α = [a_0; a_1, a_2, …] with convergents p_k/q_k,
q_{k+1} = a_{k+1} q_k + q_{k−1}, p_{k+1} = a_{k+1} p_k + p_{k−1}
(k ≥ 0), p_0 = a_0, p_{−1} = 1, q_0 = 1, q_{−1} = 0 (3), and
q_{k+1} p_k − q_k p_{k+1} = (−1)^{k+1} (4). Theorem 1 (page 2): for
N ∈ N, α ∈ R \ Q, K = K(N, α) the largest integer with q_K ≤ N, γ ∈ R
and n′ given by (2),

    T_N(α, γ) < 4N(log q_K + 1) + 2q_{K+1}(log(N/q_K) + 1)   (5)

and Σ_{0≤n≤N, n≢n′ (mod q_K)} 1/{nα − γ} < 4N(log q_K + 1) (6).
Remark 1 (page 3): q_k(−α) = q_k(α), so Theorem 1 applies to −α, and
1 < 1/{x} + 1/{−x} − 1/‖x‖ ≤ 2 (7).
[[library/beresnevich_leong_2017_inhomogeneous_shifted/corollary_1|Corollary 1]]
(page 3): with N, α, p_k/q_k, K as in Theorem 1, γ ∈ R and n* ∈ [0, N]
with ‖n*α − γ‖ = min_{0≤n≤N} ‖nα − γ‖,

    Σ_{0≤n≤N, n≠n*} 1/‖nα − γ‖
      ≤ 8N(log q_K + 1) + 4q_{K+1}(log(N/q_K) + 2)   (8),

proved from Theorem 1 at α and −α through (7), n* being n′ or n″ and
the other of the two at distance at least ½‖q_K α‖ ≥ 1/(4q_{K+1}) from
γ. § 2 states the three distance theorem (Theorem 2) and its full form
with the order of the gaps (Theorem 3, pages 4–5, "not new", proved in
§ 2.1 on pages 6–7); the proof of Theorem 1 from Theorem 3 occupies
pages 8–11 (§ 3.1 the semi-homogeneous case, § 3.2 arbitrary γ); § 4
(pages 11–13) gives Theorem 4 (page 12), the analog of Theorem 1 for
T_N^b(α, γ) = Σ_{0≤n≤N, n≠n′} 1/{nα − γ}^b with explicit constants in
the cases b > 1 and b < 1, and Remark 6 (page 13), which notes that a
nearest-integer analog follows as in Corollary 1 and leaves bounds for
the weighted sums Σ 1/(n^a {nα − γ}^b) and Σ 1/(n^a ‖nα − γ‖^b), a ≥ 0,
b > 0, to the reader by partial summation. Nothing past Corollary 1 is
consumed.

The corpus consumes Corollary 1 once, on a research route at tier 0.
[[research/g1_tower/shared_break_ledger_l428/routes/burst_energy_floor/_index|burst_energy_floor]]
names it as the inhomogeneous variant of its cumulative floor "at any
fixed shift γ (moving/shifted targets)", citing this file and recording that all
constants are printed and that the bound holds for all irrational α; the passage
from the reciprocal sum to a lower bound on Σ ‖nα − γ‖ ("+ Cauchy–Schwarz, one
log worse") is the route's own and is not displayed there. Cautions for that
use: the corollary excludes the index n* of the closest point, whose term can be
arbitrarily large, so a consumer summing over all indices must treat that term
separately; the sum runs over 0 ≤ n ≤ N; and K is defined by q_K ≤ N < q_{K+1}.
On the shelf the paper sits beside the three distance theorem of
[[library/alessandri_berthe_1998_three_distance_theorems/_index|Alessandri–Berthé
(1998)]] and the homogeneous sums of
[[library/borda_2023_reciprocals_fractional_parts/_index|Borda (2023)]], the
route's other carrier. No claim consumes it.

**Read status: claims checked.** Theorem 1, Remark 1 and Corollary 1
were read clause by clause on the page images of pages 2–3; the
definitions (1)–(4) of pages 1–2 and the rest of the paper were read in
the text layer for structure. Corollary 1's proof (page 3) was read on
the page image and is not verified; Theorem 1's proof (pages 8–11) and
Theorem 3 were not read.

## Extracted result

- [[library/beresnevich_leong_2017_inhomogeneous_shifted/corollary_1|Corollary 1: the shifted nearest-integer reciprocal sum bound]].
