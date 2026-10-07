---
name: research/g0_cycles/shift_twisted_symmetrization_identities_l84/leads/lagarias_ensemble_equidistribution
desc: |-
  Open literature lead: Lagarias (Acta Arith. 56, 1990), Section 4,
  proves equidistribution upper bounds on the Bohm-Sontacchi
  numerator ensemble Sigma_n -- the residue-census lane's rho
  family, ensemble-grade: F(n,M) <= n + 1 for M > 3^n; <= 2n 2^n /
  M^phi for M <= 3^n; sharpened to 2n^4 2^n / M at small M; plus
  the Equidistribution Conjecture. The fixed-k slices and
  sub-period windows L84/L85 need are not covered -- the bounds do
  not transport as-is. Tier-0 context.
tags: []
sources: []
research_state: candidate
review_status: unreviewed
created: 2026-07-28T09:00:00Z
updated: 2026-10-07T21:00:56Z
---

# research/g0_cycles/shift_twisted_symmetrization_identities_l84/leads/lagarias_ensemble_equidistribution

[[research/g0_cycles/shift_twisted_symmetrization_identities_l84/leads/_index|..]]

***

**Status: open.**

**The observation.** J. C. Lagarias, "The set of rational cycles for
the 3x+1 problem", Acta Arithmetica 56 (1990), no. 1, 33-53,
Section 4, proves published equidistribution upper bounds on exactly
the object family of this claim's residue-census lane. For
Sigma_n = {N(v) = sum_j v_j 2^j 3^{v_{j+1} + ... + v_{n-1}} :
v in {0,1}^n} -- the Bohm-Sontacchi numerators, the rho ensemble
with all odd-step counts mixed -- and F(n,M) the maximum
multiplicity of Sigma_n in any residue class mod M: Theorem 4.1
gives, for (M,3) = 1 and M = 2^{alpha n}, F(n,M) <= n + 1 for
M > 3^n and F(n,M) <= 2n 2^n / M^phi for 0 < alpha <= log_2 3, i.e.
1 < M <= 3^n (phi = (log_2 3)^{-1} ~ 0.63093; p. 47); Theorem 4.2
(p. 48) sharpens, for (M,6) = 1, to F(n,M) <= 2 n^4 2^n / M for
alpha <= alpha_c = (1 - H(phi))/(2 - H(phi)) ~ 0.04766 (the proof's
closing display on p. 50 reads 4n^4 and prints alpha_c ~ 0.0476598;
recomputed, alpha_c = 0.0476594); and the Equidistribution
Conjecture on p. 47 posits, for (M,6) = 1, F(n,M) <= n^c for
M > 2^n (4.2a) and F(n,M) <= n^c 2^n / M for M <= 2^n (4.2b). These
theorems are the printed analytic antecedent for this ensemble mod
M -- the only published nontrivial equidistribution bounds on rho
residue multiplicities located. Tier-0 context; nothing here
re-proves or grades the paper.

**Where it points.** At the localized analytic gap this claim's
canonical form isolates, and its two-shift sharpening:
[[theory/g0_cycles/L84_shift_twisted_symmetrization_identities/_index|L84
localizes the remaining analytic question of the ray-sum route to
nontrivial cancellation bounds for P_L(c) with L << sqrt(p), below
every completion-type threshold]], and
[[theory/g0_cycles/L85_two_shift_normal_form/_index|L85's finite-box
reduction poses the same gap in its cleanest coordinates:
corner-vs-box equidistribution of the zero box S_k(p) below the
period scale]]. Lagarias's Section 4 bounds multiplicities of
precisely this numerator family across residue classes -- the
equidistribution genre both demands, in print, on the ensemble.
Any localization of the F(n,M) machinery to the per-prime slices
would feed both needs, which back
[[theory/g0_cycles/L229_w92_window/_index|the (M92)/(M92+)
residue-obstruction demand on the corner window W92*, the one
statement whose truth closes m = 92 below the brute-force floor]].

**The honest mismatch, stated.** The published bounds are
ensemble-grade: all words v of length n, all odd-step counts mixed,
multiplicity counted over the full 2^n ensemble -- the paper defines
the fixed-count slices Sigma_{n,l} but bounds only their union --
whereas L84/L85 need fixed-k slices and incomplete orbit sums below
the period scale mod p. The bounds do not transport as-is; what the
lead asserts is the printed antecedent and the localization
question, never a slice-grade bound.

**What it rests on.**
[[theory/g0_cycles/L59_unipotent_transfer_matrix_identity/_index|L59's
group-ring dynamic program computes the full residue distribution of
rho mod p, exact and cheap, in O(nkp) integer additions]] -- the
corpus side already holds the slice-grade census the paper's
ensemble bounds envelope. On the literature side the paper is
shelf-held as
[[../library/lagarias_1990_rational_cycles/_index|Lagarias 1990, whose
card is claims checked for Theorem 2.1 only; Section 4 lies outside its
read record]]; the Section 4 statements above were read against the
held scan's page images (pp. 47-50) on 2026-10-07, without the proofs.
[[research/g2_divergence/gf/rational_genfun_periodicity_l172/doors/prior_art_positioning/_index|L172's
prior-art door waits on the same paper's Cor. 2.1b and p. 37
dichotomy]].

**What would upgrade it.** Check against the held paper whether
Theorem 4.1's word-splitting recursion (p. 47ff) localizes to the
fixed-(n,k) slices Sigma_{n,l} mod p at moduli below the ensemble
scale -- a positive answer promotes this entry to a route on the
short-window gap. Short of that, a calibration-grade comparison of
L59's exact DP tables against the 2n 2^n / M^phi envelope -- an
evidence-grade probe under this entry, exact integer arithmetic,
exit 0 = green -- would type the ensemble-vs-slice gap: how much
sharper the true slice multiplicities run than the printed ensemble
bound, at the rung-prime pairs the census already covers.
