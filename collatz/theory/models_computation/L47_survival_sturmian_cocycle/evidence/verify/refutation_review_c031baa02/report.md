---
name: theory/models_computation/L47_survival_sturmian_cocycle/evidence/verify/refutation_review_c031baa02/report
title: L47 whole-claim review (refutation charge)
desc: |
  Refutation-charge whole-claim review of L47 at revision c031baa02 by a
  fresh-context session (Claude Fable 5.1): the encoding bridge and the jump
  characterization re-derived by hand, nu_m and the Sturmian word recomputed
  for every odd m <= 101, the cocycle recomputed by three routes, a
  from-definitions class sweep on Z with negative and shifted representatives
  in twelve rigs, twelve planted controls; verdict refutation-failed, six
  findings, none a counterexample or an unproved step.
tags: []
sources: []
created: 2026-09-18T07:10:00Z
updated: 2026-09-18T07:10:00Z
---

# L47 whole-claim review (refutation charge)

***

Verdict: **refutation-failed** (written in full; the claim survived).

## Subject

- Reviewer: fresh-context session, Claude Fable 5.1. Independence facts
  are in the final section.
- Frozen subject revision: `c031baa02`
  (`c031baa02d081bfea059f8ada763a69f98a3db02`), which resolves as a commit
  in the read-only worktree used; the worktree HEAD is that commit and its
  working tree is clean.
- Frozen extraction folder: the frozen extraction of L47 at `c031baa02`.
  Its files and the repository-relative paths they were taken from, as the
  files name them:
  - `statement.md`: the statement field of
    `collatz/theory/models_computation/L47_survival_sturmian_cocycle/_index.md`
    (lines 15-46 at the pin; header reads status proved, tier 0,
    depends_on ['L21']; no conventions paragraph exists, the statement
    carries its conventions). Checked against
    `git show c031baa02:<path> | sed -n '15,46p'`: identical after
    whitespace normalization; the only difference is the YAML key line
    `statement: |` itself.
  - `_proof.md`:
    `collatz/theory/models_computation/L47_survival_sturmian_cocycle/_proof.md`
    (105 lines). Byte-identical to the pinned file.
  - `evidence/_index.md`, `evidence/main.py`:
    `collatz/theory/models_computation/L47_survival_sturmian_cocycle/evidence/`
    (main.py 212 lines). Both byte-identical to the pinned files.
  - `premises/L21_statement.md`: L21's statement field (status proved,
    tier 0), the one premise the proof cites.
  - `standing_rows.md`: the `collatz/standing.md` rows for L47 and L21 at
    the pin.
- Exact claim scope and convention: see (a) below. In short: the shortcut
  cousin family T_{m,b} on all of Z, m >= 3 odd, b odd (all such b);
  nu_m(j) = least a >= 0 with m^a > 2^j; survival of a parity word through
  level j means m^{a_i} > 2^i for every i <= j; the excess vector g_j(e)
  counts length-j survivors with a_j = nu_m(j) + e; never-dipped classes
  are defined inline as those whose word survives through level k.
- Read set: the six extraction files above; in a read-only worktree of
  that revision at `c031baa02`:
  `wiki/verification.md` (whole page), `wiki/anatomy.md` section
  'Tiers' (plus its heading list), `tools/__init__.py`,
  `tools/core/__init__.py`, `tools/core/harness.py`, `tools/core/maps.py`
  (the modules `main.py` imports: `Checker`, `evidence_parser`, `t_step`),
  a directory listing of `tools/` and `tools/core/`; and, by
  `git show c031baa02:...`, the L47 and L21 rows and the header of
  `collatz/lemmas.md` and `collatz/standing.md`, plus the three pinned
  subject files only for the byte comparison above.
- Not read: the L47 card body (`_index.md` beyond the statement field;
  its Standing is known to describe an unretained review and was
  excluded), any other card, L21's card, proof or evidence, L48 or any
  other consumer, research pages, any `evidence/verify/` folder, any
  review or grade. No tree search. One disclosure: I piped lines 1-14 of
  the pinned `_index.md` through `grep -E '^(status|tier|depends_on|lean|standing):'`
  to confirm the header fields; it matched nothing and displayed nothing.
- Independent code and rerun instructions: everything is under
  `collatz/theory/models_computation/L47_survival_sturmian_cocycle/evidence/verify/refutation_review_c031baa02/`
  (exact integers only, no floats, no randomness except seeded random
  lift multipliers in leg 3). With `PY` a Python >= 3.12 and `ROOT` a
  checkout of `c031baa02`, from that folder:

      $PY attack_nu.py "$PWD"            # leg 1; writes N_m.txt, g_m.txt (m = 3, 5, 7)
      $PY attack_words.py "$PWD" 18      # leg 2 (reads leg 1's files)
      $PY attack_classes.py "$PWD" 18    # leg 3 (reads leg 1's files)
      $PY make_and_run.py                # planted controls (mutates the committed evidence/main.py)
      PYTHONPATH="$ROOT" PYTHONDONTWRITEBYTECODE=1 $PY "$ROOT"/collatz/theory/models_computation/L47_survival_sturmian_cocycle/evidence/main.py [--quick]

  Logs of the runs reported here: `attack_nu.log`, `attack_words.log`,
  `attack_classes.log`, `mutants.log`,
  `author_evidence/run_quick.log`, `author_evidence/run_full.log`.
  Interpreter used: the worktree's `.venv` Python 3.12.13.

## Attacks run

Each attack is named with its outcome. "Held" means the attacked
statement or step survived.

1. **Author evidence rerun, verbatim, from a scratch copy.** `main.py
   --quick`: exit 0, `ALL CHECKS PASS (20 checks)`, 0.12 s. `main.py`
   (full): exit 0, 20/20, 0.55 s. Held. The coverage line (semantic
   sweep exhausts every class mod 2^18 in full mode) is confirmed by
   reading `KSEM = 12 if arguments.quick else 18` and
   `for s in range(1 << k)`, and by the printed D lines saying
   `at every j <= 18`.
2. **(i) driving word, independent nu certificate.** nu_m(j) recomputed by
   binary search on a in [0, j] with the literal big-integer predicate
   m^a > 2^j (not the author's power loop), for every odd m in [3, 101]
   and j <= 200: nu_m(1) = 1; s_{j+1} in {0, 1}; s_{j+1} = 1 iff exactly
   one power of m lies in (2^j, 2^{j+1}) (scanning all exponents a in
   [0, 201]), and when present that power is m^{nu_m(j)}; never two
   powers in the interval. Held.
3. **(i) Sturmian identification and indexing.** With
   floor(j theta) computed exactly as max{a : m^a <= 2^j}
   (theta = log_m 2): nu_m(j) = floor(j theta) + 1 for all j <= 200 and
   s_{j+1} = floor((j+1) theta) - floor(j theta) = c_theta(j) for all
   j >= 1, so the word (s_2, s_3, ...) is the characteristic word
   (c_theta(n))_{n >= 1} in the standard indexing from n = 1. Also
   m^a = 2^j never holds for j >= 1 (odd versus even), so theta is
   irrational and 0 < theta < 1, which is what the designation
   "characteristic Sturmian word" needs. Held; see Finding 1 on wording.
4. **(ii) base and matrices, raw word enumeration.** All 2^j words for
   j <= 18 and m in {3, 5, 7}, tested letter by letter under the literal
   predicate m^{a_i} > 2^i with no nu anywhere; the histogram of a_j over
   survivors, re-indexed by excess, equals the cocycle vectors at every
   level; no survivor ever has a_j < nu_m(j). The word "0" dies at level
   1 (m^0 = 1 is not > 2) and "1" survives with excess 0, so
   g_1 = (1, 0, 0, ...). Held.
5. **(ii)/(iv) deficit-state cocycle.** The recursion re-implemented with
   the state carrying the deficit d = nu_m(j) - a_j <= 0 as dict keys
   (transition d' = d + s_{j+1} - x, kept iff d' <= 0), m in {3, 5, 7},
   k <= 40: support d in [nu_m(j) - j, 0], top entry (deficit
   nu_m(j) - j) equal to 1, and N(j+1) = 2N(j) - [s_{j+1} = 1] g_j(0) at
   every level. Held.
6. **(ii) no-nu literal DP.** A second DP on (level, ones-count) whose
   survival test is the literal m^{a+x} > 2^{j+1}, never nu; full vectors
   match the cocycle for j <= 40, m in {3, 5, 7}. Held.
7. **Data recomputation.** N_3(1..14) = 1, 1, 2, 3, 4, 8, 13, 19, 38, 64,
   128, 226, 367, 734; N_3(20) = 27328; N_3(40) = 6402835000: all match
   the assignment's data. N_5(1..40) recorded in `attack_nu.log`
   (N_5(18) = 59850, N_5(40) = 215787786144). g_j(0) at every jump level
   j <= 39 for m = 3 and m = 5 listed in the log; each satisfies
   N(j+1) = 2N(j) - g_j(0) (e.g. m = 3: j = 7, g_7(0) = 7, 13 -> 19;
   j = 20, g_20(0) = 8045, 27328 -> 46611).
8. **(iii) from-definitions class sweep over Z with negative
   representatives and non-standard lifts.** Own T_{m,b} defined on all of
   Z (exact division asserted). For each of the four commissioned rigs
   (3, +1), (3, -1), (5, +1), (5, -1) at k = 18, every class s mod 2^18
   was given the representatives s - 2^18 (negative) and s + 3 * 2^18;
   the two length-18 parity words and deepest surviving levels agree for
   every class (class function over Z); the 2^18 words are pairwise
   distinct (bijection); the never-dipped counts at every level j <= 18,
   under the literal predicate, equal N_m(j) 2^{18-j} with N_m from leg
   5 (N_3(18) = 7495, N_5(18) = 59850). Then at k = 13 with five
   representatives per class (s, s - 2^13, s - 5 * 2^13, and s plus and
   minus a random multiple in [1, 10^6] of 2^13) for twelve rigs: the
   four above plus (3, +3), (3, -5), (5, +7), (7, +1), (7, -3), (9, +1),
   (11, -1), (3, -3): all lifts agree, bijection holds, counts match.
   Held. This is the leg the author evidence lacks: `t_step` raises
   `ValueError` for n <= 0, so the author sweep cannot touch negative
   representatives at all.
9. **(iii) hand re-derivation of the encoding bridge** (part (c) below):
   the class-function induction, the exact-remainder lift
   T^j(n + 2^j t) = T^j(n) + m^{a_j} t, the parity flip from m^{a_j} odd,
   injectivity by induction on the level, bijectivity by cardinality.
   Held over all of Z for every odd b; b never enters the survival
   predicate.
10. **(iv) sum identity, top entry, support: hand derivation.** Column sums
    of M_0 (2 everywhere) and M_1 (2 for e >= 1, 1 at e = 0); the
    all-ones word is the unique word with a_j = j and survives since
    m^i > 2^i; a_j <= j gives e <= j - nu_m(j); nu_m(j) <= j since
    m^j > 2^j. Held.
11. **Statement edge cases.** j >= 1 throughout (nu_m(0) is never used);
    m^a = 2^i impossible for (a, i) != (0, 0) with m odd; mn + b is even
    for odd n, m, b so T_{m,b} is integer-valued on Z including n <= 0
    and n = 0 (T(0) = 0); the matrices act on sequences indexed by
    e >= 0 with g(-1) = 0, so "0/1 bidiagonal, independent of m, j, b" is
    exact; "(necessarily unique)" verified. Held.
12. **Planted controls on the author harness** (twelve mutants of a copy of
    `main.py`, run in `--quick` mode; `mutants/mutants.log`):
    - Detected (exit 1): M1 drop the x = 1 term of M_1 (11 checks fail);
      M2 drop the x = 1 term of M_0 (12 fail); M3 ones-count DP tests
      against nu(j) instead of nu(j+1) (leg C fails); M4 semantic test
      against 2^{j-1} (leg D fails, all four rigs); M6 base vector
      (1, 0) (leg B support width fails); M7 nu off by one level (12
      fail, including all A and D checks).
    - Not detected, and provably no-ops: M8 and M12 replace `>` by `>=`
      in the nu loop and in the semantic test (m^a = 2^j is impossible).
    - Not detected, benign by the claim: M9 representative s + 5 * 2^k;
      M10 the sweep ignores b (always b = +1), which is exactly the
      b-independence the claim asserts.
    - Not detected although the program is then wrong: M5 the sweep
      multiplies m^a on EVEN steps (tests the complemented word); M11
      the sweep iterates T_{m+2,b} instead of T_{m,b}. Both pass because
      leg D is a count-only check: any bijective class -> word encoding
      composed with any bit-relabelling gives the same census. See
      Finding 2. These do not refute the claim; they bound what leg D
      certifies.
13. **Reproducibility notes as claims.** `evidence/_index.md`: "exit 0 =
    green", "--quick ~0.1 s, full ~0.8 s": exit 0 reproduced; 0.12 s and
    0.55 s measured (the assignment's ~1.3 s and the page's ~0.8 s are
    both consistent as approximations on different machines). The
    listed leg order differs from the program's (Finding 3). "20/20
    full" reproduced.

## (a) Restatement

Fix an odd m >= 3 and any odd integer b, and let T = T_{m,b} act on all
integers by T(n) = n/2 for even n and T(n) = (mn + b)/2 for odd n (an
integer, since mn + b is even). For j >= 1 let nu_m(j) be the least
a >= 0 with m^a > 2^j. A word w = v_1 ... v_k over {0, 1} has prefix
ones-counts a_j = v_1 + ... + v_j; it survives through level j when
m^{a_i} > 2^i for every i <= j, equivalently a_i >= nu_m(i) for every
i <= j (equality m^a = 2^i never happens except at (0, 0), so the two
forms agree). g_j(e), for e >= 0, is the number of length-j words that
survive through level j and have a_j = nu_m(j) + e.

(i) nu_m(1) = 1; each step s_{j+1} = nu_m(j+1) - nu_m(j) is 0 or 1;
s_{j+1} = 1 exactly when some power of m lies strictly between 2^j and
2^{j+1}, and then that power is unique; the sequence (s_{j+1})_{j >= 1} is
the characteristic Sturmian word of slope log_m 2.

(ii) g_1 = (1, 0, 0, ...), and for every j >= 1, g_{j+1} = M_0 g_j if
s_{j+1} = 0 where (M_0 g)(e) = g(e) + g(e-1), and g_{j+1} = M_1 g_j if
s_{j+1} = 1 where (M_1 g)(e) = g(e+1) + g(e) (the zero-extension of the
excess-0 stratum dies). M_0 and M_1 are the same two 0/1 bidiagonal
integer matrices for every m, every level and every b.

(iii) For every k >= 1 and every rig (m, b): each residue class mod 2^k
has a well-defined length-k parity word (the parities of n, T(n), ...,
T^{k-1}(n) for any member n, the same for all members); the map class ->
word is a bijection onto {0, 1}^k; and the number of never-dipped classes,
defined as classes whose word survives through level k, is
N_m(k) = sum_e g_k(e), independent of the odd b.

(iv) For every j >= 1: N_m(j+1) = 2 N_m(j) if s_{j+1} = 0 and
N_m(j+1) = 2 N_m(j) - g_j(0) if s_{j+1} = 1; g_j(j - nu_m(j)) = 1, attained
by the all-ones word; g_j(e) = 0 unless 0 <= e <= j - nu_m(j).

Convention notes carried by the statement: the machine evidence covers
only m in {3, 5}, b in {+1, -1} and positive representatives; the Z-scope
and the all-(m, b) scope rest on the proof. The map tag is the shortcut
cousin family T_{m,b}.

## (b) Checklist verdicts

Canonical failure modes:

- "almost all" upgraded to "all": not present. Every count is exact and
  every quantifier is finite-level; no density language is used as a
  proof step.
- Induction that presupposes termination: not present. Both inductions
  (on the level j for the class function and the lift; on the level for
  injectivity) are finite and assume nothing about orbits reaching 1.
- Probabilistic or averaging heuristics as proofs: not present.
- Circular use of a statement equivalent to the claim: not present. The
  only cited claim, L21, contributes a name, not an assertion (see (e));
  L48 is mentioned as a downstream consumer, not used.
- Exceptional sets dropped from density arguments: inapplicable (no
  density argument).
- Finite verification cited as more than base-case coverage: not
  present. The statement itself scopes the machine evidence to m in
  {3, 5}, b in {+1, -1}, positive representatives, and says the Z-scope
  rests on the proof; the proof is general in m, b and k.
- Convergence of a relaxed system standing in for the actual objects:
  inapplicable; the objects are the finite words and residue classes of
  the integer map itself.

Named patterns:

- Model-class transport instead of entailment: inapplicable (no axiom
  system or certificate class is classified).
- Uniformity over an infinite family from finitely many instances: passes.
  The uniform objects (M_0, M_1 independent of m, j, b) are proved
  uniformly in Step 3 from e + x >= s_{j+1} with s_{j+1} in {0, 1}, not
  inferred from m in {3, 5}. My legs confirm for m up to 101 (part (i))
  and m in {3, 5, 7, 9, 11} (parts (ii)-(iv)).
- Extremal claims audited in the claim's own units: passes. The top
  entry g_j(j - nu_m(j)) = 1 is an exact count checked as a count (legs
  4-6, k <= 40 and raw k <= 18), and derived by hand (unique word with
  a_j = j).
- Consequence sentences are claim surfaces: checked separately. "(the
  never-dip decay is exactly the boundary mass shed at the jump levels
  of nu_m)" is the sum identity restated and holds; "(the all-ones word)"
  holds; "the same count for every odd b" holds since b is absent from
  the survival predicate; "the word s is the characteristic Sturmian
  word of slope log_m 2" holds (attack 3), with a wording remark in
  Finding 1.
- Carry hypotheses actually used: passes. m odd (used for m^a odd, for
  m^a != 2^j, and for mn + b even), m >= 3 (used for m 2^j > 2^{j+1} and
  m^j > 2^j), b odd (used for mn + b even) are all stated in the
  statement's first sentence.
- A composition inherits its unproved premises: passes. No consumed
  clause is owed to another claim (see (e)).
- Reproducibility notes are claims: passes with one cosmetic mismatch
  (Finding 3). Rerun verbatim: exit 0, 20/20 in both modes.
- Verifier quotations are claims: inapplicable to the extraction (the
  card body carrying a Standing was excluded by the assignment; to be
  reconciled at filing by the integrator).
- Verdict words spelled in full: this report writes refutation-failed in
  full; no verdict word occurs in the extraction.
- Certified-bracket functions fail loudly: inapplicable (exact integers,
  no caps; the nu loops are bounded by a <= j since m^j > 2^j).
- A harness leg with no failing input is decoration: passes for legs A,
  B, C, D (each fails under a named mutant: A under M7, B under M1/M6, C
  under M3, D under M4/M7) and for E1/E2 (E2 fails for m = 3 under M1,
  showing it can fail). Leg D's discrimination is bounded (Finding 2).
- A gate that reads caches: passes. Every quantity is computed at run
  time; nothing is read from a file.

Collatz-specific:

- 2-adic conjugacy misuse (true-for-the-shift is not
  true-for-the-integers): passes. The bijection class mod 2^k -> length-k
  word is proved directly on Z by the exact-remainder lift, for finitely
  many steps, and my leg 8 checks it on the integers themselves,
  including negative representatives. No property is transported from the
  shift.

The two neighboring disciplines: no statistical inference occurs; the
evidence's coverage matches its stated scope (statement sentence one and
`evidence/_index.md`).

## (c) Weakest steps, re-derived

1. **Exact-remainder lift (Step 4).** Claim: if n' = n + 2^j t then
   T^j(n') = T^j(n) + m^{a_j} t, with a_j the ones-count of n's length-j
   word. Induction on i <= j with the invariant
   T^i(n') = T^i(n) + 2^{j-i} m^{a_i} t. At i = 0 it is the hypothesis. If
   it holds at i < j, then T^i(n) and T^i(n') differ by a multiple of
   2^{j-i} with j - i >= 1, so they have the same parity. Even case:
   halving gives T^{i+1}(n) + 2^{j-i-1} m^{a_i} t and a_{i+1} = a_i. Odd
   case: (m T^i(n') + b)/2 = (m T^i(n) + b)/2 + m 2^{j-i-1} m^{a_i} t =
   T^{i+1}(n) + 2^{j-i-1} m^{a_{i+1}} t since a_{i+1} = a_i + 1. At i = j
   the invariant is the claim. Nothing used positivity; all steps are
   exact integer identities on Z. With t = 1 and m^{a_j} odd, T^j(n) and
   T^j(n + 2^j) have opposite parities, so the two lifts of a class mod
   2^j to classes mod 2^{j+1} get different (j+1)-th letters. (The same
   invariant with i <= j - 1 gives the class-function property: n = n'
   mod 2^j forces the first j letters to agree.)
2. **Injectivity by level (Step 4).** Induction on k: for k = 1 the two
   classes mod 2 have words 0 and 1. If distinct classes mod 2^k have
   distinct length-k words, take distinct classes C, C' mod 2^{k+1}. If
   they differ mod 2^k, their length-k prefixes differ by hypothesis. If
   not, they are the two lifts of one class mod 2^k and step 1 gives
   different last letters. So class -> word is injective on 2^k classes
   into 2^k words, hence bijective. The proof states this as "injective
   level by level"; the induction hypothesis is implicit but the argument
   is complete (Finding 5).
3. **Jump characterization (Step 1).** Let A = nu_m(j), so m^A > 2^j and
   m^{A-1} <= 2^j. If m^A > 2^{j+1}: A is least with m^a > 2^{j+1} since
   m^{A-1} <= 2^j < 2^{j+1}; so nu_m(j+1) = A. Otherwise m^A < 2^{j+1}
   (equality impossible, m^A odd for A >= 1), and m^{A+1} >= 3 m^A >
   3 2^j > 2^{j+1}, so nu_m(j+1) = A + 1. Hence s_{j+1} = 1 iff
   2^j < m^A < 2^{j+1}. Conversely, if any m^a lies in (2^j, 2^{j+1})
   then a >= A (since m^a > 2^j) and a <= A (else m^A <= m^a / 3 <
   2^{j+1}/3 < 2^j, contradicting m^A > 2^j), so a = A and the power is
   unique. Sturmian identification: floor(j theta) = max{a : m^a <= 2^j},
   and since m^a = 2^j is impossible for j >= 1, nu_m(j) = floor(j theta) + 1;
   thus s_{j+1} = floor((j+1) theta) - floor(j theta) = c_theta(j) for
   j >= 1, the characteristic word of the irrational slope theta = log_m 2
   in (0, 1).

## (d) Strongest attack

The strongest attack was on the Z-scope of (iii), which is exactly where
the author evidence has no coverage: `t_step` refuses n <= 0, the sweep
uses only the representative s + 2^k, and the statement admits that the
Z-scope rests on the proof. I attacked it two ways. First, by hand: I
looked for a way the class-function property or the lift identity could
depend on the sign of n or on b; both are exact integer identities that
never divide with remainder or compare magnitudes, so no such dependence
exists (part (c) items 1-2). Second, by computation from the definitions
with my own map on Z: for all 2^18 classes in each of the four
commissioned rigs, the words computed from the negative representative
s - 2^18 and from s + 3 * 2^18 agree letter for letter and in deepest
surviving level, the 2^18 words are pairwise distinct, and the survivor
counts at every level are N_m(j) 2^{18-j}; the same holds at k = 13 with
five lifts per class (including random positive and negative multiples of
2^13) in twelve rigs spanning m in {3, 5, 7, 9, 11} and b in
{+1, -1, +3, -3, -5, +7}. The attack failed because the bridge is a
statement about congruences mod 2^{j-i} propagated by exact affine steps,
which is sign-blind and b-blind.

A second serious attack targeted leg D of the author harness: the
mutants M5 (complemented predicate) and M11 (wrong multiplier in the
iterated map) pass all twenty checks. This shows leg D certifies only the
census N_m(j) 2^{k-j}, which any bijective encoding reproduces, and does
not itself assert the bijection or that the right classes survive. It is
not a defect in the claim: the claim's (iii) is a count plus a bijection,
the proof carries the bijection, and my leg 8 asserts it directly. It is a
bound on what the author evidence shows (Finding 2).

## (e) Dependencies

Ledger reading used: `git show c031baa02:collatz/lemmas.md` and
`collatz/standing.md`, revision `c031baa02` (the worktree HEAD is the same
commit; there is no pending dependency, so a single reading suffices).

- **L47** itself: proved, tier 0, no stale mark, area models_computation.
- **L21** (the sole `depends_on` entry and the sole claim cited in
  `_proof.md` as a source): proved, tier 0, no stale mark
  (`standing_rows.md` and the live ledger row agree).

Classification of L21 under the definitional-material rule: the proof
cites L21 once, in Step 4, as the source of the term "never-dipped"
("the survival condition of the statement, per L21"). L47's statement
defines never-dipped inline ("those whose word survives through level
k") and defines survival itself; the definition is well-formed without
any assertion of L21, and I confirmed it is exactly L21's own definition
specialized to (3, +1) (L21: "never-dipped at level k if its parity word
keeps 3^{a_j} > 2^j for every j <= k"). No theorem clause of L21 is
consumed: L21(i)'s all-ones survival and nonemptiness, L21(ii)'s "first
dips only by appending 0", and L21's scope remark that the survivor DP
depends only on the multiplier are each re-proved inside L47 for general
m (Steps 3 and 5). L21 is also scoped to (3, +1) on Z_{>= 1} and could
not ground an all-(m, b), all-Z statement even if it were cited for
content. My classification: **terminology / definitional material,
not an (e) citation**; the `depends_on: ['L21']` declaration
over-declares relative to what the proof consumes (Finding 4). The
grader rules. If the grader rules L21 load-bearing, (e) fails at tier 0
and the remedy is a proof-wording clarification (drop "per L21" or
replace it with "as defined above"), not any change to the mathematics.

Other pages mentioned by the proof: L48 (named as the theorem that
sharpens an observation; a consumer, not a premise) and the research
door `exact_rate` (named as holding downstream questions). Neither is
consumed, neither is an (e) citation.

## Findings

Numbered, with severity and whether load-bearing for the verdict.

1. **Low; not load-bearing.** The designation "the word s is the
   characteristic Sturmian word of slope log_m 2" in (i) requires theta =
   log_m 2 to be irrational and in (0, 1). Both hold, and the proof's
   Step 1 supplies the ingredient (m^A odd, "unique factorization") and
   the statement's parenthetical says m^a = 2^i is impossible, but neither
   the statement nor Step 1 states the inference "hence theta is
   irrational, so s is Sturmian rather than eventually periodic". The
   proof's closing Remark says irrationality "appears nowhere above";
   that is accurate for the counting content of (ii)-(iv) but not for the
   Sturmian designation in (i), which does consume it. Suggested
   wording: add one clause to Step 1 ("m^a = 2^j only at (0, 0), so
   log_m 2 is irrational and s is the characteristic Sturmian word") and
   narrow the Remark to "(ii)-(iv)". The mathematics is correct.
2. **Low; not load-bearing.** Leg D of the author evidence is a count-only
   check. Mutants M5 (m^a accumulated on even steps, i.e. the predicate
   applied to the complemented word) and M11 (iterating T_{m+2,b} in place
   of T_{m,b}) pass all twenty checks in `--quick` mode, because any
   bijective class -> word encoding, composed with any relabelling of the
   letters, yields the same census. Leg D therefore does not assert the
   bijection in (iii) and could not detect a wrong map that is still a
   bijective encoder; the prose "the encoding bridge is exercised against
   the map itself" (main.py docstring) and "against the actual maps"
   (`evidence/_index.md`) overstate what the leg discriminates. This does
   not affect the claim (the proof carries the bijection; my leg 8 checks
   the 2^k words are distinct in every rig), but a future strengthening of
   the evidence could assert distinctness of the 2^KSEM words, which costs
   nothing extra in the sweep.
3. **Informational; not load-bearing.** `evidence/_index.md` lists what
   `main.py` checks "in order" as nu certificate, cocycle, DP, semantic
   sweep, then the two mutations. The program runs, per multiplier, legs A,
   B, C, E2, E1, and then leg D for the four rigs after both multipliers.
   The set of checks and their content are as described; only the order
   differs. The timing line (quick ~0.1 s, full ~0.8 s) is consistent with
   my measurements (0.12 s, 0.55 s) as an approximation; the docstring
   names Python 3.13, I ran 3.12.13.
4. **Informational (procedural); load-bearing only if the grader rules
   against my classification.** `depends_on: ['L21']` declares a
   dependency the proof does not consume as content (see (e)). L21 is
   tier 0 and, per its own statement, scoped to (3, +1) on Z_{>= 1}. If
   read literally as a load-bearing premise, (e) fails; read as
   definitional material, which is what the proof text and the inline
   definition support, it passes. The remedy in either case is wording
   ("as defined above" for "per L21"), not mathematics.
5. **Informational; not load-bearing.** Step 4's injectivity is stated as
   "injective level by level" with the induction hypothesis implicit. The
   argument is complete once the two cases (classes differ mod 2^j;
   classes are the two lifts of one class) are named, as in (c) item 2.
6. **Informational; not load-bearing.** The statement asserts that classes
   "carry well-defined length-k parity words" without saying in the
   statement which word (the parities of n, T(n), ..., T^{k-1}(n)); the
   proof supplies it and it is the only reading consistent with a_j being
   the exponent in T^j(n) = (m^{a_j} n + rho_j)/2^j. Unambiguous in
   context; a statement-level half-sentence would remove the need to
   consult the proof.

No finding refutes any of (i)-(iv) as stated, and no finding leaves a
load-bearing step unproved.

## Verdict

**refutation-failed.** Each of (i)-(iv) survived hand re-derivation and
the structurally independent computations listed above. No counterexample
exists in the ranges searched (part (i) for all odd m <= 101 to j <= 200;
parts (ii) and (iv) for m in {3, 5, 7} to k = 40 by two DPs and to k = 18
by raw enumeration; part (iii) on the integers, including negative
representatives and arbitrary lifts, for twelve rigs at k = 13 and the
four commissioned rigs at k = 18). The proof's general argument for all
odd m >= 3, all odd b, all k on Z is complete as written, modulo the
wording remarks in Findings 1, 5 and 6.

## Limitations

- All machine legs are finite: nu and the Sturmian word to j <= 200 and
  m <= 101; the cocycle, deficit DP and no-nu DP to k = 40 for m in
  {3, 5, 7}; raw word enumeration to k = 18; the class sweep over Z to
  k = 18 (four rigs, two lifts each) and k = 13 (twelve rigs, five lifts
  each). The all-m, all-b, all-k content rests on the proof, which I
  re-derived by hand in (c).
- I did not read L21's card, proof or evidence; its classification in (e)
  rests on L21's statement field and standing row in the extraction and
  on what L47's proof text actually uses of it.
- I did not read L47's card body, so I cannot reconcile its Standing
  prose (known to describe an unretained review); the integrator must do
  that at filing.
- The live ledger was read only at `c031baa02` (the commissioning
  revision and the worktree HEAD). I did not read the ledger in the main
  checkout; if L21's or L47's standing has changed since, the (e) reading
  must be refreshed at filing.
- Timing notes were measured on one machine with Python 3.12.13, not the
  3.13 named in the docstring.
- My planted controls were run in `--quick` mode (KSEM = 12); the full
  mode's larger sweep would not change which mutants are detected, since
  the undetected mutants are undetectable by any count-only check.

## Independence

- Fresh context: this session was given only the assignment and the
  frozen extraction. It had no part in authoring L47, its proof, or its
  evidence, and no prior context on the claim.
- Material read: exactly the read set in the Subject block: the six
  extraction files; `wiki/verification.md`; the 'Tiers' section of
  `wiki/anatomy.md`; `tools/__init__.py`, `tools/core/__init__.py`,
  `tools/core/harness.py`, `tools/core/maps.py`; a listing of `tools/`
  and `tools/core/`; the L47 and L21 rows (and header) of
  `collatz/lemmas.md` and `collatz/standing.md` at `c031baa02` via
  `git show`; and the three pinned subject files only through `diff`
  against the extraction (identical, so nothing new was displayed) plus
  the statement lines 15-46 of the pinned `_index.md` through a
  whitespace-normalized `diff` (only the `statement: |` key line
  differed). One grep over the pinned `_index.md` lines 1-14 for header
  fields matched nothing and displayed nothing.
- Not read: the L47 card body, any other card, any research page, any
  `evidence/verify/`, any review or grade. No tree search was run.
- Frozen subject unchanged: `c031baa02` resolves as a commit; the
  worktree HEAD is that commit with a clean status; the extraction files
  are byte-identical (proof, evidence index, evidence program) or
  whitespace-identical (statement field) to the pinned paths.
- No messages were exchanged with any author, grader or other agent; no
  work was delegated; no excluded communication or search exposure
  occurred.
- Nothing under the read-only worktree or the main checkout was created,
  edited or deleted. The author evidence was run from a scratch copy with
  `PYTHONDONTWRITEBYTECODE=1`.
