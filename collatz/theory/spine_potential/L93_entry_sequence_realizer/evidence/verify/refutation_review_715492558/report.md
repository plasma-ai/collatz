---
name: theory/spine_potential/L93_entry_sequence_realizer/evidence/verify/refutation_review_715492558/report
title: 'Review report: L93 (entry sequence realizer, stage 1)'
desc: |
  Refutation-charge whole-claim review of L93 at 715492558 by a
  fresh-context session (Claude Fable 5.1): eleven attacks over sixteen
  maps including a < 0 and |a| = 1, a closed-form (V1) route, a 5280-run
  all-members realizer battery and five planted controls; verdict as
  written refutation-failed, with Finding 1 (the last-entry depth can be
  v2(0) under the statement's hypotheses) filed as a real minor defect and
  its reading deferred to the grader; eight findings.
tags: []
sources: []
created: 2026-09-19T01:30:00Z
updated: 2026-09-19T01:30:00Z
---

# Review report: L93 (entry sequence realizer, stage 1)

***

Refutation-charge whole-claim review under the Collatz corpus verification
contract (`wiki/verification.md`, report contract and audit checklist).

## Subject

- **Reviewer:** fresh-context session, Claude Fable 5.1. Independence facts:
  fresh context; isolated assignment; no authorship or collaboration on the
  subject; no messages received or sent; no delegation; read only the frozen
  extraction, the two law pages named below, and one file under `tools/`.
- **Frozen subject revision:** 715492558
  (`7154925586b017329fe7fa3012c1be9f63845c3d`, confirmed with `git rev-parse
  HEAD` in a read-only checkout of that revision;
  the commit resolves and its paths are what the extraction names).
- **Extraction folder (read in full):**
  a frozen extraction folder in scratch, not filed (the subject is
  `git show 715492558:<path>`)
  - `statement.md`: the `statement:` field of
    `collatz/theory/spine_potential/L93_entry_sequence_realizer/_index.md`
    (depends_on `[L26]`), plus that card's `**Conventions.**` paragraph and its
    two Scope paragraphs (`**The infinite boundary, stated exactly.**`,
    `**Scope honesty (what stage 1 does not claim).**`).
  - `_proof.md`: `collatz/theory/spine_potential/L93_entry_sequence_realizer/_proof.md`
    (whole file).
  - `evidence/_index.md` and `evidence/main.py`:
    `collatz/theory/spine_potential/L93_entry_sequence_realizer/evidence/` (index
    with the standard extraction cut; program whole file).
  - `premises/L26_statement.md`: the `statement:` field of
    `collatz/theory/spine_potential/L26_schema_v1_reduction/_index.md`.
  - `standing_rows.md`: L26's row of `collatz/standing.md` at 715492558.
- **Law pages read (worktree):** `wiki/verification.md` (whole file);
  `wiki/anatomy.md` section `## Tiers` (lines 280-322, located by grep for
  "tier").
- **Shared package read (worktree):** `tools/core/dyadic.py` lines 1-40 (the
  `v2` definition, which raises `ValueError` on zero: "the valuation is
  infinite"). `evidence/main.py` imports only `sys` and `itertools`, so
  `tools/` is not on its import path and nothing else in `tools/` was needed;
  a `ls tools/` and a grep for `def v2|def syr|def syracuse` inside `tools/`
  were the only searches, both confined to `tools/`.
- **Not read:** the L93 card outside the extracted fields (Standing, Status,
  History, Roadmap, front-matter tier); any other claim card; any research
  page; any `evidence/verify/` folder; any review or grade; L37's and L62's
  cards (their statement fields were quoted in the assignment note, marked
  UNDECLARED, and are treated as assignment text, not as read material).
- **Claim scope and convention:** as restated in (a) below; map `Syr_{a,b}`
  on odd integers with a, b odd; exact-realization convention "v(x_j) =
  u_{j+1} for the first |u| blocks"; entry depth `v2(n - x_W) := v2(n den(x_W)
  - num(x_W))`.
- **Independent reasoning and code:** the mathematical re-derivations are in
  sections (c), (d) and "Attacks run" below. Independent code (exact integer
  and `Fraction` arithmetic, deterministic seed) is at
  `collatz/theory/spine_potential/L93_entry_sequence_realizer/evidence/verify/refutation_review_715492558/`:
  `leg.py` (main leg), `witness.py` and `witness2.py` (finding witnesses and
  edge cases), `mut1_depth_sign.py` ... `mut5_c_plus2.py` (planted controls,
  each a one-line `sed` mutation of the author's `main.py`, with `.out`
  files). Rerun: `cd <work>; PYTHONDONTWRITEBYTECODE=1 python3 leg.py`
  (exit 0, about 5.8 s wall); `python3 witness.py`; `python3 witness2.py`;
  `python3 mutN_*.py` (exit 1 expected for N = 1..4, exit 0 for N = 5).
- **Author evidence rerun** (verbatim from the extraction copy):
  `cd <extraction>/evidence && PYTHONDONTWRITEBYTECODE=1 python3 main.py --quick`
  exit 0, last line `L93 evidence: ALL CHECKS PASS`, 0.04 s user / 0.185 s
  wall; full mode (no flag) exit 0, same last line, 0.06 s user / 0.186 s
  wall; Python 3.13.12. Both match the preparer's run and the docstring's
  runtime note (user time ~0.02-0.06 s; wall time includes interpreter start).

## (a) Restatement

Fix odd integers a, b and Syr(n) = (an + b)/2^{v(n)} with v(n) = v2(an + b)
on odd n (undefined only when an + b = 0). For a finite word u of positive
integers with e(u) = sum of its letters, "n realizes u exactly" means the
first |u| block valuations of n's orbit are exactly the letters of u.

Lemma V. (V1) For every u, the set of odd integers realizing u exactly is
exactly one residue class mod 2^{e(u)+1}, nonempty. (V2) If odd 2-adic
integers y, x realize the same exact word over j blocks with e evens, then
Syr^j(y) - Syr^j(x) = a^j (y - x)/2^e. (V3) If their words agree for j blocks
(e evens) and then differ at block j+1 with valuations A != B, then v2(y - x)
= e + min(A, B) exactly. (V4) If v2(y - x) >= e + 1 with e the evens of x's
first j blocks, then y realizes x's j-block word.

Realizer (stage 1). Let V = (v_1..v_P), sigma = sum v_i, with a^P > 2^sigma
(expanding); x_W = rho/(2^sigma - a^P) its 2-adic periodic point, asserted an
odd 2-adic unit, and for a > 0 negative iff b > 0 (sign not load-bearing). For
ANY finite depths d_1 < ... < d_N, set m_i = ceil(d_i/sigma), c = v_1 + 1,
U = V^{m_1} c V^{m_2} c ... c V^{m_N}. Then the exact-U class is one nonempty
class mod 2^{e(U)+1}; EVERY positive odd n_0 in it has, at block p_i = (m_1 +
... + m_{i-1})P + (i - 1), depth v2(x_{p_i} - x_W) >= m_i sigma + 1 > d_i,
exactly m_i sigma + v_1 for i < N, and at q_i = p_i + m_i P (i < N) depth
exactly v_1; the re-entries are consecutive and "genuine" (exit below every
threshold) when d_1 > v_1; the class (residue, modulus), n_0, block indexes
and depths are explicit integers computed exactly; n_0 is positive; and when
a > 0 and a + b > 0 every orbit value is a positive integer. Dual contract:
finite symbolic chaining is unobstructed; infinite generalized schedules pin
a unique 2-adic limit whose integrality is one-directionally linked to
divergence (existence side only). Stage 2 (mixed words) is open.

Conventions and Scope (in subject): x_W formula and unit property; sign
remark with its argument and examples; depth definition; x_W's v-word is V
repeated; existence of expanding words in every class is context only. The
infinite-boundary paragraph: arbitrary finite gap words keep the class
structure and entry bounds; exactness clauses hold when the gap's first
letter exceeds v_1 and fail when it equals v_1 (stated example: Syr_{3,1},
V = (1,2), m = (2,3), gap (1,1): first entry depth 8 not 7, exit 2 not 1);
infinite schedules give a single 2-adic n_infty, not claimed integral; a
positive integer in an intersection has entry depths -> infinity and
conversely lies in the intersection read off its itinerary; only "such an
integer, if one exists, is an orbit with unbounded re-entry depth at x_W" is
claimed about divergence. Scope honesty: mixed words open; no value-growth
coupling; nothing about orbits not produced; no joint (v, t)-grammar needed;
map-generic; reachability only.

## Attacks run

Each attack is named with its route and outcome. Battery numbers are from
`leg.py` (deterministic).

1. **(V1) closed-form re-derivation and disjoint computational route.**
   Re-derived: on the exact-u' class, a n_{L-1} + b = (a^L n + rho_L)/2^{e'},
   so v(n_{L-1}) = u_L iff a^L n + rho_L = 2^{e(u)} (mod 2^{e(u)+1}), one
   linear congruence with a^L odd, hence exactly one class mod 2^{e(u)+1}; I
   also checked that this single final congruence implies every earlier
   letter condition (reduce mod 2^{e_k+1}, use that -b a^{-1} is odd), so the
   class is the solution set of one congruence, not a lifted chain. Code:
   `class_closed_form` solves that congruence directly (the author lifts
   letter by letter and enumerates n < 2^{e+2}); then exhaustive count over
   ALL odd residues mod 2^{e+1} (e <= 14) equals exactly the closed-form
   residue, the other half-class r + 2^e never realizes u, and 40 random
   members of both signs up to 2^300 realize u while random non-members do
   not. 856 (word, map) pairs over 16 maps including a in {-7,-5,-3,-1,1,3,
   5,7,9} and b of both signs, words up to length 14. Outcome: no defect. The
   author's injectivity/counting argument was re-derived separately
   (differences t 2^{e'+1+s}, 0 <= s <= u_L - 1, map to t a^{L-1} 2^{1+s},
   nonzero mod 2^{u_L+1}; 2^{u_L} classes on both sides) and is correct; base
   L = 0 is the odd class mod 2.
2. **Totality of Syr (an + b = 0).** Maps with a | b (e.g. (3,-3), (1,-1),
   (-1,1), (3,9)) have an odd n with an + b = 0. Analysis: such an n, or an n
   whose orbit hits it before block |u|, fails "realizes u exactly" (the
   valuation is undefined, not equal to a positive letter), and the congruence
   an + b = 2^{u} (mod 2^{u+1}) excludes it automatically; (V1)-(V4) and the
   realizer clauses are unaffected because all their conditions are
   congruences satisfied only by orbits whose first |u| valuations exist.
   Battery includes (3,-3), (1,-1), (-1,1), (-1,-1), (3,9). Outcome: no
   defect; the statement's "a and b odd" admits these maps harmlessly.
3. **(V2)/(V3)/(V4) with a < 0, |a| = 1, A > B, 2-adic x.** 480 random pairs
   over 8 maps: transport identity as exact `Fraction`s through j <= 6
   shared blocks, exact divergence for both orders of (A, B), (V4) forcing
   for random z = x (mod 2^{e+1}), and the sharpness of the (V4) threshold
   (z = x + odd * 2^e never copies all j blocks). For x = x_W (2-adic
   non-integer) the entry-exactness checks in attack 5 exercise (V3) against
   a rational x. Outcome: no defect. Re-derivation of (V3): a n_j(y) + b =
   2^A (mod 2^{A+1}) and a n_j(x) + b = 0 (mod 2^{A+1}) when B > A, so
   v2(n_j(y) - n_j(x)) = A; symmetric otherwise; no cancellation since A != B.
4. **Periodic point grounding and the sign remark.** For 13 maps (a of both
   signs, b of both signs including |b| > a, e.g. (3,-5), (7,-9), (11,-13))
   and 43 words: x_W has odd numerator and denominator, Syr^P(x_W) = x_W, its
   v-word over 3 periods is V repeated, rho = b * bracket, v2(a x_W + b) = v_1.
   Checked for 280 expanding AND 279 non-expanding words. Sign remark: on all
   255 expanding (a > 0) cases sign(x_W) = -sign(b) and the bracket is
   positive; the stated a < 0 example Syr_{-3,1}, V = (1,2) gives x_W = +1
   (orbit 1 -> -1 -> 1 with valuations 1, 2), and on Syr_{-3,1} the sign
   varies with V at fixed b > 0. Stated examples reproduce: x_W = 1 for
   (3,-1),(1); -5 and -17 for the (3,1) germs; -101/17 for (1,2,2,1).
   Outcome: no defect.
5. **Realizer battery beyond the least member and beyond (3,1).** 5280 runs:
   11 maps (including (-3,1), (-3,-1), (-5,3), (3,-3), (3,-5), (5,-3),
   (9,-7)), 12 words, 9 schedules (N = 1..4, d_1 from 1 to 12, including
   d_1 <= v_1 and a sigma-divisible d), class members k in {0,1,2,-1,7}. For
   each: entry bound, interior exactness m_i sigma + v_1, exit exactness
   v_1, ordering p_i < q_i < p_{i+1} = q_i + 1, last-entry conditional
   exactness, positivity when a > 0 and a + b > 0. The author's demo values
   (13/22/43; 23/34/56/101) reproduce exactly. 1840 runs used
   NON-expanding V and 1440 used a < 0; every depth clause held in all of
   them (see Finding 4). Outcome: one degenerate defect, Finding 1: in 41
   runs the last-entry depth is v2(0); 20 of these satisfy the statement's
   hypotheses (expanding V, positive n_0).
6. **Phase bookkeeping at entry and exit.** Re-derived: after V^{m_i} the
   next letter of n_0's word is c (i < N), x_W at phase 0 has v_1, so the
   shared prefix is exactly m_i P blocks and (V3) gives m_i sigma + v_1; at
   q_i the words differ at the first letter so (V3) with e = 0 gives v_1.
   For i = N the statement claims only the bound; the proof's conditional
   exactness (post-letter != v_1) is checked in the battery. Outcome: no
   defect; the statement claims nothing stronger than proved.
7. **"Genuine" and d_1 > v_1.** With V = (2,1), d = (2,5) on (3,1): exit depth
   is 2 = v_1, not below d_1 = 2; the statement correctly conditions
   "genuine" on d_1 > v_1 and claims nothing without it. Outcome: no defect.
8. **Infinite-boundary paragraph.** Stated example reproduces: gap (1,1),
   V = (1,2), m = (2,3): first entry depth 8 (shared 5 blocks, 7 evens, then
   1 vs 2), exit depth 2. Gaps with first letter > v_1 ((2), (3,1), (2,2,1),
   (5)) keep exactness. Nesting of the U_N classes for N = 1..6 confirmed
   (moduli grow, residues compatible). The one-direction divergence sentence
   and the (V4) converse were re-derived (see Finding 8). Outcome: no false
   sentence; two silences noted (Findings 5, 8).
9. **Depth range convention.** d_1 = 0 gives m_1 = 0, p_1 = q_1 = 0 (the
   proof's p_i < q_i fails; the statement's clauses still hold: entry depth
   exactly v_1 = m_1 sigma + v_1, exit exactly v_1 at the same block).
   Negative d gives m <= 0 and V^{m} undefined. Outcome: Finding 6, low.
10. **Dependencies.** L26's supplied statement field has no affine window
    form; the proof derives that form inline (attack 1 re-derived it). L37
    and L62 are cited without declaration and consumed nowhere. Outcome:
    Findings 2-3; (e) below.
11. **Evidence program: what it checks; can it pass while the claim is
    false; planted controls.** Read line by line. Coverage: (V1) on (3,1)
    for 16/43 words plus 3/6 words on (3,-1) and (5,1); (V2)/(V3) on (3,1)
    only; realizer demos on (3,1) only, least member only; no a < 0; no
    assertion about the sign of x_W; positivity asserted only on (3,1). The
    constructor's `assert len(survivors) == 1` re-verifies the one-subclass
    count along each word given one representative per subclass (it relies
    on the true fact that realization depends only on n mod 2^{e+v+1}, which
    `v1_by_enumeration` covers by counting exactly two hits in [1, 2^{e+2})).
    Planted controls (copies of `main.py`, one-line mutations): sign error in
    `depth` -> exit 1 (realizer entry bound); wrong reduction modulus in
    `exact_v_class` -> exit 1 (constructor/enumeration disagreement);
    off-by-one in the periodic-point numerator -> exit 1 (unit check); (V1)
    enumeration modulus 2^e -> exit 1 (count); connector c = v_1 + 2 (a TRUE
    variant per the gap-word paragraph) -> exit 0, as it should. The harness
    would HANG (infinite loop in `v2(0)`) rather than fail on the Finding-1
    instances, which it never runs. Outcome: the program cannot pass while
    its covered instances are false; it could pass while the sign remark, the
    a < 0 behaviour or the Finding-1 degenerate clause were false (Finding 7).

## (b) Checklist verdicts

Canonical failure modes:

- "almost all" upgraded to "all": **not present.** (V1) and the realizer are
  exact congruence statements about every member; verified for every member
  of sampled classes, both signs.
- induction that presupposes termination: **not present.** The only inductions
  are on word length (V1) and block count (V4), finite and well-founded.
- probabilistic or averaging heuristics as proofs: **not present.**
- circular use of a statement equivalent to the claim: **not present.** (V4)
  uses the one-block case of (V1), which is proved directly; the realizer uses
  (V1)-(V3) only.
- exceptional sets dropped from density arguments: **inapplicable** (no
  density argument).
- finite verification cited as more than base-case coverage: **not present.**
  The evidence is illustrative and the proof is general; the evidence index
  claims only "exit 0 = green".
- convergence of a relaxed/averaged system standing in for the actual objects:
  **not present.** The objects are integer orbits and one 2-adic point; the
  2-adic limit is explicitly not claimed integral.

Named patterns:

- Model-class transport instead of entailment: **inapplicable** (no
  axiom-system or certificate-class classification).
- Uniformity over an infinite family from finitely many instances: **not
  present.** The realizer's constants (m_i, c, moduli) are explicit functions
  of (V, d); nothing uniform is asserted from instances.
- Extremal claims audited in the claim's own units: **checked.** The "exactly"
  clauses (interior depth m_i sigma + v_1, exit v_1, (V3)'s exact min) were
  recomputed as exact valuations of exact differences, not as bounds.
- Consequence sentences are claim surfaces: **checked.** "UNOBSTRUCTED" is a
  restatement of (V1) + realizer, true; the divergence sentence is attacked
  in Finding 8; "every valuation word occurs" is (V1)'s nonemptiness.
- Carry hypotheses actually used: **one finding.** The "expanding" hypothesis
  is carried but unused by the depth clauses (Finding 4, not a defect); the
  finiteness of the last-entry depth is used implicitly by the explicitness
  clause but not hypothesized (Finding 1).
- A composition inherits its unproved premises: **not present.** No consumed
  clause is owed; L26 is attribution only (Finding 2).
- Reproducibility notes are claims: **checked.** Rerun line reproduced verbatim,
  exit 0, output as stated; runtime note consistent (user time); docstring
  item 1 slightly overstates the cousin-map word battery (Finding 7).
- Verifier quotations are claims: **outside the reviewer's subject** (card
  standing text excluded); nothing in the extraction quotes a verifier.
- Verdict words spelled in full: **complied with** (see Verdict).
- Certified-bracket functions fail loudly: **one observation.** The evidence's
  `v2(0)` loops forever instead of raising; reachable only in Finding-1
  instances, which the harness does not run (Finding 7).
- A harness leg with no failing input is decoration: **not present.** Each
  leg has a failing input (the author's two mutations and my four planted
  controls all fail; the true variant passes).
- A gate that reads caches instead of re-running: **not present.** `main.py`
  recomputes everything; no cached summaries are read.

Collatz-specific:

- 2-adic conjugacy misuse (true-for-the-shift is not true-for-the-integers):
  **not present.** The integer statements ((V1), the realizer) are proved by
  integer congruences; the 2-adic point x_W enters only as a residue mod
  powers of 2, and the infinite-boundary paragraph explicitly refuses to call
  n_infty an integer.

Neighboring disciplines: no statistical inference is made (correlated samples
inapplicable); the evidence's coverage is matched to its docstring except as
noted in Finding 7.

## (c) Weakest steps, re-derived

1. **(V1) induction step: the map n -> n_{L-1} is a bijection from the 2^{u_L}
   subclasses of C mod 2^{e'+u_L+1} onto the 2^{u_L} odd classes mod
   2^{u_L+1}.** Well-defined: n = n' (mod 2^{e'+u_L+1}) gives n_{L-1} -
   n'_{L-1} = a^{L-1}(n - n')/2^{e'} = 0 (mod 2^{u_L+1}). Injective: distinct
   subclasses differ by t 2^{e'+1+s} with t odd, 0 <= s <= u_L - 1; the image
   difference t a^{L-1} 2^{1+s} has valuation 1 + s <= u_L < u_L + 1. Equal
   finite cardinalities give surjectivity. The condition v(n_{L-1}) = u_L is
   one odd class mod 2^{u_L+1} (a odd), so exactly one subclass. Alternative
   route (mine): the class is the solution set of a^L n = 2^{e(u)} - rho_L
   (mod 2^{e(u)+1}); reduction mod 2^{e_k+1} recovers each earlier condition
   because -b a^{-1} 2^{e_k} = 2^{e_k} (mod 2^{e_k+1}). Both routes agree on
   856 (word, map) pairs. The step holds for every odd a (including a < 0 and
   |a| = 1), since only oddness of a and b is used.
2. **The (V1) class statement transferred to the 2-adic point x_W (ENTRY).**
   The proof needs x_W = x_{p_i} (mod 2^{m_i sigma + 1}) from "both realize
   V^{m_i}". For an integer n = x_W (mod 2^{m_i sigma + 1}), (V4) with x = x_W
   and j = m_i P blocks gives that n realizes V^{m_i}, so n lies in the (V1)
   class, hence so does x_W's residue; (V4) itself is pure congruence algebra
   valid for odd 2-adic x, and x_W's word is V repeated (attack 4, and the
   Conventions' argument a x_W + b = 2^{v_1} b u/(2^sigma - a^P) with u =
   a^{P-1} + even odd, plus the identity Syr(x_W) = x_{W'} for the shifted
   word, which I verified algebraically: the bracket after dividing by
   2^{v_1} is exactly the shifted word's rho). Holds.
3. **EXIT and interior-entry exactness via (V3).** At q_i the first letters
   are c = v_1 + 1 and v_1: (V3) with e = 0 gives min = v_1. At p_i (i < N)
   the words share exactly m_i P blocks (x_W's word is V repeated and c !=
   v_1), then c vs v_1: depth m_i sigma + v_1. Holds; and the gap-word
   generalization (first letter g_1 != v_1 gives m_i sigma + min(g_1, v_1)
   and exit min(g_1, v_1)) is exactly what the battery measures (Finding 5).

## (d) Strongest attack

**Attack:** push the statement's universal quantifiers ("any odd a, b",
"any expanding W", "ANY prescribed finite depths", "EVERY positive odd n_0")
into the regime the evidence never visits, b < 0 or a < 0, where the
periodic point x_W is a positive INTEGER (the classic 3n - 1 cycles 1, 5-7,
17-... are exactly such points), and ask whether every clause still has a
finite, exactly computable value.

**Result:** the load-bearing clauses survive: the class structure, every
interior entry depth, every exit depth, the ordering and the positivity
clause held in all 5280 battery runs, including 1440 with a < 0. What fails
is peripheral: when x_{p_N} = x_W (always possible for N = 1 when x_W is a
positive integer below 2^{e(U)+1}, since x_W then IS the least positive member
of the V^{m_1} class; also possible for N >= 2, witness below), the last-entry
depth is v2(0), which is not an integer, so the sentence "all data -- ... the
depths -- explicit integers computed exactly" and the Conventions' "the entry
depth v2(n - x_W) ... is well-defined" are false for that n_0. Exact
witnesses (all reproduced by `witness.py` / `witness2.py` and by hand):

- Syr_{3,-1}, V = (1) (expanding: 3 > 2), x_W = -1/(2 - 3) = 1, Syr(1) = 1.
  d = (3,), m = (3,), U = (1,1,1). Exact-U class: 1 mod 16 (brute force:
  realizers below 32 are exactly {1, 17}). Least positive member n_0 = 1 =
  x_W; x_{p_1} - x_W = 0. The next member 17 has depth 4 = m sigma + 1, so
  the bound clause is fine for it. Here a + b = 2 > 0, so this map is inside
  the statement's positivity regime too.
- Syr_{3,-3}, V = (2,1) (9 > 8), x_W = 21 (cycle 21 -> 15 -> 21 with
  valuations 2, 1). d = (2,3), m = (1,1), U = (2,1,3,2,1), class 53 mod 1024,
  least positive member n_0 = 53: orbit 53, 39, 57, 21, 15, ... with
  valuations 2, 1, 3, 2, 1; interior entry depth 5 = m_1 sigma + v_1 (exact,
  as claimed), exit depth 2 = v_1 (exact, as claimed), last entry x_{p_2} =
  21 = x_W, depth v2(0). So the defect is not confined to the trivial N = 1
  case.
- Under the statement's own hypotheses the battery found 20 such runs across
  (3,-1), (5,-3), (-3,1), (-3,-1), (3,-5), (-5,3), (3,-3), (9,-7). A search
  for N >= 2 witnesses on maps with a + b > 0 (exact affine preimage of x_W
  along V^{m_1} c, integrality test, 10 maps, words up to length 3, d_1 < 10,
  d_2 < 16) found none; the N = 1 witnesses on (3,-1) and (5,-3) already lie in
  that regime. On the Collatz map (3,1) the defect cannot occur (x_W < 0 for
  every expanding word, as the sign remark proves), and it cannot occur at any
  interior entry or exit (the connector makes the words differ, so the
  difference is nonzero).

**Why this does not bring down the claim:** the inequality clause holds
under the standard convention v2(0) = +infinity; every "exactly" clause is
about interior entries and exits, where the difference is provably nonzero;
the proof of the mathematics is untouched. The repair is a phrase ("the
depths, finite at every interior entry and exit and at the last entry unless
x_{p_N} = x_W, in which case the orbit has landed on x_W and follows W
forever"), or restricting the explicitness clause to the certified values
(m_i sigma + v_1, v_1, and the bound m_N sigma + 1), which ARE explicit
integers. I file it as a real, minor, non-load-bearing defect (Finding 1) and
leave the reading of "explicit integers" to the grader.

## Findings

1. **Last-entry depth can be v2(0) under the statement's hypotheses; the
   explicitness clause and the Conventions' "well-defined" sentence fail
   there.** Severity: minor (degenerate, non-Collatz maps, last entry only,
   repairable by a phrase). Load-bearing: no. Witnesses and analysis in (d).
   Note the shared package's `tools/core/dyadic.py` `v2` raises on 0 ("the
   valuation is infinite"), and the evidence's own `v2` would loop forever;
   the corpus itself does not treat v2(0) as an integer.
2. **L26 is attribution, not a consumed premise.** The (V1) induction step
   derives the affine window form inline for general odd (a, b) (I
   re-derived it in attack 1); L26's supplied statement field contains
   certificate conditions (C1)-(C5) and no "(B2)" or affine form, so nothing in
   the proof consumes L26's statement. `depends_on: [L26]` therefore declares
   a citation the proof does not need. Severity: informational (bookkeeping,
   not mathematics). Load-bearing: no. Whether L26's proof page contains a
   "(B2)" is outside my read set (Limitation 2).
3. **L37 and L62 are cited without declaration and consumed nowhere.** L37
   appears in the closing Remark as a comparison and in Scope honesty as a
   contrast ("bind the joint (v, t) reading"); L62 appears in Conventions
   with the explicit label "existence context only, not load-bearing here".
   No step reads either. Severity: informational. Load-bearing: no.
4. **The "expanding" hypothesis is not used by any depth clause.** Since a is
   odd and sigma >= 1, 2^sigma != a^P always, so x_W exists and is an odd
   2-adic unit for EVERY periodic word; (V1)-(V4) and the entry/exit clauses
   then hold verbatim (1840 non-expanding battery runs). Only the sign remark
   ("denominator is negative") uses expansion. The statement is therefore
   narrower than the proof supports, not wrong. Severity: informational.
   Load-bearing: no.
5. **The gap-word paragraph is silent on a first letter below v_1.** It says
   exactness runs when g_1 > v_1 and fails when g_1 = v_1; for g_1 < v_1 (so
   v_1 >= 2) the exactness clauses also fail, the entry depth being
   m_i sigma + g_1 and the exit depth g_1 (checked: V = (2,1), gaps (1) and
   (1,2), on (3,1): entry 7, exit 1). Nothing stated is false. Severity: low
   (incompleteness). Load-bearing: no.
6. **Depth range not pinned.** "Depths" must be read as non-negative integers
   for m_i = ceil(d_i/sigma) and V^{m_i} to make sense; d_1 = 0 gives m_1 = 0
   and p_1 = q_1 (the proof's ordering p_i < q_i fails, though every
   statement clause still holds at block 0: entry exactly v_1 = m_1 sigma +
   v_1, exit exactly v_1); negative d_i are undefined. Severity: low
   (convention gap). Load-bearing: no.
7. **Evidence coverage and robustness.** Realizer demos on (3,1) only and
   least member only; (V2)/(V3) on (3,1) only; cousin maps get 3 (quick) or 6
   (full) words while the docstring's item 1 reads as if the full battery
   ran on them; no leg exercises a < 0, the sign remark, or the positivity
   clause off (3,1); `v2(0)` hangs instead of raising (the "fail loudly"
   pattern), reachable only in Finding-1 instances. The program cannot pass
   while any instance it covers is false (four planted mutations caught; the
   author's two mutations also fail as claimed); it could pass while the
   uncovered clauses were false. Severity: low. Load-bearing: no.
8. **Dual-contract sentences.** "UNOBSTRUCTED" is a true consequence gloss of
   (V1) + realizer (any finite fixed-word schedule is realized by a positive
   integer). "INTEGRALITY question one-directionally linked to divergence":
   the card's precise content ("such an integer, if one exists, is an orbit
   with unbounded re-entry depth at x_W") is tautological and has no
   falsifiable negation. The natural stronger reading (n_infty a positive
   integer implies its orbit is not eventually periodic, hence unbounded) is
   TRUE for the statement's own c-connector schedules: an eventually periodic
   orbit takes finitely many finite depth values unless its cycle contains
   x_W, and then it follows V forever, contradicting the next connector. It
   FAILS for generalized gap words that merely continue V (n_infty = x_W,
   which is a positive integer for e.g. (3,-1), V = (1)). As written the
   sentences claim nothing false. Severity: informational. Load-bearing: no.

No finding is load-bearing for the proof. Findings 2-8 require no change to
the mathematics; Finding 1 requires a one-phrase repair of the statement's
explicitness clause and of the Conventions' "well-defined" sentence.

## (e) Dependencies and dependency standing

- **L26** (`theory/spine_potential/L26_schema_v1_reduction`): standing row at
  715492558 reads `proved`, tier **1**, Lean `Collatz.L26.claim`, no stale
  mark. The proof cites L26 once, for the affine window form, which it
  derives inline in full; the cited statement field contains no such form.
  Reading used: L26 is not consumed (attribution only); had it been consumed,
  tier 1 would satisfy (e). Either reading passes (e).
- **L37, L62**: cited, undeclared, not consumed (Finding 3). Not (e)
  citations. Their standing rows were not supplied and were not needed.
- No batch-internal citations. No pending dependency. Dependency reading is
  the frozen ledger at 715492558 as supplied in `standing_rows.md`; I have no
  access to a live ledger (Limitation 3).

## Verdict

**refutation-failed.**

The claimed proof survived the commissioned attacks: Lemma V's four parts
were re-derived and confirmed by a structurally disjoint computation over 16
maps including a < 0 and |a| = 1; the realizer's class, entry, exit,
ordering and positivity clauses held in 5280 runs across 11 maps, several
class members and non-expanding words; the stated examples and the author's
demo values reproduce exactly; the evidence reruns green and is falsifiable.
One real but minor and non-load-bearing defect is filed (Finding 1): under
the statement's own generality, the last-entry depth can be v2(0), so the
explicitness clause and the Conventions' well-definedness sentence are false
in exhibited degenerate instances on non-Collatz maps. This does not disprove
any load-bearing clause and is repaired by a phrase; if the grader reads the
explicitness clause as a refutation target in its own right, the witnesses in
(d) are the exact disproof of that clause.

## Limitations

1. I could not test any claim about the card's Standing, Status, History or
   Roadmap text, nor whether the card exposes Finding 1; those are outside
   the extraction by contract.
2. The proof's label "L26's (B2), stated and proved there for (a, b) = (3, 1)"
   refers to material not in L26's supplied statement field (presumably its
   proof page); I could not confirm the attribution. It does not affect the
   proof, which is self-contained on this point.
3. Dependency standing is read from the frozen `standing_rows.md` only; I had
   no live ledger. The grader should confirm L26's standing at filing.
4. L37's and L62's statement fields were seen only as quotations inside the
   assignment note; I did not read their cards and make no judgment about
   them beyond "not consumed".
5. The search for N >= 2 Finding-1 witnesses on maps with a + b > 0 was small
   (10 maps, words up to length 3, d_1 < 10, d_2 < 16) and found none; the
   finding rests on the N = 1 witnesses in that regime and the N = 2 witness
   on (3,-3).
6. The random-member checks in `leg.py` are sampled (deterministic seed); the
   exhaustive checks cover e(u) <= 14. The mathematics does not depend on the
   sampling; the exact congruence derivation in attack 1 is the proof-level
   check.

## Independence

- Reviewer: fresh-context session, Claude Fable 5.1; not the author, not a
  collaborator, no prior context on L93 or its route.
- Material allowed: the extraction folder, `wiki/verification.md`,
  `wiki/anatomy.md` 'Tiers', and `tools/` in the read-only worktree. Material
  actually read: all six extraction files in full; `wiki/verification.md` in
  full; `wiki/anatomy.md` lines 280-322 (the Tiers section) plus a grep of
  that file for "tier"; `tools/core/dyadic.py` lines 1-40; a directory
  listing of `tools/` and a grep inside `tools/` for `def v2|def syr|def
  syracuse` (an attempted display of `tools/core/maps.py` failed before
  printing and was not retried). No other file, card, research page, review,
  grade or `evidence/verify/` folder was opened; no tree-wide search was run.
- The frozen subject stayed unchanged: the worktree's HEAD is
  `7154925586b017329fe7fa3012c1be9f63845c3d` and the extraction's own
  headers name 715492558; the extraction files were read, not the working
  tree's card.
- No messages were received or sent; no delegation to any other agent; no
  excluded communication or search exposure occurred. The assignment note's
  quoted L37/L62 statement fields are the only text about undeclared claims
  that reached me, and they were part of the commissioned assignment.
- Nothing under the read-only checkout of the frozen revision or the main
  checkout was created, edited or deleted. All writes are under a scratch
  review folder outside the repository.
