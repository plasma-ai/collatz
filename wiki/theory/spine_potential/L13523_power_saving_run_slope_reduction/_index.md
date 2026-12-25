---
name: theory/spine_potential/L13523_power_saving_run_slope_reduction
desc: |
  A bound of slope at most 7/3 for the odd terms per maximal odd run,
  on every orbit segment without repeat, gives L527; and any power
  saving for the count E_(9/4,32)(H) of exceptional odd starts below
  2^H gives such a bound with slope 23/10, while a slope below
  2.27313... gives the saving back. The count itself is not estimated:
  the power saving is open.
tags: []
sources: []
id: L13523
statement: |
  T is the shortcut map on the positive integers: T(x) = x/2 for even x
  and (3x + 1)/2 for odd x. For n >= 1 and x_s = T^s(n): O_t(n) is the
  number of odd x_s with s < t; N_t(n) is the number of maximal odd
  runs that start before time t; rho(n) is the least t >= 1 with x_t
  among x_0, ..., x_(t-1), and infinity if there is none. A real
  a >= 0 is admissible if there are real Lambda, B_0 with
  O_t(n) <= a N_t(n) + Lambda log2(n + 1) + B_0 for every n >= 1 and
  every finite 0 <= t <= rho(n). For odd y, let y_0 = y, y_1, ... be the
  odd terms of its orbit in order, e_i = v_2(3 y_i + 1), G_i the number
  of k < i with e_k > 1, and b(y) the bit length of y. E_(A,L)(H) is the
  number of odd y < 2^H for which some integer q with
  L b(y) <= q <= L (b(y) + 1) has its first q odd terms consumed before
  any repeat and q - i > A (G_(q-1) - G_i) for every 0 <= i < q. Put
  kappa = 1/(2 - log2 3) and, for real 1 < A < 7/3 and an integer
  L >= 3, a_c(A, L) = A (L - kappa) / (L - kappa - kappa max(A/2 - 1, 0)).
  (a) If some a <= 7/3 is admissible, then L527 holds. (b) If
  E_(A,L)(H) = O(2^((1 - delta) H)) for some delta > 0, then every
  a > a_c(A, L) is admissible. (c) If some a < a_c(A, L) is admissible,
  then E_(A,L)(H) = O(2^((1 - delta) H)) for some delta > 0.
  (d) a_c(9/4, 32) = 2.27313634... < 23/10 < 7/3, so a power saving for
  E_(9/4,32) makes 23/10 admissible and gives L527. (e) For
  2 < A < 7/3, E_(A,2)(H) = O(2^((1 - delta) H)) for some delta > 0,
  with no hypothesis. [map: shortcut T]
status: proved
tier: 0
depends_on: [L118, L13522]
created: 2026-12-01T07:38:08Z
updated: 2026-12-24T10:51:36Z
---

# theory/spine_potential/L13523_power_saving_run_slope_reduction

[[theory/spine_potential/_index|..]]

[[theory/spine_potential/L13523_power_saving_run_slope_reduction/_proof|_proof]]: Proof of the reduction: the setting and the count, the clock and the
gap count down to a small odd value, the counted incoming paths from
L13522, the record and its true predecessors, the opposite
inequality, the passage from a slope at most 7/3 to L527, the numbers
at A = 9/4 and L = 32, what was checked by program, and what the
argument uses.

[[theory/spine_potential/L13523_power_saving_run_slope_reduction/evidence/_index|evidence/]]: Exact checks for the reduction: the constants of clause (d) in ball
arithmetic, the definition of the count in two forms, the start
63,728,127, a census below 2^17, the inequality of one stretch on
110,123 stretches of real orbits, and the padding and parents of
section 3. Two Lean files are kept with Lean's output: clause (a) on
Mathlib alone, and clauses (a), (b) and (d) on an outside
development; the run compares their text and runs no Lean. The power
saving cannot be tested.

***

## Statement

`T(x) = x/2` for even x and `T(x) = (3x + 1)/2` for odd x, on the
positive integers; `x_s = T^s(n)`.

- `O_t(n)` is the number of odd `x_s` with `s < t`.
- `N_t(n)` is the number of maximal odd runs that start before time t.
- `rho(n)` is the first time at which the orbit repeats a term, and
  infinity if it never does.

**Admissible slopes.** A real `a >= 0` is admissible if there are real
`Lambda` and `B_0` such that, for every `n >= 1` and every finite
`0 <= t <= rho(n)`,

    O_t(n) <= a N_t(n) + Lambda log2(n + 1) + B_0.

**The count.** For odd y, let `y_0 = y, y_1, ...` be the odd terms of
its orbit, `e_i = v_2(3 y_i + 1)`, `G_i` the number of `k < i` with
`e_k > 1`, and `b(y)` the bit length of y. `E_(A,L)(H)` is the number
of odd `y < 2^H` for which some integer q with

    L b(y) <= q <= L (b(y) + 1)

has its first q odd terms consumed before any repeat, and

    q - i > A (G_(q-1) - G_i)    for every 0 <= i < q.

So every suffix of the first q odd terms has more odd terms than A
times its number of gaps. Each y is counted once.

**Claim.** Put `kappa = 1/(2 - log2 3) = 2.40942...`, and for real
`1 < A < 7/3` and an integer `L >= 3`

    a_c(A, L) = A (L - kappa) / (L - kappa - kappa max(A/2 - 1, 0)).

- **(a)** If some `a <= 7/3` is admissible, then
  [[theory/spine_potential/L527_g1_tower_kill/_index|L527]] holds.
- **(b)** If `E_(A,L)(H) = O(2^((1 - delta) H))` for some `delta > 0`,
  then every `a > a_c(A, L)` is admissible.
- **(c)** If some `a < a_c(A, L)` is admissible, then
  `E_(A,L)(H) = O(2^((1 - delta) H))` for some `delta > 0`.
- **(d)** `a_c(9/4, 32) = 2.27313634... < 23/10 < 7/3`. So a power
  saving for `E_(9/4,32)` makes `23/10` admissible and gives L527.
- **(e)** For `2 < A < 7/3`, `E_(A,2)(H) = O(2^((1 - delta) H))` for
  some `delta > 0`, with no hypothesis.

Nothing is asserted at the slope `a_c` itself. The proof is on the
[proof page](_proof.md).

## Standing

Proved, tier 0: author-recorded. No independent review is filed. No
Lean declaration of the corpus covers the claim; clauses (a), (b) and
(d) have a Lean check outside the corpus's tree, described below, and
clauses (c) and (e) have none. The power saving of clause (d) is not
proved: the claim is a reduction, and L527 stays open.

**Dependency roles.**

- [[theory/g2_divergence/L13522_counted_predecessor_paths_arc_bound/_index|L13522 supplies the counted incoming paths]]:
  for an odd target t prime to 3 and `X >= D t`, at least
  `X / (D t^(25/11))` odd starts in `[X/32, X)` reach t, with at most
  `(202/3) log2 v` accelerated steps left at every value v of the path.
  It is used in section 2 of the proof, for clause (b) only. It is at
  tier 0, checked by Lean against an outside development and not in the
  corpus's Lean tree, so clause (b) and clause (d) rest on that check.
  The Lean file of clauses (b) and (d) contains its Lean file and uses
  its last theorem.
- [[theory/g0_cycles/L118_joint_local_blindness/_index|L118, clause (A), supplies the bijection between parity words and residue classes]],
  at tier 0. It is used in section 1 to pass from independent geometric
  letters to the odd starts of one bit length.
- [[theory/spine_potential/L527_g1_tower_kill/_index|L527]] enters only
  through its statement, as the conclusion of clauses (a) and (d).
  Clauses (c) and (e) use neither L13522 nor L527.

**Derived again for this card.**

- Clause (a), in full, in section 5 of the proof page: the scores, the
  successive pd run starts, the inequality of one stretch and its value
  `(Q - 5)/3` at the slope `7/3`.
- The numbers of clause (d): `kappa`, `a_c(9/4, 32)`, the threshold
  `L >= 11` at `A = 9/4`, and the margin at the slope `23/10`.
- Section 2, which now cites L13522 in place of a deduction from the
  preprint's printed proof.
- On real orbits: the definition of the count in two forms, the start
  63,728,127, a census below `2^17`, the padding and the parents of
  section 3.

**Read once and not derived again.** Sections 1, 3 and 4 of the proof
page: the clock down to a small odd value with its exceptional set, the
record and the attachment of its predecessors, and the opposite
inequality. They have the independent reading named below. The Lean
check of clause (b) covers what sections 1 to 3 give to that clause;
section 4, which gives clauses (c) and (e), has no Lean check.

**A Lean check of clause (a).** The file
[`evidence/assets/Slope.lean`](evidence/assets/Slope.lean) proves

    Reduction.l527_of_admissible :
      ∀ {a : ℝ}, a ≤ 7 / 3 → Reduction.Admissible a → Collatz.L527.statement

on the axioms `propext`, `Classical.choice` and `Quot.sound`, with no
`sorry`. It was compiled on 2026-12-01 at 08:01 UTC with Lean
`leanprover/lean4:v4.35.0-rc2` and the Mathlib revision named on the
[[theory/g2_divergence/L13522_counted_predecessor_paths_arc_bound/evidence/_index|evidence page of L13522]];
it imports Mathlib and nothing else. The
[[theory/spine_potential/L13523_power_saving_run_slope_reduction/evidence/_index|evidence page]]
has its definitions of the counts and of an admissible slope, and its
route, which is shorter than section 5.

- **Same text.** The file copies, from the corpus's Lean tree, the
  shortcut map, the definition of a divergent orbit and the whole
  statement file of L527. The evidence compares the nine definitions
  with the tree, character by character, at every run.
- **Same meaning, as far as checked.** The corpus's tree is on another
  Lean and another Mathlib. The Mathlib definitions that the statement
  reaches (`padicValNat` and the function it is defined by, iterates,
  `IsGreatest`, the supremum on the integers, `Set.range`,
  `Filter.Tendsto`, `Filter.atTop`, and for the hypothesis `Odd`,
  `Set.ncard`, `Set.InjOn`, `Real.logb`) were compared on 2026-12-01
  and are the same text in both. Lean's own core was not compared
  between the two versions.
- **No tier.** The check is outside the corpus's Lean tree. The
  reading named under "On record" compared `Reduction.Admissible` and
  the counts with this card; it is not a filed review.

**A Lean check of clauses (b) and (d).** The file
[`evidence/assets/Joined.lean`](evidence/assets/Joined.lean) proves

    Reduction.admissible_of_powerSaving : ∀ {A : ℝ} {L : ℕ},
      1 < A → A < 7 / 3 → 3 ≤ L → Reduction.PowerSaving A L →
        ∀ {a : ℝ}, Reduction.criticalSlope A L < a → Reduction.Admissible a

    Reduction.l527_of_powerSaving :
      Reduction.PowerSaving (9 / 4) 32 → Collatz.L527.statement

on the axioms `propext`, `Classical.choice` and `Quot.sound`, with no
`sorry`. The first is clause (b); the second is clause (d). The file
was compiled on 2026-12-01 at 14:13 UTC with the same Lean and Mathlib
as the file of clause (a). It imports Mathlib and the outside
development of L13522, contains the Lean file of L13522, and has the
text of `evidence/assets/Slope.lean` as its first part. The
[[theory/spine_potential/L13523_power_saving_run_slope_reduction/evidence/_index|evidence page]]
has the command of the run and its sandbox profile, the file's
definitions of the count, its contents in order, the terms of the
adapted lines, and the places where the Lean proof takes another road
than the proof page. No gap of the proof page was met in sections 1 to
3.

- **Not in the corpus's Lean tree.** The corpus's tree is on another
  Lean version and does not depend on the outside development. This
  file needs that development, the one that L13522's check uses, on
  its Lean version. So no declaration of the tree covers clause (b) or
  (d).
- **Clauses (c) and (e) are not checked by Lean.**
- **Same text.** The conclusion is the corpus's statement of L527: the
  evidence compares the nine copied definitions with the tree at every
  run, as for clause (a). The statements of the two theorems and the
  definitions of the count are the text of
  [`evidence/assets/CountStatement.lean`](evidence/assets/CountStatement.lean),
  which was fixed and compiled before the proofs existed; the evidence
  compares them at every run.
- **Same meaning.** Two readings of the file against this card's
  statement and the Setting of the proof page, named under "On record"
  below, each gave the verdict "same meaning, with notes": every
  definition has the page's meaning on the range the theorems use.
  The two readers are models of two families, and each ran a program
  of its own against the census. Four points stand beside that
  verdict.
  - `Reduction.Admissible` does not require `a >= 0`. The two forms
    are equivalent: `N_t(n) >= 0`, so a negative admissible slope
    makes 0 admissible.
  - The output prints the seventeen definitions as Lean elaborated
    them, with the type of every numeral and of every coercion: the
    subtractions of the suffix test and the power of 2 in the power
    saving are real.
  - The corpus's Lean tree is on Lean `v4.34.1` and this file on
    `v4.35.0-rc2`. The comparison of Mathlib definitions named under
    the check of clause (a) covers what the conclusion reaches. The
    hypothesis, the power saving, is stated in this file only, so
    nothing of it has to agree with the corpus's tree. Lean's own core
    was not compared between the two versions.
  - Whether the corpus's formal statement of L527 is faithful to
    L527's card is a matter of the corpus's Lean tree. This file takes
    that statement as it is.
- **One changed name.** The text of L13522's Lean file is in the file
  with one name qualified in two places, `conductor` written
  `CollatzPosDens.conductor`, because Mathlib has a `conductor` of its
  own.
- **No tier.** The check is outside the corpus's Lean tree, and the
  reading of the definitions is not a filed review. The check is one
  run of Lean's own kernel on one machine.

**On record.** Six readings, each in a fresh session, on 2026-12-01:
four by one outside model and two by another. None is a filed review,
so none gives a tier.

- **A short reading at the end of the step** judged what the step
  changed. Its finding: the sufficient condition on the same count went
  from a linear allowance in H to any power saving in `2^H`; the bound
  proved for every orbit did not change.
- **A full adversarial reading** of clauses (b) to (e), charged to
  assume the argument broken. Its verdict was that the implications
  stand. It checked the proof line by line, recomputed the constants,
  ran the argument on five families of controls and found for each the
  line where it fails, and computed the count exactly for every odd
  start below `2^35`: `E_(9/4,32)(35) = 0`. It read section 2 as it
  then stood, deduced from four places of the preprint's printed proof,
  and confirmed that deduction; L13522 has since replaced it. The
  constants it fixed are listed in section 6 of the proof page.
- **An earlier adversarial reading** of clause (a). It confirmed the
  inequality of one stretch after a repair, the split at `A = 1`, and
  the step from a bound on orbits without repeat to L527, and it found
  that a bounded surplus at the slope `7/3` already suffices.
- **An independent reading of sections 1 to 4**, by the model Claude
  Fable 5.2, which wrote none of them. It was given the proof page up
  to section 4 and the statement of L13522, not the other readings, and
  was charged to find an error. Its verdict: clauses (b), (c) and (e)
  stand. It derived each step again and ran exact programs on small
  cases, among them the exact proportion of a cylinder among the odd
  starts of one bit length and the whole construction of section 3 on
  real orbits. It supplied lines the page lacked, which the proof page
  now carries: the bound on `eps` in section 1, the condition on the
  size of the target in section 2, the line for `b(y) = o(j)` and the
  order of the choices in section 3. It also found that
  `b(t) <= b(y) + 11`, that the padding has `s >= 15`, that clause (b)
  does not use `A > 1` and that clause (e) does not use `A < 7/3`. It
  took L13522 as given. The asymptotic steps of section 4 are checked
  by hand only; those of sections 1 to 3 also have the Lean check of
  clause (b).
- **A reading of the meaning of the Lean file**, by the model Claude
  Fable 5.2, which is also the model that wrote the file. It worked in
  a fresh session, saw neither the author's notes nor the author's
  checking programs, and did not run Lean. It read
  `evidence/assets/Joined.lean` against this card's statement and the
  Setting of the proof page. Its verdict: same meaning, with notes.
  - **The definitions.** Each has the page's meaning on the range the
    theorems use: an odd first term starts a run; both ends of the
    window of q are inclusive; the subtractions of the suffix test are
    real; the constant of the power saving is fixed before H. One
    nominal difference: `Reduction.Admissible` does not require
    `a >= 0`, which is equivalent.
  - **A test by program.** Its own transliteration of the count, line
    by line, agreed with the census of the
    [[research/g1_tower/power_saving_count_l13523/_index|research page on the count]]
    in all 576 cells compared (six slopes, sixteen horizons, `H` from 5
    to 24; 226 of them not zero), with the least counted start in each.
    It found 63,728,127 counted at `L = 12` and not at `L = 16`.
  - **The conclusion.** It is the corpus's statement of L527 character
    for character, and nothing later in the file touches it.
  - **Ways to prove less than stated.** None found: one instance, on a
    predicate of the file; two limits on elaboration steps; four uses
    of classical decidability, none in a definition of the statements;
    three uses of `decide`; 74 axiom reports for 74 commands.
  - **Not vacuous.** The hypothesis is neither true nor false by a
    quirk of the definitions.
  - **Left open by the reading.** The command of the compile, which
    the output records. The elaborated definitions, which the output
    prints. The two Lean versions. The fidelity of the corpus's formal
    statement of L527 to L527's card, which it did not examine.
  - **The text it read.** The file as it stood before two comments
    were corrected and before the closing `#print` commands were added.
    Nothing else differs from the file kept here.
- **A second reading of the meaning of the Lean file**, by the model
  `gpt-6.2-astra`, of another family than the model that wrote the
  file. It was given the file kept here with the output of its run,
  this card, the Setting of the proof page, the corpus's three Lean
  files of the copied statements and the census table, and not the
  first reading's notes. It did not run Lean. Its verdict: same
  meaning, with notes.
  - **The definitions.** All seventeen printed definitions have the
    page's meaning. The one nominal difference is again that
    `Reduction.Admissible` does not require `a >= 0`. It leaves
    clauses (a), (b) and (d) as on the page: a negative slope that
    satisfies the bound gives the same bound at the slope 0, and in
    clause (b) the slope exceeds `a_c > 0`.
  - **A test by program.** Its own program, written from the Lean
    text, gives the census's count and least counted start in every
    cell it compared: the slopes 2 and `9/4`, the horizons 2, 3, 5, 8
    and 32, at 15 and 20 bits. It names two starts for which the
    inclusive ends of the window of q decide: 41 and 103 at
    `(9/4, 2)`.
  - **The conclusion.** The copied statement of L527, the map and the
    definition of a divergent orbit are byte for byte the corpus's,
    and nothing later in the file redefines them.
  - **Outside the page's range.** At the horizon `L = 0`, which the
    page does not allow, the file's definition would count every odd
    start.
  - **Taken as given.** The recorded run of Lean and the libraries it
    imports.

**What it says.** Suppose the slope `23/10` fails. Then some orbit
segments have a surplus of odd terms over runs that no multiple of the
bit length of their start pays for. Take the long final part of such a
segment and one small odd value t at its head. L13522 gives t at least
`2^B / (D t^(25/11))` true predecessors below `2^B`, which is
`2^(B - o(B))` when the bit length of t is `o(B)`, and bounds the steps
left on each incoming path where its values are small. Almost all of those paths
have the generic clock and gap count, so each attaches to the segment
and gives one start counted by `E_(9/4,32)`, after a padding of two
steps that sets the bit length. The count then has exponent one. A
power saving for the count therefore makes the slope `23/10`
admissible.

**The plane of slope and horizon.** Three facts place the count
`E_(A,L)` in the plane of the slope A and the horizon L, read for a
real `L > 0`. The [proof page](_proof.md) proves the first two at the
end of its section 4; the third is arithmetic.

- **Where a power saving is proved.** For every real `A > 2` and
  every real `0 < L < kappa A/2`,
  `E_(A,L)(H) = O(2^((1 - delta) H))` for some `delta > 0`, with no
  hypothesis. Clause (e) is the case `L = 2`. At `A = 9/4` the region
  is `L < 9 kappa/8 = 2.71059...`.
- **Where a power saving would give L527.** Clause (b) has a
  quantitative form, on the same input. If
  `E_(A,L)(H) = O(2^((1 - delta) H))` with `0 < delta < 1`, then a
  slope `a > A` is admissible whenever

      L > (1 - delta) kappa (1 + max(A/2 - 1, 0)/(1 - A/a)).

  As `delta` tends to 0 the condition becomes `a > a_c(A, L)`, which is
  clause (b). Because `1 - delta < 1`, a saving of any size gives an
  admissible slope below `7/3` on a closed region: `L >= kappa` for
  `A <= 2`, and `L >= kappa A/(14 - 6A)` for `2 < A < 7/3`. On the
  lower edge of that region `a_c` is exactly `7/3` when `A > 2`, and
  clause (b) alone would give only the slopes above `7/3`. At `A = 9/4`
  the region is `L >= 9 kappa/2 = 10.84239...`; clause (d) takes
  `L = 32`.

- **The two regions do not meet, and their closures meet at one
  point.** For `A > 2`, `14 - 6A < 2`, so
  `kappa A/(14 - 6A) > kappa A/2`. Both bounds tend to `kappa` as A
  tends to 2 from above, and the saving proved in the first region
  disappears there. The closures meet only at `(A, L) = (2, kappa)`. A
  saving of any size for `E_(2,kappa)` would make every slope above 2
  admissible; none is proved. For `A <= 2` no saving is proved at any
  `L >= kappa`.

The horizon need not be an integer. The quantitative form holds for
every real `L > 0`, the proof of clause (c) uses of L only that
`L > kappa max(1, A/2)`, and the definition of `E_(A,L)` reads the same
for a real L. The statement keeps an integer `L >= 3`, the form that
the Lean file and the readings on record are tied to.

The quantitative form and the closed edges come from work by the
outside model `gpt-6.2-astra` on the open step of this claim, with one
adversarial reading by that model on 2026-12-01, whose verdict was
that they stand; the reading is not independent in the sense of the
corpus and is not a filed review. The form was derived again for the
proof page by a model of another family, Claude Fable 5.2. The same
work states, with an estimate on the letters of the integers of a
progression that is not on file, that for `1 < A < 2` and
`0 < L <= kappa` the count `E_(A,L)` has exponent one, so that no
saving exists on that edge; that statement was read once and is not
derived here. The same work reports four exact counts at the corner:
`E_(2,kappa)(H)` is 6730, 91693, 1300549 and 17662935 at
`H = 16, 20, 24, 28`. They were computed and not rerun; the program
is not in the repository. Their successive ratios correspond to
exponents between 0.94 and 0.96, and four values decide nothing about
a saving.

**The corpus's own route, for comparison.** The corpus has a
predecessor count of its own, with exponent `21/32` in place of one:
[[theory/models_computation/moving_scale_hubs/L5432_boxed_floor_mod243/_index|L5432 gives at least `2^(-46) (X/b)^(21/32)` predecessors of every fertile odd b, with a clock]].
On it,
[[theory/models_computation/moving_scale_hubs/L5440_polynomial_climber_consumer/_index|L5440 turns a count `o(R^(21/32))` of the starts that climb to a polynomial height into a bound for every orbit]],
and
[[theory/models_computation/moving_scale_hubs/L5448_quantified_record_transfer/_index|L5448 shows that a fixed power saving below `R^(21/32)` is equivalent to a polynomial bound on records]].
That route needs a saving that beats the exponent `21/32`. The present
claim needs any saving at all, because one offending segment receives
`2^(B - o(B))` predecessors. The price is the input: a predecessor
count of full exponent with a clock along the path, which only L13522
supplies. Section 1 of the proof discards `2^((1 - delta) B)` starts,
which a family of exponent `21/32` cannot afford, so L5432 cannot stand
in for L13522 here. The two routes also count different things: starts
that reach a height there, starts with a surplus of odd terms per run
here. If L13522 were withdrawn, clause (a), clause (c), clause (e) and
the corpus's route at `21/32` would all remain.

**Relation to the corpus.**

- [[theory/g1_tower/L1453_pd_exit_mass_uniformity/_index|L1453 has the inequality `3d' > 2G` for selected pd run starts]],
  and a conditional passage to L527 from a hypothesis on selected
  chains. Clause (a) is that passage for every started run, with an
  explicit slope, from a bound on orbits without repeat.
- [[theory/g0_cycles/L13501_subexponential_odd_step_ceiling/_index|L13501, clause (i), gives the best bound of this kind proved for every orbit]]:
  it bounds the bit heights of the run starts, and with them `O_t`,
  subexponentially in the number of runs. Read as a floor, it gives an
  orbit that is at least half odd steps at least about
  `(ln t)(ln ln t)/530` runs before time t; its card has the
  derivation. No slope is known to be admissible.
- [[theory/g2_divergence/L984_no_odd_density_one_orbit/_index|L984 would follow from any admissible slope]]:
  the runs before time t number at most one more than the even terms.
  [[theory/g2_divergence/L13535_linear_even_floor_equivalent_forms/_index|L13535 (tier 0), clause (b), gives from an admissible slope a the uniform linear floor at every time, past a repeat too, with the coefficient `min(1/(1 + a), 1 - 1/log2 3)`]],
  and sets that floor beside four equivalent statements.
- [[theory/spine_potential/L13527_exceptional_starts_logarithmic_density/_index|L13527 shows that L527 needs less than the saving]]:
  a lower logarithmic density zero for the starts counted at
  `(9/4, 32)` is enough. It also sharpens clauses (b) and (c) at that
  pair: the saving holds if and only if some slope below `a_c` is
  admissible.
- [[research/g1_tower/power_saving_count_l13523/_index|A research page records the count as measured]],
  on every odd start below `2^40`, with a model of it.
- [[research/g1_tower/power_saving_count_l13523/_index|The same research page files four reports on the slope bound of clause (a)]]:
  why `7/3` is sharp, an open inequality on one prefix that would make
  the slope `227/100` admissible, statements on determinants of anchor
  rows, and a barrier for proofs that read local records. None has a
  tier, and none shows a slope admissible.
- [[theory/spine_potential/L13529_core_above_floor_slope/_index|L13529 gets the slope `16/7` from another count]]:
  the starts with a core of at least 16 odd terms per bit that stays
  above half the bit length of the start. There an exponent below
  `21/64` is asked for in place of any saving, and
  [[theory/spine_potential/L15000_depth_count_threshold_one_half/_index|L15000 (tier 0) asks only for one below `1/2`]].
  [[theory/spine_potential/L13531_two_parity_windows_half_floor/_index|L13531 proves the exponent `0.9739`]],
  [[theory/spine_potential/L13532_block_energy_half_floor/_index|L13532 the exponent `0.96928`]],
  [[theory/spine_potential/L13533_joint_projection_half_floor/_index|L13533 the exponent `0.9654`]],
  and
  [[theory/spine_potential/L13537_guarded_count_horizon_171/_index|L13537 the exponent `0.96446`]].
  The predecessors that copy one core, as in section 3 of the proof
  here, do not stay above such a floor in number: one target receives
  at most about `2^(H/2)` starts that are still above it.

**What must not be concluded.**

- **L527 is not proved.** Clause (d) is conditional on a power saving
  for `E_(9/4,32)`, and no estimate of that count is proved for large
  H.
- **The census is not evidence of the saving.** The count is zero
  below `2^35` at `L = 32`, because no start that small has `32 b(y)`
  odd terms before a repeat. At `L = 13` the census is also zero, and
  a search beyond it found four counted starts.
- **Clause (e) does not feed clause (b).** The saving at `L = 2` is
  outside `L >= 3`.
- **No slope is shown admissible**, and nothing is said at `a_c`.

**How to verify.** Read the [proof page](_proof.md), with
[[theory/g2_divergence/L13522_counted_predecessor_paths_arc_bound/_index|L13522]]
and its record for section 2. Then rerun the evidence from the
repository root:

    uv run --no-sync python \
      wiki/theory/spine_potential/L13523_power_saving_run_slope_reduction/evidence/main.py

The
[[theory/spine_potential/L13523_power_saving_run_slope_reduction/evidence/_index|evidence]]
checks the constants in ball arithmetic and the items listed above on
real orbits. It does not test the asymptotic statements.

## Roadmap

The open step is the power saving: prove
`E_(9/4,32)(H) <= C 2^((1 - delta) H)` for some fixed `C` and
`delta > 0`, or exhibit, for a sequence of H, more than
`2^((1 - 1/j) H)` counted starts below `2^H`. Any pair `(A, L)` with
`a_c(A, L) < 7/3` serves in place of `(9/4, 32)`; at `A = 9/4` these
are the `L >= 11`. To raise the standing of the reduction itself,
sections 1, 3 and 4 need an independent review under the corpus's
rules, or a formal proof. Clauses (c) and (e), which section 4 of the
proof page gives, have no Lean check, in the corpus's tree or outside
it; that check is work not done.

Towards
[[theory/spine_potential/L527_g1_tower_kill/_index|L527]]: clauses (a)
and (d) conclude it, from an admissible slope at most `7/3` and from
the power saving. The claim does not use L527. See also
[[research/g1_tower/power_saving_count_l13523/terras_horizon_phase_transition|the Terras-horizon phase-transition diagnosis]]
for the exact pole `L = kappa A / 2` (above which any power saving
forces a finite admissible slope and `L984`) and the exact `L527`
boundary `L = kappa A / (14 - 6 A)`.
