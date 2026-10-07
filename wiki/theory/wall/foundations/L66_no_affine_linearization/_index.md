---
name: theory/wall/foundations/L66_no_affine_linearization
desc: |
  L66 (no affine linearization): times-3 is an isometry of Z_2, so
  multiplicative configuration sets are cylinders; no chart or
  conjugacy makes C affine (entropy obstruction); the Z_2 x Z_3
  extension is a skew product with slaved 3-adic fiber; in the
  6-solenoid the +1-cocycle is a Z[1/6]-coboundary, erasing
  integrality; the exact unlikely-intersection statement, with the
  topological channel erasing both sets and the measure channel
  closing at density-zero, never emptiness. Proved; map: C on Z_2.
tags: []
sources: []
id: L66
statement: |
  C is the charter map, C(x) = x/2 on 2Z_2 and 3x + 1 on 1 + 2Z_2,
  continuous on Z_2 (the shared tools package fixes the map
  definitions); pi : Z_2 -> Sigma_GM is the itinerary conjugacy to
  the golden-mean subshift (L30). Orbit bookkeeping, fixed
  throughout: for a C-orbit (n_t), b_t is the parity of n_t, a_k and
  e_k count odd and even steps t < k, and 2^(e_k) n_k =
  3^(a_k) n_0 + rho_k with rho_0 = 0, rho_{k+1} = rho_k on even
  steps and 3 rho_k + 2^(e_k) on odd steps; equivalently rho_k =
  sum_{i <= a_k} 3^(a_k - i) 2^(e_{t_i}) over the odd-step times
  t_i. (1) TIMES-3 IS AN ISOMETRY of Z_2: |3x - 3y|_2 = |x - y|_2;
  {x : 3^m x in r + 2^k Z_2} = 3^(-m) r + 2^k Z_2, so the
  configuration language of the 3-action is exactly the cylinder
  language -- finite-level data, blind by L290(4); the closure of
  {3^n} in Z_2^* is U = {u == 1 or 3 mod 8} with ord(3 mod 2^k) =
  2^(k-2) for k >= 3, every times-3 orbit closure in Z_2 - {0} is a
  coset x U, the closed 3-invariant sets are arbitrary closed unions
  of such cosets (no Furstenberg-type dichotomy for the 3-action
  alone -- an isometry has entropy 0), and saturating any set to
  3-invariance retains only level-3 residue data per sphere.
  (2) NO CHART, NO CONJUGACY: no affine phi(x) = ux + v with u a
  unit intertwines both branches multiplicatively (the even branch
  forces v = 0, the odd branch forces u = 2v; single branches
  linearize, never both); C(3x) - 3C(x) = 0 on evens and -2 on odds,
  so C commutes with no x -> 3^m x on any set containing an odd
  point; every continuous affine self-map of Z_2 is 1-Lipschitz with
  topological entropy 0 while h_top(C) = log((1 + sqrt 5)/2) > 0
  (via L30's conjugacy to the golden-mean shift), so NO
  homeomorphism of Z_2 conjugates C to an affine map or group
  endomorphism -- (Z_2, +) admits no expanding continuous
  endomorphism at all, so the x2-x3 configuration (two commuting
  expanding algebraic endomorphisms of one compact group) has no
  Z_2 counterpart, unconditionally. (3) SKEW PRODUCT WITH SLAVED
  FIBER: C has no continuous extension to Z_3 (parity is 3-adically
  discontinuous); the two-completion object is Chat(x, y) =
  (x/2, y/2) on 2Z_2 x Z_3 and (3x + 1, 3y + 1) on (1 + 2Z_2) x Z_3,
  driven entirely by the 2-adic coordinate; the composed fiber map
  after k steps has 3-adic Lipschitz constant 3^(-a_k), and n_k ==
  sum_{l < j} 3^l 2^(-d_l) mod 3^j for every j <= a_k, where d_l
  counts the even steps back to the last j odd steps -- independent
  of n_0; in the natural extension the fiber over any past with
  infinitely many odd steps is the SINGLETON Phi(past) =
  sum_{i >= 1} 3^(i - 1) 2^(-c_i) in Z_3 (formal check on the
  inadmissible all-odd past: -1/2, the odd branch's fixed point), and
  over every other past at most one 3-adic cylinder: adjoining Z_3
  yields no second dynamical direction, no entropy, no invariant-set
  freedom -- the rank stays 1. (4) SOLENOID ANNIHILATION: on the
  6-solenoid Sigma_6 =
  (R x Q_2 x Q_3)/Delta(Z[1/6]), every C-orbit satisfies [n_k] =
  (3^(a_k)/2^(e_k)) [n_0], because n_k - (3^(a_k)/2^(e_k)) n_0 =
  rho_k/2^(e_k) in Z[1/6]: the +1-cocycle is a coboundary with
  values in the quotiented lattice, so the Sigma_6-image of any
  hypothetical divergent orbit coincides with the image of a FREE
  multiplicative sequence q_k [n_0] with the same (a_k, e_k)-word,
  which exists unconditionally -- no theorem about closed invariant
  sets, invariant measures, or orbit closures in Sigma_6 can
  distinguish divergence from a vacuous truth; and the erasure is
  categorical: any compact abelian group receiving Z equivariantly
  for both x -> x/2 and x -> 3x makes the receiving subgroup a
  Z[1/6]-module containing every rho_k/2^(e_k), so the coboundary
  identity holds verbatim in every abelian-algebraic
  compactification. (5) THE UNLIKELY-INTERSECTION STATEMENT: with
  W = {s in Sigma_GM : liminf a_k(s)/k >= log2/log6} (the divergence
  window class, L31), unconditionally: no divergent positive C-orbit
  exists iff pi(Z+) does not meet W. Both classical closing channels
  provably fail: (5c) TOPOLOGICAL -- pi(Z+) and W are both dense (W
  with empty interior), so passing to closed sets erases BOTH
  constraints; (5d) MEASURE -- pi^(-1)(W) is Haar-null by the exact
  Chernoff certificate chain (beta = 23/60 < log2/log6 by
  2^60 > 6^23; F_k <= 3 mu^k for mu = 1281/1000 by the
  componentwise matrix certificate M v <= mu v, v = (1, 781/500);
  mu < 2^beta by 1281^60 < 2^23 * 10^180), so first-moment and
  counting arguments close at "divergence candidates have density
  zero" and NEVER at emptiness: a measure channel ends at null, and
  null-yet-dense sets meet countable dense sets or not independently
  of all measure data; (5e) any decisive form must consume tail data
  (the liminf) AND trace positivity (n_0 in Z+) simultaneously --
  each alone is provably insufficient (L290's pair (X, X') and
  witness nu_7) [map: C on Z_2; itinerary side Sigma_GM;
  solenoid side Sigma_6]
status: proved
tier: 0
depends_on: [L29, L30, L31, L290]
created: 2026-07-23T21:40:00Z
updated: 2026-10-07T21:33:44Z
---

# theory/wall/foundations/L66_no_affine_linearization

[[theory/wall/foundations/_index|..]]

[[theory/wall/foundations/L66_no_affine_linearization/_proof|_proof]]: Proof of L66 (no affine linearization): the isometry and
subgroup-closure computation for the 3-action; the forced-solution
linear algebra and entropy obstruction against charts and
conjugacies; the skew-product slaving congruence and past formula;
the solenoid coboundary identity with the general abelian
recipient; and the unlikely-intersection statement with the
topological erasure and the exact Chernoff/Borel-Cantelli
density-zero fence.

[[theory/wall/foundations/L66_no_affine_linearization/evidence/_index|evidence/]]: Machine evidence for L66: the cylinder collapse and closure of
the 3-semigroup, the forced-solution system and commutation
defect, the no-extension witnesses, orbit algebra, slaving
congruence and past formula (all-odd past and the -7 cycle), the
solenoid coboundary identity in Z[1/6], the one-cylinder
realizing sets, and the window/Chernoff certificate chain.
Exact arithmetic; quick ~0.1 s, full ~0.2 s; exit 0 = green.

***

**Significance.** The kill of the x2-x3 / Furstenberg-rigidity route,
and with it of every abelian-algebraic compactification of the
Collatz dynamics. The rigidity tradition needs two commuting
expanding algebraic endomorphisms of one compact abelian group;
clause (2) shows Z_2 supports no expanding endomorphism at all and no
conjugacy makes C affine, clause (3) shows the only two-completion
home is a skew product whose 3-adic direction is slaved to the 2-adic
past (rank stays 1), and clause (4) shows that in every abelian home
of BOTH expansions the +1-cocycle -- the entire Collatz-specific
content -- becomes a coboundary and is annihilated. The failure is a
complementarity, not a weakness of the rigidity theorems: every home
that keeps both expansions erases the cocycle, and every home that
keeps the cocycle supports only one expanding direction, which is
non-algebraic. Clause (5) states exactly what a no-divergence theorem
must do -- keep the countable dense special set pi(Z+) out of the
dense null tail set W -- and prices both classical closing channels:
the topological channel erases both constraints, and the measure
channel closes at density-zero, never emptiness. The measure fence is
precise: Haar-nullity of the window class is PROVED here (the
classical Terras/Everett-shaped conclusion, in exact-certificate
form), and that is the terminal point of the channel -- measure
hypotheses see neither the countable trace nor the null window, so no
strengthening of measure data alone crosses from "density zero" to
"empty".

**Conventions.** C is the charter map; the itinerary conjugacy pi to
Sigma_GM is the terrain of
[[theory/wall/foundations/L30_golden_mean_conjugacy/_index|L30]], and
h_top(C) = log((1 + sqrt 5)/2) is the golden-mean shift's entropy (the
log of the Perron root of ((1, 1), (1, 0))) carried to C by that conjugacy
([_proof.md](_proof.md) (2c)); L30 itself states no entropy; the
divergence window [log2/log6, 1/2], the trichotomy density tags
(convergent tail (100)^infinity at 1/3, cycles strictly below
log2/log6, divergent orbits in the window), and the empirical-limit
packaging are the terrain of
[[theory/wall/foundations/L31_divergent_boundary_conditions/_index|L31]];
the dichotomy (bounded iff eventually periodic) is
[[theory/wall/foundations/L29_divergence_dichotomy/_index|L29]];
finite-level blindness is consumed from
[[theory/wall/foundations/L290_mahler_windows_level_blind/_index|L290]].
Exact certificates used (machine-checked): 2^3 > 6, 2^5 < 6^2,
2^60 > 6^23, the matrix certificate M v <= mu v with M =
((1/2, 1/2), (2, 0)), mu = 1281/1000, v = (1, 781/500) (the pivot
inequality 1000000 <= 1000461), F_k <= 3 mu^k, and 1281^60 <
2^23 * 10^180. Statements (1)-(3) live on the Z_2 / shift side;
(4) is rational/adelic; (5b)-(5e) are integer-side and
unconditional.

**Scope.** The kill covers the abelian-algebraic category: affine charts and
conjugacies on Z_2, the Z_2 x Z_3 extension, the 6-solenoid, and every compact
abelian group receiving Z equivariantly for both expansions. What is NOT killed:
a compact object outside that category carrying the C dynamics, a second
genuinely independent expanding direction, AND the retained cocycle -- the
repair specification of the
[[research/wall/foundations/no_affine_linearization_l66/doors/remark2_repair/_index|remark2_repair
door]]; a non-abelian or operator-algebraic home is unexplored (the
[[research/wall/foundations/no_affine_linearization_l66/doors/nonabelian_home/_index|nonabelian_home
door]], priced far-fetched, not impossible). Barrier discipline: as an
impossibility-of-method statement this transfers to cousin maps -- the isometry,
skew-product, and coboundary arguments run verbatim for 3n - 1 and for the
5n + 1 family with their own windows; only would-be proofs must break on
cousins.

**Area frame.** [[theory/wall/_index|The wall chapter grades the
x2-x3 / Furstenberg-rigidity route as walled with this claim as the
brick: every abelian-algebraic compactification either loses an
expanding direction or annihilates the +1-cocycle, and the two
doors hold the honest ways past — the repair specification and the
unpriced operator-algebraic home]].

**Standing.** Proved (see [_proof.md](_proof.md)); machine evidence
green in quick and full modes -- the cylinder collapse and the
closure of the 3-semigroup, the forced-solution linear algebra and
the commutation defect, the no-extension witnesses, the orbit
algebra, the slaving congruence with its n_0-independence, the past
formula on the all-odd past and on every phase of the -7 cycle, the
solenoid coboundary identity in Z[1/6], the one-cylinder realizing
sets, and the full window/Chernoff certificate chain are all checked
in exact arithmetic. Recorded at tier 0 by its author. On 2026-10-07
the statement's entropy citation in (2) was corrected from "(L30)"
to "(via L30's conjugacy to the golden-mean shift)", since L30
supplies the conjugacy pi o C = sigma o pi (its clause (iii)) and no
entropy figure, the value being the golden-mean shift's entropy
carried by that conjugacy ([_proof.md](_proof.md) (2c)). On 2026-10-07
the statement's past-formula check in (3) was corrected from "(all-odd
past: -1/2, ...)" to "(formal check on the inadmissible all-odd past:
-1/2, ...)", since an odd step of C is always followed by an even one, so
the all-odd past is no fiber of the natural extension and checks the
formula only ([_proof.md](_proof.md) (3c)).

## Roadmap

- [x] Proved: the times-3 isometry with the cylinder collapse, the
  no-chart/no-conjugacy theorem, the slaved skew product, the
  solenoid coboundary annihilation with its categorical form, and
  the unlikely-intersection statement with both classical closing
  channels priced; recorded at tier 0 by the author.
- [x] Machine evidence green in quick and full modes, exact
  arithmetic throughout.
- [ ]
  [[research/wall/foundations/no_affine_linearization_l66/doors/remark2_repair/_index|remark2_repair]]
  -- the exact specification a repaired rigidity route must build (C dynamics, a
  second independent expanding direction, the retained cocycle), jointly
  impossible in the abelian-algebraic category.
- [ ]
  [[research/wall/foundations/no_affine_linearization_l66/doors/nonabelian_home/_index|nonabelian_home]]
  -- dormant: an operator-algebraic home for both expansions with the cocycle
  retained, the one unpriced direction.

**Next:**

1. Independent fresh-context verification: the kill is the area's
   method fence and stands at author grade.
2. remark2_repair: hunt an object meeting all three legs of the
   repair specification at once, or extend the annihilation
   pricing further into the non-algebraic terrain.
3. nonabelian_home stays dormant until a concrete lever appears
   (priced far-fetched, not impossible).

## Research

Approaches and exploratory work concerning L66 are collected in
[[research/wall/foundations/no_affine_linearization_l66/_index|its research collection]].
