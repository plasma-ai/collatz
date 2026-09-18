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
tier: 0
depends_on: [L21, L497, L498]
created: 2026-07-23T17:55:59Z
updated: 2026-09-05T00:54:50Z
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
self-contained given
[[theory/models_computation/L21_fixed_level_obstruction/_index|L21's
staircase mechanism, the dip law behind the emptiness pattern of
(C11) at (3, +1)]]; the _proof.md page
gives the construction and the reasons the checks certify the
statement.

**Scope and standing.** Author-recorded (tier 0): the retained evidence is the
author's `evidence/main.py` and, under
[[theory/models_computation/L496_first_dip_automata/evidence/verify/_index|evidence/verify]],
the second-route checker of a fresh-context verification pass with its
provenance page -- a reviewer leg without a report or grade, so it confers no
tier. This card describes that pass, its checker written from the statement and
the _proof.md page alone and frozen before the author's evidence code or outputs
were opened: it matched all 48 statement size rows exactly under three
independent construction routes with its own Hopcroft and Moore minimizers,
pushed the horizon past the statement boundary (j = 20 at m = 3, j = 14 at
m = 5) with the staircase law, three-way isomorphism, and survivor identity all
holding beyond the certified range, re-derived the C10c closure at full
quantifier, certified minimality algorithm-independently by Myhill-Nerode
certificates (per-state representative words plus distinguishing extensions
verified pairwise against a pure orbit-simulation oracle: 567, 109, and 102
states), ran C12 exhaustively to 2^16 plus 80-bit randoms, matched every pinned
N3/N5 table entry by its own direct count with the C13 identity at every level,
verified witness scoping (equal bit lengths, sigma-re-simulation), audited both
dependency directions with zero spectral references corpus-wide, and caught all
three planted mutations. No record of that pass (subject revision, scope,
verdict, grade) is retained.
The horizons (18/18/12) are the statement boundary -- no uniform-in-j claim is
made, and every cross-j pattern is labeled finite data. The shortest-witness
values recorded in the evidence are checked by bit length and by re-simulation
of sigma; witness integers of equal minimal length are not unique, so the
specific recorded integers are data, not part of the statement. The survivor
tables consumed by C13 are the same N_m data whose growth L497/L498 pin; they
enter as exact table values, re-checked against the g vector by the complement
identity, and the depends_on row declares them (the L68/L21 pinned-table
precedent). No Lean formalization is planned for this claim.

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
- [ ] Tier 1 needs a retained record under `evidence/verify/`: a report
  of an independent fresh-context refutation review naming its subject
  revision, paths and verdict, graded by a separate grader, with the
  dependencies L21, L497 and L498 reading tier at least 1 at filing
  (L497 and L498 read tier 1 and L21 tier 0 in the live ledger). The
  pass described above has none; the retained checker is a leg, not a
  report.
- [x] The four-layer refutation surface has been run and failed --
  [[research/models_computation/first_dip_automata_l496/doors/refute_the_certification/_index|refute_the_certification]]
  (walled).
- [ ] Uniform-in-j characterization past the certified horizons --
  [[research/models_computation/first_dip_automata_l496/doors/close_the_horizon/_index|close_the_horizon]]
  (dormant; the growing-modulus obstruction).

**Next:**

1. Upgrade the L21 mechanism from per-level citation to an all-j
   emptiness theorem -- settles C11 beyond the horizon without new
   machinery (the door's second route).
2. Hunt a growth law for |F_j|min along Beatty levels (the recorded
   sizes suggest roughly geometric growth) -- turns the size table into
   a checked prediction.

## Research

Approaches and exploratory work concerning L496 are collected in
[[research/models_computation/first_dip_automata_l496/_index|its research collection]].
