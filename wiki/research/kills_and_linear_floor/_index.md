---
name: research/kills_and_linear_floor
desc: |
  A map of the open kills L526, L527, L528 and of the linear floor for
  the even steps, which reports and derives nothing: the targets and
  the implications between them, with the constant 1 - log_3 2; what
  a proof must use; the routes tried and where each stopped; open
  statements that are not the floor; proposed next steps. Proved
  statements cite their claims, and the rest is reported on the
  research pages linked. No target has moved.
tags: []
sources: []
created: 2026-12-04T03:05:49Z
updated: 2026-12-06T04:25:41Z
---

# research/kills_and_linear_floor

[[research/_index|..]]

[[research/kills_and_linear_floor/barriers|barriers]]: The properties of a start that a proof of the linear floor, or of a
floor for the gaps of a window, has to use, each with the object
that an argument without it would also cover: the start -1 and
negative rationals of fixed height, starts in Z[1/p], rational
cycles at every density above 1 - log_3 2, walks with other
corrections, the mirror interval. Proved claims are cited; the rest
is reported on the pages linked, with their standing. The page
derives nothing.

[[research/kills_and_linear_floor/next_steps|next_steps]]: Proposals, not results. Six next steps in order, each with its
target, its inputs on file, a method, and what either outcome would
give: two long gaps; what a floor for gaps may use; a growth
exponent for one orbit; rational cycles with every quotient at
least 1; a rational control at 1 - log_3 2; the number of terms in
the theorems on sums of S-units. None would give the linear floor
or a kill. Then rules for an argument, each drawn from a filed
page.

[[research/kills_and_linear_floor/number_of_terms_in_formalized_statements|number_of_terms_in_formalized_statements]]: A table of 29 rows, reported and not derived: the statements on the
unit equation and on the Subspace theorem in an outside Lean library,
with the theorems in print beside them, each with what it bounds, how
its constant depends on the number of terms, its hypothesis on subsums
and its standing. Every row bounds a number of solutions or of
subspaces, or gives finiteness only; none bounds a height or the
length of a window. Nothing was built.

[[research/kills_and_linear_floor/open_statements|open_statements]]: Open statements near the three kills that are not the linear floor,
each with what is on file on each side: a growth exponent for one
orbit; the floor for positive rationals at and below 1 - log_3 2;
floors for the gaps of a window and the circuits of a cycle; what
else is on file on cycles; the entry inequality of the log-depth
family; shorter entries; a summable boundary for the starts that
never reach 1. Proved parts cite claims; the rest is reported on
the pages linked.

[[research/kills_and_linear_floor/routes_tried|routes_tried]]: One paragraph for each route on the linear floor and on L526, L527
and L528 that the corpus records: the idea, the claims that hold
what is proved, the research page that holds the rest, and the
reason the route stopped, in the words of that page. Thirty-seven
routes in four groups, and the reasons that recur. Closed means
that a statement on file shows that a class of arguments fails;
stopped means that the route ran out. The page reports and derives
nothing.

[[research/kills_and_linear_floor/targets|targets]]: The open kills L526, L527, L528 and the uniform linear floor for the
even steps, with the implications between them on file. A floor
above 1 - log_3 2 leaves no divergent orbit and finitely many
cycles (L13553); at 2/5 a report says that it is the conjecture; at
1 - log_3 2 a report says that it leaves no divergent orbit; below
it no kill is known to follow. Then statements equivalent to the
floor, reported forms, and statements that imply it. Nothing is
derived here.

***

**This folder is a map of the work on the three open kills and on the
linear floor for the even steps. It states the targets, says what a
proof must use, lists what was tried and where it stopped, and names
what is open and where one could begin. It reports and derives
nothing, it proves nothing about an orbit, and no target has moved.**

[[research/frontiers|The page of frontiers]] is the map of the whole
corpus by kill, with its reductions and obstructions. This folder is
narrower: it follows one question, a floor for the number of even
steps and the three kills seen through it, and it is meant to be read
before the collections of
[[research/spine_potential/no_nontrivial_t_cycles_l526/_index|L526]],
[[research/spine_potential/g1_tower_kill_l527/_index|L527]] and
[[research/spine_potential/g2_prime_top_density_kill_l528/_index|L528]]
and before
[[research/g2_divergence/growth_ceiling_l984/_index|the folder on the growth ceiling]],
which holds most of the reports that the pages here cite.

## How to read it

**Order.** The five pages are meant to be read in this order:
[[research/kills_and_linear_floor/targets|targets]],
[[research/kills_and_linear_floor/barriers|what a proof must use]],
[[research/kills_and_linear_floor/routes_tried|routes tried]],
[[research/kills_and_linear_floor/open_statements|open statements]],
[[research/kills_and_linear_floor/next_steps|proposed next steps]].
The sections below give the content of each in a few lines. A sixth
page is a table that the last of the next steps points to:
[[research/kills_and_linear_floor/number_of_terms_in_formalized_statements|what the formalized theorems on unit equations and subspaces bound, with their constants in the number of terms]].

**Standing.** Every statement in the folder has one of four
standings.

- *Proved*: a claim of the corpus, cited with its id and tier. The
  card has the statement and its proof, and nothing is cited for more
  than its statement says.
- *Reported*: a statement on a research page of the corpus, which is
  linked and holds the argument. The pages here do not repeat the
  argument. They give the standing that the research page gives: a
  second reader confirmed, judged or repaired it, or no second reader
  has read it. No report has a review record or a tier, and a report
  must be derived or reviewed before anything is built on it.
- *Open*: with the card or the page that says so, and at the end of
  each page the search that was run again.
- *Proposal*: on the last page only.

**What is not here.** Further judgments on why routes stopped, and
questions that the readings left unsettled, are kept in working notes
outside the corpus. They were checked by no one and are not part of
it.

**Leads from notes of October.** Three leads record what working notes
of October 2026 prove, by their closing text:
[[research/spine_potential/g2_prime_top_density_kill_l528/leads/face_freeze_residual_scope/_index|on the two faces of L528 and the readings of their checkpoints]],
[[research/spine_potential/g2_prime_top_density_kill_l528/leads/pf_h2_minus_two_block_words/_index|on PF-H2-minus, the residual of L528, through the two-block words of L1206]],
and
[[research/spine_potential/g1_tower_kill_l527/leads/linear_contact_pole_conjecture/_index|on a pole conjecture for staircases of binary ratios, an input to the log-depth family of L527]].
No second reader has read any of them.

**Notation.** `T(x) = x/2` for even x and `(3x + 1)/2` for odd x;
`E_t(n)` is the number of even terms among the first t terms of the
orbit of n, `b(n)` the bit length, `alpha = log2 3` and
`c_0 = 1 - 1/alpha = 1 - log_3 2 = 0.36907...` In `y = x + 1` an odd
step is `y -> 3y/2` and an even step `y -> (y + 1)/2`.

## 1. The targets

The three kills are
[[theory/spine_potential/L526_no_nontrivial_t_cycles/_index|L526]]
(no cycle but `{1, 2}`),
[[theory/spine_potential/L527_g1_tower_kill/_index|L527]] and
[[theory/spine_potential/L528_g2_prime_top_density_kill/_index|L528]]
(no divergent orbit, in two shapes), all open, and
[[theory/spine_potential/L315_reaching_one_iff_kills/_index|L315 (tier 2) proves that together they are the conjecture]].
The **linear floor** (LF_c) asks for B with
`E_t(n) >= c t - B (1 + b(n))` for every n and t. It is not proved
for any `c > 0`; the best floor proved is the squared logarithm of
[[theory/g2_divergence/L13534_squared_log_even_step_floor/_index|L13534 (tier 0)]].

The scale of constants has one mark, at `c_0`.
[[theory/g2_divergence/L13553_linear_floor_above_critical_density/_index|L13553 (tier 0): a floor with `c > c_0` leaves no divergent orbit and finitely many cycles, and the same floor for positive rationals fails for every `c > c_0`]].
With `c = 2/5` a report says that the floor is the whole conjecture.
At `c = c_0` a report says that the floor still leaves no divergent
orbit, and that it is then a polynomial bound for every orbit. Below
`c_0` no implication to a kill is on file; a report says that a floor
above `1/3` would exclude two classes of words, which are cases of
L528. For one orbit, by the report at `c_0`, "bounded" is the same as
a floor at `c_0` with a bounded defect, so the divergence kills are a
floor at the constant `c_0` with nothing uniform in the start.
[[theory/g2_divergence/L13535_linear_even_floor_equivalent_forms/_index|L13535]]
and
[[theory/g2_divergence/L13565_subset_sum_multiplicity_form_of_linear_floor/_index|L13565 (tier 0)]]
prove statements equivalent to the floor, in heights, valuations,
counts, moments and subset sums; six more are reported to be the
floor again.
[[research/kills_and_linear_floor/targets|The page of targets has them]].
It also points to two surveys of outside mathematics, which found
nothing that helps finish the conjecture or a kill once a count of
exceptional starts is granted.

## 2. What a proof must use

The objects are on the pages of the growth-ceiling folder; the page
here says which property each one lacks. A proof of the floor at any
`c > 0` has to use that the start is not `-1`, and, if it reads the
start by its height, the sign. Beyond a logarithm it has to use, for
each prime p from 5 on, a property of the integers that fails in
`Z[1/p]`. It has to use the exact exponent of almost every correction
`3^j`. Above `c = 1/3` it has to use that one is added at every
halving. Above `c_0` it has to use that the start is an integer, and
above `24/65` it has to fail for the map with `3x + 29`. A test on one
word at one cut, of any degree, is the floor again. For a floor on
gaps, sizes give four gaps in a window ten times the bit length, the
height alone allows eleven, and the inequality `Y >= 2^(v_2(Y))` holds
at every point of some cycles of positive rationals.
[[research/kills_and_linear_floor/barriers|The page of barriers has each with its source and its standing]].

## 3. The routes tried

Thirty-seven routes, by idea. On the floor: approximants on one grid,
which reach the squared logarithm; a second grid for the even counts,
whose clause is open below one height and false above it; rows on one
word, counts of starts, a finite game, machines of fixed size,
weights on the starts, marks on digits, least violations and
histories that meet. On L527: the log-depth family at a change of
depth, by its entry inequality and by rows; a clearance inequality on
pd anchors; a slope between odd steps and runs; residence under the
tower hypothesis. On L528: bands, sharp returns, blocks at the pole
`-5`, the two-block classes. On L526: the number of circuits, spread,
margins, words on two circuits, denominators of saturated words, and
a bound for the signed phase of the closing words, which
[[theory/g0_cycles/L13571_phase_bound_equivalences/_index|L13571 (tier 0) shows to be L526 itself]].
[[research/kills_and_linear_floor/routes_tried|The page of routes gives one paragraph to each, with the reasons that recur]].

## 4. What is open and is not the linear floor

- A growth exponent for one orbit: by a report, a ceiling
  `C(n) (T + 1)^A` with `A < 20/19` for the running maximum of every
  orbit is L529.
- The floor for positive rationals at and below `c_0`.
- A floor `c log2 N` for the gaps of a window; the same floor asked
  only of the windows with two long gaps; a floor for the windows
  with few even terms outside two or more marked gaps; and the cone
  clause at the heights up to `1/(1 + alpha)`, where it is neither
  proved nor refuted for every candidate.
- On cycles: more circuits than the order of
  `(ln K)(ln ln K)`, and rational cycles with every quotient at
  least 1 for every number of runs.
- The entry inequality of a plateau of the log-depth family, with a
  surplus of the order of `M/d^2` over the plateau's multiplier.
- A stay of about `sqrt(X)` values in bands of width eight, on an
  orbit whose pd depths do not tend to infinity;
  [[theory/g2_divergence/L13569_eightfold_band_pd_and_midpoint_counts/_index|L13569 (tier 0) treats the orbits whose pd depths do]].
- A summable boundary for the set of the starts that never reach 1:
  with one outside premise it is equivalent to the conjecture, and
  neither it nor a stronger condition that would give it is proved.

[[research/kills_and_linear_floor/open_statements|The page of open statements has each with what is on file on each side]].

## 5. Where one could begin

Six next steps are proposed, in this order: two long gaps; what a
floor for gaps may use; a growth exponent for one orbit at `c_0`;
rational cycles with every quotient at least 1; a rational control at
`c_0`; and a reading of the theorems on sums of S-units for their
dependence on the number of terms. None would give the floor or a
kill. An argument should first show that its hard step is not the
target, name the line at which it fails on each control, and say what
it gives at `c_0`.
[[research/kills_and_linear_floor/next_steps|The last page has the proposals and the rules]].
A scan of two outside Lean libraries, made on 2026-12-06, answers the
last step in the negative as far as formalized statements go, and
answers no to the question of the first step on Roth lemmas and zero
estimates; both answers are on that page, and neither moves a target.
