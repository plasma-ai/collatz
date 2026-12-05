---
name: research/spine_potential/g2_prime_top_density_kill_l528/leads/face_freeze_residual_scope
desc: |
  Lead from unfiled notes on the face freeze of L528. By the closing text of
  working notes of October 2026: on FLOOR (L683, tier 0) the DIV face is
  empty under every fixed-base reading of its checkpoints and L528 is
  equivalent to PF-H2-minus; with no filed row, L527 holds exactly when
  every orbit has H2. No second reader has read any of it; the arguments are
  kept in working notes outside the corpus.
tags: []
sources: []
research_state: candidate
review_status: unreviewed
created: 2026-12-05T08:50:00Z
updated: 2026-12-05T09:38:20Z
---

# research/spine_potential/g2_prime_top_density_kill_l528/leads/face_freeze_residual_scope

[[research/spine_potential/g2_prime_top_density_kill_l528/leads/_index|..]]

***

**Lead. Nothing on this page is a claim or a report of the corpus.** It records
what working notes of October 2026 prove, by their closing text, on the two
faces of
[[research/spine_potential/g2_prime_top_density_kill_l528/routes/face_freeze_anchor_form/_index|the face-freeze route]]
of [[theory/spine_potential/L528_g2_prime_top_density_kill/_index|L528]]. The
notes end with a closing text, which re-derives the results of the notes'
proposals and settles the disputes over them; "by the closing text" below
means as that text states a result. The corpus has derived none of it and
holds none of the arguments.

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

**What would make it usable.** Statement 1, with statement 2 and the lemma
`Div and (F) => NT` behind it, is the composition that has no claim card.
Derived on a card, at the standing of L683 and L325, it would make PF-H2-minus
the whole of L528 whatever the reading of the faces; it moves no kill.
