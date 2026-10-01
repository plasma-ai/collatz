---
name: theory/g2_divergence/b1/L10_parity_words_above_floor/evidence/verify/refutation_review_a9fa24a6a/report
title: L10 (parity words above the floor) — refutation-charge whole-claim review
desc: |
  Refutation-charge whole-claim review of L10 at revision a9fa24a6a by a
  fresh-context session (Claude Fable 5.1): seventeen exact-arithmetic
  attacks on the substitution bridge, the one-class realization law and
  its modulus, Cap 2's integer pin and real-W falsifier, the drift
  identity, the finite-k window on 400017 (orbit segment, floor) pairs,
  the cyclic no-11 bound and the pinning constant, with the author
  evidence rerun and nine planted controls; verdict refutation-failed,
  L9 read at tier 0.
tags: []
sources: []
created: 2026-09-18T04:13:00Z
updated: 2026-09-18T04:13:00Z
---

# L10 (parity words above the floor) — refutation-charge whole-claim review

***

**Verdict: refutation-failed.** No real defect in the frozen statement or its
proof survived the attacks below. Dependency standing: the one cited premise,
L9, is author-recorded (tier 0) at the subject revision; see part (e).

## Subject

- Reviewer: fresh-context session, Claude Fable 5.1.
- Frozen subject revision: `a9fa24a6a` (`a9fa24a6a4db77c155acdac8bdca4b0df2d4e4dc`),
  read-only checkout. `git rev-parse HEAD` returned that commit;
  `git diff a9fa24a6a HEAD -- <subject paths>` was empty and `git status --short`
  was clean on every path read, before and after the review.
- Claim: `collatz/theory/g2_divergence/b1/L10_parity_words_above_floor/_index.md`,
  frontmatter `statement:` field (clauses (a), (a'), (b), (c), (d) and the
  bracketed convention line), `status: proved`, `tier: 0`, `depends_on: [L9]`.
- Proof: `collatz/theory/g2_divergence/b1/L10_parity_words_above_floor/_proof.md`
  (whole page).
- Author evidence:
  `collatz/theory/g2_divergence/b1/L10_parity_words_above_floor/evidence/_index.md`
  and `.../evidence/main.py` (whole files; `main.py` executed with `--quick` and
  with no flag).
- Premise: `collatz/theory/g2_divergence/b1/L9_bad_set_structure/_index.md`,
  frontmatter `statement:` field and the `id`, `status`, `tier`, `depends_on`
  keys only (extracted with `awk`; the body was not read).
- Standing: `collatz/standing.md` (header and rows L9, L10);
  `collatz/lemmas.md` (header row and the non-statement columns of rows L9,
  L10, to check for a stale mark; none).
- Law: `wiki/verification.md` (whole page); `wiki/anatomy.md` (section
  headings and the `## Tiers` section).
- Tool definitions the evidence imports, read to audit the program and nothing
  else in `tools/`: `collatz_c`, `c_step` (`tools/core/maps.py`),
  `orbit_until` (`tools/core/orbits.py`), `parity_word`, `class_word`
  (`tools/core/words.py`), `Checker`, `evidence_parser`
  (`tools/core/harness.py`).
- Not read: research pages; roadmaps other than the L10 card's own Roadmap
  section (see Independence); other reviews or grades; any `evidence/verify/`
  folder of any claim; L9's body, proof or evidence; the cards L11, L82, L118,
  L199, L543 and the library cards the L10 body links; Lean sources; the git
  history of the card beyond `git log -1` dates.
- Exact scope and convention. C is the charter map, T the shortcut map; parity
  words are C-orbit words on Z_{>=1}; a(k), e(k), D(k) with exact real
  logarithms; B, B_div and V = 2^68 are L9's objects; map C, with the T bridge
  in (a)/(a') and the Terras parity bijection consumed in (a') as a literature
  input.
- Independent reasoning: parts (c) and (d) below and the attack table.
  Independent code (no import from the repository's `tools` package, exact
  integer/Fraction arithmetic, one 60-digit `Decimal` margin evaluation):
  `collatz/theory/g2_divergence/b1/L10_parity_words_above_floor/evidence/verify/refutation_review_a9fa24a6a/attacks.py`
  (`python3 attacks.py`, stdlib only, about 18 s, prints 17 `[ok]`/`[FAIL]`
  lines and a summary). Planted-control mutants of the author evidence,
  `work/m1_spans_t.py` through `work/m9_map.py` (`diff work/main_orig.py
  work/mX.py` shows each one-line plant), run with
  `<worktree>/.venv/bin/python work/mX.py --quick`. This is scratch, not a
  durable leg; the report carries the mathematics.

## Independence

- Fresh context: this session was given only the assignment text and read
  only the paths listed above. It had no part in authoring L10, L9, or their
  evidence, and did not build on L10 before this review.
- No messages were sent or received apart from the assignment; no work was
  delegated; nothing under the worktree or the main checkout was created,
  edited or deleted.
- Exposure disclosure. The card `_index.md` was printed as a whole file, so the
  body sections after the statement (Significance, Statement repairs, Boundary
  conditions, Pressure remark, Cross-area alias, Cousin calibration, How to
  verify, Dependency roles, Area frame, Standing, Roadmap) were in view. The
  assignment excluded the Standing prose beyond the statement and its
  conventions, and roadmaps. The Standing paragraph describes an earlier
  fresh-context review with no retained record, naming its attack areas in one
  sentence (finite-k window on orbit segments, tight Cap-2 packings,
  realization stress past the evidence's word length, the properness
  mechanism) and one repaired precision finding; the Roadmap section says tier
  1 needs a retained record. No mathematical content beyond the statement and
  proof reached me from those sections, and no verdict or grade of another
  reviewer was read. The attacks below were chosen from the statement and
  proof; where they overlap in area with that sentence (A2, A5, A7) the overlap
  is noted so the grader can weigh it. No other excluded material was read and
  no broad search of the tree was made (`grep` was confined to the ledger rows
  and to locating the seven imported tool definitions).
- Frozen subject unchanged: the commit resolves, the paths read are the paths
  named, and `git diff a9fa24a6a HEAD` on them is empty.

## (a) Restatement

Conventions. C(n) = n/2 (n even), 3n + 1 (n odd); T(n) = n/2 (n even),
(3n + 1)/2 (n odd). For a C-orbit n_0, n_1, ... in Z_{>=1}, w_j = n_j mod 2;
a(k) counts the ones among w_0..w_{k-1}, e(k) = k - a(k), and
D(k) = a(k) log 3 - e(k) log 2. B is the set of positive integers whose C-orbit
never reaches 1; B_div its members with pairwise distinct orbit values; V = 2^68.

(a) Every C-orbit word on Z_{>=1} avoids the factor 11. The C-word of n equals
s(T-word of n) for the substitution s: 1 -> 10, 0 -> 0, and s is a bijection
from all infinite 0-1 words onto all infinite 11-free words, as a statement
about symbol sequences only. Realized infinite C-words form a proper subset of
the 11-free words; no infinite word is claimed realizable.

(a') For a finite 11-free word w of length l with a ones, put t = l - a if w
ends in 0 and t = l - a + 1 if w ends in 1. The positive integers whose first l
C-parities spell w are exactly one residue class mod 2^t; hence infinitely
many, of relative density 2^{-t}.

(b) For every k >= 0, in Q: n_k = n_0 3^{a(k)} 2^{-e(k)} prod_{j<k, w_j=1}
(1 + 1/(3 n_j)); so log n_k = log n_0 + D(k) + E(k), where E(k) is the sum of
log(1 + 1/(3 n_j)) over odd steps j < k, E(k) >= 0, and E(k) > 0 when
a(k) >= 1. Cap 1: if every odd-step value n_j (j < k) exceeds a real W > 0 then
E(k) <= a(k) log(1 + 1/(3W)) <= a(k)/(3W). Cap 2: if W is a positive INTEGER
and the odd-step values (j < k) are pairwise distinct integers > W then
E(k) <= sum_{i=1}^{a(k)} log(1 + 1/(3(W + i))) <= (1/3) log(1 + a(k)/W); the
integrality of W is part of the statement, and for real W the first bound is
false (witness in the proof).

(c) If n_j > V for all 0 <= j <= k and k >= 1 (which every B-orbit satisfies
for every k >= 1), then a(k)/k > [log 2 + (1/k) log(V/n_0)] / [log 6 + 1/(3V)];
hence on every B-orbit liminf a(k)/k >= log 2/(log 6 + 1/(3V)). On B_div orbits
liminf a(k)/k >= log 2/log 6, limsup a(k)/k <= 1/2, and limsup D(k) = +infinity.

(d) A C-cycle not containing 1, with a odd and e even values, p = a + e, has
a >= 1, e >= 1, 2^e = 3^a prod_{odd v} (1 + 1/(3v)) > 3^a, hence
a/p < log 2/log 6. If every cycle value exceeds an integer W >= 1 (W = V for
B-cycles, by L9(b)), then 0 < log 2/log 6 - a/p = (e log 2 - a log 3)/(p log 6)
<= (a/p)/(3W log 6) <= 1/(6W log 6), which is < 2^{-70} at W = 2^68. So
nontrivial-cycle densities lie in [log 2/log 6 - 2^{-70}, log 2/log 6) while
B_div words have liminf density at or above log 2/log 6.

## Attacks run

| # | Attack | What it did | Outcome |
| --- | --- | --- | --- |
| A1 | Terras bijection, independent | For t <= 16, first t T-parities of n = 1..2^t pairwise distinct (fresh code). Also re-proved by induction (part c) | no defect |
| A2 | (a') exhaustive realization | For every 11-free w, l <= 14, computed all n <= 8 * 2^{t(w)} whose length-l C-prefix is w by direct C-iteration: nonempty, all congruent mod 2^t, exactly 8 of them (so nothing outside the class); every realized prefix is 11-free and every 11-free word is realized | no defect |
| A2b | (a') sharpness of t | For l <= 10, the realizer set is one class mod 2^t and shifting a realizer by 2^{t-1} leaves it (the class is not a union of two classes mod 2^{t+1}, nor a class mod 2^{t-1}) | no defect |
| A3 | (a) bridge | C-word(n) == s(T-word(n)) on 60-T-step prefixes, n <= 100000 (fresh code) | no defect |
| A3b | (a) no-11 | Whole C-orbits to 1, n <= 100000 | no defect |
| A4 | (a) properness mechanism | The all-ones T-word of width t is realized by exactly the class -1 mod 2^t (t <= 16); 2^t - 1 has T-word 1^t 0 | no defect |
| A5 | (b) Cap 2 adversarial packings | Exact Q: for W in 1..24 and a in 1..5, every a-subset of odd integers in (W, W + 2a + 8] satisfies the display and [prod(1 + 1/(3(W+i)))]^3 <= 1 + a/W. Max ratio true/display = 1 (attained at a = 1, m_1 = W + 1: the display is sharp there) | no defect |
| A5b | (b) real-W falsifier | 1/51 > 2/105 exactly; the family W = j + 1/2 with the single value j + 1 (odd) violates the display for all 29 odd j + 1 with j < 60 | witness confirmed; statement's "false for real W" holds |
| A5c | (b) Cap 1 | Exact product form on whole orbits, odd n_0 < 5000, tight integer floor | no defect |
| A6 | (b) identity | Exact in Q at every step of every orbit, n_0 <= 3000 | no defect |
| A7 | (c) finite-k window | 400017 (segment, floor) pairs, n_0 <= 2000, every k >= 1 along the orbit, with the tight floor V' = min_{j<=k} n_j - 1 and fixed floors 1, 16, 256, 4096 when the hypothesis holds; exact sufficient check 6^a (1 + a/(3V')) n_0 > 2^k V' and a 60-digit margin. Min margin 7.2e-4 > 0 | no defect |
| A7b | (c) upper bound | a <= ceil(l/2) on every 11-free word, l <= 14 | no defect |
| A8 | (d) cyclic no-11 | Enumeration p <= 18: cyclic max ones = floor(p/2), linear max = ceil(p/2) (so the cyclic clause is load-bearing exactly as the proof says) | no defect |
| A8b | (d) periodic identity | Exact on (1, 4, 2); reversed sign on the 3n - 1 cycles through 1, 5, 17 | no defect |
| A8c | (d) numeric pin | 6 log 6 > 4 via 6^6 = 46656 > 81 = 3^4 >= e^4; hence 1/(6W log 6) < 2^{-70} at W = 2^68 | no defect |
| A8d | (d) middle equality | log 2/log 6 - a/p = (e log 2 - a log 3)/(p log 6) as a coefficient identity in (log 2, log 3) | no defect |
| A9 | margin certificates | 8 > 6, 8 < 10, e < 3 by series with tail | no defect |
| E0 | author evidence rerun | `main.py --quick`: 11 checks, exit 0, 0.18 s; `main.py`: 11 checks, exit 0, 0.55 s; `--help` exit 0 | matches the card and `evidence/_index.md` |
| M1 | plant: t = l - a always | legs 2b and 3 FAIL, exit 1 | teeth |
| M2 | plant: decoder consumes one letter per 1 | legs 2b and 3 FAIL, exit 1 | teeth |
| M3 | plant: falsifier display uses W instead of W + 1 | leg 5b FAIL, exit 1 | teeth |
| M4 | plant: s(1) = 1 | legs 2 and 2b FAIL, exit 1 | teeth |
| M5 | plant: Terras table permuted (r ^ 1) | leg 3 FAIL, exit 1 | teeth |
| M6 | plant: members taken mod 2^{t-1} | leg 3 FAIL, exit 1 | teeth |
| M7 | control: neighbor-exclusion line removed | ALL PASS, exit 0 | redundant line (expected) |
| M8 | control: leg 5 Cap 2 packed at W + i - 1 | ALL PASS, exit 0 | leg 5's product check cannot see the integer pin; leg 5b (M3) carries it |
| M9 | plant: odd branch 3n + 3 | leg 1 FAIL, then AssertionError in leg 5, exit 1 | teeth (non-zero exit by crash) |

Re-derivations of every load-bearing proof step are in parts (c) and (d) and
the checklist; each step was found valid.

## (b) Checklist verdicts

Canonical failure modes:

- "almost all" upgraded to "all": no instance. (c) and (d) are statements about
  one orbit word's liminf/limsup and one cycle's density; no set-density step
  exists.
- Induction presupposing termination: no instance. The two inductions (Terras
  bijection over widths t; all-ones class -1 mod 2^t) are over t, not over
  orbit termination; termination is never assumed.
- Probabilistic or averaging heuristic as proof: no instance. The 1/3
  calibration is labelled heuristic in the proof and no proof step consumes it.
- Circular use of an equivalent statement: no instance. Nothing cited is
  equivalent to L10; L9 is used for facts about B, V and B_div only.
- Exceptional sets dropped from density arguments: inapplicable (no density
  argument over integer sets).
- Finite verification cited as more than base-case coverage: no instance. The
  verified range enters only as the floor V through L9(b) (B-orbit values
  exceed V); it is never used to conclude a property of all n. The evidence's
  finite ranges are presented as instance checks, not as coverage of the
  infinite clauses.
- Convergence of a relaxed or averaged system: no instance. The identity is
  exact in Q and the caps are termwise inequalities on the actual orbit.

Named patterns:

- Model-class transport instead of entailment: inapplicable (no axiom-system
  or certificate-class classification).
- Uniformity over an infinite family from finitely many instances: no
  instance. Every constant (log 2/log 6, 1/(3V), 2^{-70}, the caps) is an
  explicit expression in W, a(k), V; none is inferred from instances.
- Extremal claims in the claim's own units: pass. "PROPER subset" (a) is shown
  by the witness (10)^infinity via A4's mechanism; "false for real W" (b) is
  checked in exact rationals (1/51 vs 2/105, A5b); "< 2^{-70}" (d) is checked
  as 6 log 6 > 4 by integer certificate (A8c); "limsup D(k) = +infinity" is
  re-derived in (c) below.
- Consequence sentences are claim surfaces: attacked separately. "hence
  log n_k = log n_0 + D(k) + E(k)" (b): logarithm of the exact identity. "hence
  every B-orbit has liminf a(k)/k >= log 2/(log 6 + 1/(3V))" (c): the
  (1/k) log(V/n_0) term vanishes; consumes L9(b). "hence a/p < log 2/log 6"
  (d): equivalent to 3^a < 2^e, the strict inequality just proved.
  "Nontrivial-cycle densities are pinned in [...]" (d): the pinning chain with
  W = V, consuming L9(b)/(c) for every cycle value > V. "the two faces of B
  straddle the edge": conjunction of (c)'s B_div sentence and (d). None is
  stated stronger than what its display proves; the closed left end
  [log 2/log 6 - 2^{-70}, ...) is weaker than the strict chain, hence safe.
- Carry hypotheses actually used: pass. Cap 2 carries both integrality and
  pairwise distinctness; (c) carries n_j > V for all j <= k including j = k
  (n_k > V is used) and k >= 1 (division); (d) carries "every cycle value
  exceeds W" and the cyclic no-11 property (proof names it load-bearing; A8
  confirms the linear bound alone would allow a = (p + 1)/2).
- A composition inherits its unproved premises: recorded. The B-specific
  clauses inherit L9's author-recorded standing, and through L9(b) the
  literature floor (Barina 2020); see (e).
- Reproducibility notes are claims: rerun verbatim. `evidence/_index.md` says
  "exit 0 = green; --quick ~0.2 s, full ~1 s": observed exit 0, 0.18 s and
  0.55 s, 11 checks each. The card's "machine evidence green in quick and full
  modes" holds. One overstatement in `main.py`'s docstring: finding 3.
- Verifier quotations are claims: the statement field quotes no verifier. The
  Standing prose describes a prior review with no retained record and asserts
  no tier from it; that prose was excluded from my scope and was not verified.
- Verdict words in full: this report writes refutation-failed in full
  everywhere.
- Certified-bracket functions fail loudly: pass. The evidence has no bracket
  or enclosure routine; `orbit_until` returns `None` at its step cap and every
  leg treats `None` as failure (leg 1, 4) or asserts on it (leg 5).
- A harness leg with no failing input is decoration: pass with note. Mutants
  name a failing input for legs 1 (M9), 2 (M4), 2b (M1, M2, M4), 3 (M1, M2,
  M5, M6, M9), 5b (M3). Leg 5's Cap 2 product check has no failing input for
  the W + i versus W + i - 1 confusion (M8 passes); leg 5b is the leg that
  fails on it (M3). The neighbor-exclusion line in leg 3 is redundant (M7).
  Legs 6, 7 are integer certificates whose failing inputs are wrong constants.
- A gate that reads caches instead of re-running is defective: pass. `main.py`
  recomputes every orbit, word and product on each run and reads no stored
  summary; there is no separate gate.

Collatz-specific item:

- 2-adic conjugacy misuse: pass. The proof mentions Z_2 only to name the trap.
  The properness argument stays in integers: n == -1 mod 2^t for every t
  forces n + 1 = 0, impossible for a positive integer. No shift-space truth is
  transported to the integers; (a) explicitly denies infinite-word
  realization and (a') states only finite-prefix realization.

Neighbouring disciplines: no statistical inference occurs (correlated-sample
discipline inapplicable). Coverage matching: the finite checks are labelled as
instance checks; the infinite clauses ((c) limits, (d) for hypothetical
cycles) are carried by the proof, and the report re-derives them.

## (c) Weakest steps, re-derived

1. **Cap 2's packing and integral comparison.** Sort the a distinct odd-step
   values m_1 < ... < m_a. They are integers > W with W an integer, so
   m_1 >= W + 1 and m_i >= m_{i-1} + 1 >= W + i. Since x -> log(1 + 1/(3x)) is
   decreasing, log(1 + 1/(3 m_i)) <= log(1 + 1/(3(W + i))) termwise, giving the
   display. For the outer bound, log(1 + y) <= y gives each term
   <= 1/(3(W + i)), and 1/(W + i) <= integral over [W + i - 1, W + i] of dx/x
   because 1/x >= 1/(W + i) there; summing, sum_{i=1}^a 1/(W + i) <=
   log((W + a)/W). Divide by 3. If W is not an integer the first step fails:
   m_1 >= ceil(W + epsilon) may be < W + 1 (W = 33/2, m_1 = 17 < 35/2), and
   the display is then false, as the witness shows (1/51 > 2/105 since
   105 > 102). The integrality hypothesis in the statement is therefore
   necessary and sufficient for the packing step. A5 found the display sharp at
   a = 1, m_1 = W + 1 (ratio exactly 1), so no slack was overlooked.

2. **(a')'s t formula and the one-class law, including the trailing-1
   truncation.** The code {10, 0} is a prefix code (neither word is a prefix of
   the other), so s is injective on finite and infinite words and a
   left-to-right parse of any 11-free word succeeds (every 1 is followed by a
   0, or is the last letter). Parsing w yields u of length t = (number of
   complete or started blocks) = a + (l - 2a) = l - a when w ends in 0, and
   (a - 1) + (l - 2(a - 1) - 1) + 1 = l - a + 1 when w ends in 1. The length-l
   C-prefix of n equals w iff the first t T-parities of n equal u: "if" because
   the C-word is s(T-word) and s(u) begins with w (s(u) has length l or l + 1,
   the extra letter being the forced 0 after an odd value); "only if" because
   a prefix of s(T-word) parses to a prefix of the T-word. Terras bijection:
   the first T-parity is n mod 2; for n even, n mod 2^t -> n/2 mod 2^{t-1} is a
   bijection from the even classes mod 2^t onto all classes mod 2^{t-1}; for n
   odd, n mod 2^t -> (3n + 1)/2 mod 2^{t-1} likewise, since 3 is invertible mod
   2^t. By induction on t the map (n mod 2^t) -> (first t T-parities) is a
   bijection onto {0,1}^t. Hence the realizers of u, and so of w, form exactly
   one class mod 2^t. A1, A2, A2b confirm this exhaustively for t <= 16,
   l <= 14, including the sharpness of t.

3. **Unbounded drift on B_div.** Suppose D(k) <= D* for all k. By the identity
   and Cap 2 at W = V (odd-step values pairwise distinct and > V by L9(c),
   L9(b); V an integer), log n_k <= log n_0 + D* + (1/3) log(1 + a(k)/V)
   <= log n_0 + D* + (1/3) log(1 + k/V), so n_k <= G(k) :=
   n_0 e^{D*} (1 + k/V)^{1/3}, and G is increasing, so n_0, ..., n_k <= G(k).
   These are k + 1 pairwise distinct positive integers (L9(c)), so
   k + 1 <= G(k), i.e. (k + 1)^3 <= n_0^3 e^{3D*} (1 + k/V), a cubic below a
   linear function for all k, impossible. So limsup D(k) = +infinity (in fact
   D(k) -> +infinity since n_k -> infinity and E(k) = O(log k), but the
   statement claims only the limsup). The liminf bound on B_div follows from
   D(k) = log(n_k/n_0) - E(k) > log(V/n_0) - E(k) with E(k) = o(k), and the
   finite-k display from the same line with Cap 1: a(k)(log 6 + 1/(3V)) >
   k log 2 + log(V/n_0), the algebra being D(k) = a(k) log 6 - k log 2 and
   n_k > V (strict). Every step checks.

Also re-derived, found valid: (a)(1) odd n_j gives even 3n_j + 1; the
interleaving (odd m -> m, 3m + 1, T(m); even m -> m, T(m)) directly from the
definitions of C and T, without L9; the properness witness (A4); the periodic
identity 2^e = 3^a prod(1 + 1/(3v)) by cancelling v_0 in the identity around
one period; a >= 1 (an all-even cycle strictly halves) and e >= 1 (an odd
cycle value v has C(v) = 3v + 1 even in the cycle; the proof's route via
p >= 2 also works); the cyclic no-11 bound a <= floor(p/2) (A8); the middle
equality (A8d); and 6W log 6 > 4W = 2^70 at W = 2^68 from log 6 > 1 (A8c).

## (d) Strongest attack

The strongest attack was on (a'), the clause whose earlier wording the card
says was wrong, and specifically on the trailing-1 case where a wrong t would
hide: an off-by-one in t makes the realizer set either two classes mod 2^t
(if t is too large) or half a class (if too small). The author evidence
verifies only four members of the located class and one neighboring class. I
computed, by direct C-iteration in fresh code, the complete realizer set of
every 11-free word of length l <= 14 among n <= 8 * 2^{t(w)} (A2), and then
tested the sharpness of t by shifting a realizer by 2^{t-1} (A2b). Every set
was exactly one class mod 2^t with exactly 8 members in range, no realized
prefix contained 11, every 11-free word was realized, and the shifted integer
never realized w. The attack failed because the parse argument in (c)-2 is
exact: a trailing 1 forces the next C-letter to be 0, so nothing is lost by
truncation, and Terras's bijection then pins one class of the correct width.

The second strongest was the integer pin of Cap 2 (A5, A5b): an adversarial
enumeration of the tightest packings of distinct odd values just above an
integer W, in exact rationals, together with the half-integer family of
falsifiers. The display held on every packing (ratio at most 1, equality at
a = 1, m_1 = W + 1) and the outer bound held on every (W, a), while every
half-integer W with an odd smallest integer above it violated the display, as
the statement says. The attack failed because m_i >= W + i is forced for
integer W and is exactly what fails for real W.

## (e) Dependencies

Premise list derived from the frozen statement and proof: L9 (only). The
proof consumes L9(0) (map bridge, cited as "(0)(i)"), L9(b) (floor: for
n in B and every k >= 0, C^k(n) > V), and L9(c) (decomposition: B_div values
pairwise distinct; nontrivial C-cycles entirely > V and inside B). Literature
inputs: the Terras parity bijection (Terras 1976), consumed in (a') and
re-proved above; Barina 2020 enters only inside L9's statement of V.

Standing read at `a9fa24a6a`, `collatz/standing.md` line 25 and the matching
`collatz/lemmas.md` row: **L9 — status proved, tier 0, no Lean declaration, no
stale mark.** L9 is author-recorded. L10 itself reads status proved, tier 0
(line 26). No grade of L9 is pending in the ledger I read, so I report one
reading.

The proof uses no more than L9 states. L9(b) is used exactly as "every
B-orbit value exceeds V"; L9(c) as "B_div orbit values are pairwise distinct"
and "a nontrivial C-cycle's values all exceed V"; L9(0)'s interleaving fact is
used in (a)(2) but is elementary from the definitions and I re-derived it
without L9, so (a), (a') and (b) do not rest on L9. The definitions B, B_div,
V are well-defined without L9's assertions (B is a set defined by orbit
behavior; V is the integer 2^68).

Which clauses rest on L9: the parenthetical "every B-orbit qualifies" and the
"hence every B-orbit has liminf ..." sentence in (c); the whole B_div sentence
in (c) (liminf, limsup, unbounded drift); in (d), "(for B-cycles W = V applies
by L9(b))", "Nontrivial-cycle densities are pinned in [...]" and "B_div words
live at or above the edge". Which do not: (a), (a'), (b) entirely, the finite-k
display of (c) (V there is just the number 2^68 in a conditional hypothesis),
and in (d) a >= 1, e >= 1, the identity, 2^e > 3^a, a/p < log 2/log 6, and the
pinning chain under its explicit hypothesis "every cycle value exceeds an
integer W >= 1".

Under the report contract, a tier-0 load-bearing citation fails (e). As of
`a9fa24a6a`, (e) therefore fails for the B-specific consequence sentences
listed above, and is satisfied (no premise) for the unconditional clauses. If
L9 later stands at tier >= 1 without a stale mark, (e) is satisfied for the
whole statement; the grader applies the reading warranted at integration.

## Findings

1. **Dependency standing (severity: standing, not a mathematical defect;
   load-bearing for the B-specific clauses).** L9 is tier 0 at `a9fa24a6a`.
   The clauses of L10 that read along B, B_div and B-cycles consume L9(b) and
   L9(c) and inherit author-recorded standing; the unconditional clauses do
   not. Exact list in part (e).
2. **(d) does not restate the domain (severity: low; not load-bearing).** The
   statement's (d) says "a nontrivial C-cycle (one not containing 1)" without
   repeating "on Z_{>=1}". The page's conventions fix the domain ((a) says
   "any C-orbit on Z_{>=1}"; B is a subset of Z_{>=1}; the proof says
   "impossible in Z_{>=1}"), so under the stated conventions the clause is
   correct. Read over Z it would fail: the fixed point 0 has a = 0, and the
   negative cycles have 2^e < 3^a. A reader transporting (d) should be told
   the domain in the clause itself.
3. **Evidence docstring overstates leg 3 (severity: low; not load-bearing).**
   `main.py` item 3 says the set {n <= 4 * 2^t : C-prefix = w} is checked to
   be "exactly one residue class mod 2^t ... nothing else". The code checks
   four members r + i 2^t (i = 1..4) of the located class and that r + 1 + 2^t
   does not realize w; the "nothing else" is a mathematical consequence of the
   exhaustively verified Terras bijection plus the bridge, not a computation
   the leg performs. `evidence/_index.md` describes the leg accurately. A2
   performs the exhaustive check (l <= 14, n <= 8 * 2^t) and confirms it.
4. **Proof citation label (informational).** `_proof.md` (a)(2) cites
   "L9(0)(i)"; L9's statement clause (0) has no sub-item (i). The fact used
   (an odd T-step m appears in the C-orbit as m, 3m + 1) is the second clause
   of L9(0) and is elementary; no repair to the mathematics is needed.
5. **Evidence coverage note (informational).** Leg 5's Cap 2 product check on
   the orbit of 27 (W = 4) cannot distinguish the integer packing W + i from
   the real-W reading W + i - 1 (mutant M8 passes); the integer pin's teeth
   are entirely in the falsifier leg 5b (mutant M3 fails). The
   neighbor-exclusion line in leg 3 is redundant (mutant M7 passes). Neither
   is a defect; the harness as a whole has a failing input for every plant
   tried except these two deliberate controls.

No finding refutes any clause of the frozen statement or exhibits an unproved
load-bearing step in the proof.

## Verdict

**refutation-failed.** The frozen statement (a), (a'), (b), (c), (d) and the
proof in `_proof.md` at `a9fa24a6a` survived every attack above. The one cited
premise, L9, is author-recorded (tier 0) at the subject revision; part (e)
records which clauses that standing reaches.

## Limitations

- Computational attacks are finite: l <= 14 and n <= 8 * 2^t for (a'),
  t <= 16 for Terras, n <= 100000 for the bridge and no-11, n_0 <= 3000 for
  the identity, n_0 <= 2000 for the finite-k window, W < 25 and a < 6 for the
  Cap 2 packings. The infinite clauses ((c)'s limits, (d) for hypothetical
  cycles) are established by re-derivation only.
- No element of B is known, so the B-specific sentences cannot be tested on
  data; they are vacuous if B is empty and were checked as implications.
- The finite-k window's 60-digit `Decimal` margin is not exact arithmetic; it
  was paired with the exact sufficient check 6^a (1 + a/(3V')) n_0 > 2^k V',
  and the algebraic proof carries the clause.
- L9 was not audited; only its statement field was read and used, as
  commissioned. L9's floor V rests on a literature input (Barina 2020) I did
  not examine.
- The Terras bijection is a literature input; I re-proved it (part (c)-2) and
  checked it to width 16, so the verdict does not rest on the citation.
- The card's Standing and Roadmap sections were exposed by printing the whole
  file (disclosed under Independence); the grader should weigh whether the
  one-sentence description of a prior review's attack areas affects the
  independence of attacks A2, A5, A7, which cover the same areas.
- The independent code lives in scratch; it is not filed under
  `evidence/verify/`. The report carries the mathematics and rerun
  instructions.

## Independence facts

- Fresh context; role: reviewer; model: Claude Fable 5.1.
- Allowed material read: the L10 card, proof and evidence folder; L9's
  statement field and standing keys; `collatz/standing.md` and the two ledger
  rows' standing columns; `wiki/verification.md`; `wiki/anatomy.md` Tiers; the
  seven tool definitions `main.py` imports. Excluded material seen: the L10
  card's own Standing and Roadmap sections, incidentally, as disclosed above.
  Nothing else outside the read set was read; no broad search was run.
- No messages sent or received beyond the assignment; no delegation.
- No edits: nothing under the review worktree or the main checkout was
  created, modified or deleted; all scratch work was kept in scratch outside
  the repository.
- Frozen subject unchanged: HEAD is `a9fa24a6a`, `git diff a9fa24a6a HEAD` on
  the subject paths is empty, and the working tree is clean on them.
