---
name: theory/models_computation/L496_first_dip_automata
desc: |
  L496 (first-dip automata family): for rigs (m,b) in {(3,+1),
  (3,-1), (5,+1)} and levels j up to 18/18/12, the exact
  stopping-level set F_j = {n : sigma_T(n) = j} is regular in base
  2 with a certified minimal complete DFA over canonical LSB-first
  encodings; two independent constructions isomorphic, partition of
  the dip sets certified, emptiness exactly off the Beatty
  staircase, survivor complement identity against N3/N5. The drift
  layer is sign-blind; six minimal sizes move with b.
tags: []
sources: []
id: L496
statement: |
  Fix the T-form shortcut maps T_{m,b}(n) = n/2 for even n,
  (m n + b)/2 for odd n, at (m, b) in {(3,+1), (3,-1), (5,+1)},
  and let sigma_T(n) be the least t >= 1 with T^t(n) < n. Encoding
  convention: alphabet {0,1}, a word w_0 ... w_{L-1} denotes
  val(w) = sum_i w_i 2^i (LSB first); canonical encodings are
  exactly the words with last letter 1, in bijection with the
  integers n >= 1; the empty word and words with trailing zeros
  are rejected by every automaton below. For each rig and each
  level j up to the horizon K (K = 18 for m = 3, both signs;
  K = 12 for (5,+1)), the exact stopping-level set F_j =
  {n >= 1 : sigma_T(n) = j} is regular in base 2, and a certified
  minimal complete DFA for it satisfies, as machine facts per j:
  (C9) two independent constructions -- the threshold-fold
  difference B_j minus B_{j-1} and the descent-event difference
  E_j minus (E_1 | ... | E_{j-1}) -- are isomorphic as minimal
  automata; (C10) chain containment L(B_{j-1}) subset of L(B_j)
  and running-union equality F_1 | ... | F_j = B_j hold per j
  (pairwise disjointness follows by set algebra and is
  product-checked directly on spot pairs i < j <= min(K, 10) and
  (j, K)); (C11) F_j is empty exactly at the levels off the Beatty
  staircase {j : exists a >= 0 with 2^(j-1) <= m^a < 2^j};
  (C12) the automata agree with a fresh orbit simulation
  exhaustively and on random 63-bit samples, and reject
  non-canonical words; (C13) with g(j) the number of classes
  c mod 2^j whose drift first turns positive at j, N(k) = 2^k -
  sum_{j <= k} g(j) 2^(k-j) reproduces the never-dipped survivor
  tables N3 (k <= 18) and N5 (k <= 12) of L497/L498's N_m. The
  minimal sizes |F_j|min are (3,+1): 4, 5, 1, 7, 10, 1, 15, 22, 1,
  34, 1, 67, 109, 1, 198, 325, 1, 567; (3,-1): 4, 5, 1, 7, 10, 1,
  13, 22, 1, 37, 1, 68, 110, 1, 198, 328, 1, 568; (5,+1): 4, 1, 6,
  1, 11, 1, 20, 1, 1, 49, 1, 102 (stable levels are the 1-state
  reject-all automaton). The g vectors are identical for (3,+1)
  and (3,-1); h(j) (classes acquiring their first dip content of
  any kind at j — threshold data, not necessarily member-occupied:
  a fresh piece can be a memberless bound) equals g for b = +1 and is 1 at every level
  j <= 18 for (3,-1); |F_j|min differs across the additive sign at
  exactly j in {7, 10, 12, 13, 16, 18}. Per fixed j everything is
  decided exactly; every cross-j pattern (the staircase, size
  growth) is finite data in range, with the only-at-Beatty-levels
  mechanism cited to L21, not re-proved here (L21's statement
  scope is (3, +1) step data; at m = 5 the in-range facts are
  machine-decided on this page and the mechanism reading is an
  analogy, not a consumption).
  [map: T-form shortcut]
status: proved
tier: 1
depends_on: []
created: 2026-07-23T17:55:59Z
updated: 2026-10-31T20:25:08Z
---

# theory/models_computation/L496_first_dip_automata

[[theory/models_computation/_index|..]]

[[theory/models_computation/L496_first_dip_automata/_proof|_proof]]: Proof of L496: the parity-prefix algebra and per-class descent
thresholds, the two independent automaton constructions and why
their agreement certifies semantics, the encoding bridge, the
set-algebra partition argument, the staircase emptiness
decisions, and the survivor complement identity.

[[theory/models_computation/L496_first_dip_automata/evidence/_index|evidence/]]: Machine evidence for L496: both construction routes rebuilt from
the map definition with own trie construction and Moore
minimization; checks C9-C13, the DC1 sign layers, the exact size
tables, and three mutation-falsifiability legs. Exact integer
arithmetic; quick ~0.2 s, full ~3.5 s.

***

**Significance.** The automatic characterization of "the orbit
first drops strictly below its start at step exactly j", delivered
as a certified family of minimal DFAs rather than a single
automaton: per fixed level the set F_j is decided exactly by a
machine object small enough to certify (hundreds of states at
j = 18), and the family structure -- partition of the dip sets,
emptiness exactly on the Beatty staircase, the survivor complement
identity -- ties the integer-level automata to the sign-blind
drift layer that
[[theory/models_computation/L497_m3_survival_growth_floor/_index|L497]] and
[[theory/models_computation/L498_m3_survival_upper_bound/_index|L498]]
quantify. The two-layer
split is the honest boundary: the g vectors and the staircase are
identical for (3,+1) and (3,-1), so any argument consuming only
that layer holds verbatim for the cycling 3n-1 rig; the additive
sign enters exactly where thresholds and finite pieces live, moving
six of eighteen minimal sizes (and (3,-1) is SMALLER at j = 7 --
the sign can simplify the integer-level automaton, not only
complicate it).

**Conventions.** T-form shortcut map throughout, named per rig in
the statement. All automata are complete DFAs over {0,1} on
canonical LSB-first encodings (last letter 1); language facts
transfer to arithmetic exactly: emptiness of F_j means no integer
has stopping level exactly j, a shortest accepted word is an
accepted integer of minimal bit length (not necessarily the
minimal integer), and the partition F_1 | ... | F_K = B_K means
every integer dipping within K steps has a unique exact stopping
level. For b = -1 the accepted sets include the finite-piece
members (n <= U(c) inside otherwise non-dipped classes): the same
automaton statement covers rays and pieces uniformly because the
per-class membership predicate (n >= L or n <= U) is what the
construction encodes. n = 1 is accepted by no F_j on any rig,
consistent with sigma_T(1) undefined.

**Area frame.** [[theory/models_computation/_index|The models_computation
chapter frames the descent-automata layer this claim refines to
exact stopping levels, tied to the survival-spectra lane through
the complement identity]].

**How to verify.** Run `evidence/main.py` (quick ~0.2 s, full
~3.5 s): it rebuilds the family from the parity-prefix algebra by
both routes and checks C9-C13, the DC1 sign layers, the exact size
tables, and the mutation legs. The claim's statement is
self-contained: each clause is a per-level machine decision, and
[[theory/models_computation/L21_fixed_level_obstruction/_index|L21's
staircase mechanism, the dip law behind the emptiness pattern of
(C11) at (3, +1), is context for that pattern, not a consumed
premise]]; the _proof.md page gives the construction and the
reasons the checks certify the statement.

**Scope and standing.** Tier 1: the whole statement survived an independent
fresh-context refutation-charge review as of 2026-09-18 (reviewer:
fresh-context session, Claude Fable 5.1; verdict **refutation-failed**), graded
**PASS** by a separately spawned fresh-context grader (Claude Fable 5.1),
distinct from author and reviewer, whose grade asserts tier 1 for L496 at that
revision; the record is retained under
[[theory/models_computation/L496_first_dip_automata/evidence/verify/refutation_review/_index|evidence/verify/refutation_review/]],
whose filing page names the subject by date and paths, the reviewer and the
grader by role and model, the legs with their rerun lines and exit codes, the
planted controls with their reconstruction line, and the dependency reading.
This card cites the grade (`grade.md`) and the report (`report.md`) and asserts
no tier of its own. The review restated the claim with its rigs, horizons,
encoding convention and per-j machine-fact framing, ran eleven attacks, reran
`evidence/main.py` in both modes (25 and 26 checks, exit 0), recomputed N_3 and
N_5 from L497's survival definition by two routes (agreeing with the evidence
literals and with L21's N3(20) = 27,328), re-derived the dip algebra and the
high-part comparator with an orbit-simulation audit of every threshold, rebuilt
all 48 minimal automata by a structurally different route (class data from
orbit simulation, thresholds on the full integer, bitwise three-way
comparators, no threshold folding, Hopcroft minimization) that reproduced the
three size tables exactly and is language-equal and isomorphic to both of this
page's routes at every level, checked all 153 + 153 + 66 pairs disjoint, the
emptiness pattern, g, h and the size-difference levels, and 242,850 boundary
and large-integer probes plus exhaustive oracles below 2^16 (m = 3) and 2^12
(m = 5) with no mismatch, measured the integer-level content of C11 beyond
L21 (ii), and ran seven planted controls on copies of the evidence. The grader
reran the evidence, the legs and the M10b and M1 controls, re-derived the
threshold algebra and the C13 identity with its own code, computed N_m by its
own DP from L497's definition, and pinned the size tables from below by
Myhill-Nerode residual counts from orbit-simulation membership at 13, 13 and 10
of the levels. Seven findings, all low severity, none load-bearing: the
exhaustive oracle never reaches the suffix automata at j >= 17 for (3,+1) and
j >= 15 for (3,-1), so a live single-class level-18 error (the M10b control)
passes C9-C13 and is caught only by the size table produced by the same code,
and the proof's sentence that the oracle "certifies the semantics of exactly
the object whose state count the statement records" overstates C12 (F1); C13's
N3/N5 values are evidence literals, not premise content, recomputed by the
reviewer and the grader and correct (F2); the proof's C11 mechanism paragraph
explains the class layer only, the integer-level emptiness at non-Beatty
levels being the machine decision the statement labels it (F3); h's reading
of a vacuous bound is implicit -- the evidence counts a piece as content only
when U >= 1, the natural reading under the Conventions paragraph, under which
"h ... is 1 at every level j <= 18 for (3,-1)" is true (F4); the C10c
spot-pair description "i < j <= min(K, 10) and (j, K)" is imprecise, the code
checking (i, K) for i in {1, ..., 10, K - 1} only, while disjointness follows
by set algebra and all pairs were checked (F5); the third mutation leg is
tautological and the second cannot fail once C13 has passed, so the evidence
index's "three mutation-falsifiability legs" counts one real sensitivity check
(F6); C9's two routes share the sweep, the level builder and the minimizer, so
C9 cross-checks the fold algebra rather than "the whole pipeline" as the proof
says, the isomorphism itself confirmed externally (F7). The repairs the review
suggests outside the statement field -- boundary probes per class or an
exhaustive bound above 2^K in C12, N_m computed inside the evidence from
L497's definition, an exact C10c pair-set description, a mutation leg that
can fail, and softer "whole pipeline" and "certify the semantics" wording in
the proof -- are separate changes not made here; each is an edit to a
reviewed byte to be disclosed on this line when made. The remaining repair,
"a piece with U >= 1" in the h parenthetical (F4), lies in the `statement:`
field: making it would make the repaired statement a new frozen subject that
this record does not cover, and the card would stay author-recorded,
disclosing the repair and the grade's condition, until a fresh blind review
of the repaired statement. The statement field,
the Conventions paragraph, the scope sentences below in this paragraph,
`_proof.md`, `evidence/_index.md` less its generated `verify/` row and
`updated:` stamp, `evidence/main.py`, `evidence/util/dfa.py` and
`evidence/util/first_dip.py` are the reviewed bytes, and the current text
except in the last scope sentence below, whose reviewed text ended "and the
depends_on row declares them (the L68/L21 pinned-table precedent)"; the
current sentence says the tables are cited for L497 and L498's definition of
N_m only, as the empty `depends_on:` line records. That correction lies
outside the statement field the grade's acceptance covers (its fifth
condition) and leaves the acceptance in force (apart from path moves, this
folder has changed since the review of 2026-09-18 only in this card's tier
line, `depends_on:` line, `updated:` stamp and body, the `verify/` pages, the
`verify/` row and `updated:` stamp of `evidence/_index.md`, and the added
record). Dependency reading: the card declares no `depends_on` edge. The
record's dependency reading took L21 as attribution of the class-level Beatty
mechanism and L497 and L498 as the definition of N_m, well-defined without
their bounds; none of the three is a consumed result. All three read proved,
tier 1, no stale mark as of 2026-09-18 and read the same in the live ledger at
this filing, each having reached tier 1 on its own record before this filing
(L497 and L498 at `refutation_review/`, L21 at `refutation_review/`), so no
acceptance filed together with this one is behind them. The grade's tier
assertion was written conditional on the standing of L21, L497 and L498 (its
first condition) and is governed by it: should one of them later fall to tier
0 for want of a retained record rather than by refutation, the acceptance
stays in force, this card discloses that claim's live standing, and the tier
this card records follows the grade's condition. No excluded material
reached the reviewer; the grade records no exposure. The second-route
checker retained under
[[theory/models_computation/L496_first_dip_automata/evidence/verify/_index|evidence/verify]]
(`aut.py`, `l436.py`, `run.py`, with its provenance page) is the leg of an
earlier fresh-context pass without a report or grade, outside the graded
subject, and confers no tier; written from the statement and the _proof.md
page alone, it matched all 48 statement size rows under three construction
routes with its own Hopcroft and Moore minimizers, pushed the horizon past the
statement boundary (j = 20 at m = 3, j = 14 at m = 5) with the staircase law,
three-way isomorphism and survivor identity holding beyond the certified
range, and certified minimality algorithm-independently by Myhill-Nerode
certificates (567, 109 and 102 states) -- data the record above does not rest
on.
The horizons (18/18/12) are the statement boundary -- no uniform-in-j claim is
made, and every cross-j pattern is labeled finite data. The shortest-witness
values recorded in the evidence are checked by bit length and by re-simulation
of sigma; witness integers of equal minimal length are not unique, so the
specific recorded integers are data, not part of the statement. The survivor
tables consumed by C13 are the same N_m data whose growth L497/L498 pin; they
enter as exact table values, re-checked against the g vector by the complement
identity, and are cited for L497 and L498's definition of N_m only,
consuming neither claim's result. No Lean formalization is planned for this
claim.

## Roadmap

- [x] Proved at the stated horizons (18/18/12): the certified minimal
  DFA family with checks C9-C13, the two-layer sign split, and the
  exact minimal size tables.
- [x] A fresh-context verification pass, described under Scope and
  standing, matched all 48 size rows under three construction routes,
  pushed past the horizon (j = 20 at m = 3, j = 14 at m = 5), and
  certified minimality algorithm-independently by Myhill-Nerode
  certificates; its second route is retained runnable under
  `evidence/verify/`, without a report or grade.
- [x] Tier 1: filed at `evidence/verify/refutation_review/` --
  the subject by date and paths, the fresh-context reviewer's report
  with its restatement, eleven attacks and verdict refutation-failed, the
  reviewer's five legs and seven planted controls with recorded outputs,
  and the grade PASS by a grader distinct from author and reviewer, with
  L21, L497 and L498 at tier 1 without a stale mark at filing.
- [ ] The review's suggested repairs outside the statement field, each a
  separate change to a reviewed byte to be disclosed on the standing line
  when made: boundary probes per class or an exhaustive bound above 2^K in
  C12 (F1); N_m computed inside the evidence from L497's definition (F2);
  the proof's C11 paragraph saying the integer-level emptiness is decided
  by machine (F3); an exact description of the C10c pair set (F5); a
  mutation leg that can fail (F6); softer "whole pipeline" and "certify the
  semantics" wording in the proof (F7). The seventh, "a piece with U >= 1"
  in the statement's h parenthetical (F4), changes the `statement:` field
  and makes a new frozen subject that holds no tier until a fresh blind
  review of the repaired statement. None of the findings is load-bearing.
- [x] The four-layer refutation surface has been run and failed --
  [[research/models_computation/first_dip_automata_l496/doors/refute_the_certification/_index|refute_the_certification]]
  (walled).
- [ ] Uniform-in-j characterization past the certified horizons --
  [[research/models_computation/first_dip_automata_l496/doors/close_the_horizon/_index|close_the_horizon]]
  (dormant; the growing-modulus obstruction).

**Next:**

1. Upgrade the L21 mechanism from per-level citation to an all-j
   emptiness theorem for C11 (the door's second route) -- L21 (ii)
   locates only first class-level dips and only at (3, +1), so
   integer-level emptiness beyond the horizon also needs arguments
   that no member of an earlier-dipped class first dips off the
   staircase and that the (3, -1) fresh pieces there are memberless
   (the review's F3), plus an m = 5 analogue.
2. Hunt a growth law for |F_j|min along Beatty levels (the recorded
   sizes suggest roughly geometric growth) -- turns the size table into
   a checked prediction.

## Research

Approaches and exploratory work concerning L496 are collected in
[[research/models_computation/first_dip_automata_l496/_index|its research collection]].
