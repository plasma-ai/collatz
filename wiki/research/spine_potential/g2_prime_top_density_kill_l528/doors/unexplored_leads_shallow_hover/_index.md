---
name: research/spine_potential/g2_prime_top_density_kill_l528/doors/unexplored_leads_shallow_hover
desc: |
  Dormant door: the backlog of unexplored approaches to the
  shallow/hover face -- corridor residency, schedule rigidity,
  dwell bounds -- ideation-sweep one-liners judged meritorious,
  never pushed past their first tests.
tags: []
sources: []
status: dormant
created: 2026-07-24T14:00:00Z
updated: 2026-11-25T07:24:21Z
---

# research/spine_potential/g2_prime_top_density_kill_l528/doors/unexplored_leads_shallow_hover

[[research/spine_potential/g2_prime_top_density_kill_l528/doors/_index|..]]

***

**Status: dormant.** The shallow-horn front's unexplored
approaches: corridor residency, chart switching, schedule
rigidity, and dwell bounds, each named and judged meritorious in
a systematic ideation sweep and never pushed past its first
test. No entry is a claim or asserts a tier; each carries one
mechanism, one wall answer, one first test.
Where a pilot RAN, that is recorded-only measurement data, not a
tier. A pushed entry that yields independent value graduates to
its own claim.

## Corridor and schedule bounds

- **Kotecky-Preiss polymer expansion across rungs.** Mech: treat
  deviations from the corridor floor word as polymers with
  activities from certified constants (the CF-ladder and toll
  rows
  [[theory/wall/wallb/d1/L261_cf_ladder/_index|L261]],
  [[theory/wall/wallb/d1/L322_reentry_toll/_index|L322]] among the
  suppliers); the KP criterion is a FINITE exact-rational check
  whose convergence yields uniform-in-scale carry control -- an
  all-scale budget of the M2 type. Wall: the bounded object IS
  the word constant; for c = 0 the budget trivializes. First
  test: recompute the constant along the floor-word ladder and
  width-L3 deviation blocks through rung q <= 12; evaluate the
  KP sum (activities ~1 means it dies).
- **The switching ledger: a positive toll per chart switch.**
  Mech: after the atlas net-loss ledger the only enemy is
  bounded-depth residency with unbounded chart switching; tools:
  the Fine-Wilf toll (recorded as proved and machine-checked,
  author-recorded; no ledger row carries it)
  plus the cocycle chain rule; the missing theorem is a uniform
  positive cost per primitive switch via the kernel amortization
  layer. Wall: switch costs are valuations of chart-center
  differences; on the twin map the ledger has a zero-cost
  absorbing state, so the toll theorem is false there, as
  required. First test: enumerate itineraries among period-<= 5
  charts to horizon 60 for x < 2^24; test for a positive floor
  per period pair.
- **Almost-periodic schedule rigidity: a Bohr-regularity
  squeeze.** Mech: quantitatively extend the kernel schedule
  floor ([[theory/wall/wallb/d1/L260_schedule_rigidity/_index|L260]])
  to words at Bohr/Hamming distance delta from periodic, then
  run the density-increment dichotomy on the switching-time set
  (Bohr-structured => composed period => the kernel floor;
  pseudorandom => incoherent tolls; middle => increment and
  recurse). Wall: floor and toll constants are exact +1
  integers; minus-sign periodic cores are the permitted
  tightness cases. First test: symbolic single-switch
  toll for (011)^p s (011)^q; two-switch demand growth with
  gap (the needed monotonicity). Shares its floor lemma with the
  pin-class Freiman lead on the div/carry door -- build once,
  consume twice.
- **The mixed-schedule toll ledger.** Mech: any m-block schedule
  of tight-cell words is pinned to one class mod 2^L with a
  closed form; the pilot RAN (recorded-only): all 1548 schedules
  m <= 4 pay essentially the FULL toll (deficit <= log2
  #schedules exactly); theorem shape: back-to-back residency of
  ANY word composition dead by finite certificate. Wall: the
  constants are accumulated +1 carries; on the twin the same
  computation yields its actual cycle as realizer. First test:
  sweep m <= 6 including census-cell words (~10^6 schedules by
  closed form).
- **Cech H^1 torsor obstruction for corridor emptiness.** Mech:
  cover corridor residency by plank windows; the nerve is
  1-dimensional, so the ONLY obstruction is a Cech 1-cocycle in
  a finite phase group (entry pins and re-entry tolls from the
  plank rows); class nonzero iff the stratum is empty at that
  scale (an iff) -- a new per-scale kill-certificate format.
  Wall: the +1 lives in the transition 1-cochain; on the twin
  the cocycle MUST trivialize at its realized cycle (mandatory
  self-test). First test: the mismatch cocycle table for the
  small-N census from certified planks; calibrate on the
  width-L3 floor-word strip (must reproduce the four recorded
  Z-kills).
- **The pullback-sign program.** Mech: the nonautonomous
  pullback tracking point of any expanding-on-average signal is
  strictly negative at c = +1 with a uniform bound at bounded
  depth; the shallow horn becomes "can a bounded-depth signal's
  2-adic realizer be a positive integer while its Archimedean
  tracking point is uniformly negative?", attacked
  window-by-window with the effective irrationality measure
  ([[theory/g1_tower/L328_rhin87_effective_measure/_index|L328]]).
  Wall: the tracking point's strict negativity IS the sign of c
  (verified flip at the twin's realizable cycles). First test:
  hours -- tracking-point truncations along greedy hover words vs
  real orbit prefixes (collapse toward 0 = wrong knife, cheap
  kill).

## Games, synthesis, and proof-format leads

- **The plank-assembly game: mean-payoff completeness over the
  certified plank library.** Mech: pose the shallow-horn
  adversary as a finite mean-payoff game constrained ONLY by
  certified planks; mean-payoff completeness means sup over ALL
  infinite plays = max cycle mean, so aperiodic switching can
  never beat the best lasso -- value < 0 disposes of the
  switching face; value >= 0 machine-names the missing plank.
  Wall: every edge weight is a +1-derived row; the twin's
  {5,7,10} is a value-0 loop (verified); its 17-cycle a
  zero-mean lasso in the mirrored arena. First test: one day --
  build the game at small block/width parameters, exact LP,
  publish value + dual profile + twin control. Source note: the
  [[../library/openai_2026_deterministic_quasipolynomial_mean_payoff_games/theorem_1_1|deterministic quasipolynomial winning-set theorem]]
  and its
  [[../library/openai_2026_randomized_quasipolynomial_mean_payoff_games/_index|randomized companion with a polynomial-time certificate check]]
  are unrefereed release preprints (claims checked, proofs not
  verified). As posed this arena has one chooser -- sup over
  ALL plays IS the max cycle mean -- a one-player problem that
  classical minimum-mean-cycle algorithms already solve in
  polynomial time, so the preprints add nothing to the first
  test as written; they would matter only for a two-player arena
  (prover-chosen planks or charts against the adversary), where
  handling weights of large binary length in quasipolynomial
  time is what they add. A later release preprint, *Strongly
  polynomial linear programming* (OpenAI, November 24, 2026,
  folder `preprints/Strongly-polynomial-linear-programming-November-24-2026`
  at <https://github.com/openai/math>, unrefereed and not carded
  here), claims in its Theorem 11 (page 42) a deterministic
  algorithm for discounted and priority mean-payoff games on
  finite turn-based arenas of perfect information. It computes
  the values and optimal policies; in a two-player game with
  binary rational transition probabilities its step bound is
  polynomial in the size of the arena and the probabilities'
  bit lengths, with rewards, weights and discount factors
  arbitrary real scalars, and the paper reads it as strongly
  polynomial when every action has one outcome. The release's
  Lean covers that paper's linear-programming results, not
  Theorem 11. In a two-player plank arena it would replace the
  quasipolynomial bound by a strongly polynomial one. The
  one-chooser first test is unchanged, and the mean-payoff
  parity objective of the div_carry door's source note is a
  distinct objective that the theorem does not cover. No lead
  opened.
- **Lex/ordinal progress-measure synthesis.** Mech: templates --
  tropical polynomials, lex stacks evading the telescoping
  obstruction, progress measures synthesized by lex-LP or
  energy-game value iteration (emits a measure or a Pusher
  strategy); a fence from the ghost-family analysis: lex/ordinal
  codomains over BOUNDED 2-adic features die on the known
  adversarial plays -- live terrain is exactly stacks with an
  unbounded-feature component. Wall: components built from
  v_2(x+1) scores; mandatory calibrations on the adversarial
  family, the twin's cycles, and 5x+1 (the feasibility gap is
  the signal). First test: the two-block-type linear system by
  hand in exact rationals. Source note: the
  [[../library/openai_2026_deterministic_quasipolynomial_mean_payoff_games/_index|deterministic mean-payoff preprint]]
  (unrefereed; claims checked, proofs not verified) computes
  exact minimum energy credits with positional policies in
  quasipolynomial bit operations (its Corollary 8.1), citing
  the energy progress-measure characterization of minimum
  credits. It bears on the value-iteration step only if the
  synthesis arena has two players, where handling weights of
  large binary length in quasipolynomial time is what it adds;
  one-player energy feasibility is a shortest-path computation,
  polynomial in the binary input length. Fence and first test
  unchanged; no lead opened.
- **Fuel-labeled dependency pairs.** Mech: semantic labeling
  of the string-rewriting encoding by (value mod 2^{B+1},
  mod 3); translate kernel amortization and deep-ladder
  constants into hand-built strictly-decreasing weights on deep
  labels (imported, not searched); the dependency-pair stack
  then closes only the shallow residual. Wall: labels are the 2-
  and 3-adic data of the +1; the seeded weights are
  plus-sign-only theorems. First test: the B = 2 labeling (~176
  rules), verify the model condition, arctic search with the
  seed frozen.
- **Non-idempotent intersection types.** Mech: minimal
  derivation size equals exact evaluation length; the size delta
  at an odd step is the carry loop's resource count v_2(n+1);
  test conjecture: principal type SHAPES stabilize per 2-adic
  residue class, yielding a compositional finite presentation of
  the carry structure. Honest risk noted: possibly a
  re-encoding (the test is designed to kill in two days). Wall:
  the successor gadget's type multiset counts the exact +1
  ripple; the twin term is untypable by divergence. First test:
  implement, verify size = step count, then shape stabilization
  mod 4/8/16.
- **Corridor residency as a safety property (BMC/IC3).** Mech:
  corridor life as a transition system; "no positive integer
  below 2^K is corridor-resident k blocks under connector budget
  c" is a safety property with human-checkable inductive
  certificates; a pilot RAN (recorded-only): the two-block toll
  is ROUTING-INVARIANT (61 +- 4 bits for EVERY budget --
  connectors carry zero net discount). Wall: pin classes and
  word constants are the +1's carry arithmetic; invariants must
  consume the sign to separate from the twin (cheap re-entry
  EXISTS there). First test: z3 bounded model checking at k = 3
  mixed blocks, c <= 8. A full IC3 analysis is a possible follow-up to bounded model checking.

## Census automata and window dynamic programming

- **The census automaton: corridor wall counts exact at all
  (O,N).** Mech: full-wall admissible words form a REGULAR
  language (walls collapse to right-to-left finite-state
  predicates); a DP reproduced the committed enumerator
  cell-for-cell and extended the census exactly to N = 170,
  discovering a slack-s polynomial law (defect gas) and corridor
  mass ~2^{-0.7N}. Wall: the automatized predicates ARE
  distilled +1 arithmetic; the language is sign-variant. First
  test: hand-write the walls-equal-automaton lemma (one page);
  file the all-N census as a finite-certificate theorem. Further work: a written proof and kernel formalization.
- **The shallow-horn window automaton: class-refinement
  inclusion.** Mech: both sides of the kill shape are unions of
  residue classes mod 2^c, so the inclusion is automaton
  emptiness decided by adaptive refinement; the pilot RAN
  (recorded-only): at one parameter triple all 16,544 determined
  shallow-pd classes are word-forced to drop, with zero
  determined-no-drop classes. Wall: pd/depth data are the
  v_2(x+1) calculus; the drop certificate is value-reading
  through an open schema door (flagged for adversarial check,
  still owed). First test: refine the undetermined mass at
  c = 40..64 to decide the inclusion outright.
- **Pd-cap window DP: the shallow escape family and the
  per-window premium floor.** Mech: exhaustive word-level DP
  over dig profiles (recorded-only): the minimum premium over
  ALL positive-growth shallow windows equals the known floor
  exactly (0.485 bits); an explicit ESCAPE FAMILY
  (premium-per-growth decaying to 0.150 along a dig ladder
  saturating the pd line at rate exactly 5/3, integer witness
  18,662,265) refutes "premium >= c per growth bit" at word
  level; the surviving target: the floor premium per
  positive-growth window forced infinitely often. Wall: both
  sides are 2-adic +1 data; on the twin the pole voids the
  instrument. First test: the chained-family ledger census
  against the divergence criterion of the
  entry-crossing ledger
  ([[theory/g2_divergence/div/L330_entry_crossing_run_ledger/_index|L330]]),
  gap measured on the family FIRST. A pilot is recorded.
- **The premium-reciprocal bridge.** Mech: a one-line inequality
  couples window premium to the divergence reciprocal sum;
  corollary pincer: dwell >= 2^{beta j} at anchor scale forces
  premium >= beta j there -- the hover exponent gap and the
  shallow premium rate cannot both vanish at anchor scale; pilot
  16,383 windows, zero violations, near-tight at max-dwell hover
  windows. Wall: nonnegativity of the partial carries IS the +1
  (fails on the twin). First test: formalize the bridge and the
  r = 1 equality as a prose lemma for a verifier; derive the
  anchor-scale pincer against the ledger
  criterion and measure its charge on spray shapes. A pilot is recorded.

## Operator, numeration, and limit-object leads

- **Base-3/2 numeration: the depth calculus as a suffix
  statistic.** Mech: in the rational-base-3/2 system the odd
  step is literally appending a digit and +1 is the odometer; if
  v_2(x+1) is a recognizable suffix statistic of the
  representation, the whole depth/fuel calculus transports to a
  word tree with published structure theory. Wall: exempt in the
  strongest sense -- the +1 IS the alphabet; the twin appends
  digit -1, outside the canonical language. First test: hours --
  compute representations to 10^6, identify v_2(x+1) as a suffix
  functional, prove from the odometer (half-page induction).
  Fence carried from the assessment: import structure, never export
  into Mahler's Z-number problem.
- **3-adic word determinism: divergence as forever-anomalous
  least residues.** Mech: proved earlier (author-recorded): for
  n past the mixing time, the orbit value EQUALS the least
  nonnegative residue of an explicit 3-adic functional of the
  parity word -- the word alone reconstructs exact orbit tails; a
  divergent word has least residues smaller than moduli by an
  exact linear factor FOREVER, plus a two-sided density gap.
  Wall: the functional IS the accumulated +1 read 3-adically;
  the twin has different increments. First test: sample
  bounded-depth words to length ~40; attempt the first
  non-existence lemma (no fixed-r window sustains the anomaly).

- **The joint (2^a x 3^b) transfer operator.** Mech: the
  finite-level operator on Z/2^a x Z/3^b tracking both adic
  coordinates; a spectral gap UNIFORM IN b with power saving
  toward critical scale is the operator face of the
  least-residue anomaly -- and literally the named reopen
  condition of the never-built tree-gap instrument (see the
  divergence chapter's what-remains). Wall: entries are the
  exact affine CRT maps (+1 in every entry); twin-cap honesty
  control built into the instrument's terms. First test: one
  hour -- sparse matrices a,b <= 6, subleading spectrum vs b,
  both signs.
- **Two-sided limit objects: compactifying the shallow horn in
  Z_2 x Z_3 (anti-shadowing).** Mech: shift-limits of divergence
  words give a limit word with coherent 3-adic value that NO
  positive integer realizes; target: bounded-depth divergent
  orbits cannot approximate their own inadmissible limits at the
  rate their affine expansions demand. Wall: the limit
  functional is a limit of accumulated-+1 functionals; coherence
  classes flip under the twin. First test: write the
  limit-object lemma (~1 day, no compute); empirical
  past-density profiles on record orbits.
- **J-defect arithmetic: denominator growth of the complement
  transport.** Mech: the known conjugacy makes the divergence
  face EQUIVALENT to a rationality statement about the
  complement transport J; a denominator law was verified to 3000
  (recorded-only); the lemma to write: J conjugates the depth
  ladder to the divisibility ladder -- transporting the CLOSED
  deep-horn ladder and auditing whether existing machinery
  proves the transported statement (a pincer where the horns
  exchange roles). Wall: consumes c at unbounded scale. First
  test: prove the denominator form; write the transport lemma;
  audit against the anchored ladder theorems.
- **Depth-marked backward transfer operator with certified
  rational Perron enclosures.** Mech: exact nonnegative transfer
  matrix on (residue mod 3^j, capped depth) for the BACKWARD
  step; deliverables: certified Perron enclosures in the banked
  tree-gap LP format, and the deep-sector rate vs the 5/3
  replenishment demand -- the weighted ceiling the forest-pincer
  lead needs AND tree-gap progress, one computation serving two
  horns. Wall: spectra expected c-blind; all sign consumption at
  the sector-INHABITATION layer (the deep target is uninhabited
  at c = +1, inhabited for the twin). First test: ~1 day exact
  linear algebra at small (j, V); same-day kill if the sector
  rate exceeds demand uniformly.
- **Wiener dichotomy for the orbit's empirical 3-adic offset
  measures.** Mech: the bounded-depth horn as resonance --
  non-resonant branch: offset equidistribution forces pd depths
  unbounded (contradiction); resonant branch: a persistent
  coherent character forces asymptotic congruence rigidity and
  the kernel wall theorems FIRE AS THE WEAPON (only trivial
  schedules realizable). Wall: the offset algebra IS the +1;
  branch two terminates at the twin's realized cycles -- exactly
  where the method must fail there. First test: state the
  resonance reformulation; offset Fourier coefficients along a
  twin cycle (Dirac tower), large plus-sign trajectories
  (decay), 5n+1 control.
- **The effective cutting-sequence dictionary of log2 3.** Mech:
  derive once, in-corpus: CF growth, effective three-distance,
  two-sided coding-cell bounds, and a whole-orbit defect ledger
  (effective mantissa equidistribution along
  convergent-reciprocal-sum orbits) -- a first effective
  three-distance instrument. Wall: exempt as a declared
  non-deciding Archimedean input -- one jaw of a pincer; every
  named consumer couples it to a +1-exact 2-adic jaw. First
  test: the first three tools were derived earlier
  (author-recorded); next is a verifier-ready
  write-up.
- **The refuel skew product: a 2-adic large sieve for moving
  targets.** Mech: fuel >= t iff the odd part agrees with a
  moving target -3^{-d} mod 2^t -- digit agreement in <3>'s coset
  geometry; the mountain is a Linnik-type 2-adic large sieve
  with the pole obstruction as anchor (exact resonances =
  negative cycles). Wall: the target is -3^{-d}, not +3^{-d} --
  the sign IS the pole structure; every candidate lemma must
  fail on the twin at its cycle classes. First test: the exact
  finite Markov chain on (d_n, u_n mod 2^8), both signs;
  LP-search a Lyapunov functional whose absorption denies the
  twin.
- **BetaN dichotomy splitter.** Mech: split shallow visit sets
  by the piecewise-syndetic dichotomy: the PWS horn REDUCES to
  the corridor program (gifting it train structure); the thin
  horn is locally deep-cofinal and the anchored chain fires
  inside its windows (one owed lemma: a windowed deep-ladder
  step) -- a theorem-grade partition of THE open seam into the
  two existing machines' domains. Wall: the splitter is glue
  consuming nothing; all consumption delegated to sign-reading
  atoms. First test: write the PWS-horn lemma against the kernel
  floor's actual quantifiers and the thin-horn windowed lemma
  against the ladder constants.

## Checked syntheses (adversarially checked compositions, never dived)

- **EP saturation: the spray's +1 singletons are one open
  kernel.** Weld the exponent-pinning mechanism on composed
  words to the deep-word census, naming the spray residual's
  counting-invisible mass and the shallow horn's B = 2 case as
  ONE open kernel (with the at-most-one-candidate claim
  Terras-pinning-airtight). Checked sound, wall OK, with tier
  bookkeeping softenings. Assessment note: a genuine
  two-thread weld. Never dived.
- **The corridor Weyl problem.** Transplant the
  quantitative-Denjoy tool shape (head-sum family, exactness
  bit, Ostrowski renormalization) to corridor words via the
  two-sided cylinder calculus
  ([[theory/g2_divergence/div/L338_two_sided_cylinder_calculus/_index|L338]])
  and the spray window census
  ([[theory/g2_divergence/div/L341_spray_window_census/_index|L341]]),
  explicitly DISCLAIMING the Sturmian factor collapse. Checked
  sound (wall OK), attribution repairs only. Never dived.
- **The corridor pivot.** The pivot object of the assembled
  corridor program: corridor occupancy pinned by a Lemma-U-shaped
  bound with an N <= A reduction closing the per-window count,
  welding the cylinder calculus, the window census, and the
  dwell cap
  ([[theory/g2_divergence/div/L343_dwell_cap_theorem/_index|L343]]).
  Checked SOUND, wall OK (one wording repair). Never dived.

**What would change this door.** A pushed entry either dies with its kill
recorded or graduates to its own claim; the assessments above are
author-recorded, and nothing deeper is asserted. The
[[research/spine_potential/g2_prime_top_density_kill_l528/doors/twisted_continuant_invariant/_index|twisted
continuant]] door is the worked example of the killed fate.
