---
name: theory/g2_divergence/kl/L100_kl_count_interlock/evidence
desc: |
  Machine evidence for L100: exact-integer verification of the
  Lemma-GT exactness facts and self-witness bound, the cycle-witness
  ratio certificates on both tracks (exact and bracket forms), the
  known-cycle witness facts, Theorem' both signs, and the
  (1/4, 1/4) and (9/40, 1/4) floors against BFS ancestry counts of
  S_W at roots 4, 20, 1, and 5.
tags: []
sources: []
created: 2026-07-23T21:00:59Z
updated: 2026-12-04T02:12:50Z
---

# theory/g2_divergence/kl/L100_kl_count_interlock/evidence

[[theory/g2_divergence/kl/L100_kl_count_interlock/_index|..]]

[[theory/g2_divergence/kl/L100_kl_count_interlock/evidence/main.py|main.py]]: ...

[[theory/g2_divergence/kl/L100_kl_count_interlock/evidence/verify/_index|verify/]]: Second-route check for L100, preserved from the fresh-context
adversarial verification round: a root-universal floor sweep on
S_W (every unit-label root u <= 400, every integer x in
[u, 10^5]), Theorem' floor sweeps on the backward trees of genuine
T and T_minus (every unit root u <= 200, all three T_minus
attractors, forward-scan cross-check of the backward law), and
exact-integer certificate probes at 10x the primary evidence's
range. Exit 0 = all attacks survived.

***

From the repository root, run `uv run --no-sync python wiki/theory/g2_divergence/kl/L100_kl_count_interlock/evidence/main.py` (about a second; m-range 10^4, BFS cap 10^5) or
`uv run --no-sync python wiki/theory/g2_divergence/kl/L100_kl_count_interlock/evidence/main.py --quick` (bounds 10^3, well under a second). Exit 0
means every check passed. All arithmetic is exact integer arithmetic;
the floor checks use the cleared forms (4 cnt)^4 s >= x and
(4 cnt)^40 s^9 >= x^9, so no real-number exponentiation ever occurs.
