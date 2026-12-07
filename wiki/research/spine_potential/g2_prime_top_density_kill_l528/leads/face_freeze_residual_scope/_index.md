---
name: research/spine_potential/g2_prime_top_density_kill_l528/leads/face_freeze_residual_scope
desc: |
  Lead on the face freeze of L528. Core statements are proved on tier-0
  cards L13595-L13597 (row-free EP properties, face collapse under L683,
  sharp wait, reciprocal mass, and B = 1 vs B = 2 phase transition) and
  L13626 (L13583 + L13595 quantitative tame count O(2^(0.9273 W)),
  excess floor (10000/9273) log_2 N, L528 <=> PF-H2-minus(9273/10000)
  without L683, and zero-import adaptive-word obstruction w^(beta) for
  every beta in (0, 1)). Unconditional kill(E_10) without L683 or L13583
  stays open.
tags: []
sources: []
research_state: candidate
review_status: unreviewed
created: 2026-12-05T08:50:00Z
updated: 2026-12-07T10:43:42Z
---

# research/spine_potential/g2_prime_top_density_kill_l528/leads/face_freeze_residual_scope

[[research/spine_potential/g2_prime_top_density_kill_l528/leads/_index|..]]

***

**Lead, with core statements now proved on tier-0 cards.** The four main
statements, the tame-depth trapping theorem, and the depth-2 countermodel
of the working notes on
[[research/spine_potential/g2_prime_top_density_kill_l528/routes/face_freeze_anchor_form/_index|the face-freeze route]]
of [[theory/spine_potential/L528_g2_prime_top_density_kill/_index|L528]]
are now established with self-contained proofs and exact computational
evidence on three tier-0 claim cards:

- [[theory/spine_potential/L13595_face_freeze_collapse_and_l528_equivalences/_index|L13595 (tier 0)]]
  proves Statements 1 and 2 in full (including a self-contained proof of
  `Div and (F) => NT` without importing `L325`, row-free `EP` properties
  and `L527` / `L528` equivalences, and face collapse under
  [[theory/spine_potential/L683_garcia_tal_floor/_index|L683]] alone:
  `NT <=> Div`, `CT <=> EP`, `FaceDIV = empty`, `not(Div and ACT_C)` for
  every reading `C`, and `L528 <=> kill(FaceCARRY) <=> PF-H2-minus <=> (kill(Div and Bdd) and kill(Div and H2 and not Bdd))`).
- [[theory/g2_divergence/L13596_sharp_bounded_depth_wait_and_reciprocal_mass/_index|L13596 (tier 0)]]
  proves Statement 3 (`u - k <= floor((3B - 1)/2)` with attainment for
  every `B >= 1`, sharpening `L873(a)` by 1 on all even `B >= 2`) and
  strictly sharpens Statement 4 and `L785(a)` by a factor of 2
  (`sum_(m in S_B) 1/m <= 2^(B+1) - 1`, `sum 1/x_p^odd <= 2^(B+1) - 2`,
  and zero-import `FaceDIV = E_10`), with zero corpus dependencies.
- [[theory/g2_divergence/L13597_tame_depth_phase_transition/_index|L13597 (tier 0)]]
  proves the exact tame-depth phase transition with zero corpus
  dependencies: depth `<= 1` on late tame times traps the tail, forces
  `ACT_(C^(i))` (`i = 1, 2, 3`), and drives positive `T`-orbits to 1
  without `L683` (Theorem 5.7), while at depth `<= 2` an explicit
  infinite parity word `w^*` has `CT` (`T_(0,0)` infinite) and `H2_1`
  (clearance `4 <= 5`) yet `not ACT_C` (Theorems 7.2–7.4).
- [[theory/spine_potential/L13626_quantitative_tame_count_and_adaptive_obstruction/_index|L13626 (tier 0)]]
  couples
  [[theory/g2_divergence/L13583_unconditional_occupation_exponent_9273/_index|L13583 (`beta_0 = 9273/10000`)]]
  with `L13595` to upgrade `L976`'s finiteness of `T_(r,W)(n)` to the
  quantitative power-saving bound `#T_(r,W)(n) = O_(n,r)(2^(0.9273 W))`,
  proves the excess floor `max_(k <= N) E(k) >= (10000/9273) log_2 N - O_n(1)`
  and `L528 <=> PF-H2-minus(9273/10000)` without `L683`, and proves with
  zero imports that for every `beta in (0, 1)` an explicit greedy
  adaptive word `w^(beta)` satisfies `NT`, `H2_1`, and
  `sum 2^(-beta H(t)) < infinity` simultaneously.

The remaining open question of this lead is `kill(E_10)` without `L683`.
The summary below preserves the mapping against the original working notes.

## What the notes prove, by their closing text

`T` is the shortcut map, `x_k = T^k(n)` and `a_k = v2(x_k + 1)` the depth.
`Div`, `H2_V`, `NT`, `(F)`, the tame sets `T_{r,W}` and PF-H2-minus are as on
[[research/spine_potential/g2_prime_top_density_kill_l528/leads/post_floor_residual/_index|the page of the post-FLOOR residual]];
`H2` is `H2_V` for some `V`, `H1 = not H2`, `CT = not NT`, and `FaceDIV`,
`FaceCARRY`, anchors and clearance are as on the route page. `EP`: the orbit is
eventually periodic. `Bdd`: the depths are bounded. `kill(X)`: no `n >= 1` has
`X(n)`. FLOOR is the statement of
[[theory/spine_potential/L683_garcia_tal_floor/_index|L683 (tier 0)]].
A **reading** `C` gives for each `V` a set `C_V(n)` of times, and `ACT_C(n)`
holds when, for some `V` and `W`, infinitely many times of `C_V(n)` lie in
`T_{0,W}(n)`. The notes' three readings are the pd times of depth at most `V`,
the pd anchors of depth at most `V`, and those of clearance at most `5V`.

1. **On FLOOR (L683), for every `n >= 1`** (Theorem 4.2). (a) `Div(n)` implies
   that `T_{r,W}(n)` is finite for every `r >= 0` and every real `W`.
   (b) `NT <=> Div` and `CT <=> EP`. (c) `FaceDIV` is empty, and for every
   reading `C` no `n` has `Div and H2 and ACT_C`. (d) L528 is equivalent to
   `kill(FaceCARRY)`, to PF-H2-minus, and to `kill(Div and Bdd)` with
   `kill(Div and H2 and not Bdd)`.
2. **With no filed row** (Theorem 3.1, Corollary 3.1). Every eventually
   periodic positive orbit has `CT`, `H2`, `Bdd` and `ACT_C` for the three
   readings. Hence `NT => Div` and `H1 => Div`; L527 is equivalent to "every
   `n >= 1` has `H2`", and L528 to "`H2(n)` implies `EP(n)` for every `n`".
3. **With no filed row** (Theorem 3.2). If `a_j <= B` for every `j >= k`, with
   `B >= 1`, the first pd time `u >= k` has `u - k <= floor((3B - 1)/2)`, and
   parity words attain the bound.
4. **With no filed row** (Theorem 3.3, Corollary 3.3). If `Div(n)` and
   `a_k <= B` for every `k`, the odd points have `sum_p 1/x_p <= 2^(B+2) - 2`,
   so `(F)` and `NT` hold. Hence `FaceDIV` is the cell
   `E10 = Div and H2 and CT and not Bdd`, and for every reading the orbits with
   `Div and H2 and CT and not ACT_C` lie in it.

**The rest.** The closing text has 41 numbered results in eight parts, and two
remarks: ten basic lemmas, two theorems on the faces and the targets of the
lanes, six row-free results, two on FLOOR, eight on spending H2 on the DIV
face, four on the converse of FLOOR and on the map `3x - 1`, six countermodels
that are parity words and not orbits, and three other items. Among them are a
bound on the depth at tame times that forces `ACT_C` (Theorem 5.7) and words
with `CT` and `H2_1` on which `ACT_C` fails (Theorems 7.2 to 7.4).

## Standing, and where the arguments are

No second reader has read any of it. The closing text was written within the
work that produced the proofs: it re-derived the results of the notes' five
proposals and settled their disputes with the readers who tried to refute them
within that work. A statement above must be derived on a claim card, or read
by a second reader, before anything is built on it. The closing text records:

- **Open:** `kill(E10)` without FLOOR, which L528 and FLOOR each imply.
- **Rejected sentences of the proposals:** "no bound on the depth at tame
  times, free of FLOOR, can close the gap between the readings", false by
  Theorem 5.7; a reduction "to one clean statement", true only modulo L527.
- **A dispute on a card:** a proposal claimed to refute the sentence of
  [[theory/g2_divergence/L393_exact_factorization/_index|L393 (c)]]
  that the `3n - 1` analog of its gap "closes by ledger positivity". The
  closing text rejects the refutation and calls the sentence ambiguous: true
  in the reading of FLOOR that the card lists, open for integers in another.
- **Not checked:** the results marked as compiled rest on a scratch kernel
  file that has no tier and is not among the notes, and some finite checks
  are quoted from the proposals and were not run again.

The arguments are not in the corpus: they are kept in working notes outside
the corpus. The notes consist of the closing text, with the 41 numbered
results, their proofs and a log of its computations; the five proposals with
the reports of their readers; and the programs that the closing text cites,
with their outputs.

## How it meets what the corpus has

- **Statement 1.** Clause (a) is
  [[theory/spine_potential/L976_floor_no_cofinal_tameness/_index|L976 (tier 0)]].
  Clause (d) is on file without a card:
  [[research/spine_potential/g2_prime_top_density_kill_l528/routes/face_freeze_anchor_form/scope_composition|the scope composition has it, in display (3) and in its paragraph on bounded and unbounded depth]],
  and
  [[research/frontiers|the frontier map says that this composition lacks its own claim card]].
  On clause (c) the corpus has less: the route page says that a consumer of
  the bounded-depth reading still owes a threading argument.
- **Statement 3.**
  [[theory/g2_divergence/L873_bounded_depth_sat_face_identification/_index|L873 (a) (tier 0) has the weaker wait `floor(3B/2)`]],
  equal for odd `B`.
- **Statement 4.** Its first sentence is clauses (a) and (c) of
  [[theory/g2_divergence/L785_bounded_depth_survivor_bounds/_index|L785 (tier 0)]].
  The route page poses `kill(FaceDIV)` without FLOOR as its second
  sub-problem, without the restriction to unbounded depth.
- **Statement 2, Theorem 5.7 and the words with `CT`.** Nothing was found, in
  a search on 2026-12-05 of the ledger, the research and theory pages and the
  library for the fixed strings `checkpoint reading`, `FaceDIV_lit`,
  `(3B-1)/2`, `(3B - 1)/2`, `K1B`, `K1D`, `FLOOR_H2`, `H1 implies Div`,
  `H1 => Div`, `NT implies Div`, `NT => Div` and `every positive orbit has H2`.
- **No statement of the closing text was found to contradict a page of the
  corpus.**

**Status of usability.** `L13595`–`L13597` and `L13626` supply tier-0
claim cards for Statements 1–4, Theorem 5.7, Theorems 7.2–7.4, the
quantitative `O(2^(0.9273 W))` tame-set count and `L528 <=>
PF-H2-minus(9273/10000)` coupling via `L13583`, and the exact
`beta in (0, 1)` adaptive-word obstruction showing that ledger-only
occupation improvements cannot close `PF-H2-minus`. `L528` itself and
`kill(E_10)` without `L683` or `L13583` remain open.
