---
name: library/dynamics/symbolic
desc: |
  Symbolic dynamics of irrational rotations: the Alessandri-Berthe
  survey of three distance theorems and their combinatorics-on-words
  formulations (Sturmian codings, factor frequencies), the
  bounded-remainder-set line (Kesten's one-dimensional
  characterization and the Grepstad-Lev multi-dimensional theory),
  plus the Ostrowski-numeration automata line -- the Hieronymi-Terry
  addition automaton and the decidability of first-order Sturmian
  theories.
tags: []
sources: []
created: 2026-07-25T02:24:57Z
updated: 2026-09-04T06:53:36Z
---

# library/dynamics/symbolic

[[library/dynamics/_index|..]]

[[library/dynamics/symbolic/alessandri_berthe_1998_three_distance_theorems.pdf|alessandri_berthe_1998_three_distance_theorems.pdf]]:
Alessandri-Berthe (1998): three distance theorems and their
combinatorics-on-words generalizations.

[[library/dynamics/symbolic/allouche_shallit_2003_automatic_sequences.pdf|allouche_shallit_2003_automatic_sequences.pdf]]:
Allouche-Shallit (2003): the standard reference on automatic sequences --
k-automatic and k-regular sequences, morphic words, and their closure and
decidability theory.

[[library/dynamics/symbolic/grepstad_lev_2014_bounded_discrepancy_rotation.pdf|grepstad_lev_2014_bounded_discrepancy_rotation.pdf]]:
Grepstad-Lev (2014): bounded remainder sets for irrational rotations of the
d-torus -- parallelepiped constructions and the equidecomposability
characterization.

[[library/dynamics/symbolic/hieronymi_2021_decidability_sturmian_words.pdf|hieronymi_2021_decidability_sturmian_words.pdf]]:
Hieronymi et al. (2024): first-order statements about Sturmian words are
decidable, with automated proofs via Ostrowski automata.

[[library/dynamics/symbolic/hieronymi_terry_2014_ostrowski_addition_automata.pdf|hieronymi_terry_2014_ostrowski_addition_automata.pdf]]:
Hieronymi-Terry (2015): addition in quadratic Ostrowski numeration systems is
recognizable by a finite automaton.

[[library/dynamics/symbolic/kesten_1966_bounded_remainder.pdf|kesten_1966_bounded_remainder.pdf]]:
Kesten (1966): an interval has bounded remainder under rotation by xi exactly
when its length lies in xi Z + Z.

***

## Card catalog

### allouche_shallit_2003_automatic_sequences.pdf

Jean-Paul Allouche and Jeffrey Shallit, *Automatic Sequences: Theory,
Applications, Generalizations*, Cambridge University Press, 2003
(587 pp.). Held as a sponsor-purchased copy. Chapter 3 (numeration
systems) is the citation base for Ostrowski numeration as
[[g0_cycles/L187_rung_sum_completeness/_index|L187 consumes it: the
unique-digit-expansion and carry rules its rung-sum enumeration
walks]], alongside the shelf's Ostrowski-automata line
(Hieronymi-Terry, Hieronymi); the book's breadth (automatic and
Sturmian sequences, numeration, transcendence) makes it the shelf's
general reference.

Read status: unread — ch. 3's Ostrowski numeration facts (unique digit expansion with `0 <= c_0 <= a_1 - 1`, `0 <= c_j <= a_{j+1}`, and `c_j = a_{j+1}` forcing `c_{j-1} = 0`; the `E(b)` sign-alternating expansion and the `beta` recurrence) are consumed by L187 as classical input cited not re-proved, never read clause by clause against the held text; proofs not verified.

### alessandri_berthe_1998_three_distance_theorems.pdf

Pascal Alessandri and Valerie Berthe, *Three distance theorems and combinatorics
on words*, Enseign. Math. (2) 44 (1998) 103-132 (author-page copy,
irif.fr/~berthe/Articles/3d.pdf; 30 pp.). Investigates the three distance
theorem for the points {n alpha} on the circle and its generalizations through
the codings of irrational rotations: Sturmian words, factor frequencies, and the
continued-fraction geography that controls which gap lengths and return times
occur. Consumed by [[g2_divergence/z/L346_balanced_word_kill/_index|L346's
balanced-word kill, whose Proposition J7 setting imports factor complexity 2n
for rotation words as a classical fact credited to this survey]]. The remaining
hooks are prospective -- the missing citation base for the three-distance-shaped
supply lemma of
[[g2_divergence/z/L441_cf_lock_partial_closing_theorem/doors/r_b_uniform_intercept_timing/_index|L441's
uniform-intercept-timing door]], for
[[wall/wallb/d1/L261_cf_ladder/_index|L261's CF ladder, whose uniform-intercept
timing lemma is three-distance-shaped]], and for the long-range zero law with
its CF/Ostrowski geography --
[[g1_tower/L378_consecutive_germ_empty/doors/long_range_zero_law/_index|L378's
long-range zero-law door]] and
[[g1_tower/L217_ostrowski_battery_negative/_index|L217's Ostrowski battery,
whose companion slice records three-distance necessity]].

Read status: unread — the one consumed statement, factor complexity `2n` for rotation words (the setting of L346's Proposition J7), is imported as a classical fact credited to the survey and never read against the held text (no theorem number or page cited); the three-distance hooks at L378's long-range zero-law door, L441's uniform-intercept door, L261 and L217 are shape-only citation base, consumed at no strength; proofs not verified.

### grepstad_lev_2014_bounded_discrepancy_rotation.pdf

Sigrid Grepstad and Nir Lev, *Sets of bounded discrepancy for
multi-dimensional irrational rotation*, arXiv:1404.0165v2 (2014;
published Geom. Funct. Anal. 25 (2015) 87-133; 39 pp.). The
multi-dimensional theory of bounded remainder sets: constructs a
class of d-dimensional parallelepipeds of bounded remainder
(extending Hecke-Ostrowski), and characterizes the Riemann-measurable
bounded remainder sets as those equidecomposable to such
parallelepipeds by rigid motions from a natural restricted family.
BRS theory characterizes which address sets admit uniform drift
control under rotation -- here by log2(3). Every hook is prospective
-- candidate machinery, consumed nowhere yet:
[[wall/foundations/L44_obstruction_stratification/_index|L44's
regime-II kill on the bounded-discrepancy stratum, named open
in-statement]], the one critical-line slope
[[wall/wallb/d1/L265_run_ledger/_index|L265's run ledger cannot
price]] with
[[wall/strips/L321_twin_strip_finiteness/doors/missing_floor/_index|its
missing floor, where discrepancy upper bounds are the named absent
tool]], and
[[g1_tower/L377_u1_residual_collapse/doors/s3_giant_o/_index|L377's
s3-giant-O door, read as an aperiodic-address war rather than a
constant hunt]].

Read status: unread — no consumer; the parallelepiped construction and the equidecomposability characterization of Riemann-measurable bounded remainder sets are named as prospective instrument only (L377's s3-giant-O door, L526's corner-displacement leads, the wall's L44/L265/L321 fronts), consumed by no proof path; the card's summary is not a read against the text.

### kesten_1966_bounded_remainder.pdf

Harry Kesten, *On a conjecture of Erdos and Szusz related to uniform
distribution mod 1*, Acta Arith. 12 (1966) 193-212 (ICM/matwbn digitized scan
via EuDML doc 204796; two journal pages per sheet, no text layer). The
one-dimensional floor of bounded-remainder-set theory: R(M, xi, a, b) = N(M, xi,
a, b) - M(b - a) is bounded in M if and only if b - a = {j xi} for some integer
j -- necessity, the hard direction, resolving the Erdos-Szusz conjecture via
continued-fraction analysis. Consumed twice: by
[[g2_divergence/z/L346_balanced_word_kill/_index|L346's balanced-word kill,
whose Proposition J7 setting invokes the characterization to place its rotation
words outside the balanced stratum ([1-c, 1) is bounded-remainder iff c is in
Z + alpha Z)]], and as the played instrument of
[[spine_potential/L527_g1_tower_kill/doors/kesten_timetable_discrepancy/_index|L527's
walled Kesten-timetable door, which priced this bounded-remainder machinery
against the deep-horn timetable and recorded the categorical cofinality-vs-rate
mismatch]]. Prospectively it is the exact characterization the held Grepstad-Lev
paper extends to the d-torus, on the same fronts: the wall's bounded-discrepancy
stratum ([[wall/foundations/L44_obstruction_stratification/_index|L44]]),
critical line ([[wall/wallb/d1/L265_run_ledger/_index|L265]]), missing floor
([[wall/strips/L321_twin_strip_finiteness/doors/missing_floor/_index|L321's
missing-floor door]]), and g1's s3 giant-O front
([[g1_tower/L377_u1_residual_collapse/doors/s3_giant_o/_index|L377's s3-giant-O
door]]).

Read status: unread — the consumed statement is the bounded-remainder characterization (`R(M, xi, a, b)` bounded iff `b - a = {j xi}`, i.e. `[1-c, 1)` bounded-remainder iff `c` in `Z + alpha Z`), invoked by L346's Proposition J7 to place its rotation words outside the balanced stratum, priced and walled at L527's Kesten-timetable door, and named by L428's stretch-exit route as "consumed at statement level pending transcription"; no page records reading it against the scan (no text layer; no page or theorem cited), and the hard necessity direction is what every consumer leans on; proofs not verified.

### hieronymi_terry_2014_ostrowski_addition_automata.pdf

Philipp Hieronymi and Alonza Terry Jr., *Ostrowski numeration systems, addition
and finite automata*, arXiv:1407.7000v2 (2015; published Notre Dame J. Form.
Log. 59 (2018); 17 pp.). An elementary three-pass algorithm for addition in
Ostrowski numeration systems; when the base alpha is quadratic, addition is
recognizable by a finite automaton, so first-order predicates over Ostrowski
representations become automaton-decidable. All hooks prospective -- the adder
is candidate tooling, consumed nowhere yet. The automaton substrate for g0's
zero-bin question -- whether the residual corner word-class is regular at block
granularity, posed by
[[g0_cycles/L229_w92_window/doors/zero_bin_automaton/_index|L229's
zero-bin-automaton door]] over corner words that are Sturmian/Ostrowski-shaped
per [[g0_cycles/L120_achievable_set_parametrization/_index|L120's Sturmian
rung-word parametrization]] and
[[g0_cycles/L86_rung_word_octave_law/_index|L86's octave law on characteristic
Sturmian words]] -- and for
[[models_computation/L68_congruence_covering_partition/doors/ndk_growth_law/_index|the
models area's survivor-automaton growth-law door (L68), the program this adder
is held for]], with [[models_computation/L21_fixed_level_obstruction/_index|its
Beatty dip law (L21), the staircase substrate beneath that program]].

Read status: unread — no consumer; the three-pass Ostrowski addition algorithm and the quadratic-base automaton-recognizability theorem are held as candidate tooling for L229's zero-bin-automaton door and L68's ndk-growth-law door, which name the shelf as held inputs and consume nothing from it; the card's summary is not a read against the text.

### hieronymi_2021_decidability_sturmian_words.pdf

Philipp Hieronymi, Dun Ma, Reed Oei, Luke Schaeffer, Chris Schulz, and Jeffrey
Shallit, *Decidability for Sturmian words*, arXiv:2102.08207 (journal version:
Log. Methods Comput. Sci. 20(3) (2024) 12:1-12:38). Shows that first-order
statements about Sturmian words — with quantification over the slope — are
decidable, by reducing to an extension of Presburger arithmetic recognized
through Ostrowski-automatic sequences, and demonstrates the Pecan prover
re-deriving classical Sturmian theorems automatically. The decidability layer
above the Hieronymi-Terry adder, on the same prospective hooks:
[[g0_cycles/L229_w92_window/doors/zero_bin_automaton/_index|L229's corner-word
regularity question]] and the models area's survivor-automaton laws
([[models_computation/L68_congruence_covering_partition/doors/ndk_growth_law/_index|L68's
growth-law door, the program this decidability layer is held for]],
[[models_computation/L21_fixed_level_obstruction/_index|L21's Beatty dip law
beneath it]]) — no page consumes this source.

Read status: unread — no consumer; the decidability theorem for first-order Sturmian statements with slope quantification, and the Pecan re-derivations, are held as the decidability layer above the Hieronymi-Terry adder for the same L229 and L68 doors, which consume nothing from it; the card's summary is not a read against the text.

### baranwal_schaeffer_shallit_2021_ostrowski_automatic (reference only)

Aseem Baranwal, Luke Schaeffer, and Jeffrey Shallit,
*Ostrowski-automatic sequences: theory and applications*, Theor.
Comput. Sci. 858 (2021) 122-142 (ScienceDirect pii
S0304397521000311). No file held: Elsevier paywall, no arXiv version,
and the authors' pages link only the publisher DOI. Defines
Ostrowski-automatic sequences, builds the adder recognizing addition
in a generalized Ostrowski numeration system, and derives decision
procedures for first-order predicates about such sequences. The
middle member of the Ostrowski bundle held here (hieronymi_terry_2014
for the quadratic adder, hieronymi_2021 for the Sturmian decidability
layer); its hooks are the bundle's, prospective -- the same
corner-word regularity and survivor-automaton growth-law doors the
two held cards above link, with no page consuming any member.
Baranwal's openly hosted MMath thesis *Decision algorithms
for Ostrowski-automatic sequences* (Waterloo, 2020) covers the same
material and is the open surrogate should a held copy be needed.

Read status: unread — no file held (Elsevier paywall, no arXiv version) and no consumer; the Ostrowski-automatic sequence definitions, generalized adder and decision procedures are bundle hooks for the same L229 and L68 doors as the two held Ostrowski cards, consumed by no page; nothing has been read against any text.
