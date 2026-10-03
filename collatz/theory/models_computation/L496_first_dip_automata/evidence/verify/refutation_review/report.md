---
name: theory/models_computation/L496_first_dip_automata/evidence/verify/refutation_review/report
title: L496 refutation-charge whole-claim review
desc: |
  Refutation-charge whole-claim review of L496 as of 2026-09-18 by a
  fresh-context session (Claude Fable 5.1): eleven attacks, five runnable
  exact-arithmetic legs (survivor tables from L497's definition, an
  independent construction of all 48 minimal automata, the route-2 comparison,
  C11's integer-level content, a liveness test for planted controls) and seven
  planted controls; verdict refutation-failed, seven low-severity findings,
  none load-bearing; premises L21, L497 and L498 then at tier 1.
tags: []
sources: []
created: 2026-09-18T21:05:00Z
updated: 2026-09-18T21:05:00Z
---

# L496 refutation-charge whole-claim review

***

## Subject

- **Reviewer:** fresh-context session, Claude Fable 5.1. Refutation charge:
  find a real defect in L496's statement field, proof, or evidence.
- **Frozen subject:** the paths named below as of 2026-09-18 (read in a
  read-only worktree of the repository as it stood on that date, clean
  working tree).
- **Extraction folder read:** a frozen extraction folder in scratch, not
  filed, containing `statement.md`, `_proof.md`, `evidence/_index.md`,
  `evidence/main.py`, `evidence/util/dfa.py`, `evidence/util/first_dip.py`,
  `premises/L21_statement.md`, `premises/L497_statement.md`,
  `premises/L498_statement.md`, `standing_rows.md`.
- **Repository-relative paths the files name** (relative to the `collatz/`
  wiki root, as the page names and standing rows write them):
  `theory/models_computation/L496_first_dip_automata/_index.md` (statement
  field with its Conventions paragraph and the scope sentences, supplied as
  `statement.md`), `theory/models_computation/L496_first_dip_automata/_proof.md`,
  `theory/models_computation/L496_first_dip_automata/evidence/_index.md`,
  `.../evidence/main.py`, `.../evidence/util/dfa.py`,
  `.../evidence/util/first_dip.py`; premises
  `theory/models_computation/L21_fixed_level_obstruction/_index.md`,
  `theory/models_computation/L497_m3_survival_growth_floor/_index.md`,
  `theory/models_computation/L498_m3_survival_upper_bound/_index.md`
  (statement fields only); `collatz/standing.md` rows for L21, L497, L498.
- **Law pages read:** `wiki/verification.md` (whole page) and
  `wiki/anatomy.md` section "Tiers" (lines 278-330) in the worktree.
- **Shared package read:** `tools/__init__.py`, `tools/core/harness.py`
  (`Checker`, `evidence_parser`), directory listings of `tools/`,
  `tools/core/`, `tools/cli/`.
- **Not read:** the L496 card file itself (Standing, Status, History,
  Roadmap), any other card, any research page, any `evidence/verify/`
  folder, any review or grade, the ledger, and nothing else in the tree. No
  tree search was run.
- **Exact claim scope and convention:** as restated in (a) below; map
  bracket T-form shortcut; canonical LSB-first encodings with last letter 1;
  complete DFAs over {0,1}; horizons K = 18 (m = 3, both signs), K = 12
  ((5,+1)); no uniform-in-j claim.
- **Independent code and rerun instructions:** in this folder
  (`collatz/theory/models_computation/L496_first_dip_automata/evidence/verify/refutation_review/`;
  standard library only, exact integer arithmetic, no floats):
  - `survivors.py` -- N_3(k), N_5(k) from L497's survival definition by two
    routes (parity-word DP; class enumeration with orbit simulation); run
    `python3 survivors.py` (about 1 s, exit 0 on agreement).
  - `indep_dfa.py` -- independent construction of every F_j (all three
    rigs, full horizons), minimization, comparison with the statement tables
    and with the author's automata, C10/C11/C13/DC1 recomputation, oracle
    and boundary probes; run `PYTHONDONTWRITEBYTECODE=1 python3 indep_dfa.py`
    (about 15 s total; it imports the author's modules from the card's
    `evidence/` folder, two levels up from this folder, for the
    cross-comparison only -- the filed copy is repointed there from the
    reviewer's extraction path, as the record page says). Log kept in
    `indep_dfa.log`.
  - `c9_route2.py` -- author's route-2 automata compared with my F_j.
  - `c11_mechanism.py` -- integer-level content of C11 beyond L21's
    class mechanism; h under the alternative U = 0 reading.
  - `compare_mutant.py` and `planted/` -- the planted controls, copies of
    the author's evidence with one mutation each (filed as unified diffs
    under `planted/`, whose page carries the reconstruction line), and a
    liveness test (pristine vs mutant language equality per level).
  - Author evidence rerun line (verbatim, from the extraction's evidence
    folder): `PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=<repository root> python3 main.py --quick`
    and the same without `--quick`.

## (a) Restatement

Fix the shortcut maps T_{m,b}(n) = n/2 (n even), (mn + b)/2 (n odd), for
(m, b) in {(3,+1), (3,-1), (5,+1)}, and sigma_T(n) = least t >= 1 with
T^t(n) < n (undefined when no such t exists). Words over {0,1} are read
LSB-first, val(w) = sum w_i 2^i; the canonical encodings are the words
ending in 1, one per integer n >= 1; every automaton in the claim rejects the
empty word and every word ending in 0. For each rig and each level
1 <= j <= K (K = 18, 18, 12 respectively), F_j = {n >= 1 : sigma_T(n) = j}
is a regular set of canonical encodings, and its minimal complete DFA (dead
state counted; the empty language is the 1-state automaton) satisfies, per j
as exactly decided machine facts: (C9) the minimal automata of
B_j minus B_{j-1} (B_j = "dips within j steps", built from folded per-class
thresholds) and of E_j minus (E_1 | ... | E_{j-1}) (E_i = "dips at step i",
built from per-level thresholds) are isomorphic; (C10) L(B_{j-1}) is
contained in L(B_j), and F_1 | ... | F_j = B_j as languages; pairwise
disjointness of the F_i follows by set algebra and is directly checked on
spot pairs; (C11) F_j is empty exactly when no a >= 0 has
2^(j-1) <= m^a < 2^j; (C12) each automaton agrees with a fresh orbit
simulation on an initial segment of the integers and on seeded random 63-bit
integers, and rejects non-canonical words; (C13) with g(j) the number of
classes c mod 2^j whose drift 2^j - m^(a_j) first becomes positive at j,
N(k) = 2^k - sum_{j<=k} g(j) 2^(k-j) equals N_3(k) for k <= 18 and N_5(k)
for k <= 12, N_m being L497/L498's survivor count. The minimal sizes are the
three listed tables. The g vectors of (3,+1) and (3,-1) coincide; h(j) (the
number of classes mod 2^j whose first dip content of any kind, ray or piece,
arrives at level j; content is threshold data and need not contain a class
member) equals g for b = +1 and equals 1 for every j <= 18 at (3,-1); the two
m = 3 size tables differ exactly at j in {7, 10, 12, 13, 16, 18}. Everything
is decided per fixed j; cross-j patterns are finite data within the horizon;
the only-at-Beatty-levels mechanism is attributed to L21 and not re-proved
(L21 is (3,+1) only; at m = 5 the reading is analogy). Conventions: for
b = -1 the accepted sets include finite-piece members n <= U(c) because the
per-class predicate (n >= L or n <= U) is what is encoded; n = 1 is in no F_j.
Scope: horizons are the statement boundary; witness integers are data; the
survivor tables enter C13 as exact values re-checked by the complement
identity.

## Attacks run

1. **Evidence rerun, both modes.** Quick: 25 checks, `ALL CHECKS PASS`,
   exit 0, about 0.2 s. Full (no `--quick`): 26 checks (the extra one is
   `|B_18|min = 645`), `ALL CHECKS PASS`, exit 0, 2.7 s user time on
   Python 3.13.12 (evidence states about 3.5 s). What it checks: per rig
   C9-C13 and the size table; DC1 (g equality, h = g at b = +1, h all ones
   at (3,-1), size-difference levels); three mutation legs. Outcome: as
   stated.

2. **Survivor tables from the definition (surface 1).** Route A (DP over
   parity words with m^(a_i) > 2^i for all i <= k) and route B (enumerate
   classes mod 2^k, simulate T on a representative, apply the same
   condition; Terras bijection check) agree with each other for
   (3,+1), (3,-1) to k = 18 and (5,+1) to k = 14, and with the evidence
   literals `PUBLISHED_N3` (all 18 entries) and `PUBLISHED_N5` (all 18
   entries, of which the claim uses 12). Route A also gives
   N_3(20) = 27,328, matching L21's statement value. Outcome: the literals
   are the true N_m values; C13 as a statement about L497/L498's N_m is
   true. See finding 2 for what the frozen subject itself warrants.

3. **Dip algebra re-derivation (surface 4).** On the class of c mod 2^j,
   T^j(n) = (m^a n + rho)/2^j and T^j(n) < n iff d n > rho with
   d = 2^j - m^a (d = 0 impossible for odd m, j >= 1). d > 0: n > rho/d,
   i.e. n >= floor(rho/d) + 1 -- when d divides rho the member n = rho/d
   does not dip, so `+1` is right (n = 1 in the class 1 mod 4 at (3,+1),
   d = 1, rho = 1, is exactly this boundary and is correctly excluded).
   d < 0: n < rho/d, nonempty on n >= 1 only when rho < 0; then
   n <= ceil(rho/d) - 1; the author's `-(rho // (-d)) - 1` equals this
   (ceil(x) = -floor(-x)), and my `(-rho - 1) // (-d)` is the same value by
   a different formula. b = +1 forces rho >= 0 (induction on the recurrence),
   so pieces exist only for b = -1; d > 0 with rho < 0 gives N <= 0 (every
   member dips), handled. Boundary audit by orbit simulation: for every
   class at every level <= 14 and 8,000 sampled classes per level 15-18, the
   members nearest each threshold (one class step on either side) and the
   three smallest members were simulated directly -- 0 mismatches on all
   three rigs. Outcome: no defect.

4. **Automaton semantics re-derivation (surface 2).** With n = c + 2^j v,
   n >= L iff v >= lo = ceil((L - c)/2^j) and n <= U iff
   v <= up = floor((U - c)/2^j) (exactly `-((c - L) // 2^j)` and
   `(U - c) // 2^j`). Reading the next bit t of v, v = t + 2v', gives
   v' >= ceil((lo - t)/2) = (lo - t + 1) // 2 and v' <= (up - t) // 2, as
   coded. The pairs shrink strictly while lo >= 2 or up >= 1; the two
   non-shrinking situations (lo = 1 with no piece: "v' >= 1 still needed";
   up = 0 with no ray: "v' must be 0") are self-loop states seeded by hand
   (WAIT, Z0/Z1) and are correct (WAIT accepts exactly the suffixes ending in
   1, Z accepts only the empty suffix when the last letter was 1). Leaf
   acceptance (word of exactly j letters, v = 0) requires last letter 1 and
   (lo <= 0 or up >= 0); the code's `lo == 0 -> A`, `lo None and up == 0 ->
   Z`, and `acc = last and up is not None` for lo >= 2 implement this.
   Interior nodes (n < 2^j) accept iff top bit 1 and n satisfies its own
   class row, which is n's class mod 2^j since n < 2^j. Empty word rejected
   at the root. Outcome: construction proved correct; see attack 5 for the
   machine confirmation.

5. **Independent reconstruction by a structurally different route
   (surfaces 2, 3, 5, 6, 7).** `indep_dfa.py` builds every F_j with: class
   data (a, rho) read off an orbit simulation of a representative
   (rho = 2^i T^i(n) - m^a n) rather than the author's parity-lift
   recurrence; thresholds on the full integer n; a suffix automaton that
   compares n against each threshold bit by bit with a 3-way comparison
   register (no division of the high part); the level predicate as the
   boolean formula E_j and not (E_1 or ... or E_{j-1}) over these
   comparators (no min-N/max-U folding); interior acceptance by direct
   sigma simulation; Hopcroft splitter minimization (author: Moore
   refinement); isomorphism by canonical BFS form. Results at full horizons:
   - |F_j|min: (3,+1) 4, 5, 1, 7, 10, 1, 15, 22, 1, 34, 1, 67, 109, 1, 198,
     325, 1, 567; (3,-1) 4, 5, 1, 7, 10, 1, 13, 22, 1, 37, 1, 68, 110, 1,
     198, 328, 1, 568; (5,+1) 4, 1, 6, 1, 11, 1, 20, 1, 1, 49, 1, 102 --
     identical to the statement's tables (dead state counted; 1-state
     automata exactly at the empty levels).
   - Language equality (symmetric-difference product emptiness) and
     canonical-form isomorphism with the author's route-1 automata at all
     48 levels; `c9_route2.py`: the same against the author's route-2
     automata at all 48 levels (closes C9 with an external reference).
   - C11: empty levels (3,+1) and (3,-1): {3, 6, 9, 11, 14, 17}; (5,+1):
     {2, 4, 6, 8, 9, 11}; Beatty levels from powers of m: {1, 2, 4, 5, 7,
     8, 10, 12, 13, 15, 16, 18} and {1, 3, 5, 7, 10, 12}; "empty iff off
     the staircase" holds at every level on every rig.
   - C10: all 153 pairs (m = 3) and 66 pairs (m = 5) product-checked
     disjoint, not only spot pairs; the union of my F_1..F_K minimized has
     645 states at (3,+1) (the evidence's `|B_18|min = 645` line), 647 at
     (3,-1), 109 at (5,+1).
   - g: (3,+1) = (3,-1) = 1, 1, 0, 1, 2, 0, 3, 7, 0, 12, 0, 30, 85, 0,
     173, 476, 0, 961; (5,+1) = 1, 0, 1, 0, 2, 0, 5, 0, 0, 14, 0, 56.
     N(k) from g reproduces N_3(1..18) and N_5(1..12) from attack 2.
     h = g at (3,+1) and (5,+1); h = all ones at (3,-1). Size-difference
     levels (7, 10, 12, 13, 16, 18).
   - Oracle: exhaustive n < 65,536 on all 18 levels for both m = 3 rigs and
     n < 4,096 on all 12 levels for (5,+1), against both my and the author's
     automata, 0 mismatches; targeted probes at every threshold boundary of
     every class at levels <= 12 (2,000 sampled classes per level above),
     the three smallest members, and one 60-bit and one 200-bit random
     member per class -- 100,950 + 100,950 + 40,950 = 242,850 tests with
     sigma computed by my own simulation, 0 mismatches on either automaton
     family. Canonicity: 0 violations (empty word, 300 padded words per
     level, both families). n = 1 rejected everywhere (inside the
     exhaustive range).
   Outcome: every machine fact in the statement is reproduced by an
   independent route; no defect.

6. **C10 set algebra (surface 5).** F_i = B_i minus B_{i-1} is contained in
   B_i; C10a per adjacent pair gives B_i contained in B_{j-1} for i < j by
   transitivity; F_j is disjoint from B_{j-1} by construction; hence the
   F_i are pairwise disjoint. Running union: induction with
   B_{j-1} | (B_j minus B_{j-1}) = B_j needs only C10a. C10a is also
   provable from the fold (minn only decreases, maxu only increases along
   the sweep); the proof's "machine fact" label is accurate but weaker than
   needed. Outcome: valid derivation; the "spot pairs" wording is imprecise
   (finding 5).

7. **C11 beyond L21 (surface 6).** L21 (ii) is a class-level statement
   (drift first turns positive only at Beatty levels). F_j empty is an
   integer-level statement: it also needs that no member of a class already
   drift-positive at an earlier level has its first dip at j, and (for
   b = -1) that fresh pieces at non-Beatty levels contain no members.
   `c11_mechanism.py` shows this content is real: at non-Beatty levels the
   level-j ray threshold lies strictly below the parent's folded threshold
   for 1, 3, 11, 31, 210, 1,788 classes at (3,+1) levels 3, 6, 9, 11, 14, 17
   (widest gap 23), and for 1, 9, 53, 171, 1,310, 10,026 classes at (3,-1)
   (widest gap 50), yet no class member lands in any gap (gaps are far
   smaller than the class spacing 2^j in range). At (3,-1) the single fresh
   piece at each non-Beatty level is memberless (classes 5 mod 8 with U = 4,
   33 mod 64 with U = 1, 257, 1,025, 8,193, 65,537 with U = 1). Outcome: C11
   is true in range as a machine fact; the proof's mechanism paragraph
   explains only the class layer (finding 3).

8. **DC1 (surface 7).** g depends only on (a_j) hence only on the parity
   prefix, and prefixes of length j are in bijection with classes mod 2^j
   for either sign (the bijection itself moves with b, the count does not);
   recomputed and equal. h at (3,-1) recomputed = all ones under the
   reading "a piece is content when U >= 1". Under the alternative reading
   that any bound from the algebra (including the vacuous U = 0 bound of the
   class of n = 1) is content, h would be (2, 0, 0, ..., 0). Outcome:
   finding 4.

9. **C12 certification (surface 8) and planted controls.** The random
   sample is seeded (`random.Random(20260723)`), so C12 is a fixed finite
   test set: 65,536/16,384/16,384 exhaustive plus 2,000 fixed 63-bit
   integers per level. Since 2^16 < 2^17, the exhaustive leg never reaches
   the suffix automaton at levels 17-18 of (3,+1) (levels 15-18 of (3,-1)),
   and 2,000 samples over 2^18 classes touch a given class with probability
   below 1%. Planted controls on copies of the author's evidence, run with
   the verbatim full rerun line:
   - M1 (ray threshold `floor(rho/d)` instead of `+1`): caught (C11, C12,
     sizes fail).
   - M3 (piece bound off by one): caught ((3,-1) C11, C12, sizes, DC1 fail).
   - M2 (`floor` for `ceil` in the high-part lower bound), M5 (merge-to-all
     with a one-value gap), M8 ("v' must be 0" treated as "all"), M10
     (threshold shift on one arbitrary level-18 class): all 26 checks pass.
     `compare_mutant.py` shows each of these leaves every F_j language
     identical to the pristine one in range (the mutated code paths are not
     exercised within the horizons: e.g. `lo >= 2` never occurs), so these
     are dead mutations, not harness misses.
   - M10b (first fresh level-18 ray at (3,+1) pushed past one member, in
     the shared sweep so both routes see it): live -- F_18 differs at
     n = 131,311 and its minimal size becomes 573 -- and caught only by the
     size-table check (`|F_j|min equals the claim table`) and the
     `|B_18|min = 645` line; C9, C10, C11, C13 and the (3,+1) C12 oracle
     all pass. Outcome: finding 1.

10. **Statement edge cases and conventions.** Empty word, trailing zeros,
    n = 1, the 1-state convention, dead-state counting, minimal bit length
    versus minimal integer, piece members for b = -1, sigma undefined for
    n = 1 on all rigs (1 -> 2 -> 1 at (3,+1); fixed point at (3,-1);
    1 -> 3 -> 8 -> 4 -> 2 -> 1 at (5,+1)): all consistent with the
    automata and the oracle. K = 12 for (5,+1) and the 12-entry table
    match; `PUBLISHED_N5` has 18 entries of which only 12 are consumed, as
    the statement says. Outcome: no defect.

11. **Reproducibility notes as claims.** Rerun lines run as stated; check
    counts 25/26; timings 0.2 s / 2.7 s against stated 0.2 s / 3.5 s;
    the index's "three mutation-falsifiability legs" exist but one is
    vacuous (finding 6); the docstring's "|B_j|min tails" is one value
    (|B_18| at (3,+1)).

## Findings

1. **Oracle coverage at the top levels is thin; the size table is the only
   live detector there, and it is circular as certification.** Severity:
   low. Load-bearing: no. The statement's machine facts are true (attack 5
   reproduces them externally), but within the frozen subject the semantic
   certification of levels whose suffix automata lie beyond the exhaustive
   range (j >= 17 at (3,+1), j >= 15 at (3,-1)) rests on the construction
   proof plus a sparse fixed sample; the planted M10b control shows a live
   single-class error at level 18 passes C9-C13 and is caught only because
   the recorded size table was produced by the unmutated code. The proof's
   sentence "the oracle checks certify the semantics of exactly the object
   whose state count the statement records" overstates what C12 certifies.
   Suggested repair: add boundary probes per class (as in attack 5) or raise
   the exhaustive bound above 2^K for each rig.

2. **C13's table values are evidence literals, not premise content.**
   Severity: low. Load-bearing: no. Neither L497's nor L498's statement
   field lists N_3(1..18) or N_5(1..12); the values enter the subject only
   as `PUBLISHED_N3`/`PUBLISHED_N5` in `main.py`, and the program never
   recomputes N_m from the survival definition it cites. I recomputed them
   by two routes and they are correct (attack 2), so the clause is true; but
   as the frozen subject stands, C13 checks the complement identity against
   an unverified literal, which is a tautology for a correctly computed g.
   Suggested repair: compute N_m(k) inside the evidence from L497's
   definition (a ten-line DP) and compare, then the literals become a
   cross-check rather than the anchor.

3. **The proof's C11 mechanism paragraph explains the class layer only.**
   Severity: low. Load-bearing: no (the statement makes C11 a per-level
   machine fact and labels the mechanism "cited, not re-proved"). L21 (ii)
   says drift first turns positive only at Beatty levels; F_j empty at a
   non-Beatty level additionally requires that members of earlier
   drift-positive classes do not first dip at j although their level-j ray
   threshold lies below the parent's folded threshold in thousands of
   classes (attack 7), and at (3,-1) that the fresh piece at each such
   level is memberless. Neither is L21's statement, and at (3,-1) L21 does
   not apply at all. The proof should say that the integer-level emptiness
   is decided by machine and that the cited mechanism covers only why no
   fresh drift class appears.

4. **h's treatment of vacuous bounds is implicit.** Severity: low.
   Load-bearing: for the single sentence "h ... is 1 at every level
   j <= 18 for (3,-1)" only. The evidence records a piece only when
   U >= 1; a class with d < 0, rho < 0 and U = 0 (the class of n = 1 at
   (3,-1) at every level, whose bound is n <= 0) is treated as having no
   content. Under the reading that any bound produced by the algebra is
   "threshold data", h at (3,-1) would be (2, 0, 0, ..., 0) and the
   sentence would be false. I judge the intended reading (content = a dip
   predicate that some positive integer can satisfy; the Conventions
   paragraph speaks of "finite-piece members n <= U(c)") to be the natural
   one, under which the sentence is true, so this is an ambiguity, not a
   refutation. Suggested repair: say "a piece with U >= 1" in the
   parenthetical.

5. **C10's spot-pair set is described imprecisely.** Severity: low.
   Load-bearing: no (disjointness is derived by set algebra, and I checked
   all pairs directly). The statement says pairs "i < j <= min(K, 10) and
   (j, K)"; the code checks (i, K) only for i in {1, ..., 10, K - 1}, so at
   K = 18 the pairs (11..16, 18) and all pairs inside 11..17 are not
   product-checked. "(j, K)" reads as all j < K.

6. **The third mutation leg is tautological.** Severity: low.
   Load-bearing: no. `toggled = set(beatty) ^ {kb}` followed by
   `toggled != set(beatty)` can never fail and never consults the machine
   emptiness decisions, despite its name "a toggled staircase disagrees with
   the machine emptiness pattern". The second leg (g perturbed by one) also
   cannot fail once C13 has passed. Only the first leg (nulling a fresh ray
   class breaks the two-route isomorphism) is a real sensitivity check.
   This is the checklist's "harness leg with no failing input" pattern; it
   affects the evidence index's "three mutation-falsifiability legs"
   sentence, not the mathematics.

7. **C9's "independent constructions" share most of the pipeline.**
   Severity: low. Load-bearing: no. Route 1 and route 2 share the sweep
   (all thresholds), `build_level_dfa`, `HighPartStates`, and the minimizer;
   they differ only in folding (min/max) versus union. C9 therefore
   cross-checks the fold algebra, not "the whole pipeline" as the proof
   says. The isomorphism itself is true (attack 5 and `c9_route2.py`).

No finding is load-bearing against the frozen statement; no counterexample
to any clause was found.

## (b) Checklist verdicts

Canonical failure modes:

- "almost all" upgraded to "all": not present -- every clause is a finite
  exact decision or an explicitly finite table.
- induction presupposing termination: not present -- the only induction is
  T^j(n) = (m^{a_j} n + rho_j)/2^j over finitely many steps.
- probabilistic or averaging heuristics presented as proofs: not present --
  the random samples are described as agreement checks, not proofs; see
  finding 1 for how much they certify.
- circular use of a statement equivalent to the claim: not present in the
  proof. Circularity exists only in the evidence's self-certification (size
  table produced by the same code it checks; C13 anchored to literals) --
  findings 1 and 2, non-load-bearing.
- exceptional sets dropped from density arguments: not applicable.
- finite verification cited as more than base-case coverage: pass -- the
  statement bounds every clause by the horizon and labels cross-j patterns
  finite data; the L21 attribution is a mechanism reading, and finding 3
  notes it covers less than the machine fact.
- convergence of a relaxed or averaged system standing in for the actual
  objects: not applicable.

Named patterns:

- Model-class transport instead of entailment: not applicable.
- Uniformity over an infinite family from finitely many instances: pass --
  "no uniform-in-j claim is made" is explicit and honored.
- Extremal claims audited in the claim's own units: pass -- |F_j|min was
  recomputed as the state count of an independently minimized complete DFA
  at every level (attack 5), not inferred from neighboring quantities.
- Consequence sentences are claim surfaces: checked separately --
  "pairwise disjointness follows by set algebra" (attack 6, valid, and all
  pairs machine-checked); "the partition ... means every integer dipping
  within K steps has a unique exact stopping level" (follows from C10 and
  the oracle-confirmed semantics of B_K); "n = 1 is accepted by no F_j"
  (checked); "|F_j|min differs ... at exactly j in {7, 10, 12, 13, 16, 18}"
  (recomputed); "h ... is 1 at every level" (recomputed; finding 4 on its
  reading).
- Carry hypotheses actually used by a quantified argument: not applicable
  (no infinite-family quantification).
- A composition inherits its unproved premises: pass -- L21 is cited for
  attribution only; L497/L498 are consumed as the definition of N_m, which
  is well-defined without their bounds; the survivor table values are not
  premise content (finding 2) and were verified here.
- Reproducibility notes are claims: rerun lines, exit codes, check counts
  and timings verified (attack 1); "three mutation-falsifiability legs"
  exist but one is vacuous (finding 6).
- Verifier quotations are claims: outside the reviewer's subject (card
  standing text excluded); for the grader.
- Verdict words spelled in full: honored in this report.
- Certified-bracket functions fail loudly: pass -- `sigma_oracle` returns
  `None` on cap exhaustion and every use compares `== k` with the cap set to
  the level or the horizon, so a cap artifact cannot masquerade as a dip.
- A harness leg with no failing input is decoration: fails on the third
  mutation leg and, weakly, the second (finding 6); all C9-C13 and size
  legs have failing inputs (M1, M3, M10b demonstrate).
- A gate that reads caches instead of re-running is defective: pass -- the
  evidence rebuilds every automaton and recomputes every table on each run;
  there is no cached summary.
- Collatz-specific, 2-adic conjugacy misuse: not present -- all objects are
  integers n >= 1 and finite words; the parity-prefix/residue-class
  bijection is used only at finite depth j.

Neighboring disciplines: no statistical inference is drawn from the seeded
samples (they are agreement checks, correlated or not); coverage of each
computational check against its actual reach is stated in attack 9 and
finding 1.

## (c) Weakest steps, re-derived

1. **Threshold boundaries.** dn > rho with d = 2^j - m^a. For d > 0 the
   least integer solution is floor(rho/d) + 1 -- when d | rho the member
   n = rho/d has T^j(n) = n exactly and must be excluded, which is what the
   `+1` does; the n = 1, class 1 mod 4, (3,+1) case (d = 1, rho = 1) is this
   boundary and is correctly excluded. For d < 0, rho < 0: n < rho/d = |rho|/|d|,
   greatest solution ceil(|rho|/|d|) - 1 = (|rho| - 1) // |d|; when |d|
   divides |rho| the member n = |rho|/|d| has T^j(n) = n and is excluded.
   Confirmed by direct simulation at every boundary (attack 3).

2. **High-part comparator.** n = c + 2^j v; v >= lo, v <= up with lo, up by
   exact ceiling/floor division; reading bit t: v = t + 2v', so
   v' >= ceil((lo - t)/2), v' <= floor((up - t)/2); strict shrinking except
   at lo = 1 (no piece) and up = 0 (no ray), which are the two hand-seeded
   self-loop states, both correct. Confirmed by a construction that avoids
   division altogether (bitwise 3-way comparison on the full n) and is
   language-equal at all 48 levels (attack 5).

3. **C13's identity.** Survival at i (L497: m^{a_i} > 2^i) is the negation
   of drift-positive at i (m^{a_i} < 2^i), equality being impossible for
   odd m and i >= 1; a class mod 2^k is never-dipped in drift iff no prefix
   level j <= k is its first drift-positive level; each of the g(j) fresh
   classes mod 2^j has exactly 2^(k-j) extensions mod 2^k; hence
   N_m(k) = 2^k - sum_j g(j) 2^(k-j). The identity is exact; its evidential
   weight depends on g being right (independently recomputed) and on the
   table literals being the true N_m (independently recomputed, finding 2).

## (d) Strongest attack

The strongest attack was the full independent reconstruction of all 48
automata by a structurally different route (attack 5) combined with the
planted M10b control (attack 9). M10b showed that the author's harness
cannot see a live level-18 error except through its own size table, so the
top levels of the statement stood or fell on my external reconstruction.
That reconstruction -- different class-data derivation, different threshold
formula for pieces, division-free bitwise comparators on the full integer,
no folding, different minimizer -- produced exactly the statement's three
size tables, exactly the statement's emptiness pattern, language-equal
minimal automata at every level against both of the author's routes, and
242,850 boundary and large-integer probes with zero disagreement against my
own orbit simulation. The attack failed to find any level, class, or
integer on which the frozen statement is wrong. The second-strongest attack,
reading h under the alternative U = 0 convention, produced a different
vector but not a refutation, because the natural reading of "dip content"
excludes the vacuous bound n <= 0 (finding 4).

## (e) Dependencies

Standing rows read from `standing_rows.md` as of 2026-09-18:

- L21 fixed level obstruction -- proved, tier 1, no stale mark. Consumed as
  attribution of the class-level Beatty mechanism only ("cited, not
  re-proved"); L21 (i) and (iii) not consumed; the proof does not rely on
  L21 for any decided clause. Not load-bearing.
- L497 m3 survival growth floor -- proved, tier 1, no stale mark. Consumed
  as the definition of N_m(k) (survivor words / never-dipped classes by the
  Terras bijection); its bounds (i)-(iv) not consumed. The definition is
  well-defined without any unproved assertion. Not load-bearing beyond the
  definition.
- L498 m3 survival upper bound -- proved, tier 1, no stale mark. Consumed
  as the same definition for N_3; bounds not consumed.

Undeclared proof-cited claims: none (the proof cites only L21). The
survivor table values are not stated by any premise (finding 2); they were
verified here from the definition. The live ledger at verdict filing is
outside my read set; this reading is the frozen one and the grader should
confirm it against the live ledger.

## Verdict

**refutation-failed.** Every clause of the frozen L496 statement field --
regularity, the three size tables, C9, C10, C11, C12, C13, the g and h
vectors, and the size-difference levels -- was reproduced by an independent
route or re-derived, with no counterexample. The seven findings concern
evidence coverage, proof exposition, and statement precision; none defeats
a clause, and the only one that touches a clause's truth (finding 4) does
so under a reading the Conventions paragraph does not support.

## Limitations

- I did not open the L496 card, so I cannot check the card's own Standing,
  Status or History text, and I read the scope sentences only as the
  extraction's marked excerpt.
- The live ledger was not read; dependency standing is the frozen reading
  from `standing_rows.md`.
- I did not diff the extraction against the worktree's copies of the
  subject files (that would have meant opening card paths outside the
  allowed folder); I rely on the preparer's statement that the extraction
  was taken from the tree as it stood on 2026-09-18 and confirmed only
  that the worktree held that state and was clean.
- My exhaustive oracle ran to n < 65,536 for m = 3 and n < 4,096 for
  m = 5 (the author's own leg reaches 16,384 there); large-integer coverage
  comes from the targeted boundary probes, which sample 2,000 classes per
  level above level 12 rather than all classes.
- The threshold boundary audit sampled 8,000 classes per level at levels
  15-18 rather than all classes.
- I did not review whether the recorded witness integers `WITNESSES_M3B1`
  are the intended data beyond the evidence's own bit-length and sigma
  checks; the scope sentence excludes them from the statement.
- L21 (ii)'s truth was not re-examined; it is not load-bearing here.

## Independence

- Fresh context: this session received only the assignment text, the
  extraction folder, the two law pages and the `tools/` package as read
  set; no author narrative, sibling verdict, prior review or grade was
  read.
- Material actually read: listed in the Subject block, and nothing else;
  no tree search was run; the only worktree commands outside reading those
  files were `git rev-parse HEAD` and `git status --short` (clean).
- The frozen subject stayed unchanged for this review: the worktree
  held the repository as it stood on 2026-09-18 and the extraction
  files were read as supplied.
- No messages were exchanged with any agent or person during the review;
  no delegation; no excluded communication or search exposure occurred.
- The reviewer is not the author of any subject file and had no prior
  context on L496.
- Reviewer identification: role and model only (fresh-context session,
  Claude Fable 5.1).
