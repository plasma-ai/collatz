---
name: research/g1_tower/bounded_bank_sunit_exclusion_l580/leads/evertse_primary_pass
desc: |
  Report of facts from the Evertse 1984 primary source: Theorem 1 /
  Corollary 1 / Theorem 2 transcribed from the page images, the
  claim's import audited seam by seam — all five seams licensed as
  printed, the finiteness ineffective, no count bound in the paper.
  The printed successors (E–G 1988, ESS 2002, Amoroso–Viada) supply
  coefficient-uniform counts upgrading the bounded-endpoint exclusion
  to an explicit census bound; the seam-4 prose repair on L580's proof
  is made.
tags: []
sources: []
research_state: candidate
review_status: unreviewed
created: 2026-07-30T00:10:00Z
updated: 2026-10-07T20:31:39Z
---

# research/g1_tower/bounded_bank_sunit_exclusion_l580/leads/evertse_primary_pass

[[research/g1_tower/bounded_bank_sunit_exclusion_l580/leads/_index|..]]

***

The ESS 2002 primary pass owed here at import time is discharged on
[[theory/g1_tower/L611_ess_uniform_count_import_row/_index|L611]] (the Annals
primary is carded on the library shelf and transcribed with page
provenance; the carrier reconciles exactly; the GSTE coefficient-class
and EST rank lower bounds are recorded there with their distinct
attributions, and Rémond's published bound is named; as printed on page
2 of Evertse 2004 it is not sharper than the ESS count, its exponent
n^{4n^2}(r+1)·log 2 exceeding (6n)^{3n}(r+1) at every n ≥ 3). The
GSTE coefficient-class remark is the §5 example of
Evertse–Győry–Stewart–Tijdeman (1988), carded at
[[../library/evertse_gyory_stewart_tijdeman_1988_s_unit_equations/section_5|§5]]
(claims checked; construction read, not verified; printed constant
`4 + o(1)` in `s = |S|`, carried on L611 in Evertse 2004's form).

**Report of facts (tier-0; verbatim transcriptions from the carded library
sources, never verification-by-authority). Serves the claim's source-honest
citation: the imported theorem is consumed exactly as printed.**

## Sources, carded on the library shelf

- **Evertse 1984** — "On sums of S-units and linear recurrences,"
  Compositio Math. 53 (1984), no. 2, 225–244; numdam
  `CM_1984__53_2_225_0.pdf`, carded with its provenance line at
  [[../library/evertse_1984_sums_of_s_units/_index|evertse_1984_sums_of_s_units]];
  page images are the transcription authority (the embedded OCR layer
  drops displays). Independently fetched and transcribed twice from
  cold contexts with matching readings.
- **Evertse–Győry 1988** — "On the numbers of solutions of weighted
  unit equations," Compositio Math. 66 (1988), 329–354; numdam
  `CM_1988__66_3_329_0.pdf`, carded with its provenance line at
  [[../library/evertse_gyory_1988_weighted_unit_equations/_index|evertse_gyory_1988_weighted_unit_equations]].
- **Evertse 2004** (ESS-count carrier) — arXiv:math/0312235v1, carded with its
  provenance line at
  [[../library/evertse_2004_multiplicative_group_subspaces/_index|evertse_2004_multiplicative_group_subspaces]]. ESS 2002 itself (Ann. of Math. 155, 807–836) is carded with its provenance line at
  [[../library/evertse_schlickewei_schmidt_2002_linear_equations_multiplicative_group/_index|evertse_schlickewei_schmidt_2002_linear_equations_multiplicative_group]];
  the count is transcribed from Evertse's own citation, and the primary
  pass it needed at import time is discharged on L611 (above).

## The imported statements, verbatim (1984, pp. 226–228)

Definitions (pp. 226–227): "Let S be a finite set of primes on K, enclosing
S_∞. An S-unit is by definition and [sic] element α of K with ‖α‖_v = 1 if
v ∈ S [sic] and an S-integer an element α of K with ‖α‖_v ≤ 1 if v ∈ S
[sic]. […] A
projective point X ∈ P^n(K) is called (c, d, S)-admissible if its
homogeneous coordinates x_0, …, x_n can be chosen such that (i) all x_k
are S-integers and (ii) ∏_{v∈S} ∏_{k=0}^n ‖x_k‖_v ≤ c·H(X)^d. Clearly,
the homogeneous coordinates of (1, 0, S)-admissible projective points
can be chosen to be all S-units." (The printed definition line carries a
letterpress slip — "v ∈ S" twice where the operative convention is
v ∉ S — forced by the paper's own internal consistency: condition (6),
the "Clearly" sentence on page 227, the introduction's lineage sentence,
and every later use run the standard convention. Recorded so no future
verifier is spooked.)

THEOREM 1: "Let c, d be constants with c > 0, 0 ≤ d < 1, let S be a
finite set of primes on K enclosing S_∞ and let n be a positive integer.
Then there are only finitely many (c, d, S)-admissible projective points
X = (x_0 : x_1 : … : x_n) ∈ P^n(K) satisfying (7) x_0 + x_1 + … + x_n =
0 but (8) x_{i_0} + x_{i_1} + … + x_{i_s} ≠ 0 for each proper, non-empty
subset {i_0, i_1, …, i_s} of {0, 1, …, n}."

COROLLARY 1 (K = Q): finitely many integer tuples with (9) vanishing
sum, (10) no vanishing proper subsum, (11) gcd 1, (12)
∏_k (|x_k| ∏_{p∈S_0} |x_k|_p) ≤ c·‖x‖^d.

THEOREM 2 (p. 228, the engine; Roth-strength, every ε > 0, a constant
C asserted to exist, depending only on ε, S, K, n):
`(∏_{k}∏_{v∈S} ‖x_k‖_v)·∏_{v∈T} ‖x_0 + … + x_n‖_v ≥
C·(∏_{v∈T} max_k ‖x_k‖_v)·‖x‖^{−ε}` (14) for every non-empty T ⊆ S and
every x ∈ O_K^{n+1} with no vanishing non-empty subsum (13). Method
chain declared p. 225: Schlickewei's p-adic Thue–Siegel–Roth–Schmidt
(Theorem 4, p. 231, the p-adic Subspace Theorem) — the finiteness is
INEFFECTIVE by that method (the paper prints no effectivity remark), and
the paper contains **no bound on the number of solutions anywhere** (no
quantitative content beyond bare finiteness).

## The seam audit (all five licensed as printed)

1. **Fixed equation / enlarged S.** The four literal coordinates
   `(m·3^d, 2^g, −m'·2^{g+d'}, −1)` are S-units for
   S = {∞,2,3} ∪ {p | m·m'}, so the point is (1,0,S)-admissible and the
   equation stays exactly (7). Robustness: with S = {∞,2,3} FIXED the
   point is (M², 0, S)-admissible — one application of Theorem 1 covers
   all pairs ≤ M at once. The 1988 paper's own reading of [2] confirms
   the weighted-equation equivalence.
2. **Subsum convention.** Theorem 1 counts only points satisfying (7)
   AND (8); the claim's parity/positivity audit shows every THEOREM-U
   solution satisfies (8) in full (sizes 1, 2, 3 exhaustive at n = 3).
   Probed live: 389 consecutive-anchor hops × 14 proper nonempty
   subsums, zero vanishers; twin-carry mutation fails THEOREM U on 100%.
3. **Projective scaling.** Equivalence is scaling by λ ∈ K*; the
   constant coordinate −1 forces λ = 1, so each class holds at most one
   such tuple and (d, g, d') is recovered injectively. Two independent
   bypasses also licensed: Corollary 1 on gcd-1 tuples (the −1
   coordinate gives gcd 1 and (12) holds with LHS = 1); ratio recovery
   from projective invariants alone.
4. **Effectivity.** Confirmed ineffective as the card states. The
   card-side prose repair is made: the proof file's former clause "only
   on their number" over-credited this paper, and L580's proof reads
   that the 1984 paper bounds neither the solutions nor their number —
   solution-COUNT bounds exist only in the successors (below), not in
   1984.
5. **Place-set variation.** Theorem 1 takes arbitrary finite S over any
   number field; per-pair applications, the S_M = {∞} ∪ {p ≤ M} single
   application, and the admissibility route are all covered.

## The printed upgrade (counts uniform in the pair)

- **E–G 1988 Theorem 1** (p. 331, verbatim): "The number of
  non-degenerate solutions of (1) is at most C_1 = C_1(n, Γ)" — uniform
  in the coefficients, not explicit.
- **ESS 2002** (via Evertse 2004, p. 2, verbatim): "at most
  e^{(6n)^{3n}(r+1)} non-degenerate solutions" — explicit AND
  coefficient-uniform, for unknowns in any rank-r group;
  **Amoroso–Viada 2009** sharpens to (8n)^{4n^4(n+r+1)} (per-pair
  24^{2268} at our n = r = 3; carried via a named substitute, the
  Duke paper to be pinned at import).
- Applied to the normalized hop equation
  `m·3^d + 1·2^g + (−m')·2^{g+d'} = 1` with variables in the FIXED
  rank-3 group of ⟨2,3⟩-monomial triples (the pair rides the
  coefficients, which the bounds never see): per pair, at most an
  absolute explicit constant of hop triples — the bounded-endpoint
  exclusion's "finitely many" becomes **at most ⌈M/2⌉²·A_0 low–low
  hops ever, A_0 absolute**, and the window-uniform consequences follow
  (prefix-free adjacent-pair budget; low-bank density → 0 in every
  window with explicit modulus; an explicit return-distance rate).
  What does NOT upgrade: the exceptional hops' heights/onset stay
  ineffective (counts never bound sizes); nothing here conditions on
  the clearance. The known lower-bound construction
  (Erdős–Stewart–Tijdeman line: the EST construction is carded at
  [[../library/erdos_stewart_tijdeman_1988_many_solutions/theorem_4|Erdős–Stewart–Tijdeman (1988), Theorem 4]],
  claims checked, proof not verified; the coefficient-class fence itself
  is EGST's §5 example, carded at
  [[../library/evertse_gyory_stewart_tijdeman_1988_s_unit_equations/section_5|§5]],
  built on EST's Theorem 3) blocks only coefficient-CLASS
  uniformity claims, not this fixed-Γ use. The import row is
  [[theory/g1_tower/L611_ess_uniform_count_import_row/_index|L611]],
  carrying E–G 1988 and ESS 2002 (both carded above; the ESS primary pass
  is discharged there); size bounds for the same hops live on
  [[research/g1_tower/recycling_funnel_l427/routes/bounded_type_hop_ceiling/_index|the
  hop-ceiling route]] — counts and sizes compose, neither implies the
  other.

## What does not transfer

The paper's recurrence results (Theorem 3, Corollaries 3–4, Lemma 2)
do not apply to the anchor recursion (hop-varying exponents; Lemma 2's
closeness hypothesis `0 < |r − s| ≤ β|r|^γ` (32), with
0 ≤ γ < 1/(m + n + 2) for polynomials of degrees m, n (31), so γ < 1/4,
is never satisfiable on same-odd-part anchor pairs, whose indices
differ by ≥ (r+1)/2). No zero-multiplicity counts in the paper.

## Lens

Completion pair: R (heights H(X), the bank) vs (Z_2, Z_3) (the places
2, 3 in S), pinched at THEOREM U's four-term relation; the +1 enters as
the carry split (+2^g, −1) — carry positivity IS the nondegeneracy (8),
and the −1 pins the scaling. Ghost: no finite-prime support, no
nondegenerate unit relation. Twin transport: the tool is sign-blind and
both lanes' four-term sums are nondegenerate — no falsification, since
the claim is divergence-conditioned (L29(i)) and asserts no cycle kill.
