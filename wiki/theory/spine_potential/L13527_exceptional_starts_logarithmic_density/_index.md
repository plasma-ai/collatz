---
name: theory/spine_potential/L13527_exceptional_starts_logarithmic_density
desc: |
  The exceptional starts of L13523 in logarithmic density: if their
  lower logarithmic density is zero, L527 holds, and a positive upper
  logarithmic density forces one integer with a divergent orbit and
  long cores at the critical score. The counted starts whose orbits
  repeat have logarithmic density zero. With an exact threshold for the
  power saving and a bound on one bit shell. The density of the whole
  set is not estimated.
tags: []
sources:
  - Terence Tao, Almost all orbits of the Collatz map attain almost
    bounded values, arXiv:1909.03562v7, Propositions 1.11 and 1.14.
id: L13527
statement: |
  T is the shortcut map on the positive integers: T(x) = x/2 for even x
  and (3x + 1)/2 for odd x. For odd y, let y_0 = y, y_1, ... be the odd
  terms of its orbit in order, e_i = v_2(3 y_i + 1), G_i the number of
  k < i with e_k > 1, and b(y) the bit length of y. A core of length j
  at y is the list of the first j odd terms of y, when they are
  consumed before any repeat and j - i > (9/4) (G_(j-1) - G_i) for every
  0 <= i < j; its score fraction is u = (j - (9/4) G_(j-1)) / j, and y
  is its head. EXC is the set of odd y that have a core of some length
  j with 32 b(y) <= j <= 32 (b(y) + 1): the starts counted by
  E_(9/4,32) of L13523. For a set U of positive integers, M_H(U) is the
  sum of 1/v over the v in U below 2^H. Put kappa = 1/(2 - log2 3) and
  s_c = (kappa/8) / (32 - kappa) = 0.0101781585.... (a) If the orbit of
  an odd y never repeats and limsup over j of
  (j - (9/4) G_(j-1)) / j exceeds s_c, then
  limsup M_H(EXC)/H > 0. If a divergent orbit has the property H1 of
  L527, then liminf M_H(EXC)/H > 0. So if M_H(EXC)/H tends to 0 along
  one sequence of H, then L527 holds. (b) If limsup M_H(EXC)/H > 0,
  then some odd y has a divergent orbit and cores of lengths
  j_k -> infinity with limsup u >= s_c. The y in EXC whose orbits
  eventually repeat form a set R with M_H(R)/H -> 0. (c) For every
  sigma > 0 there is c > 0 such that, for cores of length j -> infinity
  at heads y with b(y) = o(j) and u >= s_c + sigma, and every large
  such core: for some bit length h with j/33 <= h <= j/29, at least
  c 2^h / (D t^(25/11) j^2) members of EXC have h bits and an orbit
  that reaches t and then runs through the core, less its first term
  if that term is divisible by 3. Here D = 2^(2^(2^163)) and t is an
  odd integer prime to 3, not on a cycle, with b(t) <= b(y) + 12, whose
  next odd term is the first term kept. (d) There are absolute
  constants C_0, C_1 and, for each small enough eps > 0, constants
  C_eps, c_eps > 0 such that for every B the number e_B of members of
  EXC with B bits satisfies
  e_B <= min(2^B, C_eps B^3 2^(B - c_eps min(eps B, m_B))), where m_B
  is the least b(y) over the cores with
  |j - (32 - kappa) B| <= C_0 (eps B + 1) and
  u >= s_c - C_1 (eps + 1/B), and infinity if there is none. (e) With
  D_E = limsup log2(1 + E_(9/4,32)(H)) / H: D_E = 1 if and only if there
  are cores of lengths j_k -> infinity at heads with b(y_k) = o(j_k) and
  liminf u >= s_c; cores with liminf u >= u_0 > 0 at such heads give
  D_E >= min(1, 32 u_0 / (kappa (1/8 + u_0))). So
  E_(9/4,32)(H) = O(2^((1 - delta) H)) for some delta > 0 if and only if
  some a < a_c(9/4, 32) is admissible in the sense of L13523. Clauses
  (a), (c) and the lower bounds of (e) are conditional on L13522.
  [map: shortcut T]
status: proved
tier: 0
depends_on: [L13522, L13523]
created: 2026-12-01T11:21:17Z
updated: 2026-12-04T02:58:42Z
---

# theory/spine_potential/L13527_exceptional_starts_logarithmic_density

[[theory/spine_potential/_index|..]]

[[theory/spine_potential/L13527_exceptional_starts_logarithmic_density/_proof|_proof]]: Proof of the claim: the setting, the critical score of a core and the
exact threshold of the power saving, the bound on one bit shell, the
starts that share one suffix, the transport of a sparse set at an
early odd time, records on one orbit and positive logarithmic
density, the first passage with a clock, the small head that a
positive density detects, and what the argument uses.

[[theory/spine_potential/L13527_exceptional_starts_logarithmic_density/evidence/_index|evidence/]]: Exact checks for the claim on the exceptional starts in logarithmic
density: the constants in ball arithmetic, the record lemma and the
offset identity on real orbits, the zero count below 2^40 read from
the retained census, and the exit, height and spacing inequalities on
pairs of successive pd run starts. The clauses are asymptotic and
cannot be tested.

***

## Statement

The setting is that of
[[theory/spine_potential/L13523_power_saving_run_slope_reduction/_index|L13523]]:
`T(x) = x/2` for even x and `(3x + 1)/2` for odd x; for odd y,
`y_0 = y, y_1, ...` are the odd terms of its orbit,
`e_i = v_2(3 y_i + 1)`, `G_i` is the number of `k < i` with `e_k > 1`,
and `b(y)` is the bit length of y. Here `A = 9/4` and `L = 32`
throughout.

**Cores.** A core of length j at an odd y is the list of the first j
odd terms of y, when they are consumed before any state of the orbit
repeats and

    j - i > A (G_(j-1) - G_i)    for every 0 <= i < j.

Its score fraction is `u = (j - A G_(j-1)) / j`, and y is its head.

**The exceptional starts.** `EXC` is the set of odd y that have a core
of some length j with `L b(y) <= j <= L (b(y) + 1)`. It is the set
that `E_(9/4,32)(H)` of L13523 counts below `2^H`.

**Logarithmic density.** For a set U of positive integers, `M_H(U)` is
the sum of `1/v` over the `v` in U below `2^H`. The upper and lower
logarithmic densities of U are the upper and lower limits of
`M_H(U) / H`, up to the factor `log 2`.

**The critical score.** `kappa = 1/(2 - log2 3) = 2.40942...` and

    s_c = (A/2 - 1) kappa / (L - kappa) = 0.0101781585...

**Claim.**

- **(a) One orbit gives a positive density.** If the orbit of an odd y
  never repeats and `limsup (j - A G_(j-1)) / j > s_c`, then the upper
  logarithmic density of `EXC` is positive. If a divergent orbit has
  the property H1 of
  [[theory/spine_potential/L527_g1_tower_kill/_index|L527]], then the
  lower logarithmic density of `EXC` is positive. So if
  `M_H(EXC) / H -> 0` along one sequence of H, L527 holds.
- **(b) A positive density gives one orbit.** If the upper logarithmic
  density of `EXC` is positive, then some odd y has a divergent orbit
  and cores of lengths `j_k -> infinity` with `limsup u >= s_c`. The
  members of `EXC` whose orbits eventually repeat have logarithmic
  density zero.
- **(c) The starts that share one suffix.** For every `sigma > 0`
  there is `c > 0` such that the following holds for cores of length
  `j -> infinity` at heads y with `b(y) = o(j)` and `u >= s_c + sigma`,
  for every large such core. If its first term is divisible by 3,
  delete that term. Then for some bit length h with
  `j/33 <= h <= j/29`, at least `c 2^h / (D t^(25/11) j^2)`
  members of `EXC` have h bits and an orbit that reaches t and then
  runs through the core. Here `D = 2^(2^(2^163))`, and t is an odd
  integer prime to 3, not on a cycle, with `b(t) <= b(y) + 12`, whose
  next odd term is the first term kept.
- **(d) A bound on one bit shell.** Let `e_B` be the number of members
  of `EXC` with B bits. There are absolute constants `C_0`, `C_1` and,
  for each small enough `eps > 0`, constants `C_eps`, `c_eps > 0` such
  that for every B
  `e_B <= min(2^B, C_eps B^3 2^(B - c_eps min(eps B, m_B)))`,
  where `m_B` is the least `b(y)` over the cores with
  `|j - (L - kappa) B| <= C_0 (eps B + 1)` and
  `u >= s_c - C_1 (eps + 1/B)`, and infinity if there is none. So a
  sequence of shells with `e_B = 2^(B - D_B)` and `D_B = o(B)` has
  `m_B <= C'_eps (D_B + log2(B + 2))` from some point on.
- **(e) The exact threshold of the saving.** Put
  `D_E = limsup log2(1 + E_(9/4,32)(H)) / H`. Then `D_E = 1` if and
  only if there are cores of lengths `j_k -> infinity` at heads with
  `b(y_k) = o(j_k)` and `liminf u >= s_c`. Cores at such heads with
  `liminf u >= u_0 > 0` give
  `D_E >= min(1, L u_0 / (kappa (A/2 - 1 + u_0)))`.
  So `E_(9/4,32)(H) = O(2^((1 - delta) H))` for some `delta > 0` if and
  only if some `a < a_c(9/4, 32)` is admissible, in the sense of
  L13523; and a saving `delta` makes admissible every
  `a > A / (1 - (A/2 - 1) kappa / (L / (1 - delta) - kappa))`.

Clauses (a) and (c), and the lower bounds of clause (e), are
conditional on
[[theory/g2_divergence/L13522_counted_predecessor_paths_arc_bound/_index|L13522]].
Clauses (b) and (d) are not. The proof is on the
[proof page](_proof.md).

## Standing

Proved, tier 0: author-recorded. No independent review is filed, and no
Lean declaration covers the claim. The logarithmic density of `EXC` is
not estimated: the claim is a criterion, and L527 stays open.

**Dependency roles.**

- [[theory/g2_divergence/L13522_counted_predecessor_paths_arc_bound/_index|L13522 supplies the counted incoming paths]]:
  for an odd t prime to 3 and `X >= D t`, at least
  `X / (D t^(25/11))` odd starts in `[X/32, X)` reach t, with a bound
  on the steps left at every value of the path. It is used in sections
  1, 3 and 5 of the proof: for the lower bounds of clause (e), for
  clause (c) and for clause (a). It is at tier 0, checked by Lean
  against an outside development and not in the corpus's Lean tree.
- [[theory/spine_potential/L13523_power_saving_run_slope_reduction/_index|L13523 supplies the setting and four parts of its proof]],
  at tier 0: the descent to a small odd value with its clock and gap
  count (its section 1), the parents of a head and the two-arc padding
  (section 3), the opposite inequality (section 4), and the exit
  inequality on an orbit with H1 (section 5).
- [[../library/tao_2019_almost_all_orbits/proposition_1_14|Tao's Proposition 1.14 supplies the mixing of the offsets modulo powers of 3]].
  It is used in section 4 of the proof, for clause (a): a set of
  logarithmic density zero receives few orbits at an early odd time.
  The library card has its statement checked and its proof unread.
- [[../library/tao_2019_almost_all_orbits/proposition_1_11|Tao's Proposition 1.11 supplies the stability of the first passage]].
  It is used in section 6, for clause (b): almost every start, in
  logarithmic density, first lands below a fixed bound at the generic
  clock and gap count. Its statement is checked and its proof unread.
- [[theory/spine_potential/L527_g1_tower_kill/_index|L527]] enters only
  through its statement.

**Derived again for this card.**

- The transport of a sparse set, section 4, from the statement of
  Proposition 1.14: the bound `1/x <= 2 * 3^i 2^(-s) / v`, the law of
  the offsets, the smoothing modulo `3^m`, and the bound
  `C (3^m M(U)/J + 1/m)`.
- In section 5: that every strict record of `P_j = j - A G_j` passes
  every suffix test; that the set of second odd terms of `EXC` with a
  bounded drop of bit length is sparse when `EXC` is; the count of
  pairs against section 4; the score fraction `1/46` at the late exits
  of an orbit with H1, from the exit inequality at the slope `23/10`;
  and the bounded ratios of successive exits, with
  `G <= 15 b(n) + 9 F` and `F' <= 16 F + 25 b(n)`.
- Section 7 in full, from the estimate (3) of section 6: the cut, the
  score of the remaining core, the pigeonhole on the small head.
- Section 1 in full, given the descent, the counted paths and the
  padding of L13523: the lower bound of clause (e), with its exponent
  `L c / (1 + kappa c)` and its value 1 at `u_0 = s_c`; the necessity,
  from the cut of the descent; and the admissible slopes at a given
  saving.
- The arithmetic of clause (c): the pigeonhole over the bit lengths.
- By program: the constants; the record lemma on every odd start below
  `2^14`; the identity of the offsets on real orbits; and the count
  itself, which is zero for every odd start below `2^40`.

**Read once and not derived again.** The cut and the multiplicity
bound of section 3; the choice of the shells, the crossing and the
loss at large exponents in section 5; the first passage with a clock,
section 6, and its iteration of Proposition 1.11; and the bound of
section 2. Each step was followed and no defect was found, but they
were not written out again. They have the reading named below.

**On record.** One full adversarial reading on 2026-12-01, in a fresh
session, charged to assume the argument broken. It is by an outside
model of the same family as the one that wrote the argument, so it is
not an independent reading in the sense of the corpus. It is not a
filed review and gives no tier. No reading by another model is on
record for this claim.

- **Its verdict** was that the argument stands, on fourteen points: the
  scope, the descent, the counted paths with the record and the
  padding, the threshold and its converse, the bound on one shell, the
  first crossing and the common suffix, the transport, the records and
  the weighted pairs, the lower density on an orbit with H1, the first
  passage and the converse, a computation of the count, checks of the
  intermediate steps, controls, and the published bounds.
- **Two repairs**, which this page carries. The counted paths are
  cited from L13522. And the suffix shared in clause (c) is named after
  the deletion of a first term divisible by 3: that term cannot be
  kept under a new incoming step, since the next odd term of any odd
  integer is prime to 3.
- **Its computations.** `E_(9/4,32)(H) = 0` for every `H <= 39`, by a
  certificate that every start below `2^39` has at most `30 b` odd
  terms; the counts 4259, 106, 23 and 1 at the horizons 8, 10, 11 and
  12 below `2^30`; the constants in rational arithmetic; the offsets
  of eight steps against real starts; 144,035 pairs of successive pd
  run starts on 1,200 starts of 96 to 257 bits, each with the exit,
  height and spacing inequalities of section 5; and controls on maps
  with other gaps and other offsets, each failing at a named line.
- **What it left open.** The density of `EXC`, the power saving, and
  the case of equality at `s_c` on one orbit.

**What it says.** L13523 asks for a power saving in the number of
exceptional starts. This claim shows that much less is enough for
L527: that the exceptional starts are sparse in the sense of
`sum 1/n`, along one sequence of scales. The reason is the same as
there. A divergent orbit with H1 has, at its late exits, a score
fraction of at least about `1/46`, above the critical `s_c`, and so
has long cores above it. Its head has a positive proportion of
all integers as predecessors, by L13522, and a positive proportion of
those attach to the cores and become exceptional starts. To see that
they cannot all fall into a sparse set, the proof follows them for a
short time and uses the mixing of the offsets modulo powers of 3. In
the other direction, almost every start, in logarithmic density, lands
on a bounded value at the generic clock; if the exceptional starts are
not sparse, one bounded value receives infinitely many of them, and
its orbit has long cores at the critical score.

**Relation to the corpus.**

- [[theory/spine_potential/L13523_power_saving_run_slope_reduction/_index|L13523 asks for a power saving for the count of the same set]],
  and gets an admissible slope from it. Clause (a) asks for less and
  gives less: L527 alone. Clause (e) sharpens clauses (b) and (c) of
  L13523 at the pair `(9/4, 32)` to an equivalence.
- **The same first step, in natural density.** A bad orbit has a
  positive proportion of all integers as predecessors, so a sparse set
  of bad starts is empty. This is
  [[../library/mazur_2026_positive_lower_density_predecessors/corollary_1_2|Corollary 1.2 of Mazur's predecessor note]]
  and
  [[../library/lau_2026_explicit_positive_lower_density/corollary_1_6|Corollary 1.6 of Lau's preprint]]
  for the starts that do not reach 1, and
  [[theory/g2_divergence/L13524_finite_horizon_criterion/_index|L13524 for the starts with a witness on a finite horizon]].
  Those sets are closed under taking predecessors, or nearly so, and
  the predecessor count is the whole argument. The exceptional starts
  are defined by the first `32 b` odd terms of the start itself. The
  predecessors of a bad orbit must first become exceptional starts,
  which is section 3 of the proof, and then be shown not to fall into
  a sparse set, which is section 4.
- [[theory/models_computation/tao_power_rate/L1150_twisted_mixing_power_density/_index|L1150 bounds, under a Fourier hypothesis, the logarithmic density of the starts whose orbit stays above K]].
  It is a rate for Tao's theorem and no criterion. Its proof uses the
  first passage of Tao's paper with a window for the passage time; the
  estimate (3) of section 6 keeps the clock and the gap count as well.
- [[research/spine_potential/g2_prime_top_density_kill_l528/routes/harmonic_mass_reformulation/_index|An open route under L528 proposes a finite sum of reciprocals as a target]],
  for the starts whose orbit never dips below a bound. It concerns the
  divergence face of L528 and has no proof. No other page of the
  corpus states a criterion in logarithmic density.
- **The wall between almost all and all.**
  [[theory/g2_divergence/b2/L437_tao_grade_boundary/_index|L437, clause (alpha-3), shows that no argument resting on the axioms of Tao's method alone proves the divergent set empty]],
  and
  [[research/spine_potential/g1_tower_kill_l527/leads/descriptive_axis_wall/_index|a lead under L527 records the same wall for every almost-all conclusion]].
  The claim does not cross that wall by a density argument. It uses
  the counted predecessors of L13522, which turn one orbit into a
  positive proportion of starts; what stays open is a density
  statement, on which almost-all methods act.

**What must not be concluded.**

- **L527 is not proved.** No bound for `M_H(EXC)` is proved. The count
  is zero below `2^40`, which says nothing about large H.
- **Not an equivalence.** Clause (a) needs a score fraction above
  `s_c` and clause (b) gives one at least `s_c`. Equality on one orbit
  is undecided.
- **Zero density does not give a saving.** A set with
  `2^(B - sqrt(B))` members in each bit shell has a convergent sum of
  reciprocals and population exponent one. So clause (a) does not give
  the admissible slope of L13523, only L527.
- **Clause (b) does not say that the conjecture fails** if the density
  is positive: it gives a divergent orbit, which is then what must be
  excluded.
- **Nothing for other maps.** The parents, the counted paths and the
  offsets are those of the map with `3x + 1`.

**How to verify.** Read the [proof page](_proof.md), with the proof
page of L13523 for its sections 1, 3, 4 and 5 and the two library pages
for Tao's propositions. Then rerun the evidence from the repository
root:

    uv run --no-sync python \
      wiki/theory/spine_potential/L13527_exceptional_starts_logarithmic_density/evidence/main.py

## Roadmap

To raise the standing: an independent review of sections 3, 5 and 6 of
the proof page, and a check of the proofs of Tao's two propositions or
a statement of them from the published edition. To use the claim:
prove that the exceptional starts have lower logarithmic density zero.
[[research/g1_tower/power_saving_count_l13523/_index|The census of the count and its model]]
record what is measured.

Towards
[[theory/spine_potential/L527_g1_tower_kill/_index|L527]]: clause (a)
concludes it when `M_H(EXC) / H` tends to 0 along one sequence of H.
The claim does not use L527.
