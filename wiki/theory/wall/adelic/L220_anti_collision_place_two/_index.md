---
name: theory/wall/adelic/L220_anti_collision_place_two
desc: |
  L220 (perfect anti-collision at the place 2): within a stratum —
  words of fixed length A and fixed number of ones k — the word
  sums collide 2-adically exactly as the words themselves do:
  v2(C(V) - C(W)) equals the agreement length of the periodized
  words, at most A - 1. So V -> C(V) mod 2^A is injective per
  stratum and the full 2-adic collision tree of the k-term sums IS
  the prefix tree. The ultrametric half of W1, exact and k-uniform.
  Proved; map: signed shortcut T_d.
tags: []
sources: []
id: L220
statement: |
  Map convention: the signed shortcut maps T_d(n) = n/2 (n even),
  (3n + d)/2 (n odd), d in {+1, -1}, on the 2-adic integers (d = +1
  is collatz_t of the shared tools package); words, C(V), Delta(V),
  and the agreement length ell are as on
  theory/wall/adelic/L219_halo_law (C(V) = sum_{i<A} v_i 3^{sigma_i} 2^i,
  sigma_i the number of ones above index i). CLAIM (Theorem AC,
  perfect anti-collision at 2). Fix (A, k) and let V != W be words
  of length A with k ones each. Then v2(C(V) - C(W)) =
  ell(V^infinity, W^infinity) <= A - 1. Consequently V -> C(V) mod
  2^A is injective on each (A, k)-stratum, and the full 2-adic
  collision tree of the k-term sums {C(V)} — which valuations
  v2(C(V) - C(W)) occur, with what multiplicity, in what nested
  structure — is EXACTLY the prefix tree of the periodized words.
  SCOPE (the ultrametric half of W1): for the Collatz k-cycle
  S-unit form D = (2^A - 3^k) n - d C(V) with n an integer and
  D != 0, the halo law gives v2(D) = ell(W(n), V^infinity) and
  hence |D| >= 2^{ell(W(n), V^infinity)} — an exact, effective,
  k-UNIFORM lower bound in which the word-agreement functional
  replaces all p-adic transcendence machinery. This claim says
  NOTHING about the archimedean half of W1 (lower-bounding |D| for
  pairs with SMALL agreement), which is where the wedge lives.
  [map: signed shortcut T_d on Z_2, both twins via d]
status: proved
tier: 0
depends_on: [L219]
created: 2026-07-23T22:50:00Z
updated: 2026-10-07T20:11:40Z
---

# theory/wall/adelic/L220_anti_collision_place_two

[[theory/wall/adelic/_index|..]]

[[theory/wall/adelic/L220_anti_collision_place_two/_proof|_proof]]: Proof of L220 (perfect anti-collision at 2): same-stratum words
share Delta, so C-differences factor through fixed-point
differences; the halo law's isometry and realization convert the
valuation into the periodized-word agreement, capped at A - 1 by
distinctness; injectivity, the prefix-tree reading, and the W1_2
scope corollary follow.

[[theory/wall/adelic/L220_anti_collision_place_two/evidence/_index|evidence/]]: Machine evidence for L220: Theorem AC on all pairs of the strata
(9, 4), (10, 6), (12, 7) plus seeded A = 200 swap pairs, with
per-stratum injectivity mod 2^A and the exact second-moment
identity; the W1_2 corollary on seeded samples; and the exhaustive
(24, 15) census against [1, 4095] reproducing the corrected
run-strata table, the geometric-null figures, and the 330 = 330
bijection cross-check. Quick ~0.1 s, full ~2 s.

***

**Significance.** Where a generic S-unit or subspace-theorem count of
collisions among k-term sums of the shape sum 3^{a_i} 2^{b_i} pays
super-exponential-in-k losses (the
[[../library/evertse_schlickewei_schmidt_2002_linear_equations_multiplicative_group/_index|S-unit shelf's held
Evertse–Schlickewei–Schmidt card grounds this consistency-only
contrast]], not a dependency), the structured Collatz family has an
exact
answer: within a stratum there are NO collisions mod 2^A at all, and
the entire 2-adic collision geometry is word-indexed — the collision
tree is the prefix tree, read through the halo law of
[[theory/wall/adelic/L219_halo_law/_index|L219]] at the branch fixed
points. This has two faces. Positively, it is the complete
ultrametric half of the W1-shaped uniform-law target: an exact,
k-uniform valuation formula and lower bound for the cycle-equation
form D, with no transcendence input. The same k-uniform bound
2^ell <= |D| stands re-derived self-contained, at d = +1 and the
m = 92 corner, as rigidity corollary W5 of
[[theory/g2_divergence/cyc/L239_corner_reduction_theorem/_index|L239's
in-page word engine]] — a re-derivation, not a consumer of this
page. Negatively, its very perfection
is a no-go for counting arguments: injectivity pins the second
moment of the residue distribution at exactly the random-injection
value, so pairwise 2-adic data — this theorem's entire content —
provably cannot decide a plus-or-minus-one difference in a count
(the walled door records the exact Parseval computation and the
measured instance). The archimedean half — lower bounds on |D| at
small agreement, which is where the wedge's difficulty lives — is
untouched by this page and is other terrain (the arrangement front's
rows; see the scope fence in the claim).

**Conventions.** Words are plain binary words; the stratum (A, k) is
words of length A with exactly k ones, all sharing Delta(V) =
2^A - 3^k. The agreement length of two A-periodic words is computed
on the infinite periodizations; two distinct words of the same
length differ within one period, so ell <= A - 1 — equality
ell = A - 1 occurs for words agreeing on all letters but the last,
which have different numbers of ones; two distinct words of one
stratum differ in at least two letters, so within a stratum
ell <= A - 2 and the ceiling A - 1 is not attained.
The negation twin needs no separate statement: C(V) is
twin-independent, and d enters only through the scope corollary's
form D.

**Scope.** The theorem is per-stratum: nothing is asserted about
collisions ACROSS strata (different k at the same A have different
Delta and different 3-adic weights; cross-stratum coincidences of
C-values are not word-indexed by this page). The scope corollary
consumes [[theory/wall/adelic/L219_halo_law/_index|L219]] verbatim; its
strength — exactness, effectivity, k-uniformity — is confined to
the place 2. Ensemble statements about how the residues distribute
(beyond the second moment) are neither claimed nor obstructed here;
what pairwise data cannot do is the walled door's theorem-grade
content, and what per-word data at the places 2 and 3 cannot do is
[[theory/wall/adelic/L218_adelic_dichotomy_void/_index|L218]]'s
spent-places terrain.

**Area frame.** [[theory/wall/_index|The wall chapter frames this claim as the
ultrametric half of the W1 target and the brick behind the
pairwise-counting wall: perfection at the place 2 is exactly what
the counting no-go consumes]].

**Standing.** Proved (see [_proof.md](_proof.md)); the proof is three
lines on top of L219. Machine evidence green in quick and full
modes: the valuation identity and the ell <= A - 1 ceiling on every
pair of the strata (9, 4), (10, 6) and — full mode — (12, 7),
with per-stratum injectivity mod 2^A and the exact second-moment
(Parseval surrogate) identity on each; the W1_2 corollary displayed
on seeded samples; and — full mode — the exhaustive
integrality-distance census at (24, 15) over the window [1, 4095]
— all 1,307,504 words — reproducing the corrected run-strata table
on the walled door exactly, the geometric-null histogram figures,
and the 330 = 330 bijection cross-check, in exact arithmetic.

## Roadmap

- [x] Proved ([_proof.md](_proof.md)) — three lines on top of L219;
  machine evidence green in both modes, including the exhaustive
  (24, 15) census in exact arithmetic.
- [x] The ultrametric half of W1 is complete: an exact, effective,
  k-uniform lower bound on |D| with no transcendence input.
- [x] Counting from pairwise 2-adic data is walled — the Parseval no-go
  ([[research/wall/adelic/anti_collision_place_two_l220/doors/counting_from_pairwise_data/_index|counting_from_pairwise_data]]).
- [ ] Tier 0 — author-recorded only; independent fresh-context
  adversarial verification is what a tier-1 assertion would need.

**Next:**

1. Obtain the independent fresh-context verification the
   tier ladder requires; the three-line proof over L219 and the exact
   census make the replay cheap.
2. Work the archimedean half of W1 — lower bounds on |D| at small
   agreement, where the wedge lives — on the arrangement front's
   terrain, not this page's; this claim fences it explicitly.

## Research

Approaches and exploratory work concerning L220 are collected in
[[research/wall/adelic/anti_collision_place_two_l220/_index|its research collection]].
