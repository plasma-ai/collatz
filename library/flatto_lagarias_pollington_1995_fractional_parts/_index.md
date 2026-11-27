---
name: flatto_lagarias_pollington_1995_fractional_parts
title: "Flatto–Lagarias–Pollington (1995): the range of {ξ(p/q)^n}"
desc: |
  Flatto–Lagarias–Pollington (1995): generalized Z-numbers Z_{p/q}(s, s+t),
  Mahler's decoupling of integer and fractional parts with the O(x^γ)
  count, Pollington's partial band, and the spread bound
  lim sup − lim inf {ξ(p/q)^n} ≥ 1/p for every real ξ > 0.
tags: []
sources: []
license: LicenseRef-CC-BY
created: 2026-09-09T15:13:08Z
updated: 2026-10-26T11:30:19Z
---

# Flatto–Lagarias–Pollington (1995): the range of {ξ(p/q)^n}

[[_index|..]]

[[flatto_lagarias_pollington_1995_fractional_parts/flatto_lagarias_pollington_1995_fractional_parts.pdf|flatto_lagarias_pollington_1995_fractional_parts.pdf]]: ...

[[flatto_lagarias_pollington_1995_fractional_parts/theorem_1_1|theorem_1_1]]: Under (C1) 0 < t ≤ 1/q and (C2) {(p − q)s} ≤ q − pt, the generalized
Z-number set Z_{p/q}(s, s + t) has at most one member in each unit
interval [m, m + 1), and #{ξ ≤ x} = O(x^γ) with
γ = min(log_q(p/q), log_q⌈pt + {(p − q)s}⌉), as printed.

[[flatto_lagarias_pollington_1995_fractional_parts/theorem_1_2|theorem_1_2]]: Under (C1*) t ≥ 1/q and (C2*) qt − 1 ≤ (p − q)s ≤ q − pt, the set
Z_{p/q}(s, s + t) has at most one member in each unit interval
[m, m + 1); for 3/2 the widest band is [1/5, 4/5], as printed.

[[flatto_lagarias_pollington_1995_fractional_parts/theorem_1_4|theorem_1_4]]: For coprime p > q ≥ 2 and every positive real ξ,
lim sup {ξ(p/q)^n} − lim inf {ξ(p/q)^n} ≥ 1/p; for 3/2 this is the 1/3
spread of displays (1.1)–(1.2), valid for all ξ > 0, as printed.

***

## Source and access

Leopold Flatto, Jeffrey C. Lagarias and Andrew D. Pollington, *On the
range of fractional parts {ξ(p/q)^n}*, Acta Arithmetica **70** (1995),
no. 2, 125–147. DOI
[10.4064/aa-70-2-125-147](https://doi.org/10.4064/aa-70-2-125-147), from
Crossref and the publisher's article record; no DOI is printed in the
copy.

The inspected copy is the Polish digital mathematics library file
`http://matwbn.icm.edu.pl/ksiazki/aa/aa70/aa7023.pdf` (23 pages; header "ACTA
ARITHMETICA LXX.2 (1995)" and journal pagination [125]–147; a dvips/Ghostscript
rendering of the journal typesetting dated 30 November 2006, not a page scan).
Held as
[flatto_lagarias_pollington_1995_fractional_parts.pdf](flatto_lagarias_pollington_1995_fractional_parts.pdf);
this is the corpus's only copy. The copy carries no printed usage
notice. IMPAN's listing page for the volume, read on 2026-10-02, offers the PDF
"Free download under CC-BY license", no version named
(https://www.impan.pl/en/publishing-house/journals-and-series/acta-arithmetica/all/70),
and that page grant decides the term.

## Digest and reading status

The
[[../wiki/research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/rational_base_paths/sources|paired-path source comparison]]
checks Theorems 1.1–1.4 at p=243, q=128, s=106/115, t=1/115.
Theorem 1.1 fails its width hypothesis; Theorem 1.2 gives at most one
real seed in each unit interval, not emptiness or a height bound;
Theorem 1.4's spread 1/243 is smaller than the derived band.
The statements were checked on page images 127–129.
The source proofs were not verified for this application.

The paper studies {ξθ^n} := ξθ^n (mod 1) for real ξ > 0 and non-integer
rational θ = p/q with p > q ≥ 2 coprime. Display (1.1) (page 125) is the
headline, lim sup {(3/2)^n} − lim inf {(3/2)^n} ≥ 1/3: the case ξ = 1 of
(1.2), the same bound for {ξ(3/2)^n} for all real ξ > 0, itself the case
p/q = 3/2 of
[[flatto_lagarias_pollington_1995_fractional_parts/theorem_1_4|Theorem 1.4]]
(page 129), lim sup {ξ(p/q)^n} − lim inf {ξ(p/q)^n} ≥ 1/p for all
positive real ξ (display (1.11)), so that every interval containing all
{ξ(p/q)^n} has length at least 1/p. Tijdeman's interval construction
gives the complementary Ω(θ) ≤ 1/(θ − 1) (display (1.12)), and the
Pisot-square examples of pages 125–126 show that the bound depends on the
nature of 3/2: for θ = λ² with λ a totally real Pisot number, the spread
lim sup {ξθ^n} − lim inf {ξθ^n} can be made smaller than any ε > 0 by a
choice of ξ > 0 (display (1.3)).

The tool is Mahler's method for generalized Z-numbers. Z_{p/q}(s, s + t)
is the set of ξ > 0 with s ≤ {ξ(p/q)^n} < s + t for all n ≥ 0 (display
(1.4), page 126); Mahler's Z-numbers are Z_{3/2}(0, 1/2), conjectured
empty. The properties studied are (A) at most one member in each unit
interval [m, m + 1), m ≥ 0, (B) property (A) with #{ξ ≤ x} = O(x^γ) for
some γ < 1, and (C) emptiness; page 126 records Mahler's (A) and (B) for
Z-numbers with γ = log_2((1 + √5)/2) ≅ .70, Flatto's 1992 improvement to
γ = log_2(3/2) ≅ .59, and Tijdeman's 1972 exactly-one-per-interval
examples. Page 127 states the decoupling behind Mahler's method: for a
Z-number ξ the integer parts g_n = [ξ(3/2)^n] iterate the fixed map
F_{3/2}(m) = 3m/2 (m even), (3m + 1)/2 (m odd) on Z^+, the scaled
fractional parts 2x_n, x_n = {ξ(3/2)^n}, iterate f_{3/2}(x) = (3/2)x
(mod 1), a β-transformation, and the two symbolic itineraries coincide.
Proposition 2.1 (page 131) is the precise general form: under (C1)
0 < qt ≤ 1 and (C2) {(p − q)s} ≤ q − pt, ξ ∈ Z_{p/q}(s, s + t) exactly
when θ := q({ξ} − s) stays in [0, qt) under the linear mod one
transformation f = f_{p/q, {(p−q)s}}, f_{β,α}(x) = βx + α (mod 1), and the
T-expansion of g = [ξ] under T = T_{p/q, [(p−q)s]/q},
T_{β,α}(n) = ⌈βn + α⌉, matches the f-expansion of θ through the
permutation σ(i) ≡ −pi − [(p − q)s] (mod q); then T^{(n)}(g) = [ξ(p/q)^n]
and f^{(n)}(θ) = q({ξ(p/q)^n} − s) (display (2.6)). For s > 0 the
fractional-part map is thus a linear mod one transformation, a
β-transformation only when {(p − q)s} = 0.
[[flatto_lagarias_pollington_1995_fractional_parts/theorem_1_1|Theorem 1.1]]
(page 127) draws the count: under (C1) 0 < t ≤ 1/q and (C2), property (A)
holds and #{ξ ≤ x} = O(x^γ) with
γ = min(log_q(p/q), log_q⌈pt + {(p − q)s}⌉) (display (1.8)); page 128
notes that the decoupling holds for every interval with t ≤ 1/p and that
γ < 1 unless p > q^2 and pt + {(p − q)s} > q − 1.
[[flatto_lagarias_pollington_1995_fractional_parts/theorem_1_2|Theorem 1.2]]
(page 128, from Pollington's 1978 thesis) gives property (A) under (C1*)
t ≥ 1/q and (C2*) qt − 1 ≤ (p − q)s ≤ q − pt by a partial decoupling of
the integer parts alone, applicable only for q < p ≤ q^2; for 3/2 the
widest band is [1/5, 4/5], and page 128 recalls Pollington's 1981 result
that Z_{3/2}(4/65, 1 − 4/65) has positive Hausdorff dimension. Theorem
1.3 (page 129, for p ≥ 2q − 1) gives Tijdeman-type existence, at least
one member in each interval [m + a/(p − q), m + (a + q − 1)/(p − q)],
and Corollary 1.3a (for p > q^2) exactly one member in each unit
interval [m, m + 1); Corollary 1.4a records Z_{3/2}(s, s + 1/3) = ∅ for
s = 0, 1/6, 1/3, 1/2 and 2/3.

The corpus consumes the paper as a method quarry and a calibration, never
as a lemma. The primary consumer is
[[../wiki/research/spine_potential/g1_tower_kill_l527/leads/mahler_sparse_decoupling/_index|the mahler_sparse_decoupling lead]]
with its
[[../wiki/research/spine_potential/g1_tower_kill_l527/leads/mahler_sparse_decoupling/evidence/_index|evidence index]],
which identifies the size recursion d_{i+1} = ⌈3d_i/2⌉ of
[[../wiki/theory/g2_divergence/b2/L34_ghost_ray_divergence/_index|the L34 ghost]]
with F_{3/2}, reads the decoupling (pages 127–128), Theorem 1.1's count,
Theorem 1.2's partial band and the (1.2) spread statement, and records
that (1.2) does not transport (archimedean oscillation, where the horn
needs 2-adic depth at sparse times) while the method's carry sign-site
might.
[[../wiki/theory/g1_tower/L696_doubling_ladder_mahler_class/_proof|L696's proof]]
names that lead's "Mahler" (Z-numbers, this paper) as a different Mahler
from its own, with no perimeter overlap. Calibration hooks:
[[../wiki/research/spine_potential/g1_tower_kill_l527/leads/valuation_axis_ceiling/_index|valuation_axis_ceiling]]
lists Mahler/Flatto–Lagarias–Pollington carry rigidity among the
all-points rigidity families that consume integrality;
[[../wiki/research/spine_potential/g1_tower_kill_l527/leads/reformulation_quarry_census/_index|reformulation_quarry_census]]
files the ‖(3/2)^n‖ genre as the wrong completion (archimedean bounds);
[[../wiki/research/spine_potential/g2_prime_top_density_kill_l528/leads/steady_drift_return_residual/_index|steady_drift_return_residual]]
names the paper's ×(p/q) orbit-gap bounds as the register its Theorem W
reformulation of P5 lands in;
[[../wiki/research/spine_potential/g1_tower_kill_l527/leads/growing_depth_offset_window/_index|growing_depth_offset_window]]
cites the paper only as one of the bodies the steady-drift lead lumps
into a single Mahler-3/2 register, and does not presume that one published statement
family covers both its G1 door and the g2p door;
[[../wiki/research/spine_potential/no_divergent_orbit_l529/leads/dual_completion_demand_law/_index|dual_completion_demand_law]]
names the 1/3 corridor (displays (1.1)–(1.2)) as a published row its
schema does not improve;
[[../wiki/research/spine_potential/g2_prime_top_density_kill_l528/routes/gap_a_mod8_branch_criterion/_index|gap_a_mod8_branch_criterion]]
records that its residual is Z-number shaped but not a Z-number
condition, so these results do not apply as stated; and
[[../wiki/research/spine_potential/g2_prime_top_density_kill_l528/routes/seed_support_end_to_end_map/_index|seed_support_end_to_end_map]]
cites the oscillation results as not transferring to its lacunary
staircase. The
[[mahler_1968_powers_three_halves/_index|Mahler 1968 card]]
records that the decoupling map and the count were read from this paper
rather than from Mahler's text.

**Read status: claims checked.** Displays (1.1), (1.2) and (1.4),
properties (A)–(C), the decoupling description with F_{3/2} and f_{3/2},
Theorems 1.1, 1.2, 1.3 and 1.4 and Corollaries 1.3a and 1.4a were read
clause by clause on the page images of pages 125–129; the page 130
remarks comparing (1.12) with Theorem 1.4, and Proposition 2.1 and
Lemma 2.1 (pages 131–132), in the text layer. The proofs (Sections 2–3,
pages 130–147), including the linear mod one analysis behind Theorem
1.4, are not verified.

## Extracted results

- [[flatto_lagarias_pollington_1995_fractional_parts/theorem_1_1|Theorem 1.1: decoupling and the O(x^γ) count]].
- [[flatto_lagarias_pollington_1995_fractional_parts/theorem_1_2|Theorem 1.2: the partial-decoupling band]].
- [[flatto_lagarias_pollington_1995_fractional_parts/theorem_1_4|Theorem 1.4: the spread bound 1/p for every ξ]].
