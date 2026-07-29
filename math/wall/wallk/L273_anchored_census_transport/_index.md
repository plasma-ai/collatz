---
name: wall/wallk/L273_anchored_census_transport
desc: |
  L273 (anchored-census transport): at q = 3 the anchor-adjacent
  letter shift by 3^(r-1) is an involutive bijection between the
  realized +1 and -1 depth-r INTO-1 letter-pattern classes mod D_r,
  all r. Corollary: every uncoupled read transports with equal
  soundness to the mirror map; sign-variance is exhibited to live in
  exactly three coupled/integer reads (rung price, slack profiles,
  entry-letter ledger). Exact fence: -1 in <2> mod q^r. Proved; map:
  charter M_{3,c}, Syracuse block form.
tags: []
sources: []
id: L273
statement: |
  Work in the charter family M_{q,c} at q = 3 (odd step
  x -> 3x + c, even step x -> x/2; c = +1 the Collatz side, c = -1
  the 3n-1 cousin), in Syracuse block form on odd v. Backward
  (walk-order) INTO-1 words from the anchor 1: v_0 = 1, and letter
  f_j >= 1 walks v_{j-1} -> v_j = (2^(f_j) v_{j-1} - c)/3 with
  every v_j an odd positive integer; depth r = word length;
  D_r = ord_{3^r}(2) = 2*3^(r-1). Then: (1) LEMMA T (residue
  determination): integrality of a depth-m backward c-chain from
  odd v >= 1 with letters (g_1, ..., g_m) depends only on
  (v mod 3^m, letters mod D_m); positivity is free. (2) LEMMA N
  (negation conjugation): (g_1, ..., g_m) is c-realizable from the
  residue v mod 3^m iff it is (-c)-realizable from -v mod 3^m,
  letter-identical. (3) FACT W: 2^(3^(r-1)) = -1 mod 3^r.
  (4) TRANSPORT THEOREM: for every r >= 1 the anchor-adjacent
  letter shift tau_r : (f_1, f_2, ..., f_r) ->
  (f_1 + 3^(r-1), f_2, ..., f_r) is a bijection from realized
  c = +1 depth-r INTO-1 letter-pattern classes (mod D_r per
  position) onto realized c = -1 classes, and an involution on
  classes -- all r, no window. (5) BLINDNESS COROLLARY, transport
  sense: call a read of the anchored-census tables UNCOUPLED when
  it factors as F(g, h) with g a function of order data only
  (INTO-1 letter-pattern cylinder structure at any depths, budgets
  read mod D_r) and h a function of value data only at fixed
  moduli (residues of values and anchors mod 3^k or 2^k), the two
  legs never joined on a rung label. Every uncoupled certificate
  transports through (tau on the order leg, nu : v -> -v on the
  value leg) to a certificate of equal soundness on the mirror map
  with the same conclusion schema; hence no uncoupled read proves
  any sign-variant orbit statement. PRECISION FENCE, part of the
  claim: raw set-level equality of uncoupled reads is NOT claimed
  -- gauge-fixing membership reads (e.g. anchor-letter parity) are
  uncoupled and sign-variant, and they consume exactly the E0/E2
  exhibits: the transport gauge is itself the sign datum,
  exhibited, never hidden. (6) EXHIBITS -- the family's
  sign-variance is real and lives exactly outside the fragment:
  E0 (the price) the depth-1 integer-budget minimum is
  s = v_2(3 + c), 2 vs 1 -- an integer budget read, not mod D_r;
  E1 (the profiles) the frontier slack profiles
  6, 3, 2, 1, 1, 2, 2 (c = +1) vs 6, 7, 8, 9, 10, 11, 11 (c = -1)
  over r = 1..7: order-pure data is identified by (4), and the
  profile is the min-of-sums join read whose legs transport
  separately -- the join is where transport fails; E2 (the ledger)
  the ENTRY-LETTER PARITY THEOREM: 3u = 2^(e_u) - c forces e_u
  even iff c = +1, so any single ledger entry is a one-bit sign
  read; matched-window rung cardinalities flip majority across
  windows (3-vs-4 at e <= 13, 5-vs-4 at e <= 16, 5-vs-6 at
  e <= 19 -- no single height-matched relabeling exists); the
  loop-admitting sets on [3, 33] split as {3, 7, 15, 31} vs
  {3, 5, 9, 17, 33}; E2' (the spines) the cheapest-budget spine
  tables B_u(r) are themselves coupled objects: with rung labels
  abstracted, the increment-profile multisets still differ across
  signs. (7) FENCE, exact and named: the tau-leg needs -1 in the
  subgroup <2> mod q^r -- TRUE at q = 3, 5, 11, 13, FALSE at
  q = 7, 15; and at (7, -1) the depth-1 INTO-1 grammar is empty
  while (7, +1)'s is not, so order-pure data is itself
  sign-variant at q = 7. The theorem is stated at q = 3; where the
  condition fails the wall thins [map: charter family M_{3,c},
  Syracuse block form; the shared tools package fixes the
  definitions].
status: proved
tier: 0
depends_on: [L223]
created: 2026-07-23T22:10:00Z
updated: 2026-07-28T10:22:13Z
---

# wall/wallk/L273_anchored_census_transport

[[wall/wallk/_index|..]]

[[wall/wallk/L273_anchored_census_transport/_proof|_proof]]: Proof of L273
(anchored-census transport): Lemma T by induction on depth, Lemma N by negating
the step identity, Fact W by the unique involution of the cyclic unit group, the
transport theorem by one congruence move at the anchor letter plus Lemma N on
the suffix, the blindness corollary by atom-wise rewriting, the exhibit proofs
(entry-letter parity in one line), and the exact subgroup fence with the q = 7
emptiness.

[[wall/wallk/L273_anchored_census_transport/doors/_index|doors/]]:
Doors of L273: two dormant programs -- the general-q transport (a
per-q dichotomy splitting odd q by whether -1 lies in the subgroup
generated by 2 mod q^r, with a q-analog transport on one side and a
thinner wall on the other) and the kernel (K) estate door holding
the source program's remaining rows at their honest standing, with
the aggregate-vs-pointwise gap as the residual.

[[wall/wallk/L273_anchored_census_transport/evidence/_index|evidence/]]: Machine
evidence for L273: the Lemma T shift battery with doctored controls, the
half-order involution, the complete min-rep-box transport bijection with equal
counts both signs, the Lemma N residue sweep, the recomputed sign-split slack
profiles, the entry-letter parity ledger, the coupled spine increment profiles,
the corrupted-shift negative control, the below-frontier ladder schema
consistency, and the exact subgroup fence with the q = 7 emptiness and q = 5
equal-count probe.

[[wall/wallk/L273_anchored_census_transport/leads/_index|leads/]]:
The claim's lead folder: durable graded observations on the
subgroup fence and its general-q program -- the Hasse even-order
density calibration of the unbuilt classification. Tier-0 by
construction; one directory per idea.

***

**Significance.** The transport theorem is the census stratum's blindness law:
it identifies the order-pure content of the two signs' anchored censuses
exactly, at every depth, with no window. What a backward census from the anchor
records about a chain is its letter pattern; Lemma T says realization is a
function of that pattern mod D_r (and the start residue mod 3^r), and the
theorem says one letter shift at the anchor-adjacent position carries the
realized +1 patterns bijectively onto the realized -1 patterns. The corollary
turns this into a discipline on certificates: any read that keeps its order leg
and its value leg separate -- never joining them on a rung label -- transports
to the mirror map with equal soundness, so no such read can prove a statement
that distinguishes 3n+1 from 3n-1. The exhibits then localize the family's
genuine sign-consumption to three named coupled or integer-grade reads: the rung
price s = v_2(3 + c), the slack-frontier profiles of the join read (the frontier
law, [[wall/wallk/L262_slack_frontier_law/_index|L262]]), and the integer
entry-letter ledger with its spine tables. A builder consuming sign must consume
one of those three; nothing else in this family can carry it. The classified
uncoupled reads themselves -- the ladder identities and shift invariances
recorded on other census pages
([[wall/wallb/value_law/L243_mu_equality_locus/_index|L243]],
[[wall/wallb/value_law/L254_letter_residue_shift_invariance/_index|L254]] among
them) -- transport as the theorem predicts, and the coupled reads (the frontier
law here and in its independent derivation
[[wall/wallb/value_law/L264_spine_growth_skeleton/_index|L264]], the rung price
in its general anchor-law form
[[wall/wallb/value_law/L272_cycle_dichotomy_mechanism/_index|L272]]) are
excluded with proof via the exhibits, not by inspection. The routing law
the corollary states for the census stratum is stated for the measure
stratum by [[wall/wallb/d4_d5/L205_terras_instrument/_index|L205, whose
sigma-blind certificate family proves word-defined exceptional budgets
carry no sign content -- a sign-consuming measure statement must put
sign-variant content into the exceptional-set structure itself]]; and the
discipline has a tier-1 keeper in the kernel strata lane:
[[g2_divergence/L548_pointwise_strata_floor_repair/_index|L548's NPT/BTF
floors are sign-blind after an absolute-value carry repair and declare
their coupled read -- the sign enters only through the realized-cycle
exception inventory, which its bounded census splits by sign]] (that
filing's estate standing is recorded at the kernel_k_program door; the
edge here asserts the shape, never the standing).

**Conventions.** Charter family M_{q,c} at q = 3: odd step
x -> 3x + c, even step x -> x/2; c = +1 is the Collatz map, c = -1
the 3n-1 cousin, and the pair convention is part of the statement.
Words here are in WALK order -- backward from the anchor 1, each
letter f_j >= 1 stepping v_{j-1} -> v_j = (2^(f_j) v_{j-1} - c)/3 --
the reverse of the orbit-order convention used on
[[wall/wallk/L223_ola1_face_identification/_index|L223]] and
[[wall/wallk/L284_diagonal_exact_mu/_index|L284]]; the two
conventions describe the same INTO-1 chains read in opposite
directions, and each page names its own. Letter-pattern classes are
taken mod D_r per position with min-rep representatives in
[1, D_r]^r; Lemma T makes that box a full transversal. The order
value D_r = ord_{3^r}(2) = 2*3^(r-1) is the exact periodicity of
L223 (III), consumed here in the proof of Fact W. The shared tools
package fixes the map definitions.

**Scope.** The lemma chain and the transport theorem are proved for
all r and all depths -- no window and no cap. The exhibits are exact
finite data at their stated windows (profiles r <= 7, ledger
e <= 19, loop-admitting sets on [3, 33], spine profiles r <= 7 at
budget window 34); each window is part of the exhibit's statement,
not a sampling fence. The corollary is the transport statement only:
it does not claim that uncoupled reads take equal raw values on the
two tables (they need not -- the precision fence names the
gauge-fixing reads), and it does not claim the fragment is empty of
useful content, only that its content cannot prove sign-variant
orbit statements. The q-fence is exact, not empirical: membership of
-1 in <2> mod q^r is decidable per q, and both sides of the
dichotomy are inhabited. No claim is made at any q other than 3
beyond the fence facts and the q = 5 equal-count data probe.

**Area frame.** [[wall/_index|The wall chapter's transfer-theorem
shape appears here for the census stratum: order-pure content of the
two signs' anchored censuses is identified exactly at every depth,
uncoupled reads transport with equal soundness to the twin, and the
family's genuine sign-consumption is localized with proof to three
named coupled or integer-grade reads — the wall stated with its
exact q-fence]].

**Standing.** Proved (see
[[wall/wallk/L273_anchored_census_transport/_proof|_proof]]). Machine
evidence green in quick and full modes: the Lemma T shift battery
with doctored controls, the involution and order values, the
complete-box bijection with equal counts (1, 6, 324, 157464 per
sign at r = 1..4), the Lemma N sweep, both recomputed slack
profiles, the parity ledger with its three window cardinalities,
the coupled spine profiles, the corrupted-shift negative control,
the below-frontier schema consistency, and the exact fence -- all
in exact integer arithmetic. The grade is the author's (tier 0).

## Roadmap

- [x] Proved for all r, no window: Lemma T, Lemma N, Fact W, the
  transport theorem (tau_r a bijection and an involution on
  realized letter-pattern classes), and the blindness corollary
  with its precision fence.
- [x] Sign-variance localized with proof to three named coupled or
  integer-grade reads (rung price E0, frontier slack profiles E1,
  entry-letter ledger E2/E2'), and the q-fence is exact: -1 in
  <2> mod q^r, true at q = 3, 5, 11, 13, false at q = 7, 15.
- [x] Machine evidence green in quick and full modes, exact integer
  arithmetic throughout, including the corrupted-shift negative
  control; the grade is the author's (tier 0).
- [ ] The general-q transport theorem, its per-q exhibits, the classification of
  odd q across the fence, and any consumer are unbuilt:
  [[wall/wallk/L273_anchored_census_transport/doors/general_q_transport/_index|general_q_transport]]
  (dormant).
- [x] The source program's mirror-calculus and census-certificate cores are
  refiled as fresh in-tree reconstructions
  [[wall/wallk/L563_mirror_calculus_package/_index|L563]] and
  [[wall/wallk/L564_backward_walk_duality_certificates/_index|L564]]
  (proved, tier 0, without importing their source grades).
- [ ] The rest of that estate stands at its source grades, and the
  aggregate-vs-pointwise gap is the residual -- neither fresh filing supplies
  a pointwise floor:
  [[wall/wallk/L273_anchored_census_transport/doors/kernel_k_program/_index|kernel_k_program]]
  (dormant).

**Next:**

1. Build the general-q theorem in one piece (condition -> tau_q involution),
   with the per-q exhibits re-derived -- the entry-letter parity argument is
   3-specific -- starting from the verified q = 5 equal-count probe
   ([[wall/wallk/L273_anchored_census_transport/doors/general_q_transport/_index|general_q_transport]]).
2. Attack the pointwise strata floors in the repaired wording against
   [[wall/wallk/L564_backward_walk_duality_certificates/_index|L564]]'s
   certificate terrain (the fresh reconstruction of source registry L405),
   keeping this claim's discipline -- survive transport or declare the
   coupled read
   ([[wall/wallk/L273_anchored_census_transport/doors/kernel_k_program/_index|kernel_k_program]]).
3. Record the classification and density of the odd q on each side
   of the fence (ord(2) mod q^r even with the half-power hitting
   -1) -- named unbuilt on the general-q door, and now double-paid:
   the same predicate at S-unit conductors is
   [[g2_divergence/L568_coset_minimum_reduction/_index|L568's
   twin-split criterion (BOTH SIGNS: twin and plus data split iff
   -1 is not in <2> mod D)]].
