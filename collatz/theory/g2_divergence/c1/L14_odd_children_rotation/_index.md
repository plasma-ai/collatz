---
name: theory/g2_divergence/c1/L14_odd_children_rotation
desc: |
  L14 (odd children rotation): the odd children of an odd non-3-multiple
  u form the single affine orbit of sigma(x) = 4x+1; sigma is a full
  3^h-cycle mod 3^h, so any 3^h consecutive children realize every
  class mod 3^h exactly once (zero-error equidistribution); plus
  depth-D rigidity: the backward-tree shape of m is determined by
  m mod 2*3^{1+floor((D-1)/2)}. Proved; map: C. Components classical
  in essence; the exact assembly is the content.
tags: []
sources: []
id: L14
statement: |
  Let C be the charter map on Z_{>=1} (C(n) = n/2 for even n, 3n+1
  for odd n). For odd u in Z_{>=1}, an odd child of u is an odd
  v in Z_{>=1} with 3v + 1 = 2^k u for some k >= 1 (the C-orbit of v
  reaches u through even numbers only). Then: (0) if 3 | u, u has no
  odd children. (1) If u == 1 (mod 3), the odd children of u are
  exactly v_t = (2^{2t+2} u - 1)/3 for t = 0, 1, 2, ...; if
  u == 2 (mod 3), exactly v_t = (2^{2t+1} u - 1)/3, t = 0, 1, 2, ...
  (admissible exponents k are exactly those >= 1 with
  2^k u == 1 (mod 3)). (2) Consecutive children satisfy
  v_{t+1} = sigma(v_t) with sigma(x) = 4x + 1: the child list is the
  sigma-orbit of v_0. (3) For every h >= 1, sigma is a single cycle
  of length 3^h on Z/3^h. (4) For every h >= 1 and t >= 0, the 3^h
  consecutive children v_t, ..., v_{t+3^h-1} realize every residue
  class mod 3^h exactly once -- zero-error equidistribution,
  uniformly in u and t. (R) (Depth-D rigidity.) For D >= 1, the
  shape of the depth-D backward C-tree of m -- the rooted tree with
  edges typed E (x -> 2x) and O (x -> (x-1)/3) -- is determined by
  m mod 2*3^{J(D)} with J(D) = 1 + floor((D-1)/2). Sufficiency is
  proved; minimality of the modulus in the 2*3^j scale is not
  claimed in general and is machine-witnessed for D <= 6. [map: C]
status: proved
tier: 0
depends_on: [L12, L13]
created: 2026-07-23T20:40:00Z
updated: 2026-09-05T00:54:50Z
---

# theory/g2_divergence/c1/L14_odd_children_rotation

[[theory/g2_divergence/c1/_index|..]]

[[theory/g2_divergence/c1/L14_odd_children_rotation/_proof|_proof]]: Proof of L14 (odd children rotation): parameterization of odd
children, the 4x+1 rotation, the inline valuation identity
v_3(4^N - 1) = 1 + v_3(N) and the single-3^h-cycle conclusion,
zero-error equidistribution, and the depth-D rigidity induction
with its level-consumption bookkeeping.

[[theory/g2_divergence/c1/L14_odd_children_rotation/evidence/_index|evidence/]]: Machine evidence for L14: child formulas vs brute force both signs,
single 3^h-cycles (h <= 7), zero-error equidistribution (h <= 4),
the valuation identity numerically and by orders, depth-D rigidity
sufficiency (D <= 8 full) with minimality witnesses D = 2..6, the
u = 1 self-loop, and the cousin conjugation.

***

**Definition discipline (the u = 1 exception).** For u != 1 the odd
children of u are exactly the odd-vertex children of u in the pruned
(Syracuse) backward tree. At u = 1 the parameterization gives
v_0 = (4-1)/3 = 1 = u itself -- the cycle 1 -> 4 -> 2 -> 1 appearing as a
self-loop -- so the **tree** children of 1 are v_t for t >= 1 only
(5, 21, 85, ...). Any recursion anchored at u = 1 must use the t >= 1
list or it double-counts 1. (The composition census in
[[theory/g2_divergence/c1/L36_child_count_identity/_index|L36]]'s evidence consumes
exactly this convention.)

**Significance.** This is the cornerstone of the backward-tree structure
theory: the 3-adic bookkeeping of the backward tree is *exactly* regular.
Per period 3^h the child residues mod 3^h are a permutation -- an identity
with zero error, uniform in u and t. Clause (1) rests on
[[theory/g2_divergence/c1/L12_preimage_characterization/_index|L12]]'s branching law;
the one-third of children divisible by 3 head pure rays by
[[theory/g2_divergence/c1/L13_ancestry_graph_structure/_index|L13]](c), so the
rotation plus the ray equality tile the whole tree one generation at a
time. The rigidity clause (R) globalizes L12's one-level-per-odd-step
bookkeeping: depth-D shape data costs exactly J(D) = 1 + floor((D-1)/2)
3-adic levels (odd steps consume a level each, and no two odd edges are
adjacent -- an O-edge lands on an odd node, which never branches).

**Where the loss enters (phase-tower doctrine).** If the local structure
is exactly regular, where do Krasikov-Lagarias-style counting arguments
become inequalities? Not here. Children grow geometrically
(v_t ~ 4^t 2^{eps} u / 3), so a size cutoff v <= x truncates each rotation
window MID-PERIOD, and which residues the truncated tail contains depends
on the phase of the rotation at u -- data one 3-adic level up (v_0 mod 3^h
needs u mod 3^{h+1}). Difference-inequality bookkeeping forgets that
phase; the loss is quantified as an identity in
[[theory/g2_divergence/c1/L36_child_count_identity/_index|L36]] (the boundary
indicator and the closure obstruction), and the surviving approach --
carry the phase as a coordinate -- is recorded at
[[research/g2_divergence/c1/odd_children_rotation_l14/doors/_index|doors/]] and taken
up by L36's doors. The phase tower (types refine one level per odd step,
never closing at a finite level) is the precise object a self-referential
exact cover must exploit.

**Cousin walk (navigation).** The same cyclic 3-power tower carries a
second power-of-2 walk one lane over:
[[theory/g2_divergence/L561_coset_segment_dichotomy/_index|L561's inverse-cube
coset walk M_n(k) = rep(2^{-1} 8^{-k} mod 3^n) -- a genuine unit-group
walk, the exponent progression -(3k+1) in discrete-log-base-2
coordinates -- whose open item is the order of visitation on proper
segments, never which values occur]]. The rotation sigma is its affine
cousin with multiplier 4 = 2^2, but an analog, not a sibling under one
chart: over Z[1/3] the conjugation x -> x + 1/3 turns sigma into
multiplication by 4, and no such conjugation exists mod 3^h -- 3 is not
invertible, and exactly that failure is what makes sigma a single full
cycle on all of Z/3^h, units and non-units alike, rather than a
unit-group rotation -- so sigma carries no discrete-log coordinate. What
this claim's rigidity clause (R) and phase-tower doctrine transport --
positional data one 3-adic level at a time -- is candidate visitation
tooling for that need, at the stated gap: the exactness here is
full-cycle, and L561's need is proper-segment.

**Provenance (honesty).** The ingredients are classical in essence: the
v -> 4v + 1 predecessor relation and the 3-adic layering appear in
substance in Wirsching (LNM 1681, cited unheld) and the
Applegate-Lagarias backward-tree papers
(the analytic shelf holds both Applegate-Lagarias 1995 density-bounds papers -- [[library/applegate_lagarias_1995_density_bounds_1/_index|part I (tree search)]] and [[library/applegate_lagarias_1995_density_bounds_2/_index|part II (Krasikov inequalities)]] -- provenance for these classical components, not a proof dependency). Novelty is not claimed
for components. The content here is the
exact assembled statements with self-contained proofs -- identities with
zero error, which the counting literature immediately relaxes into
inequalities -- because everything downstream depends on the exactness.

**Sign-blindness (falsifier discipline).** Everything above is sign-blind.
For the cousin map Cm (3n-1 charter-style): odd children satisfy
3v - 1 = 2^k u, admissible k have the mirrored parities (k odd for
u == 1 (mod 3), k even for u == 2 (mod 3)), consecutive children obey
sigma_-(x) = 4x - 1, and sigma_- is likewise a full 3^h-cycle mod 3^h
(same valuation identity with the constant negated, or via the conjugation
sigma_-(-z) = -sigma(z) mod 3^h), giving the same exact equidistribution.
The +1 enters only via which small cycles exist and hence which
phase-tower root data is reachable from 1 (see L13's cousin contrast).
Any exact-cover proposal must consume global root-reachability data as an
essential input, or it falsifies on 3n-1. The evidence runs the cousin
blocks alongside.

**How to verify.** [_proof.md](_proof.md) contains complete arguments: the
parameterization from the mod-3 parity of 2^k u, the rotation identity,
the valuation identity v_3(4^N - 1) = 1 + v_3(N) proved inline (no
lifting-the-exponent citation needed), the single-cycle conclusion, and
the depth-induction for rigidity. `evidence/main.py` cross-checks the
child formulas against brute-force enumeration, the full cycles for
h <= 7, zero-error equidistribution for h <= 4, the valuation identity
numerically and modularly, rigidity sufficiency exhaustively (D <= 5
quick, D <= 8 full, several shift multipliers) with minimality witnesses
for D = 2..6, the u = 1 self-loop, and the mirrored cousin blocks.

**Area frame.** [[theory/g2_divergence/_index|The g2_divergence chapter frames
L14 as the backward-tree lane's cornerstone: the exactly regular 3-adic
rotation whose truncation phase is where every counting inequality
downstream loses its exactness]].

**Standing.** Proved by the self-contained arguments in
[_proof.md](_proof.md), consuming
[[theory/g2_divergence/c1/L12_preimage_characterization/_index|L12]] (branching law,
level bookkeeping) and
[[theory/g2_divergence/c1/L13_ancestry_graph_structure/_index|L13]](c) (ray
absorption for the 3-divisible children). Recorded by its author (tier
0). This card describes a fresh-context refutation review -- the
statement audited against the row of record with the depth-D rigidity
clause given separate scrutiny and the minimality caveat checked against
its recorded scoping, the proof re-derived hostilely (the inline
valuation identity verified in all residue cases; the rigidity
induction's load-bearing non-adjacency of O-edges traced through the
level bookkeeping), the evidence mutation-tested for teeth, and original
attacks pressed past the filed ranges (child enumeration at 10^12 scale;
equidistribution at h = 5, 6 on windows of 729 consecutive children;
rigidity sufficiency at D = 9, 10 with minimality witnesses
independently re-found at every D = 2..8; the parity factor shown
genuinely necessary) -- that failed to refute the claim, with no
precision findings. No record of that review (revision, scope, verdict,
grade) is retained under `evidence/verify/`, so it confers no tier.

## Roadmap

- [ ] Modulus minimality of (R) in the 2*3^j scale -- not claimed in
  general; machine-witnessed for D <= 6 (and re-found by the
  review through D = 8).
- [ ] The phase-as-coordinate exact system -- the open
  [[research/g2_divergence/c1/odd_children_rotation_l14/doors/phase_tower_exact_system/_index|phase_tower_exact_system]]
  door.
- [ ] Tier 1 needs a retained record under `evidence/verify/`: a report
  of an independent fresh-context refutation review naming its subject
  revision, paths and verdict, graded by a separate grader. The review
  described in Standing has none.

**Next:**

1. Push the substitution presentation recorded on the door -- kill
   test first (transition-stability at the next generation); the
   first g -> g+1 rung lives on the L133/L163 line.
2. Settle modulus minimality of (R) in general -- the independently
   re-found witnesses at every D = 2..8 supply the pattern to
   generalize.

## Research

Approaches and exploratory work concerning L14 are collected in
[[research/g2_divergence/c1/odd_children_rotation_l14/_index|its research collection]].
