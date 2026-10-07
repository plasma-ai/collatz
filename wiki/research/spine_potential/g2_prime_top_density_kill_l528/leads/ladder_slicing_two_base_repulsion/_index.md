---
name: research/spine_potential/g2_prime_top_density_kill_l528/leads/ladder_slicing_two_base_repulsion
desc: |
  Sketch-map: the coset-minimum reduction, if its inventory theorem
  lands, casts the bounded-depth residual as two-base digit structure
  at S-unit conductors — the grammar of Shmerkin–Wu–Yu slicing,
  two-base repulsion free of linear-forms input. Six links: one held,
  one held in part (L568's reduction is conditional), one
  held-as-source, three gaps with owners. The link-4
  opening instantiation is refuted (no three-rung pump; a rung-8/9
  residue survives); link 6 is specified to Yu's Theorem 1.5
  windowed band-count, gated by the profiles' dimension sum.
tags: []
sources: []
research_state: candidate
review_status: unreviewed
created: 2026-07-30T03:28:07Z
updated: 2026-10-07T20:55:56Z
---

# research/spine_potential/g2_prime_top_density_kill_l528/leads/ladder_slicing_two_base_repulsion

[[research/spine_potential/g2_prime_top_density_kill_l528/leads/_index|..]]

[[research/spine_potential/g2_prime_top_density_kill_l528/leads/ladder_slicing_two_base_repulsion/evidence/_index|evidence/]]: Machine evidence for the link-4 opening instantiation: exact
cardinalities and 12-level two-prime covering profiles for all
sixteen nontrivial signed rows at window width 2*10^5, with the
Yu-band and aligned-intersection tests and the affine-exponent
scramble control. Outcome: no three consecutive rungs in the
Yu-compatible band; rungs 8-9 pass both tests both signs; the
scramble degenerates every aligned intersection. Exact integer
arithmetic, stdlib only.

***

**Status: open.** A sketch-map to the bounded-depth horn's
persistent-small-representative face, through
[[theory/g2_divergence/L568_coset_minimum_reduction/_index|L568]]'s reduction, aimed
at the one family of two-base repulsion theorems that does not ride linear
forms in logarithms. The organizing picture: L568's superseded statement cast
the residual geometry as 2-adic digit ledgers of one rational family (zero-run
at offset t of length exactly v_2(b_t); the 2-side and 3-side geometries as
digit ledgers of ONE rational, jointly capped by the ⟨2,3⟩-coset minimum) over
a recursive family of hover cosets at S-unit conductors D = |2^A − 3^K|, and
its re-scoped statement keeps the zero-run dictionary unconditionally and the
rest only as a conditional reduction (link 2) — and the Furstenberg
intersection theorem (proved independently by Shmerkin via an inverse theorem
for L^q norms of convolutions, by Wu via CP-chains, and refined by Yu via a
direct counting argument) bounds exactly how much a ×2-structured set can
share with EVERY affine copy u·A_3 + v of a ×3-structured set. No linear-forms
input appears in any of the three proofs, so the family escapes the wall's
irrationality-measure immunity by type; the (u, v)-uniformity is where the
additive datum's descendants (transport units, window offsets) land without
further argument, so the equivariance obstruction that kills circle-shadow
imports relocates entirely into the construction of the invariant pair — which
L568 does not supply: its reduction waits on an inventory theorem the corpus
lacks (link 2), and the pair itself is link 4's construction. The sign
discipline is built in: the UNWINDOWED form of the minimum statement is false
(a principal hover coset exists at the (19,12) rung), so any argument ignoring
the window offsets proves a falsehood — the offsets are the additive datum's
footprint, consumed as the (u, v) data. On 2026-10-07 this paragraph and
link 2 were corrected to L568's re-scoped statement (they had cited its
refuted reduction and both-primes clause as held), and link 3's dimension
hypothesis, which read "when the dimensions sum past 1", was corrected to the
print's.

The path, one link per entry:

1. **Held —
   [[theory/spine_potential/L315_reaching_one_iff_kills/_index|L315]] (tier 2, read
   live in the claim ledger).** The spine equivalence positions the horn:
   every positive C-orbit reaches 1 iff G0, G1, G2′ all hold. This path
   prosecutes the G2′ shell only and composes at the spine; nothing here
   touches G0/G1.

2. **Held in part —
   [[theory/g2_divergence/L568_coset_minimum_reduction/_index|L568]] (tier 0, read
   live; its original statement was refuted as stated by independent
   fresh-context verification and re-scoped to an unconditional elementary
   dictionary plus a conditional reduction).** What the link gives
   unconditionally: the zero-run dictionary converting coset minima to
   2-adic digit runs, with its twin and sieve clauses. What it gives only
   conditionally: IF an exhaustive bidirectional inventory theorem lands,
   carrying the integer lift and window anchor across every rung and the
   2/3-prime identification, THEN the bounded-depth residual is an
   offset-windowed small-representative event for one recursive ⟨2⟩-coset
   family at S-unit conductors (initial anchor ±3^b·D_{k−1}^{−1} mod D_k),
   and windowed-minimum lower bounds transfer to it. No such inventory exists
   in the corpus; it is owed on the windowed_minimum_bound door that owns
   link 4. The superseded statement's both-primes clause, which made the two
   residual geometries one rational's ledgers, is among the refuted defects
   (source-only) and is not held. This is the conversion into slicing
   grammar; without the inventory the path has no object, so its warrant is
   conditional on that theorem as well as capped at tier 0. A sharpening
   rides here: at S-unit conductors, 2^A ≡ 3^K (mod D) puts 3^K inside ⟨2⟩
   mod D, so the ⟨2⟩-orbit of 1/D on the circle already contains the
   geometric progression {3^{jK}/D mod 1} — the ×2-orbit is automatically
   ×3^K-structured, and smallness events in windowed cosets are
   intrinsically simultaneous two-base events for one rational BEFORE any
   limit is taken. Short exponential sums over ⟨2⟩ mod (2^A − 3^K) that
   consume this built-in relation are the one place the sum-product circle
   could beat its generic threshold; nothing S-unit-specific exists in the
   published record.

3. **Held as source, unminted — the slicing/counting theorems** (Shmerkin's
   L^q inverse-theorem line; Wu's CP-chain proof; Yu's counting refinement
   at [[../library/yu_han_2021_tams_arxiv/_index|Han Yu (2021)]], which, when
   dim_H A_2 + dim_H A_3 < 1, makes the box-dimension-zero bound for the
   intersection uniform over |u| ∈ (γ, γ^{−1}) and all v (Corollary 1.7) and
   adds sparseness (Theorems 1.5 and 1.6); for a dimension sum above 1 the
   paper states no zero-dimension conclusion). An import claim must be
   minted, with its standing established, before this link carries warrant;
   as it stands it is a named source, not a row. What it would give:
   dimension/counting caps on intersections of ×2-structured sets with ALL
   affine copies of ×3-structured sets — the uniformity absorbing the
   transport units and offsets without further argument.

4. **Gap — the positive-dimension pump** (owner:
   [[research/g2_divergence/coset_minimum_reduction_l568/doors/windowed_minimum_bound/_index|L568's
   windowed_minimum_bound door]]). What must exist: the rung-k windowed digit
   sets formalized as scale-D_k^{-1} discretizations whose ladder limits
   (CP-chain or Hausdorff) carry (i) ×2-invariance from within-rung coset
   structure, (ii) ×3-covariance up to affine slack from the transport law,
   (iii) positive dimension pumped by the ENEMY hypothesis — persistent small
   windowed minima = persistent long zero-runs = the smallness that must
   saturate the slicing bound. Single rationals have dimension zero, so the
   aggregation across the family and the ladder must carry the dimension, or
   the finite-scale counting form (link 6) must be used instead. The numeric
   regime gate: the covering profiles' dimension sum s decides what link 6
   delivers — s < 1/27 gives the gauge-measure kill, s < 1/2 the effective
   N^{27s} band-count, and 1/2 ≤ s < 1 only the ineffective compactness
   currency link 5 already names (the paper's sparseness statements stop at
   s < 1). One concrete instantiation is executed and refuted
   (`evidence/`): with digit sets read as chain-head values among the first
   2·10^5 powers of 2 (resp. 3-coprime multiples among powers of 3) of the
   b = 0 anchor and 12-level two-prime covering profiles at all sixteen
   nontrivial signed rows, no three consecutive rungs lie in the
   Yu-compatible band — rungs 6–7 exceed the upper dimension test on both
   signs — while rungs 8 and 9 pass both the band and the
   aligned-intersection tests on both signs (aligned intersections
   (288, 249) and (133, 152)), and the affine-exponent scramble control
   degenerates every aligned intersection. What that refutes is exactly this
   digit-set definition as a three-rung pump; the rung-8/9 residue is a
   located positive signal, and alternative aggregations, scale
   normalizations, and digit-set definitions remain the open construction.
   A position aid for any such construction: at conductors with
   gcd(K, φ(D)) = 1, 3 lies in ⟨2⟩ mod D with dlog₂3 ≡ A·K^{−1} (mod ord) —
   the two digit ledgers are two readings of ONE cyclic position stream, so
   the discretization's ×3-covariance can be made concrete (the unpremised
   converse is false: at (A,K,D) = (1,2,7), gcd(K, ord) = 1 yet
   3 ∉ ⟨2⟩ = {1,2,4} — the existence premise is load-bearing).

5. **Gap — quantifier matching** (owner:
   [[research/spine_potential/g2_prime_top_density_kill_l528/doors/coset_minimum_gate/_index|the
   coset_minimum_gate door]]). What must exist: the exact statement that a
   density-of-rungs repulsion — not all sufficiently deep rungs carry small
   windowed minima — kills the bounded-depth horn's face as L568's consumers
   require, audited against the non-finitary design fences the
   [[research/spine_potential/g2_prime_top_density_kill_l528/routes/forced_window_reduction/_index|forced_window_reduction]]
   route already carries (no convergent initial segment may satisfy the
   defining conditions). The conclusion currency is ineffective by
   construction (a compactness repulsion, not a per-rung bound); the shell's
   horn is an infinitude along a subsequence, so family-density currency is
   what the gate must certify it accepts.

6. **Gap — the finite-scale import mint** (home: a new import claim, not yet
   minted). The import is now specified: Yu's Theorem 1.5 (arXiv:1811.11073,
   Trans. AMS 2021) in its windowed band-count form — for closed
   ×2,×3-invariant sets with dimension sum s < 1/2, the occupied dyadic
   scales W of the intersection's distance set satisfy
   #(W ∩ [k+1, k+N]) = O(N^{27s}) UNIFORMLY in the window position k
   (stated at [[../library/yu_han_2021_tams_arxiv/theorem_1_5|Theorem 1.5]],
   arXiv v2/v3 numbering, TAMS numbering unverified; the print has
   l = A_2 ∩ (uA_3 + v) with u ≠ 0 and states uniformity in k only) — the
   one published statement that is simultaneously windowed, quantitative,
   and repulsion-directional (few occupied scales), so it survives the
   direction fence that kills equidistribution imports at this gate. Named
   obligations: invariance-to-covariance (exactly the link-4 pump);
   distance-set fit (favorable — the digit ledger is natively a
   distance-to-0 set); constants (traceable to the discrepancy of the
   log₂3 rotation at finite depth — computable through the continued
   fraction of log₂3 at m ~ 140, no linear-forms input, so the constants,
   too, escape the wall's immunity). Below s = 1/27 the paper's gauge-measure
   kill applies; on 1/2 ≤ s < 1 only Theorem 1.6's o(N) survives — a bound
   on W(l_{u,v}, a), the sparse index of the intersection near its own
   points, not on Theorem 1.5's distance-set index W(|l − l|), uniform in
   |u| ∈ (γ, γ^{−1}), a and k; the lead reads it as ineffective (a weak-*
   compactness proof, not checked) — and the conclusion weakens to the
   ineffective family kill, still the currency link 5 names.

What would sharpen this map: an alternative link-4 aggregation whose
covering profiles land below s = 1/2 (the executed instantiation and its
located rung-8/9 residue are in `evidence/`; the failure is of that
digit-set definition, not of the pump); the link-6 constants extraction at
m ~ 140; the link-5 fence transcription (a bounded audit, not research). The published record contains no application
of any slicing statement to any object of this problem family, and the
completion-pair reading is exact: the archimedean smallness of the enemy's
windows against the wild-place depth of its digit ledgers is controlled by a
theorem family whose only inputs are dimension and base-invariance — no
heights, no measures, no logarithmic forms.

**2026-10-06, method note for the link-4 regime gate.**
[[../library/openai_2026_entropy_rate_dimension_formula_self_similar_measures/_index|The
2026 release preprint on the entropy-rate dimension formula]] (an
unrefereed manuscript; claims checked, proofs not verified) claims
dim_H μ = min{1, h_RW/χ} for every finite self-similar measure on the real
line, exact overlaps allowed and no separation hypothesis, with h_RW the
entropy rate of the random composed affine map and χ the Lyapunov
exponent; without exact overlaps the attractor has dimension min{1, s_*}
(its Corollary 6.3). Link 4 needs the dimension sum s of the rung digit
sets' ladder limits, and the executed instantiation measured covering
profiles numerically. Should an alternative aggregation present the digit
sets as a real self-similar system, the formula computes the dimension of
each self-similar measure on the digit set exactly, exact overlaps
included. For the set itself it gives min{1, s_*} only without exact
overlaps; with them, which is the case to expect at S-unit conductors
where distinct words can land on one point, the measure formula gives only
lower bounds, and h_RW is a limit of finite-level entropies with no rate
of convergence claimed, so finite computation bounds the regime
(s < 1/27, s < 1/2, s ≥ 1/2) a model falls in rather than settling it. The
gap: the formula is a dimension identity for real self-similar measures
with no effective scale bound, so it supplies none of the per-rung
constants link 6 needs, and the link-4 construction, with its
×2-invariance and ×3-covariance, remains the open work the formula
presupposes. No verdict changes.
