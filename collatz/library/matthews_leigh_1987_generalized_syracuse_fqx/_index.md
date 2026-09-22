---
name: library/matthews_leigh_1987_generalized_syracuse_fqx
title: "Matthews–Leigh (1987): a generalization of the Syracuse algorithm in F_q[x]"
desc: |
  K. R. Matthews and G. M. Leigh (1987), J. Number Theory 25, 274–278:
  the Matthews–Watts mappings carried over to F_q[x] and its d-adic
  completion, where T preserves Haar measure and is strongly mixing; two
  mappings on F_2[x] with provably divergent trajectories (Examples 1–2,
  pages 275–278) whose residues mod x follow a regular pattern
  with no frequency limit, and periodic trajectories of every period
  2^n; the falsifier L30's matthews_cousin_falsifiers lead pins.
  Open-archive PDF held; unread.
tags: []
sources: []
created: 2026-09-22T11:41:29Z
updated: 2026-09-22T11:41:29Z
---

# Matthews–Leigh (1987): a generalization of the Syracuse algorithm in F_q[x]

[[library/_index|..]]

[[library/matthews_leigh_1987_generalized_syracuse_fqx/matthews_leigh_1987_generalized_syracuse_fqx.pdf|matthews_leigh_1987_generalized_syracuse_fqx.pdf]]: ...

***

## Source and access

K. R. Matthews and G. M. Leigh, *A generalization of the Syracuse
algorithm in F_q[x]*, Journal of Number Theory **25** (1987), 274–278.
DOI
[10.1016/0022-314X(87)90032-1](https://doi.org/10.1016/0022-314X(87)90032-1).
The running head reads "JOURNAL OF NUMBER THEORY 25, 274-278 (1987)"
and the printed title "A Generalization of the Syracuse Algorithm in
F_q[x]"; the first page gives the authors' affiliation as the
Department of Mathematics, University of Queensland, St. Lucia,
Brisbane, and records "Communicated by E. Bombieri" and "Received
February 1, 1985". The held file is the publisher's PDF, fetched
2026-09-22 from
`https://www.sciencedirect.com/science/article/pii/0022314X87900321/pdf`
(the article's open-archive PDF link on ScienceDirect, whose per-request
query string is not recorded), served without charge. It has 5 PDF
pages carrying the printed pages 274–278, a 2003 Acrobat Capture scan
with an OCR text layer that garbles the displays and the subscripts, so
statements must be read on the page images; the first page prints
"Copyright © 1987 by Academic Press, Inc. All rights of reproduction in
any form reserved." and no license notice. Held as
[matthews_leigh_1987_generalized_syracuse_fqx.pdf](matthews_leigh_1987_generalized_syracuse_fqx.pdf):
205,832 bytes, SHA-256
`bd8d4d894d18462d5fe9bfecddd6225094b53196ef0a0b1e7abc504dd5ebef93`.

The paper's one reference is the Matthews–Watts paper carded at
[[library/matthews_watts_1984_generalized_syracuse/_index|Matthews–Watts (1984)]],
printed here as "Acta Arith. 43 (1984), 75–83" where that card's held
copy prints the pages 167–175; the mapping T on Z and the conjectures
(i)–(iv) the note refers to are that paper's.

## Digest and reading status

The abstract, the introduction (Section 1, pages 274–275), the
statements named below and the two examples were read on the page
images and in the text layer when the file was filed, to identify the
paper and locate its results; nothing else was read. The abstract: the
note remarks that while much of the theory of a recent paper of
Matthews and Watts on mappings T : Z → Z generalizing the Syracuse
algorithm also goes over to mappings T : F_q[x] → F_q[x], the
conjectural picture is not as clear for polynomials, and exhibits two
divergent trajectories which possess an unexpected regularity and do
not obey a certain expected uniformity of distribution. Section 1
(page 274): for d ∈ F_q[x] of degree t > 0, a complete residue system
R_d = {x_1, …, x_{N(d)}} mod d with N(d) = q^{deg d}, and m_i ∈ F_q[x]
coprime to d with r_i ∈ R_d, r_i ≡ m_i x_i (mod d), the mapping
T(f) = (m_i f − r_i)/d for f ≡ x_i (mod d) is the F_q[x] analogue of
the Matthews–Watts mapping; as there, T extends to a continuous mapping
of the d-adic completion G of F_q[x] which preserves the Haar measure
μ, with μ(B(j, d^α)) = 1/N(d^α), and is strongly mixing, and the
question is the distribution mod d^α of the divergent trajectories
T^K(f), K ≥ 0, those not eventually periodic; analogues of Conjectures
(i)–(iv) of Matthews–Watts are suggested, and the note gives examples
of the failure of the analogue of Conjecture (iv), divergent
trajectories for which the frequency limit
lim_{N→∞} N^{−1} card{K ≤ N : T^K(f) ≡ j (mod d)} (1.2) does not exist
(page 275). Section 2, "The Examples": Lemma 2.1 (page 275) computes
T^s on the d-adically convergent series (2.1) and gives
T^s(f) ≡ x_{i_s} (mod d) (2.3). Example 1 (pages 275–277): on F_2[x]
with d = x, T(f) = f/x for f ≡ 0 (mod x) and T(f) = ((x + 1)³ f + 1)/x
for f ≡ 1 (mod x) (2.4); the trajectory of 1 is divergent, with
T^{K_n}(1) = (1 + x² + x³)^{2^n − 1} for K_n = 6(2^n − 1) (2.5) and
residues mod x prescribed by (2.6)–(2.7), so that the counts
(2.8)–(2.10) show the limit (1.2) does not exist for j = 0 or 1; the
remark that most trajectories seem divergent, though not necessarily
with this regularity; the proof through the series S_n and the
recursion (2.14). Example 2 (pages 277–278): T(f) = f/x or
((x + 1)² f + 1)/x (2.16); the trajectory of 1 + x + x³ is divergent,
with T^{L_n}(1 + x + x³) = (1 + x^{3·2^n+1} + x^{3·2^n+2})/(1 + x + x²)
for L_n = 5(2^n − 1) (2.17) and residues (2.18)–(2.19), so the limits
(1.2) again do not exist; and the polynomials
g_n = (1 + x^{2^n−1})/(1 + x) (2.20), n ≥ 1, have periodic trajectories
with T^{2^n}(g_n) = g_n (2.21) and residues (2.22) (page 278), so
there are infinitely many periods, most trajectories of this mapping
seeming eventually periodic (page 275). These statements were located and read
at statement level on the page images, not checked clause by clause
against any consumer; no result page is extracted, and no proof was
read.

**Hooks.**
[[research/wall/foundations/golden_mean_conjugacy_l30/leads/matthews_cousin_falsifiers/_index|L30's matthews_cousin_falsifiers lead]]
pins the paper, through the shelf's
[[library/lagarias_2003_annotated_bibliography_1/_index|Lagarias annotated bibliography]]
(entry 122) and the publisher's abstract, as the theorem-grade
falsifier of almost-everywhere-to-pointwise transfer in the generalized
3x + 1 category, provably divergent trajectories with provably
non-generic residue behaviour, beside the Matthews–Watts a.e. model;
[[research/wall/foundations/golden_mean_conjugacy_l30/_index|the L30 collection]]
carries the same pinning, and the lead's secondary bridge offers the
divergent trajectories as raw material for L29's lambda_meets_z_plus
door. The lead quotes the title as "to F_q[x]" and notes the
publisher's "in F_q[x]"; the print reads "in F_q[x]". Its upgrade
condition asks for the divergent-trajectory constructions to be read
at corpus grade, a reading not made here (they are Examples 1 and 2,
pages 275–278). On the p-adic dynamics shelf the paper sits beside
[[library/matthews_watts_1984_generalized_syracuse/_index|Matthews–Watts (1984)]]
and [[library/matthews_1992_borel_measures/_index|Matthews (1992)]].
Prospective: no page consumes any statement of this paper.

**Read status: unread.** The abstract, the introduction and the two
examples' statements were read on the page images to identify the file
and locate its results; no statement was checked clause by clause, no
proof was read, and this card extracts no result.
