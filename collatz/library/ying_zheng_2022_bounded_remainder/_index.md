---
name: library/ying_zheng_2022_bounded_remainder
title: "Ying–Zheng (2022): one-sided boundedness of the local discrepancy"
desc: |
  Ying–Zheng (2022; Acta Arith. 206): for irrational alpha > 0 and
  rational c = h/k in (0, 1), the local discrepancy
  D_n(alpha, c) = sum_{j <= n} 1_{{j alpha} < c} - cn is bounded above
  (resp. below) iff k divides q_{m+2n} for all n >= 0 for some even
  (resp. odd) m >= -1, iff a type-k condition on the partial quotients
  (Theorem 1.2); the one-side-bounded alpha form a dense first-category
  set of Hausdorff dimension in (0, 1) (Theorem 1.3).
tags: []
sources: []
created: 2026-09-09T18:13:31Z
updated: 2026-09-09T19:05:06Z
---

# Ying–Zheng (2022): one-sided boundedness of the local discrepancy

[[library/_index|..]]

[[library/ying_zheng_2022_bounded_remainder/theorem_1_2|theorem_1_2]]: Theorem 1.2 (page 2): for alpha in R^+ \ Q with partial quotients a_n
and convergents p_n/q_n, and c = h/k in (0, 1) with h, k coprime,
D_n(alpha, c) = sum_{j <= n} 1_{{j alpha} < c} - cn is bounded above
(resp. below) iff some even (resp. odd) m >= -1 has k | q_{m+2n} for
all n >= 0, iff some even (resp. odd) m >= -1 has (a_0, ..., a_m) of
type-k and k | a_{m+2n} for all n >= 1.

[[library/ying_zheng_2022_bounded_remainder/ying_zheng_2022_bounded_remainder.pdf|ying_zheng_2022_bounded_remainder.pdf]]: ...

***

## Source and access

Jiangang Ying and Yushu Zheng, *On the one-sided boundedness of the local
discrepancy of {nα}-sequences*,
[arXiv:2210.08441v1](https://arxiv.org/abs/2210.08441) [math.NT], 16 October
2022, 15 pages, the only version. The arXiv record gives the journal reference
Acta Arithmetica **206** (2022), 97–114, DOI
[10.4064/aa211015-12-11](https://doi.org/10.4064/aa211015-12-11), which Crossref
confirms (title, journal, volume, pages, year); the journal version was not
inspected, and page numbers below refer to the arXiv PDF. Inspected copy:
`https://arxiv.org/pdf/2210.08441v1`, held here as
[ying_zheng_2022_bounded_remainder.pdf](ying_zheng_2022_bounded_remainder.pdf)
(234,405 bytes, SHA-256
`d29223ab7afc0fd6b38032ee9e3baded174a2fbe372b4b06fa8f3fdde6798f44`, stamp
"arXiv:2210.08441v1 [math.NT] 16 Oct 2022"). The copy carries no printed usage
notice. The consuming route prints a 63-digit string for this file's hash,
missing one `e` after `d29223ab7afc0fd6b38032e`; the hash above is the file's.

## Digest and reading status

For c ∈ (0, 1), n ≥ 0 and a sequence ω = (ω_n), the local discrepancy
at c is D_n(ω, c) := Σ_{j=1}^{n} 1_{[0,c)}(ω_j) − nc (page 1); for
θ ∈ [0, 1) and α ∈ R^+ \ Q the sequence η(α, θ) = ({nα + θ})_{n≥1} is
the rotation sequence with starting point θ. Theorem 1.1 (page 1;
Hecke, Ostrowski for sufficiency, Kesten for necessity): for any θ,
(D_n(η, c)) is bounded if and only if {nα} = c for some integer n — the
characterization carded at
[[library/kesten_1966_bounded_remainder/_index|kesten_1966_bounded_remainder]].
The paper asks when an unbounded (D_n) is bounded on one side, as Sós
showed can happen. From page 2 on, θ = 0 and c = h/k ∈ (0, 1) ∩ Q with
h, k ∈ N coprime; D_n(α, c) := D_n(η(α, 0), c); α = [a_0; a_1 a_2 ⋯]
with convergents p_n/q_n defined by p_{−2} = 0, p_{−1} = 1, q_{−2} = 1,
q_{−1} = 0, p_n = a_n p_{n−1} + p_{n−2}, q_n = a_n q_{n−1} + q_{n−2}
(n ≥ 0).
[[library/ying_zheng_2022_bounded_remainder/theorem_1_2|Theorem 1.2]]
(page 2): for α ∈ R^+ \ Q and c = h/k, the following are equivalent:
(1) (D_n(α, c)) is bounded from above (resp. below), i.e.
sup D_n(α, c) < +∞ (resp. inf D_n(α, c) > −∞); (2) there exists even
(resp. odd) m ≥ −1 such that k | q_{m+2n} for n ≥ 0; (3) there exists
even (resp. odd) m ≥ −1 such that (a_0, a_1, ⋯, a_m) is of type-k and
k | a_{m+2n} for all n ≥ 1 (type-k tuples are defined in § 4).
Theorem 1.3 (page 2): the set O_c of α ∈ R^+ \ Q with one-side-bounded
(D_n(α, c)) is dense in R^+, of the first category, and of Hausdorff
dimension in (0, 1), hence uncountable, Lebesgue-null and totally
disconnected. § 2 (pages 3–5) describes the path: Lemma 2.1 (one point
{jα}, 1 ≤ j ≤ q_n, per interval [r/q_n, (r+1)/q_n)), Proposition 2.2
(the case k | q_n: D_{q_n} = 0 and D_{lq_n + j} = D_j), Proposition 2.3
(the case k ∤ q_n, n even) and Corollary 2.4; § 3 (pages 6–8) proves
the convergent criterion (1) ⟺ (2); § 4 (pages 8–12) the partial
quotient criterion through type-k tuples; § 5 (pages 12–14) the
topology. Nothing past Theorem 1.2 is consumed.

The corpus consumes Theorem 1.2 once, on a research route at tier 0.
[[research/g1_tower/shared_break_ledger_l428/routes/burst_energy_floor/_index|burst_energy_floor]]
names it, in the third of its recorded walls, as "the one-sided
bounded-remainder criterion (… one-sided boundedness of the local
discrepancy iff a CF-divisibility k | q_{m+2n} holds on a
parity-anchored tail)" and records that the criterion fails at the
dyadic windows of log₂ 3, whose certified ladder has odd q_k at both
parities, so that its cheap-window counting function oscillates
unboundedly in both directions; the route reads this as sharpening the
Kesten unbounded-remainder record. The paraphrase is (1) ⟺ (2) as
printed. Cautions for that use: the theorem is about the one-sided
interval [0, c) of the sequence {jα} with starting point θ = 0 and c in
lowest terms h/k; a symmetric window ‖jα‖ ≤ t is the union of [0, t)
and (1 − t, 1), and carrying the criterion to it, and identifying k
with a dyadic denominator, are the route's steps, not the paper's;
failure of (2) for both parities is what "unbounded in both directions"
needs. The shelf guide
[[library/dynamics_symbolic|dynamics_symbolic]] lists the Kesten card
beside the three distance theorems. No claim consumes it.

**Read status: claims checked.** The abstract, the definitions of D_n
and η, Theorem 1.1, the continued-fraction conventions and Theorems
1.2–1.3 were read clause by clause on the page images of pages 1–2;
§§ 2–5 were read in the text layer for structure. No proof is verified,
type-k tuples were not read beyond their use in (3), and the journal
version was not inspected. The consuming route's paraphrase of Theorem
1.2 agrees with the print.

## Extracted result

- [[library/ying_zheng_2022_bounded_remainder/theorem_1_2|Theorem 1.2: the one-sided boundedness criterion]].
