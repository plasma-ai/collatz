---
name: theory/wall/foundations/L290_mahler_windows_level_blind
desc: |
  L290 (finite Mahler/Fourier windows level-blind and size-blind):
  exact dictionary finite Fourier data = finite residue level =
  finite itinerary depth; polynomial-window threshold sets are
  cylinder unions; the non-separation pair (X, X') with identical
  complete finite-level data on opposite sides of the
  statistics/trace divide; the -7-cycle measure nu_7 (odd-mass 2/5,
  empty positive trace) killing measure-side arguments that do not
  consume trace positivity. Proved; map: C on Z_2.
tags: []
sources: []
id: L290
statement: |
  C is the charter map, C(x) = x/2 on 2Z_2 and 3x + 1 on 1 + 2Z_2,
  continuous on Z_2; pi : Z_2 -> Sigma_GM is the itinerary
  conjugacy to the golden-mean subshift with pi o C = sigma o pi,
  and psi is the block substitution 0 -> 0, 1 -> 10 recoding
  shortcut-map parity words to C-itineraries (the shared tools
  package fixes the map definitions; conjugacy per L30). The
  level-m data of S subset Z_2 is D_m(S) := the image of S in
  Z/2^m; the depth-l language L_l(S) := the length-l factors of
  itineraries of points of S. (1) DICTIONARY, exact: (1a) x mod 2^m
  determines the first m shortcut parities and conversely (the
  Terras level-m bijection, verbatim on Z_2); (1b) for a
  golden-mean word w with z(w) zeros, ending flag e(w) = 1 if w
  ends in 1 else 0, the set {x : C-itinerary of x starts with w} is
  EXACTLY ONE residue class mod 2^(z(w) + e(w)); (1c) hence every
  level-m cylinder is one C-itinerary cylinder of depth <= 2m and
  every depth-l itinerary cylinder is one 2-adic cylinder of level
  <= l: finite Fourier/residue data and finite itinerary-depth data
  are the SAME data, with explicit two-sided bounds. (2) FINITE
  FOURIER = FINITE LEVEL: the continuous characters of (Z_2, +) of
  order dividing 2^m span exactly the functions factoring through
  Z/2^m = the span of level-m cylinder indicators; any functional
  of finitely many Fourier coefficients (of test functions, visit
  indicators, or empirical measures along orbits) is a functional
  of finite-depth itinerary data. (3) FINITE MAHLER WINDOWS: (3a) a
  finite window P(x) = sum_{k<=K} c_k binom(x,k) is a polynomial,
  and every threshold set {x : v_2(P(x)) >= v} is clopen, hence a
  finite union of cylinders -- every 2-adic-magnitude observable of
  every finite Mahler window is a cylinder observable; (3b)
  SIZE-BLINDNESS: every nonempty cylinder meets Z+ unboundedly, so
  "nonempty but bounded positive trace" is not expressible by
  finite-level conditions, and any 2-adically continuous functional
  of finitely many exact window values is invariant under 2-adic
  perturbations that change archimedean sizes arbitrarily; (3c)
  pairing real-valued measures with 2-adic-valued test functions is
  ill-typed -- the two legitimate pairings are (complex characters,
  real measures) = (2) and (2-adic test functions, 2-adic data) =
  (3a)/(3b); there is no third channel. (4) THE NON-SEPARATION
  PAIR, unconditional: fix m >= 1, L0 := 100m + 240, [a, b] :=
  [39/100, 41/100] (inside (log2/log6, 1/2) by the exact
  certificates 6^39 > 2^100 and 2^5 < 6^2), Sigma_win := {s in
  Sigma_GM : every factor w of s with |w| >= L0 has 1-frequency in
  [a, b]}, X := pi^(-1)(Sigma_win), X' := X union Y with Y := {0}
  union {2^j : j >= 0}. Then: (4a) X is nonempty, compact,
  forward-C-invariant; every C-invariant Borel probability measure
  on X has odd-mass mu(1 + 2Z_2) in [a, b]; and X contains no
  positive integer with an eventually periodic orbit -- every
  positive integer in X (if any) has a divergent C-orbit; (4b) Y is
  compact and C-invariant with unbounded positive trace {2^j}, and
  X' carries the invariant measure delta_0 with odd-mass 0; (4c)
  D_m(X) = D_m(X') = all of Z/2^m and L_l(X) = L_l(X') = all
  golden-mean words of length l for every l <= 2m: X and X' are
  indistinguishable by complete level-m data and complete depth-2m
  language -- by (1)-(3), by ANY functional of finitely many
  Fourier coefficients of order dividing 2^m or finitely many
  Mahler-window threshold observables resolving level <= m; (4d) no
  finite-level property separates the statistics class from
  unbounded-positive-trace sets, and statistics-class membership is
  not finite-level decidable. (5) THE -7 WITNESS: the C-orbit of -7
  is the 5-cycle {-7, -20, -10, -5, -14} in Z_2, itinerary
  (10010)^infinity, and its unique C-invariant probability measure
  nu_7 (uniform) has odd-mass exactly 2/5 in [a, b] with EMPTY
  positive-integer trace; (5a) no argument whose hypotheses are
  only [mu C-invariant] + [odd-mass in the divergence window] +
  [any list of exact observable data of mu] can derive a
  contradiction -- a no-divergence proof through invariant measures
  must additionally consume the positivity/unboundedness of the
  supporting trace, which by (3b)/(4) is invisible at every finite
  level; (5b) the conjunction collapses to the target: a compact
  C-invariant S in the statistics class (all-invariant-measures
  sense) with unbounded positive trace contains a positive integer
  with divergent C-orbit; conversely a divergent orbit yields such
  an S only with the extra regularity that its closure carries no
  out-of-window invariant measure; in the empirical-limit sense the
  conjunction is the existence of a divergent orbit verbatim --
  there is no intermediate object, and finite-level data adds no
  filtering power [map: C on Z_2; itinerary side Sigma_GM]
status: proved
tier: 0
depends_on: [L29, L30, L31]
created: 2026-07-23T21:40:00Z
updated: 2026-10-07T23:39:45Z
---

# theory/wall/foundations/L290_mahler_windows_level_blind

[[theory/wall/foundations/_index|..]]

[[theory/wall/foundations/L290_mahler_windows_level_blind/_proof|_proof]]: Proof of L290 (finite windows level-blind and size-blind): the
dictionary by induction through the branch congruences and the
unique psi-block parsing; the Fourier clause by character theory
of Z/2^m; the Mahler clause by clopenness and compactness; the
pair (X, X') by the dilution construction over (10010)^infinity
with the cycle-density certificate; the -7 witness by direct
computation.

[[theory/wall/foundations/L290_mahler_windows_level_blind/evidence/_index|evidence/]]: Machine evidence for L290: the exact window certificates, the
Terras bijection exhaustively to level 8, the one-class
dictionary brute-forced over all realized itinerary words of
length 10 mod 2^16, the psi prefix words, the dilution
arithmetic behind L0 = 100m + 240, the periodic-tail and
convergent-tail frequency legs, Y-invariance, and the -7-cycle
witness data.

***

**Significance.** The finite-window kill of the Mahler/Fourier lane:
every functional built from finitely many Fourier coefficients or
finitely many Mahler-window threshold observables is a functional of
finite-depth itinerary data (clauses (1)-(3)) -- data the parent
frame already owns -- and no such functional can separate what a
divergence argument must separate (clause (4)): the pair (X, X') sits
on opposite sides of the statistics/trace divide with IDENTICAL
complete finite-level data. The -7 witness (5) closes the measure
flank: nu_7 is a C-invariant measure with in-window odd-mass and
empty positive trace, so measure-side hypotheses that do not consume
trace positivity are satisfiable by an existing object and can never
yield a contradiction. What one C-step does to the coefficient data
being windowed is the exact bookkeeping of
[[theory/wall/foundations/L289_exact_mahler_data/_index|L289]], whose slope
dictionary says the same thing from the coefficient side: residue
level m forces a coefficient-tail decay slope of at least 1/2^(m-1),
so level is a TAIL invariant that no finite set of Mahler
coefficients determines. The kill is unconditional -- the pair and
the witness exist regardless of the truth of the conjecture, and no
step assumes a divergent orbit exists.

**Conventions.** C is the charter map; the itinerary conjugacy pi to
the golden-mean subshift Sigma_GM, the parity recoding psi (0 -> 0,
1 -> 10), and the Terras level bijection are the terrain of
[[theory/wall/foundations/L30_golden_mean_conjugacy/_index|L30]]. The
divergence window [log2/log6, 1/2] for odd density along divergent
orbits, the cycle-density bound (every positive C-cycle has odd
density in [1/3, log2/log6)), and the empirical-limit (V(s))
packaging are the terrain of
[[theory/wall/foundations/L31_divergent_boundary_conditions/_index|L31]];
the dichotomy (bounded iff eventually periodic) is
[[theory/wall/foundations/L29_divergence_dichotomy/_index|L29]]. Exact
rational certificates used
throughout (machine-checked): 6^39 > 2^100 (log2/log6 < 39/100),
2^5 < 6^2 (log2/log6 < 2/5, so nu_7's odd-mass sits above the
window's defining edge), 2^3 > 6 (1/3 < log2/log6), and the
ordering 1/3 < 39/100 < 2/5 < 41/100 < 1/2. Statements (1)-(2) live
on the Z_2/shift side; (3b), (4), (5) are integer-side and
unconditional.

**Scope.** The kill covers finite windows only. The quantities NOT killed are
tails: coefficient decay slopes (bounded below by the residue level, the L289
dictionary), full itinerary languages, and the empirical-limit statistics V(s)
itself. Any Mahler/Fourier foothold on the divergence problem must therefore be
a TAIL-functional rigidity statement -- see the
[[research/wall/foundations/mahler_windows_level_blind_l290/doors/tail_functional_survivors/_index|survivors
door]]. Barrier discipline: as an impossibility-of-method statement this SHOULD
and does transfer to cousin maps -- for 3n-1 the same construction runs verbatim
with its own window, and the -7 witness is literally the 3n-1-side 5/7-cycle
under n -> -n. Only would-be proofs must break on cousins; barriers that also
hold there are consistent.

**Area frame.** [[theory/wall/_index|The wall chapter grades finite
Mahler/Fourier windows as level-blind and size-blind with this
claim as the brick: finite Fourier data equals finite residue level
equals finite itinerary depth, no finite-level functional separates
the statistics class from bounded or trace behavior, and the
surviving directions the chapter leaves open are exactly this
page's tail-functional door]].

**Standing.** Proved (see [_proof.md](_proof.md)); machine evidence green in
quick and full modes -- the dictionary legs (Terras bijection, the one-class
computation for GM words, the psi-recoded prefix words), the certificates, the
dilution inequalities behind L0 = 100m + 240, the -7 cycle data, the
Y-invariance, and the level-m fullness construction are all checked in exact
arithmetic. Recorded at tier 0 by its author; the
[[research/wall/foundations/mahler_windows_level_blind_l290/doors/estate_verification/_index|estate_verification
door]] holds the standing demand for an independent adversarial verification of
this claim. The door posed the demand for this claim together with its data
supplier L289; L289's own refutation review, filed on its card, discharged it
for L289's statement as it stood on 2026-09-18 alone, and the demand stands for
this claim. On 2026-10-07 a review of L289's changed statement found its (3)
sentence "no finite set of Mahler coefficients constrains" the level false and
L289 fell to tier 0; nothing here rests on that sentence, since this proof uses
none of L289 and this card reads the (3) gloss only in its true form, that no
finite set of coefficients determines the level.
On 2026-10-07 the statement's clause (4c) was corrected from "Fourier
coefficients of level <= 2^m" to "Fourier coefficients of order dividing 2^m",
the characters of (2) that factor through Z/2^m, which is all the level-m data
of [_proof.md](_proof.md) (2) and (4c) supports. On 2026-10-07 the proof's (4a)
count was corrected: the period-cover bound it gave only places the 1-count
within 18/5 of 2L/5, and it now splits L = 5k + r to place it within 2.
On 2026-10-07 L289 was dropped from `depends_on`: the proof cites only L29,
L30 and L31 and uses none of L289, which stays a prose cross-reference.

## Roadmap

- [x] Proved: the dictionary (1)-(3), the non-separation pair (4), and
  the -7 witness (5), unconditional throughout
  ([_proof.md](_proof.md)).
- [x] Machine evidence green in quick and full modes, exact arithmetic
  (the Terras bijection to level 8, the one-class dictionary
  brute-forced, the dilution arithmetic, the cycle data).
- [ ]
  [[research/wall/foundations/mahler_windows_level_blind_l290/doors/estate_verification/_index|estate_verification]]
  (open): the standing demand for an independent adversarial verification of
  this claim, discharged for its data supplier L289 by L289's own record;
  surviving it, with a grade, warrants tier 1 for this claim.
- [ ]
  [[research/wall/foundations/mahler_windows_level_blind_l290/doors/tail_functional_survivors/_index|tail_functional_survivors]]
  (open): the only direction the Mahler/Fourier lane can still face -- slopes,
  whole languages, V(s), consumed jointly with trace positivity.

**Next:**

1. Discharge estate_verification first: downstream kills (the L66
   no-linearization terrain) cite the finite-level blindness here, so
   the tier trigger has fired for this claim.
2. Any new building in the lane goes through tail_functional_survivors:
   a proved rigidity statement consuming tail data AND trace
   positivity; finite windows are dead by this claim.

## Research

Approaches and exploratory work concerning L290 are collected in
[[research/wall/foundations/mahler_windows_level_blind_l290/_index|its research collection]].
