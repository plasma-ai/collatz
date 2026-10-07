---
name: theory/g2_divergence/c1/L163_affine_filtration_growth
desc: |
  L163 (affine filtration growth): the affine filtration's growth is
  real at its first step -- sigma_1, the one-generation-exact state,
  is NOT two-generation determining. Explicit adjacent-x witness
  pairs (u = 5, equal sigma_1, different grandchild scale drop),
  each separated by a derived two-additive-term affine cut; the
  substitution identity generating generation-(g+1) cuts from
  generation-g cuts is proved in general. Proved; map: C backward
  tree, in-statement.
tags: []
sources: []
id: L163
statement: |
  C-map backward-tree conventions, named in-statement (those of the
  boundary-consumption transition system L133): x >= 2, N = 3x + 1;
  odd unit u (odd, not divisible by 3); eps(u) = 2 if u == 1 (mod 3)
  else 1; children v_t = (2^(eps+2t) u - 1)/3 with branch exponent
  m = eps + 2t; v_t <= x iff 2^m u <= N; sterile iff 3 | v_t;
  K(u,x) = max{k >= 0 : 2^k u <= N}; T = floor((K - eps)/2) + 1
  (K >= eps); kappa = K - eps - 2(T-1) in {0,1}. sigma_1(u,x) =
  (u mod 27, T, kappa, A) where A holds, per windowed child t, the
  selector bit 2^(K+2) u <= 3N + 2^(K+2-m) and the two B_1(v_t)
  pullback bits 2^(K_v+m+2) u <= 9N + 2^(K_v+2) and
  3 2^(K_v+m) u <= 6N + 3 2^(K_v) (3T bits). The two-generation
  data D2(u,x) is the per-child sequence: a sterile child
  contributes ("sterile", K-drop); a fertile child v contributes
  its one-level tuple (v mod 9, K - K(v), T(v) mod 3, kappa(v),
  B_1(v), eps(v)) together with the multiset over its children w of
  (w mod 3, K(v) - K(w), T(w) mod 3, kappa(w)). Claim, in the +1
  system: (a) SUBSTITUTION IDENTITY: for a fertile child
  v = (2^m u - 1)/3 and any grandchild branch m', the child-level
  selector at (v, m') is, in parent variables, the two-additive-term
  affine cut 2^(K_v+m+2) u <= 9N + 3 2^(K_v+2-m') + 2^(K_v+2); in
  general the substitution sends any cut p 2^i v <= 3^b N + c 2^j
  at the child to p 2^(i+m) u <= 3^(b+1) N + 3c 2^j + p 2^i at the
  parent -- one new additive term and one 3-power per generation,
  uniformly in all parameters. (b) sigma_1 IS NOT TWO-GENERATION
  DETERMINING: there exist pairs of nodes with equal sigma_1 (equal
  u mod 27, T, kappa, and every one of the 3T affine bits) and
  different D2. Explicit witnesses: u = 5 with x1 = 47535445,
  x2 = 47535444 (adjacent integers; K = 24, T = 12, kappa = 1, all
  36 bits equal), and u = 5 with x1 = 3042268501, x2 = 3042268500
  (K = 30, T = 15, kappa = 1, all 45 bits equal); in both pairs D2
  differs exactly at child t = 1 (v = 13, m = 3), grandchild branch
  m' = 2: the grandchild scale drop K(v) - K(w) is 0 at x1 and 1 at
  x2, decided by the (a)-cut 2^(K_v+m+2) 5 <= 9N + 3 2^(K_v) +
  2^(K_v+2) with K_v = K - 1. Consequently no truncation of the
  affine filtration at its first stage Phi_1 = sigma_1 is
  transition-stable. (c) K-EVEN WITNESS FAMILY: for even K, set
  N1 = 17 2^(K-1) (an integer == 1 (mod 3) exactly for even K),
  x1 = (N1 - 1)/3, x2 = x1 - 1; then 3 N1 = 51 2^(K-1) and the
  child-level selector at (13, m' = 2) holds at x1 with equality,
  identically in K: 2^(K+1) 13 = 3 N1 + 2^(K-1) (both sides
  52 2^(K-1)), while at x2 the right side drops by 9 and the cut
  fails; for EVERY even K >= 4 the pair is a (b)-witness -- all 3T
  sigma_1 bits agree at (x1, x2) and D2 differs at child t = 1
  (v = 13, m = 3), grandchild branch m' = 2 (the K = 24 and K = 30
  pairs of (b) are its members). The family fails at K = 2: there
  x1 = 11, x2 = 10, and the 9N pullback bit of child t = 0 (m = 1)
  holds at x1 (2^6 5 = 320 <= 338 = 9 34 + 2^5) and fails at x2
  (320 > 311 = 9 31 + 2^5), so sigma_1 differs. Scope: +1 system
  only; D2's grading (27 -> 9 -> 3, phase bucket dropped at the
  third level) is the one fixed above -- failing to determine this
  coarsened D2 a fortiori fails for any refinement of it; no claim
  about coarser gradings; the witness pairs share their x-window
  (same u, adjacent x). [map: C backward tree; affine filtration]
status: proved
tier: 0
depends_on: [L133, L152, L14, L36, L55]
created: 2026-07-23T21:40:00Z
updated: 2026-10-07T23:25:17Z
---

# theory/g2_divergence/c1/L163_affine_filtration_growth

[[theory/g2_divergence/c1/_index|..]]

[[theory/g2_divergence/c1/L163_affine_filtration_growth/_proof|_proof]]: Proof of L163 (affine filtration growth): the substitution
identity by exact integer algebra; sigma_1's two-generation
failure by reduction to the first free coordinate plus explicit
adjacent-x witnesses, with a uniform-in-K child-scale stability
lemma; and (c) at every even K >= 4 by the exact-equality anatomy
plus closed-form margins for every sigma_1 bit, failing at K = 2.

[[theory/g2_divergence/c1/L163_affine_filtration_growth/evidence/_index|evidence/]]: Machine evidence for L163: both adjacent-x witness pairs verified
end-to-end from raw integers (every sigma_1 bit, full D2 with an
all-coordinates exactness scan, decider in child and parent form,
exact-equality anatomy), plus a sweep corroboration of the
one-generation exactness the reduction consumes. Exact integers
only.

***

**Significance.** The boundary-consumption system (L133) proves that sigma_1 --
residues mod 27, window data, and one generation of affine bits -- determines
the one-generation child data exactly, and shows by pullback that each further
generation SUFFICES with one more 3-power and one more additive term; whether
the growth is REAL (whether the smaller family actually fails) was left as its
filtration-growth conjecture. This claim proves the first instance: sigma_1 is
not two-generation determining. Together with
[[theory/g2_divergence/c1/L152_straggler_nonemptiness/_index|L152]] (no pure-lattice
bucket of any depth is even one-generation determining), the
beyond-fixed-resolution obstruction now carries theorems on both axes -- lattice
depth (all b, at one generation) and generation depth (g = 1 -> 2, affine bits
included). The witnesses are as sharp as such a failure can be: the same unit
u = 5 at ADJACENT integers x, x - 1, with every sigma_1 bit equal and exactly
one aligned D2 coordinate different, the difference decided by the first
genuinely new cut of generation 2. Part (a) derives the generating substitution
in full generality -- the concrete cut family behind the growth -- and is the
standing candidate for a self-similar presentation of the whole filtration (see
the
[[research/g2_divergence/c1/affine_filtration_growth_l163/doors/substitution_presentation/_index|substitution_presentation]]
door). For the missing-ingredient exchange this is the generation-depth leg:
even with the one-generation affine offsets, generation-2 data need the new
two-additive-term offsets -- the refinement family genuinely grows.

**Conventions.** All objects are named in-statement; the setting is
the transition system of
[[theory/g2_divergence/c1/L133_boundary_consumption_transitions/_index|L133]]
(the boundary-consumption theorem whose refinement filtration this
page grows), whose
load-bearing identities are restated with one-line derivations in
[_proof.md](_proof.md): the children formula is
[[theory/g2_divergence/c1/L14_odd_children_rotation/_index|L14]], window
membership is
[[theory/g2_divergence/c1/L36_child_count_identity/_index|L36]], sterile
children are counted without recursing per
[[theory/g2_divergence/c1/L55_ancestry_first_decomposition/_index|L55]].

**Honesty.** Three points. First, part (b)'s witnesses are the theorem: the
claim is existential, the pairs are explicit, and the evidence recomputes every
sigma_1 bit and every D2 coordinate of both pairs from raw integers -- but
nothing here quantifies how OFTEN sigma_1 fails (sweep censuses find the failure
thin: the deciding bands have phase width about 2^(-m')/v, so box sweeps barely
see them). Second, (c) is proved at every even K >= 4 by an elementary
closed-form computation, not by L152's accumulation machinery: at
N1 = 17 2^(K-1) every selector bit holds with margin 11 2^(K-1) + 2^(K+2-m), so
every windowed child has K(v_t) = K - m + 2 at both nodes, and the two pullback
bits then have margins 2^(K+4-m) - 7 2^(K-1) and 3 2^(K+2-m) - 18 2^(K-1);
every positive margin is at least 9 2^(K-1), which covers the right-side drops
(9, 27 or 18 per bit) once K >= 4, and a false bit stays false because N
decreases. The bound is tight at the bottom: at K = 2 the positive margin
9 2^(K-1) = 18 is below the drop 27 and the family fails. The machine evidence
still covers only K = 24 and K = 30; the all-K argument is the hand proof in
[_proof.md](_proof.md) section 3, recorded at tier 0 like the rest of the
claim, and the
[[research/g2_divergence/c1/affine_filtration_growth_l163/doors/all_even_k_uniformity/_index|all_even_k_uniformity]]
door is closed by it. Third, what remains open above this claim: the g -> g+1
induction for every g (this page is the g = 1 -> 2 case; see the
[[research/g2_divergence/c1/affine_filtration_growth_l163/doors/g_induction/_index|g_induction]]
door) and the measured census constancy (the sharpest numerical target the
program leaves; see the
[[research/g2_divergence/c1/affine_filtration_growth_l163/doors/census_constancy/_index|census_constancy]]
door). Sign mirror: not run; +1 system only, in-statement.

**How to verify.** [_proof.md](_proof.md) proves (a) by two-line integer
algebra, (b) by reduction to the first free coordinate (any
equal-sigma_1 D2 difference must be a grandchild scale drop, decided
by an (a)-cut outside sigma_1) plus the explicit pairs -- including a
proof, uniform in even K, that every child scale K(v_t) is stable
across the pair -- and (c) by the exact-equality anatomy plus
closed-form margins for every sigma_1 bit at every even K >= 4.
`evidence/main.py` verifies both witness pairs end-to-end from raw
integers (every sigma_1 bit both nodes, full D2 with an
all-coordinates exactness scan, the decider in child and parent form,
the equality anatomy), and (default mode) runs a sweep corroboration
of the one-generation exactness that part (b)'s reduction consumes.

**Area frame.** [[theory/g2_divergence/_index|The g2_divergence chapter frames
L163 as the generation-depth leg of its beyond-fixed-resolution
obstruction: the filtration's growth proved real at its first rung,
beside L152's lattice-depth leg]].

**Standing.** Proved by the self-contained argument in
[_proof.md](_proof.md) with machine-verified witnesses. The claim is
recorded by its author (tier 0). This card describes a fresh-context
refutation review that matched the filed statement to the old statement
of record clause-for-clause (including the note that the registry row's
five-state census parenthetical is evidence inventory, not statement
content -- carried on the census-constancy door with the audit-corrected
figures); re-derived the substitution algebra, the reduction to the
first free coordinate, every witness integer, the uniform-in-even-K
child-scale stability, and the mod-3 anatomy by hand; confirmed 39/40
checks green both modes with a 4/4 mutation battery convicting red in
under 0.25 s (including the crippled-bucket-key probe showing the
one-generation-exactness scan has real teeth); verified full door
coverage (all blocked items and the successor recipe present with
provenance); and mounted original attacks (clean-room re-verification of
both witness pairs with K(v) computed by direct maximum, an even-K
family scan K = 4..64 showing every even K is a full witness with zero
sigma_1 flips, and an independent census of the x = 100003 box) that
failed to refute the claim. One provenance finding is folded in (the
census-constancy door now attributes its third attack recipe as corpus
synthesis, not inherited record). No second-route harness is filed: the
review's legs are census and enumeration echoes of the filed evidence.
No record of that review (revision, scope, verdict, grade) is retained
under `evidence/verify/`, so it confers no tier. On 2026-10-07 the statement's
clause (c) was restated from "the all-even-K statement (margins never obstruct)
is OPEN" to proved at every even K >= 4 and false at K = 2, because the
closed-form margin computation that [_proof.md](_proof.md) section 3 had
carried as a remark already settles every sigma_1 bit at every even K >= 4; it
is now written in full as the proof of (c), and the claim stays at tier 0.

## Roadmap

- [ ]
  [[research/g2_divergence/c1/affine_filtration_growth_l163/doors/census_constancy/_index|census_constancy]]
  -- decide whether the D2-collision census is constant.
- [ ]
  [[research/g2_divergence/c1/affine_filtration_growth_l163/doors/substitution_presentation/_index|substitution_presentation]]
  -- cuts(g+1) = S(cuts(g)) exactly, kill-first stability test per rung.
- [x]
  [[research/g2_divergence/c1/affine_filtration_growth_l163/doors/all_even_k_uniformity/_index|all_even_k_uniformity]]
  -- closed: (c) holds at every even K >= 4 by the margin computation.
- [ ]
  [[research/g2_divergence/c1/affine_filtration_growth_l163/doors/g_induction/_index|g_induction]]
  -- the g -> g+1 witness step for every g.
- [ ] Tier 1 needs a retained record under `evidence/verify/`: a report
  of an independent fresh-context refutation review naming its subject
  revision, paths and verdict, graded by a separate grader. The review
  described in Standing has none.

**Next:**
1. Run the census_constancy kill-or-confirm sweep -- the sharpest
   single numerical target the exact-cover program leaves.
2. Run the substitution_presentation kill test first (adjacent-x
   transition-stability at generation g+1), then attempt the
   equality-of-families build.
3. Attack g_induction's general-g witness step with the part (b)
   machinery (exact-equality pivot cut plus margin control).

## Research

Approaches and exploratory work concerning L163 are collected in
[[research/g2_divergence/c1/affine_filtration_growth_l163/_index|its research collection]].
