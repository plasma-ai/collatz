---
name: theory/spine_potential/L93_entry_sequence_realizer/evidence/verify/refutation_review_149450573/report
title: 'L93 (entry sequence realizer, stage 1): refutation-charge whole-claim review'
desc: |
  Refutation-charge whole-claim review of L93 at 149450573, the text
  repaired after 715492558, by a fresh-context session (Claude Fable 5.1):
  twenty-one attacks over sixteen maps including a < 0 and a + b <= 0, a
  closed-form (V1) route, 21642 realizer items with negative class members
  and 13 realized landings, and six planted controls each caught; verdict
  refutation-failed; ten findings, none load-bearing and none a false
  statement clause.
tags: []
sources: []
created: 2026-09-19T04:30:00Z
updated: 2026-09-19T04:30:00Z
---

# L93 (entry sequence realizer, stage 1): refutation-charge whole-claim review

***

## Subject

- **Reviewer:** fresh-context session, Claude Fable 5.1. Independence facts:
  fresh context; not the author or a collaborator on L93; given only the
  assignment text, the frozen extraction, the two law pages, and the shared
  package location (which the evidence turned out not to import); no messages
  received during the review; no delegation; no search outside the read set.
- **Frozen subject revision:** 149450573 (a read-only checkout of that
  revision, whose HEAD is
  `1494505732f2ad072dd0a562aea861ce2a06fffc`, which matches).
- **Extraction folder read:** a frozen extraction folder in scratch, not
  filed (the subject is `git show 149450573:<path>`),
  containing `statement.md`, `_proof.md`, `evidence/_index.md`,
  `evidence/main.py`, `premises/L26_statement.md`, `standing_rows.md`.
- **Repository-relative paths the extraction was taken from** (as the files
  and `statement.md` name them):
  - `collatz/theory/spine_potential/L93_entry_sequence_realizer/_index.md`:
    the front-matter `statement:` field (`depends_on: [L26]`), and the card
    body paragraphs `**Conventions.**`, `**The infinite boundary, stated
    exactly.**` and `**Scope honesty (what stage 1 does not claim).**`.
  - `collatz/theory/spine_potential/L93_entry_sequence_realizer/_proof.md`
    (whole file; its front matter names itself
    `theory/spine_potential/L93_entry_sequence_realizer/_proof`).
  - `collatz/theory/spine_potential/L93_entry_sequence_realizer/evidence/_index.md`
    (extraction cut applied) and `.../evidence/main.py` (whole file).
  - Premise L26: the `statement:` field of
    `collatz/theory/spine_potential/L26_schema_v1_reduction/_index.md` and
    its row in `collatz/standing.md`.
- **Exact claim scope and convention:** the statement field's Lemma V
  (V1)-(V4), the stage-1 realizer with all its conclusion clauses, the dual
  contract, and the three body paragraphs (Conventions; the infinite boundary
  as the exact reading of the "infinite generalized schedules" sentence; Scope
  honesty). Map bracket `[map: Syr]`, Syr_{a,b}(n) = (an + b)/2^{v(n)} on odd
  n with a, b odd; "realizes u exactly" means v(x_j) = u_{j+1} for
  j = 0, ..., |u|-1; depth v2(n - x_W) := v2(n den(x_W) - num(x_W)),
  v2(0) = +infinity.
- **Also read (law):** `wiki/verification.md` (whole page) and
  `wiki/anatomy.md` section "Tiers" in the read-only worktree.
- **Not read:** the L93 card file itself beyond the extracted paragraphs, any
  other card (including L26's, L37's, L62's), research pages, any
  `evidence/verify/` folder, any review or grade, `tools/` (not needed: the
  evidence imports only `sys` and `itertools.product`). No tree search.
- **Independent reasoning and code:** the mathematics is re-derived in
  sections (c) and (d) below. Code: `independent_checks.py` in this record
  folder
  (`collatz/theory/spine_potential/L93_entry_sequence_realizer/evidence/verify/refutation_review_149450573/`;
  at review time in the reviewer's scratch work folder outside the
  repository)
  (structurally distinct route: closed-form congruence solving of the affine
  window form instead of brute-force lifting; exact `Fraction` periodic points
  and depths) and `planted_controls.py` beside it (mutations of a copy of the
  author's harness; at review time it read the extraction's `main.py` by a
  scratch path and wrote the mutated copies beside itself; as filed it reads
  the card's `evidence/main.py` from its own location and writes the copies
  to a temporary folder; the six mutations are filed as unified diffs under
  `mutants/`). Rerun: from this folder, `python3 independent_checks.py`
  (exit 0, prints `independent checks: ALL PASS`; about 20 s) and
  `python3 planted_controls.py`. This code was written in scratch; it is
  filed here, under the claim's durable verification home.
- **Author evidence rerun:** from the extraction copy,
  `python3 main.py --quick` exit 0, first line `V1 class battery: PASS (16
  (3,1)-words + cousin words)`, last line `L93 evidence: ALL CHECKS PASS`;
  `python3 main.py` exit 0, first line `... (43 (3,1)-words + cousin words)`,
  same last line. Wall time 0.02 s and 0.04 s. CPython 3.13.12. The
  `PYTHONPATH` to the worktree was set but is unused by the program.

## Independence

Separation from authorship: this session had no part in writing L93, its
proof or its evidence, and had no prior context on the claim. Allowed
material: the extraction folder, the two law pages, `tools/`. Actually read:
the extraction folder in full and the two law pages; `tools/` was not opened
because `main.py` does not import it. The frozen subject stayed unchanged:
the worktree resolves to the frozen commit and the extraction files are what
was read; nothing under the worktree, the main checkout or the extraction was
created, edited or deleted. No excluded communication reached this session
and no search exposure occurred; the only files written are under the
reviewer's scratch work folder, outside the repository.

## (a) Restatement

Fix odd integers a, b and Syr(n) = (an + b)/2^{v2(an + b)} on odd n (Syr is
undefined at the single odd n with an + b = 0 when -b/a is an odd integer;
the statement does not mention this).

Lemma V. For every finite word u of positive integers with e(u) = sum u_i:
(V1) the set of odd integers n whose first |u| block valuations are exactly
u_1, ..., u_L is one full residue class mod 2^{e(u)+1} (so nonempty).
(V2) If odd 2-adic integers y, x have the same exact valuation word over
their first j blocks, with e evens, then Syr^j(y) - Syr^j(x) =
a^j (y - x)/2^e. (V3) If they agree exactly for j blocks (e evens) and the
next block has valuations A on y and B on x with A != B, then
v2(y - x) = e + min(A, B). (V4) If v2(y - x) >= e + 1, where e is the evens of
x's first j blocks, then y's first j valuations equal x's.

Realizer. Let V = (v_1, ..., v_P), sigma = sum v_i, with a^P > 2^sigma
(expanding). Let x_W = rho/(2^sigma - a^P), rho = b(a^{P-1} + a^{P-2}2^{v_1} +
... + 2^{sigma - v_P}), an odd 2-adic unit; for a > 0 it is negative iff
b > 0; its valuation word is V repeated. For any finite depths
d_1 < ... < d_N put m_i = ceil(d_i/sigma), c = v_1 + 1 and
U = V^{m_1} c V^{m_2} c ... c V^{m_N}. Then the exact-U set is one nonempty
class mod 2^{e(U)+1}, and for EVERY positive odd n_0 in it, with x_k its k-th
odd iterate, p_i = (m_1 + ... + m_{i-1})P + (i - 1), q_i = p_i + m_i P:
v2(x_{p_i} - x_W) >= m_i sigma + 1 > d_i for all i; for i < N the entry depth
is exactly m_i sigma + v_1 (for i = N exactly m_N sigma + min(next, v_1)
whenever the valuation after U differs from v_1); v2(x_{q_i} - x_W) = v_1
exactly for i < N; consecutive re-entries (p_{i+1} = q_i + 1), genuine when
d_1 > v_1; all data (class residue and modulus, n_0 < 2^{e(U)+1}, p_i, q_i,
the certified values) are explicit integers; the measured last-entry depth is
finite unless x_{p_N} = x_W, in which case the orbit follows W forever;
n_0 > 0, and when a > 0 and a + b > 0 every orbit value is a positive
integer. Dual contract: finite fixed-word chaining is unobstructed; an
infinite generalized schedule (any finite gap words between V-runs,
d_i -> infinity) pins a unique 2-adic limit, not claimed integral; a
positive integer in such an intersection has re-entry depths -> infinity and
conversely lies in the intersection read off its own itinerary; only that
direction is claimed. Gap words: class structure and the >= bounds hold for
any gap word; the exactness clauses hold when the gap word's first letter
exceeds v_1 and fail when it equals v_1. Stage 2 (mixed words) is open; no
value-growth coupling, nothing about orbits not produced by the construction,
no convergence conclusion.

## Attacks run (named, with outcome)

1. **(V1) induction step re-derivation, including maps with an undefined odd
   point.** Re-derived (section (c)); tested the closed-form class against
   brute-force enumeration on 18 maps (including (3,-3), (3,3), (7,-7),
   (1,+-1), (-1,+-1), a < 0) x 45 words (all words of length <= 3 over
   {1,2,3}, the empty word, five longer ones): 810 pairs, all one class, and
   the undefined point is never in a nonempty-word class. Survived.
2. **(V1) over Z_2 / x_W in its own class.** Argued that "realizes u exactly"
   depends only on the residue mod 2^{e(u)+1} for odd 2-adic integers, so the
   integer statement transfers; checked x_W mod 2^{m sigma + 1} equals the
   V^m class residue on 8 (map, word) pairs, m = 1..3. Survived.
3. **(V2), (V3), including infinite B.** 480 random pairs on 8 maps with
   arbitrary (including negative) members; 36 pairs where x's orbit reaches
   the undefined point at block j+1 (maps (3,-3), (5,-5), (1,-1), (3,3),
   (7,-7)): v2(y - x) = e + A holds, so (V3) extends to B = infinity.
   Survived.
4. **(V4) forcing, integer x and shadow form.** 500 random (x, y) pairs and
   168 shadow-form checks (y = x_W mod 2^{m sigma + 1} follows V^m).
   Survived. (C5) u odd verified for 1845 (map, word) pairs, including P = 1
   and v_1 > 1; the rotation identity Syr(x_W) = x_{rotated W} verified
   exactly.
5. **Periodic point (C2) and which clauses read "expanding".** x_W computed
   two ways (symbolic affine fixed point vs the card's rho formula), unit
   property, periodicity and exact word V^3 verified on 1845 pairs whether or
   not expanding. Only the sign sentence reads the hypothesis; every depth
   clause holds without it. Not a defect (extra hypothesis).
6. **Sign sentence (C3).** For a > 0 expanding: x_W < 0 iff b > 0 on every
   tested pair; both worked examples give x_W = +1. Survived.
7. **ENTRY (R2)**, 8. **interior exactness (R3) and EXIT (R4)**, 12.
   **explicitness (R6)**, 13. **last entry (R7)**, 14. **positivity (R8)**:
   21642 (member, clause) items over 16 maps (a < 0, a + b <= 0, a + b = 0
   with an undefined point, v_1 up to 3, P up to 7, non-primitive words) x
   12 words x 9 fixed schedules (integer, zero, Fraction, sigma-divisible,
   d_1 <= v_1, N = 1..4) plus 200 random schedules, on six class members each
   (k = 0, 1, 2, -1, -2, 5 times the modulus, so negative members too).
   Landing case realized 13 times on (3,-1) with V = (1,2), (1), (1,1,2) and
   (3,-3) with V = (2,1); the orbit then follows W forever and every earlier
   clause holds. Survived.
9. **Blocks inside a run.** Profile for (3,1), V = (2,1), d = (7,13):
   [11, 1, 8, 1, 5, 1, 2, 17, 1, 14, ...]. Depth relative to x_W at non-phase-0
   blocks is min(v_{k+1}, v_1) < v_1 here, and decreases by sigma per period
   ((V2)). No clause commits to those blocks. Observation only (finding 9).
10. **Genuine re-entries with d_1 <= v_1.** Schedules (1,2,3) and (2,5) on
    words with v_1 = 2, 3: bounds and exactness hold; the exit depth v_1 is
    not below d_1, exactly as the statement's "genuine ... when d_1 > v_1"
    qualifies. Survived.
11. **Depth range (H3).** d_1 = 0 (schedule (0, 4)): m_1 = 0, V^0 empty,
    p_1 = q_1 = 0, entry depth v_1 >= 1 > 0 and equal to 0 sigma + v_1, exit
    v_1; all clauses hold. Non-integer depths (5/2, 17/3, 9/2): fine. For
    d_i <= -sigma the word V^{m_i} is undefined (finding 1).
15. **Gap words (I1), (I2).** 1734 items with random gap words on 5 maps and
    5 words: bounds and class structure always hold; exactness holds iff the
    first gap letter exceeds v_1 and fails when it equals v_1 (verified both
    ways); the card's example reproduces exactly (entry 8, exit 2). The
    g_1 < v_1 case, which the sentence does not mention, also fails exactness
    (finding 2).
16. **2-adic limit and dual contract.** Nesting of classes with moduli ->
    infinity verified for three maps, N = 1..8. Derived that with the fixed
    connector a positive integer in the intersection has |x_{p_i}| -> infinity
    (hence a non-eventually-periodic orbit); exhibited the degenerate
    generalized-gap case where integrality holds without divergence
    (finding 3).
17. **Evidence coverage in `main.py`.** Read every leg; findings 6, 7, 8.
    Also confirmed `v1_by_enumeration` is equivalent to (V1) for the words
    tried (the property is determined mod 2^{e+1}, so exactly two hits in
    [1, 2^{e+2}) with one residue iff one class).
18. **Quick vs full and reproducibility notes.** Both modes exit 0 with the
    stated first and last lines; runtimes 0.02 s / 0.04 s match the docstring.
    The docstring's cousin-map coverage sentence does not match the code
    (finding 6).
19. **Planted controls** on a copy of the harness (extraction untouched): six
    mutations (connector c = v_1; "realizes" weakened to "at least"; wrong
    2-power in rho; interior formula +1; depth sign flipped; realizer legs
    pointed at (3,-1)) each make the harness exit 1. The harness detects
    what it tests.
20. **Dependency use.** L26's statement field checked against the proof's
    use (finding 5).
21. **Checklist sweep** including the Collatz-specific 2-adic conjugacy item
    (section (b)).

## Findings

Severity scale: high = refutes or leaves a load-bearing step unproved;
medium = a statement clause false or unsupported as written; low = wording,
scope or evidence-quality defect with the mathematics intact.

1. **(low; not load-bearing) Depth domain unstated.** "ANY prescribed finite
   depths d_1 < ... < d_N" admits nonpositive depths. For -sigma < d_i <= 0
   the construction reads V^0 as the empty word and every clause holds
   (verified). For d_i <= -sigma, m_i < 0 and V^{m_i} has no meaning. A
   2-adic depth is nonnegative, so the intended domain is d_i >= 0 (or > 0);
   the statement should say so. Non-integer depths are fine.
2. **(low; not load-bearing) (I2) case analysis incomplete.** The sentence
   covers g_1 > v_1 (exactness holds) and g_1 = v_1 (fails) but not
   g_1 < v_1, possible when v_1 >= 2, where both exactness clauses also fail:
   (3,1), V = (2,1), m = (2,3), gap (1): first entry depth 7 (the clause would
   say 8), exit depth 1 (the clause would say 2). Nothing written is false.
3. **(low; not load-bearing) "divergence" in the dual contract is a gloss.**
   The exact reading (I5) claims only unbounded re-entry depth, and it is
   true. For the fixed connector the divergence link is in fact provable: at
   an interior entry x_{p_i} != x_W (else the orbit would read V forever, not
   c), so 2^{m_i sigma + 1} divides the nonzero integer
   x_{p_i} den(x_W) - num(x_W) and |x_{p_i}| -> infinity; an unbounded orbit
   is not eventually periodic. For generalized gap words that reproduce V
   (e.g. empty gaps) on a map whose x_W is a positive integer, the
   intersection is {x_W} and its orbit is the cycle: (3,-1), V = (1),
   x_W = 1; (3,-1), V = (1,2), x_W = 5 (5 -> 7 -> 5). There integrality holds
   without divergence. On (3,1) every expanding x_W is negative (b = 1 > 0),
   so the case does not arise for the Collatz map.
4. **(low; context sentence, not load-bearing) (C7) as a map-generic
   sentence.** "Expanding words exist inside every residue class" holds for
   (3,1): for every odd class mod 2^k, k <= 11, an expanding word whose
   periodic point lies in the class was constructed (take the class's own
   valuation word to k-1 evens, pad with 1's). For |a| = 1 no expanding word
   exists at all (a^P <= 1 < 2^sigma), so read map-generically the sentence
   is false; it cites undeclared L62, whose standing is not in the
   extraction. The card labels it context only.
5. **(low; dependency shape) L26's statement field is not consumed.** The
   proof cites "L26's (B2)" for the affine window form, but that item is not
   a clause of L26's statement field (a schema-v1 certificate definition and
   its consequence for the (3,1) map). The proof derives the form inline and
   completely (re-derived in (c)). L26 is therefore not load-bearing; the
   `depends_on` row is a courtesy citation. L26 stands at tier 1, so (e) is
   met either way.
6. **(low; reproducibility note vs code) Cousin-map coverage overstated.**
   `main.py`'s docstring item 1 says the word battery (all words of length
   <= 3 over {1,2,3} plus four lopsided words) runs for (3,1) and the cousins
   (3,-1), (5,1). `leg_v1` runs the full battery on (3,1) only and 3 (quick)
   or 6 (full) short words on each cousin.
7. **(low; evidence quality) Mutation leg (a) is decoration.** After
   asserting `v2(y - x) == e + min(A, B)`, the check
   `v2(y - x) != e + max(A, B)` cannot fail (A != B). Leg (b) (connector
   c = v_1 breaks the exits) is a genuine harness self-test.
8. **(low; evidence coverage) Realizer legs are (3,1)-only demonstrations.**
   No leg exercises a < 0, a + b <= 0, the sign sentence, (V4), gap words,
   class members other than the least, or the landing case; `run_realizer`
   asserts positivity unconditionally and `depth` raises on x = x_W, so the
   harness cannot be pointed at those cases unmodified. The proof, not the
   harness, is the warrant for the general statement; the harness passes the
   claim's finite (3,1) instances and fails on each planted mutation.
9. **(observation; no defect) Intra-run depth profile.** For P > 1 the depth
   relative to the single point x_W at blocks p_i + k (k not a multiple of P)
   is min(v_{k+1}, v_1) when v_{k+1} != v_1, below v_1 when some letter is
   smaller than v_1, and the phase-0 depth decreases by sigma per period.
   The statement's entry/exit clauses speak only of blocks p_i, q_i, and the
   proof's "falls to v_1" describes phase-0 blocks; no clause is
   contradicted.
10. **(low; wording) (V4)'s "e" in the statement field.** The letter e was
    last defined in (V3) as the shared evens; (V4) means the evens of x's
    first j blocks (the proof page says so). Harmless once read with the
    proof.

No finding is load-bearing. No step of the proof is unproved and no clause of
the statement was refuted.

## (b) Checklist verdicts

Canonical failure modes:

- "almost all" upgraded to "all": **not present** (every clause is for every
  member of an explicitly computed class).
- Induction presupposing termination: **not present** (the inductions are on
  word length and block count, finite by construction).
- Probabilistic or averaging heuristics as proofs: **not present**.
- Circular use of a statement equivalent to the claim: **not present** (L26
  is cited but not used; the inline derivation is elementary).
- Exceptional sets dropped from density arguments: **not applicable** (no
  density argument).
- Finite verification cited as more than base-case coverage: **not present**
  in the statement or proof; the evidence is explicitly demonstration (see
  finding 8 for its coverage).
- Convergence of a relaxed system standing in for the actual objects: **not
  present**; the 2-adic limit is explicitly not claimed to be an integer.

Named patterns:

- Model-class transport instead of entailment: **not applicable**.
- Uniformity over an infinite family from finitely many instances: **not
  present** (the construction is uniform in d_i by proof, not by sampling).
- Extremal claims in the claim's own units: **checked** — the exactness
  clauses are equalities of 2-adic valuations and were verified as exact
  valuations, not as neighbouring quantities.
- Consequence sentences as claim surfaces: **checked separately** — "every
  valuation word occurs" (true), "consecutive re-entries" (p_{i+1} = q_i + 1,
  true), "explicit integers" (true), "finite unless x_{p_N} = x_W" (true, and
  the follow-W-forever half verified on realized landings), the gap-word
  sentence (true as written; finding 2), the dual-contract glosses (finding 3).
- Carry hypotheses actually used: **one unused hypothesis** — "expanding" is
  read only by the sign sentence; no depth clause needs it. Extra hypotheses
  are not a defect. The depth-domain hypothesis is missing (finding 1).
- A composition inherits its unproved premises: **not present** — nothing
  consumed is owed; L26 is not consumed (finding 5).
- Reproducibility notes are claims: **rerun** — both modes exit 0 with the
  stated lines and runtimes; the docstring's coverage sentence mismatches the
  code (finding 6).
- Verifier quotations are claims: **not applicable** to the reviewer's
  subject (card standing text excluded).
- Verdict words in full: **observed** in this report.
- Certified-bracket functions fail loudly: **not applicable** (no numeric
  brackets; `v2(0)` raises rather than returning a cap artifact).
- A harness leg with no failing input is decoration: **one instance**
  (mutation leg (a), finding 7); every other leg has a failing input, shown
  by the planted controls.
- A gate that reads caches: **not present** — `main.py` recomputes everything
  on each run.
- Collatz-specific: 2-adic conjugacy misuse: **not present** — every integer
  assertion is a congruence proved for integers; the shift-space object
  (n_infty) is explicitly not claimed integral.

Neighbouring disciplines: no statistical inference (correlated samples not
applicable); the evidence's coverage is matched to demonstration in
finding 8.

## (c) Weakest steps, re-derived

**1. The (V1) induction step (the bijection).** Let C be the exact-u' class
mod 2^{e'+1}. Affine window form: with rho_0 = 0, rho_{k+1} = a rho_k +
b 2^{e_k}, if n_k = (a^k n + rho_k)/2^{e_k} then a n_k + b =
(a^{k+1} n + a rho_k + b 2^{e_k})/2^{e_k} = (a^{k+1} n + rho_{k+1})/2^{e_k},
and dividing by exactly 2^{u_{k+1}} gives n_{k+1} = (a^{k+1} n +
rho_{k+1})/2^{e_{k+1}}; rho_{k+1} depends on u_1..u_k only. On C all
n_0..n_{L-1} exist and are odd (each valuation is finite, so a n_k + b != 0
and the quotient is odd), so 2^{e'} divides a^{L-1} n + rho exactly. The
letter u_L means a n_{L-1} + b = 2^{u_L} (mod 2^{u_L+1}), i.e. n_{L-1} = t
(mod 2^{u_L+1}) with t = a^{-1}(2^{u_L} - b), odd since b odd and
u_L >= 1. The value n_{L-1} mod 2^{u_L+1} depends only on n mod
2^{e'+u_L+1} (a difference divisible by 2^{e'+u_L+1} maps to one divisible
by 2^{u_L+1}). Two of the 2^{u_L} subclasses of C mod 2^{e'+u_L+1} differ
by t' 2^{e'+1+s}, t' odd, 0 <= s <= u_L - 1, and their images differ by
a^{L-1} t' 2^{1+s} with 1 <= 1+s <= u_L, nonzero mod 2^{u_L+1}: injective
into the 2^{u_L} odd classes mod 2^{u_L+1}, hence bijective, so exactly one
subclass has n_{L-1} = t, and it is a full class mod 2^{e(u)+1}. The
undefined point (a n + b = 0) never has a finite valuation, so it is
automatically outside every nonempty-word class; the argument needs no
special case. My closed-form implementation solves exactly this congruence
chain (`exact_class_closed_form`) and agrees with brute force on 810 pairs.

**2. (V3) and its application at the run boundary.** By (V2),
v2(y - x) = e + v2(n_j(y) - n_j(x)). With A < B (B possibly infinite):
a n_j(y) + b = 2^A (mod 2^{A+1}) and a n_j(x) + b = 0 (mod 2^{A+1}), so
a (n_j(y) - n_j(x)) = 2^A (mod 2^{A+1}) and, a odd, v2(n_j(y) - n_j(x)) = A.
At block p_i the orbit reads V^{m_i} c and x_W reads V^{m_i} v_1 (the
comparison is between x_{p_i} and the point x_W, whose own stream starts at
phase 0). The shared prefix is exactly m_i P blocks, m_i sigma evens; the
first differing letters are v_1 + 1 and v_1; hence depth m_i sigma + v_1. At
block q_i the shared prefix is empty: depth min(v_1 + 1, v_1) = v_1. ENTRY's
bound uses only (V1) uniqueness: both x_{p_i} and x_W realize V^{m_i}
exactly, so they are congruent mod 2^{m_i sigma + 1}, and m_i sigma >= d_i
by the ceiling.

**3. x_W's word is V repeated (C5).** rho = b sum_{j<P} a^{P-1-j} 2^{e_j},
e_0 = 0, e_j = v_1 + ... + v_j. Then a rho + b(2^sigma - a^P) =
b (a^{P-1} 2^{v_1} + a^{P-2} 2^{e_2} + ... + a 2^{e_{P-1}} + 2^sigma) =
b 2^{v_1} u with u = a^{P-1} + a^{P-2} 2^{v_2} + ... + 2^{v_2 + ... + v_P},
odd (u = 1 when P = 1). So a x_W + b = b 2^{v_1} u/(2^sigma - a^P), whose
valuation is exactly v_1 and which is nonzero, and Syr(x_W) = b u/(2^sigma -
a^P) is precisely the periodic point of the rotated word (v_2, ..., v_P,
v_1) (same denominator; u is that word's bracket). Induction on rotations
gives the whole word V^infinity and Syr^P(x_W) = x_W. Nothing here uses
a^P > 2^sigma; the denominator is odd and nonzero for every odd a. Verified
exactly on 1845 pairs.

## (d) Strongest attack

The strongest attack aimed at the exactness clauses on maps and words the
author's harness never touches: a < 0 (where expanding forces P even and
orbits change sign), a + b <= 0 (where positivity fails and an undefined odd
point may exist, e.g. (3,-3) with Syr undefined at n = 1), words with
v_1 >= 2 (where the connector c = v_1 + 1 is not the smallest letter and the
intra-run depth relative to x_W dips below v_1), negative class members, and
schedules on the boundary (d_1 = 0, non-integer d_i, d_1 <= v_1, sigma |
d_i). If any of (V1)'s uniqueness, (V3)'s exact valuation, or (C5)'s phase
bookkeeping were wrong off the Collatz map, an exact entry or exit depth
would miss by at least one on some member. Over 21642 (member, clause) items
on 16 maps, every bound, every interior exactness, every exit exactness,
every conditional last-entry exactness (including an infinite next letter on
(3,-3)) and every positivity clause held, and in 13 realized landings
(x_{p_N} = x_W an integer, on (3,-1) and (3,-3)) the orbit followed W
forever with all earlier clauses intact. The attack failed because the
proof's three load-bearing facts are pure congruence algebra with a odd:
(V1) is a bijection count, (V3) is a one-line subtraction mod 2^{A+1}, and
(C5) is the rotation identity, none of which reads the sign of a or b, the
size of a^P against 2^sigma, or the integrality of x_W.

A secondary attack on the dual-contract gloss (finding 3) produced a real
witness — (3,-1), V = (1), the integer x_W = 1 sits in the degenerate
generalized intersection and does not diverge — but the statement's exact
reading claims only unbounded re-entry depth, which holds (infinite depth),
so the witness refutes a gloss, not a clause.

## (e) Dependencies

- **L26** (declared; the only `depends_on` row): standing row at 149450573
  in `standing_rows.md`: status proved, **tier 1**, Lean `Collatz.L26.claim`,
  no stale mark. Use in the proof: cited for "(B2)" (the affine window form),
  which is not a clause of L26's statement field; the proof derives the form
  inline and completely, so L26 is not load-bearing (finding 5). Under (e)
  it passes at tier 1 in any case. Live-ledger standing at filing: not
  checked by this reviewer (read set confined to the extraction); the frozen
  reading is tier 1, and the prospective reading is the same unless the
  ledger has changed.
- **L37, L62** (cited, undeclared): positioning and context only; nothing in
  L93 derives from them. Their standing is not in the extraction (limitation).
  L62's context sentence is discussed in finding 4.
- No other claim is consumed by the statement, the three body paragraphs,
  the proof or the evidence.

## Verdict

**refutation-failed.** The proof's load-bearing steps ((V1) bijection, (V2)
transport, (V3) exact divergence, (V4) forcing, the periodic point's unit
property and exact word, the block bookkeeping and positivity) re-derive
correctly for all odd a, b, and no clause of the frozen statement was
refuted by counterexample search on 16 maps far outside the author's
evidence. The findings are low-severity wording, scope and evidence-quality
defects (a missing depth-domain qualifier, an incomplete gap-word case
analysis, a "divergence" gloss whose exact reading is correct, a context
sentence that is false for |a| = 1, a courtesy dependency, a docstring
coverage overstatement, one decorative harness leg, and (3,1)-only realizer
demonstrations). None is load-bearing and none is a false statement clause.

## Limitations

- Read only the extraction, `wiki/verification.md`, and `wiki/anatomy.md`
  "Tiers"; did not open the L93 card beyond the extracted paragraphs, the
  L26/L37/L62 cards, research pages or any review record.
- L37's and L62's standing is not in the extraction; both are marked
  undeclared and non-load-bearing, and finding 4 assesses the L62-backed
  context sentence only by direct computation on (3,1) and by the |a| = 1
  argument.
- Live claim-ledger standing at verdict filing was not checked (owner's
  read-set rule); the grader should apply the reading warranted at
  integration (frozen: L26 tier 1).
- The dual-contract sentences (D1), (D2) and the infinite-boundary sentences
  (I3)-(I5) are partly meta-statements; I checked their exact readings and
  exhibited the one gloss with a degenerate counter-case (finding 3). A gloss
  has no unique negation, so this is reported as wording, not refutation.
- The independent code is exact-arithmetic and deterministic but lived in
  a scratch folder outside the repository at review time; durable filing
  under the claim's verification home is the integrator's step (this
  record folder).
- `tools/` was not read because the evidence does not import it; had it been
  imported the definitions would have been checked.

## Independence facts

Fresh context; the reviewer is not the author or a collaborator on L93. Read
only the extraction folder, the two law pages and (by inspection of imports,
not by reading) confirmed `tools/` was unused. No messages were received and
none sent; no delegation; no search of the repository tree; no excluded
material (card standing text, other cards, research pages, reviews, grades)
reached this context. The frozen subject stayed unchanged: the worktree
resolves to `1494505732f2ad072dd0a562aea861ce2a06fffc` and the extraction
files are exactly what was read; nothing under the worktree, the main
checkout or the extraction was created, edited or deleted.

Reviewer: fresh-context session, Claude Fable 5.1.
