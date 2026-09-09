---
name: library/borda_2023_reciprocals_fractional_parts/theorem_4
title: "Theorem 4 and the Legendre step in its proof"
desc: |
  Theorem 4 (page 5): for irrational alpha, K >= 0 and q_K <= N < q_{K+1},
  the sum of 1/(n ||n alpha||) up to N equals (log N)^2 plus (pi^2/6) s_K
  plus a_{K+1} sum_{j <= N/q_K} 1/j^2 plus an error O(sum_{k <= K+1}
  a_k^{1/2} log a_k + (log s_{K+1}) log N); inside its proof (page 6):
  for q_k <= n < q_{k+1}, ||n alpha|| < 1/(2n) implies q_k | n, by
  Legendre's theorem.
tags: []
sources: []
created: 2026-09-09T18:12:46Z
updated: 2026-09-09T18:12:46Z
---

# Theorem 4 and the Legendre step in its proof

[[library/borda_2023_reciprocals_fractional_parts/_index|Source digest]]

## Statement

Setting (§ 2, page 3): α irrational with continued fraction
[a_0; a_1, a_2, …], convergents p_k/q_k, s_K = Σ_{k=1}^{K} a_k, and
log x := log max{e, x} in error terms.

Theorem 4 (page 5). For any K ≥ 0 and q_K ≤ N < q_{K+1},

    Σ_{n=1}^{N} 1/(n‖nα‖)
      = (log N)² + (π²/6) s_K + a_{K+1} Σ_{1≤j≤N/q_K} 1/j² +
          O(Σ_{k=1}^{K+1} a_k^{1/2} log a_k + (log s_{K+1}) log N)

with a universal implied constant.

The Legendre step (page 6, the opening of the proof), quoted as
printed: "Let 0 ≤ k ≤ K, and consider the integers q_k ≤ n < q_{k+1}.
If ‖nα‖ < 1/(2n), then by Legendre's theorem [26, p. 30] we have
q_k | n." Reference [26] is A. Khinchin, *Continued Fractions*,
University of Chicago Press, 1964. The proof continues: a multiple
n = jq_k satisfies ‖jq_k α‖ < 1/(2jq_k) if and only if
j < (2q_k ‖q_k α‖)^{−1/2}.

## Proof and use

**Read status: claims checked; proof not verified.** The statement was
read on the page image of page 5 and the quoted step on the page image
of page 6 of the arXiv PDF (SHA-256 `b2120ab4…`, identified on the
source digest); the reference list was read in the text layer. The
proof (pages 6–7) separates the terms with ‖nα‖ < 1/(2n), which the
Legendre step confines to multiples of the q_k, from the rest, handled
by summation by parts against
[[library/borda_2023_reciprocals_fractional_parts/theorem_3|Theorem 3]];
it was read for structure only, and the deduction q_k | n from
Legendre's theorem was not checked here.

Use.
[[research/g1_tower/shared_break_ledger_l428/routes/burst_energy_floor/_index|burst_energy_floor]]
quotes the step ("If ‖nα‖ < 1/(2n), then … we have q_k | n", citing
Khinchin p. 30) as its Legendre rigidity: at α = log₂ 3, every block
depth whose demand falls below ln 2/(2D) is a multiple of the certified
rung q_k of its window, so sub-Legendre-cheap depths ride the
progressions q_k Z — the route's R → Z_2 bridge and its
[[research/g1_tower/shared_break_ledger_l428/leads/quantized_record_improvement/_index|quantized_record_improvement]]
lead's rigidity half. Cautions: the step is a proof step, not a
numbered statement; k is the index with q_k ≤ n < q_{k+1}; the
inequality is strict, ‖nα‖ < 1/(2n); and the journal pagination differs
from the arXiv pages used here.
