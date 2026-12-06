---
name: research/kills_and_linear_floor/next_steps
title: Proposed next steps and rules for an argument on the floor and the kills
desc: |
  Proposals, not results. Six next steps in order, each with its
  target, its inputs on file, a method, and what either outcome would
  give: two long gaps; what a floor for gaps may use; a growth
  exponent for one orbit; rational cycles with every quotient at
  least 1; a rational control at 1 - log_3 2; the number of terms in
  the theorems on sums of S-units. None would give the linear floor
  or a kill. Then rules for an argument, each drawn from a filed
  page.
tags: []
sources: []
created: 2026-12-04T03:05:49Z
updated: 2026-12-06T04:25:41Z
---

# Proposed next steps and rules for an argument on the floor and the kills

[[research/kills_and_linear_floor/_index|..]]

***

**Everything on this page is a proposal. Nothing here is a result,
and none of the steps below would give the linear floor or a kill if
it succeeded.** The order weighs how far a success would move a
target against how likely it is; it is not a measure of confidence in
any statement. The targets are on
[[research/kills_and_linear_floor/targets|the page of targets]], the
controls on
[[research/kills_and_linear_floor/barriers|the page of barriers]],
the routes already tried on
[[research/kills_and_linear_floor/routes_tried|the page of routes]],
and the statements aimed at on
[[research/kills_and_linear_floor/open_statements|the page of open statements]].
Every fact used below is on one of those pages, or on the claim card
or the research page cited beside it, with its standing; a report
among them must be derived or reviewed before a step is built on it.

## What the filed pages say is missing

- **For the linear floor and for a floor on gaps.** A tool whose
  constants do not grow with the number of terms it reads.
  [[research/spine_potential/g1_tower_kill_l527/log_depth_case/_index|The page of the log-depth family says of its own target that no tool on file uses the three things a proof there needs, the multiplier 1, the denominator 1 and one constant at every block, with a number of terms that grows]].
  The statement for a fixed number of runs,
  [[theory/g0_cycles/L13499_few_circuit_cycle_finiteness/_index|L13499 (i) (tier 1)]],
  has a constant that is not effective, and the argument of L13534
  reads at most a logarithm of positions on one grid.
- **For L527 and L528.** By a report on the page of equivalent forms
  they are, together, a floor at the constant `c_0` for one orbit at a
  time, with a defect that may grow like a logarithm and nothing
  uniform in the start. The growth of one orbit is bounded from below
  by
  [[theory/g2_divergence/L980_divergent_occupation_exponent/_index|L980 (tier 0)]]
  on a divergent orbit and from above, for every orbit, only
  exponentially.
- **For L526.** No route is proposed here.

A measure of the distance, from the page of rational controls: at
ten times the bit length sizes give four gaps, and the integers of
10, 15 and 20 bits have at least 26, 34 and 42.

## The steps, in order

### 1. Two long gaps

**Target.** The floor (G2) of the page of open statements, or first
the case (MG_2) of the statement with marked gaps on that page, for
the positive integers: a window of `N >= 10 (1 + b(n))` terms with at
most `N^(4/5)/10^7` even terms outside two marked gaps has more than
`c L/log2 L` gaps, `L = log2(2N)`, from some N on. A very large
threshold is allowed. No proof of it is on file.
**Inputs.**
[[research/g2_divergence/growth_ceiling_l984/two_long_gaps|The page on windows with two long gaps, which says what (G2) would give and what the two gaps leave free]];
[[research/g2_divergence/growth_ceiling_l984/junction_tests_and_meeting_histories|the page on tests at the junction of the two gaps]];
[[research/g2_divergence/growth_ceiling_l984/gap_counts|the reported argument for one marked gap, in six steps, on the page on lower bounds for the number of gaps]];
[[theory/g2_divergence/L13534_squared_log_even_step_floor/_index|the proof of L13534]],
[[theory/g0_cycles/L13557_cycle_even_steps_outside_longest_gap/_index|L13557 (a)]],
[[theory/g2_divergence/L13564_terminal_gap_even_step_floor/_index|L13564 (b)]]
and
[[theory/g1_tower/L591_linear_forms_import_row/_index|the lower bounds for linear forms of L591 (tier 0)]].
**Method.** Carry the argument for one marked gap to two: a
polynomial in the grid variable and one variable for each marked gap,
excluded on the gaps that end late by clause (b) of L13564 and on the
others by a lower bound for a linear form in logarithms.
**Obstacles that the pages name.** For one marked gap the loss comes
from the first step, a lower bound for a polynomial in two variables
at one point, whose bound has the factor L, and the grid pays for it.
The page on gap counts has nothing for two marked gaps. Whether its
first step has a form with two gap variables is the thing to settle
first. The page on tests at the junction reports that, on one family
of words, every polynomial test of low degree vanishes at one
rational, so that two tests have a common zero; no start below the
entrance follows those words, and the question is not decided for a
word that such a start follows. The page on windows with two long
gaps reports that the two gaps fix nothing about the value at their
end beyond its size, its parity and its class modulo 3.
**Roth lemmas and zero estimates in formalized form: no.** A scan of
two outside Lean libraries, made on 2026-12-06, asked whether the first
step with two gap variables is a case of a Roth lemma or of a zero
estimate stated there
([[../library/paperlib_2026_formalized_papers_lean_library/_index|the card of the first library says what was read and how standing was read]];
[[../library/tau_ceti_contributors_2026_tauceti_lean_library/_index|the card of the second]]).
It is not. Three Roth lemmas bound an index, an order of vanishing, and
the zero estimate on the torus asks that the polynomial vanish at every
point of a whole box and then counts exponent tuples. The first step
wants a lower bound for one value at one prescribed point, and a bound
for an index allows that value to be zero. The four statements are
`TauCeti.formIndex_le_of_logHeight_le`, in
`PaperLib/NumberTheory/DiophantineApproximation/EssFormRoth.lean` (line
725), and
`Complex.exists_linearIndependent_int_char_card_le_of_mvPolynomial_eval_exp_eq_zero`,
in `PaperLib/NumberTheory/Transcendental/ToricZeroEstimate.lean` (line
890), both of the library `PaperLib` at its commit `642cfe6`; and
`TauCeti.weightedIndex_le_of_logHeight_le`, in
`TauCeti/NumberTheory/DiophantineApproximation/Roth/IndexEstimate.lean`
(line 390), and `MvPolynomial.formIndex_le_of_degree_ratio`, in
`TauCeti/NumberTheory/DiophantineApproximation/Subspace/GeneralizedRothLemma.lean`
(line 82), both of the library `TauCeti` at its commit
`d91980bdc255e6e50506be147ad9bcb88eb9fcc0`. Each is a Lean statement,
with nothing assumed found under it by a walk over the names in its
proof terms' text (244, 141, 177 and 261 declarations walked; no
instance, simp set or tactic search is seen; nothing was built). This
does not settle whether the first step has a form with two gap
variables. It says that these statements do not supply one.
**What an outcome would give.** The posed statement is less than the
gap floor: its bound is `c L/log2 L`, and the page on gap counts says
that what its reports leave is long gaps in more than half of the
windows of an orbit. (G2) itself would give the gap floor on every
window with a slack of `50 L^(4/5)` over ten times the bit length, by
a report that a second reader judged to stand; the posed statement is
another one, since it bounds the even terms outside the two marked
gaps and asks for fewer gaps. A failure of the first step with two
variables would close this use of one grid with marked gaps. It is
first because it has a method on file for one gap.

### 2. What a floor for gaps may use

**Target.** Decide whether the positive rationals of small numerator
with `Y >= 2^(v_2(Y))` at every point of a window have a gap floor:
more than `c log2 N` gaps among the first N terms when N is at least
ten times the bit length of the numerator. The integers are the case
of denominator 1.
**On file.** The page of rational controls: the height alone allows
eleven gaps; the height with the inequality, at one size, 66 gaps
among 1639 terms, which that page says is no control for the gap
floor.
**Method.** A computation and a reading. Compute the least number of
gaps among the first `10 (1 + b)` terms over three classes: the
integers of b bits, the rationals with a numerator of b bits, and
those of them with the inequality. Then, for each floor on file,
[[theory/g2_divergence/L13534_squared_log_even_step_floor/_index|L13534 (b), (c)]],
[[theory/g0_cycles/L13557_cycle_even_steps_outside_longest_gap/_index|L13557 (a)]],
[[theory/g2_divergence/L13564_terminal_gap_even_step_floor/_index|L13564]],
[[theory/g0_cycles/L13501_subexponential_odd_step_ceiling/_index|L13501]]
and
[[theory/g0_cycles/L13550_deepest_half_crossing_ceiling/_index|L13550]],
write its form for rationals by height, name the line that fails on
eleven periods of `1^d 0^g`, on the rational with five gaps and on a
cycle with every quotient at least 1, and say where, if anywhere, the
inequality is used.
[[theory/g2_divergence/L13555_squared_log_floor_two_sided_walks_and_rationals/_index|Clause (d) of L13555 (tier 0) already has the squared logarithm for rationals]].
**Obstacle.** None named: it is a test of controls and not a method.
**What an outcome would give.** A table, and one line for each floor,
would fix the inputs that a proof of a gap floor must use. A family
in the class with fewer than any multiple of `log2 N` gaps would be a
new control.

### 3. One orbit at the constant

**Target.** Entry 1 of the page of open statements on a class of
orbits: a ceiling `C(n) (T + 1)^A` with `A < 20/19` for the running
maximum; or a lower exponent above `20/19` for the divergent orbits
of a class, set against an upper exponent.
**Inputs.**
[[theory/g2_divergence/L980_divergent_occupation_exponent/_index|L980]],
[[theory/g1_tower/L3907_proper_completion_clock_spectrum/_index|L3907]],
[[theory/g1_tower/L3924_uniform_completion_comparison/_index|L3924]],
[[theory/spine_potential/L683_garcia_tal_floor/_index|L683]]
and
[[theory/g2_divergence/L13553_linear_floor_above_critical_density/_index|L13553]],
all tier 0, and
[[research/g2_divergence/occupation_exponent_l980/_index|the research page on the occupation exponent, which says where the method of L980 stops and what would pass it]].
By a report there, which a second reader judged and repaired, the
open claim L1162 would give every occupation exponent below
`0.0709208395...` on a divergent orbit; L1162 is open, and no
exponent beyond that of L980 is held.
**Method.** Look for one lemma of either shape: every divergent
orbit of a class has a running maximum above a power of T with
exponent above `20/19`; or every orbit with a property weaker than
boundedness has one below such a power. Nothing uniform in the start
is needed, and tools that are not effective are allowed.
**Obstacle.** No mechanism is on file.
**What an outcome would give.** Both divergence kills on the class,
but only if an upper and a lower exponent cross; one lemma alone
gives less.

### 4. Rational cycles with every quotient at least 1, for every number of runs

**Target.** The question that the page of rational controls leaves:
whether, for every m, there are cycles of positive rationals with m
runs, every quotient at least 1, and a number K of odd elements that
is at least a fixed multiple of `S_m log2(x_min + 1)`.
**On file.** Four such cycles, with 2, 3, 4 and 6 runs, and reported
lists: with one run only `{1, 2}`, up to 8192 odd terms by a search
and at every length by an argument of a second reader that uses L328
(tier 1); with two runs and period at most 120, five cycles; and
counts at three and four runs that no second reader has checked. By a
fourth part of that section, which another second reader judged to
stand as a conditional statement, the bound of L328 leaves finitely
many such cycles for each m, with `K <= 96, 310, 693, 1356` for
`m = 1, 2, 3, 4`; a list with two runs is complete once it reaches
the period 494, which no search there does. The bound is not uniform
in m, and it excludes no cycle.
**Method.** A construction with proof; or complete exact lists at
larger periods on which the ratio stays above a constant. With it,
one check: on the cycle of 65 letters, compute the integer constants
that
[[research/g2_divergence/growth_ceiling_l984/reported_obstructions|the last report on a second grid finds large on other rational cycles]].
That report names `Y >= 2^(v_2(Y))` as the line where an integer
parts from its cycles, and this cycle has the inequality at every
point.
**What an outcome would give.** A positive answer would be a barrier
for cycles: the bound `K <= S_m log2(x_min + 1)` would be sharp up to
a constant on rational cycles, so an argument whose only arithmetic
input is that every quotient is at least 1 could not improve it by
more. Inputs:
[[theory/g0_cycles/L116_sdw_ceiling_anatomy/_index|L116]],
[[theory/g0_cycles/L1056_small_raw_cycle_norm/_index|L1056]]
and
[[theory/g0_cycles/L2622_anchored_capacity_separation/_index|L2622]].

### 5. A rational control at the constant

**Target.** A family of positive rationals with odd denominator on
which `(c_0 t - E_t)/(1 + log2 H)` is unbounded: a failure of the
floor for rationals at `c_0`.
**On file.** The page of rational controls: on a cycle the defect is
at most the logarithm of the ratio of the largest numerator to the
one at the start, so a control on cycles needs numerators that are
not bounded by a fixed power of the least one; the two families for
which that page proves the floor at `c_0` have them bounded; and a
scan of the numerators below `2^10` finds the ratio below 1.
**Method.** A computation: every reduced `P/s` with a larger bound
on P, followed to its cycle; cycles with large common factors; and
the family of Proposition 6 on
[[research/spine_potential/g1_tower_kill_l527/raw_stretch_ancestry/certificate_barriers|the page of barriers for certificates]],
whose words have even density above `c_0` and are followed by a
positive rational of small height.
**What an outcome would give.** A control would be a barrier at the
strength of the divergence kills: a proof of the floor at `c_0` would
then have to use a property that those rationals lack. Finding none
in a range is a record and not a route, since the floor for rationals
contains the linear floor.

### 6. The number of terms, in print

**Target.** Read what the theorems in print give for the gap floor:
how their constants depend on the number of terms.
[[research/g2_divergence/growth_ceiling_l984/floor_by_constant|A page reports the form of the gap floor that such a reading aims at]]:
a gap floor at some entrance is equivalent to a bound
`N <= A' (1 + b(n)) + C K^(rho_N(n))` for every n and N, with
`rho_N(n)` the number of gaps of the first N terms and a fixed
coefficient `A'`; a coefficient below 10 gives the gap floor at the
entrance 10. A second reader judged that the equivalence stands. That
page notes that what is on file has a coefficient that grows with the
number of gaps.
**Method.** Read in print
[[../library/evertse_1984_sums_of_s_units/_index|the paper of Evertse (1984) on sums of S-units]],
the count of Evertse, Schlickewei and Schmidt (2002), which
[[theory/g1_tower/L611_ess_uniform_count_import_row/_index|L611 (tier 1)]]
imports, and Theorem 3.1 of Evertse and Ferretti (2013), which
[[theory/g0_cycles/L13500_fast_height_crossing_count/_index|L13500 (tier 0)]]
uses. Record what each bounds, the number of exceptional solutions
or their size; how its constant depends on the number of terms; and
how many exceptional solutions one long window with few gaps
supplies. Periodic words give vanishing subsums, which those
theorems exclude by hypothesis; the line must be named for eleven
periods of `1^d 0^g`.
**On file.** The count that L611 imports is
`exp((6n)^(3n) (r + 1))`, and its statement records that it bounds
no height.
[[research/g2_divergence/growth_ceiling_l984/outside_counts|A page reports what that count gives for a window: for two fixed ends and a fixed number of gaps it bounds the number of words, for one start it says nothing, and it bounds no length; a second reader judged the statement and repaired it]].
[[research/g2_divergence/growth_ceiling_l984/cone_clause|The page on the cone clause reports one use of Evertse's inequality with grouped ends of gaps, which on its words needs a number of groups proportional to the number of gaps]].
[[research/g2_divergence/growth_ceiling_l984/two_long_gaps|The page on windows with two long gaps reports a use with a fixed number of groups: a bound after k runs are removed, with a threshold that is the same for every start and is not uniform as k grows]].
**What an outcome would give.** A statement of what print gives at a
growing number of terms. It would be a route to the gap floor, and
not to a kill, only if a window with few gaps supplied more
exceptional solutions than the theorems allow.
**Answered in the negative on formalized statements.** A scan of an
outside Lean library, made on 2026-12-06, read Lean statements in place
of the print: the count that L611 imports, the statements of its proof,
and the Subspace theorems beside it
([[../library/paperlib_2026_formalized_papers_lean_library/_index|the library's card says what was read and how standing was read, by a walk over names with nothing built]]).
On those statements the answer is no. The library's quantitative
Subspace theorem,
`NumberField.evertseSchlickewei_quantitative_subspace` in
`PaperLib/NumberTheory/DiophantineApproximation/QuantitativeSubspace.lean`
(line 1157, at the commit `642cfe6`), gives no number of subspaces as a
function of the number of terms: its number of hyperplanes and its
height threshold are only said to exist. The proof of the count runs
through three ranges of height, and each bounds a number of proper
subspaces. One window supplies one vector. No statement that was read
bounds a height or the length of a window.
[[research/kills_and_linear_floor/number_of_terms_in_formalized_statements|The table of this step has 29 rows: each statement with what it bounds, its constant in the number of terms, its hypothesis on subsums and its standing, and the line for eleven periods of `1^d 0^g`]].
The print was not read for the table, so the reading proposed above is
not done. What the scan adds is that the formalized forms hold no bound
of the wanted kind.

## Rules for an argument

Each rule is drawn from a filed page.

1. **An argument should first show that its hard step is not the
   target.** Test it against the two reports on the page of
   equivalent forms: one window has one invariant, and bounds that
   the floor gives for an empty reason. A step that holds for an
   empty reason when the target holds is the target.
2. **An argument should name the line at which it fails on each
   control** of the list on the page of rational controls. An
   argument for a constant above `1/3` that does not use the sign of
   the correction, or for a constant above `c_0` that does not use
   that the start is an integer, would also prove a false statement.
3. **An argument for a floor should say what it gives at the constant
   `c_0`.** No implication to a kill is on file below `c_0`.
4. **An argument for a floor on gaps or circuits should use more than
   `Y >= 2^(v_2(Y))`.** Some cycles of positive rationals have the
   inequality at every point.
5. **An argument on the cone clause should be about the data of an
   orbit.** The page on the clause says that a general candidate has
   free coefficients, that a candidate at a height says nothing
   against the gap floor, and that solutions at small sizes do not
   test the clause.
6. **Progress should be measured at an object that can exist.** What
   is proved about a least violation is about an object that exists
   only if the floor fails at that rate.
7. **A count should end at one integer.** A bound on the number of
   words or starts that pass a test is a step only when the argument
   says how the one remaining integer is excluded.
8. **A tool for a fixed number of terms should come with its constant
   as a function of that number.**
9. **Hypotheses should travel with a statement.**
   [[theory/g2_divergence/L13567_least_violation_suffix_and_matched_orbits/_index|The separation of L13567 (d), a weighted difference of two orbits above `2^(N/4)`, is stated for `N >= 1024 (1 + b(n) + E_N(n))`]],
   and the rejoining inequality of route 12 needs a condition, without
   which it fails.
   [[research/g2_divergence/growth_ceiling_l984/gap_counts|A report shows that the hypothesis of that clause is needed: the starts 1 and 2 meet its first part at every N, and their weighted difference is `-1` or `-3`; a second reader judged that it stands]].
10. **A report is not a result.** A statement marked reported on
    these pages is to be derived or reviewed before an argument is
    built on it.

Closed on file, and not to be tried again in the same form: tests on
one word at one cut; bounds of the shape `K^q lambda^t`; the
statements that are a kill in other words; the larger sieve on the
count of starts; and the rationality criterion for the scaled
series.
