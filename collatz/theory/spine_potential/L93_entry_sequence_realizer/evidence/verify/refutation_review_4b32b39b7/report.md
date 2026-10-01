---
name: theory/spine_potential/L93_entry_sequence_realizer/evidence/verify/refutation_review_4b32b39b7/report
title: L93 whole-claim review (refutation charge)
desc: |
  Refutation-charge whole-claim review of L93 at 4b32b39b7 by a
  fresh-context session (Claude Fable 5.1): ten attacks over sixteen maps
  including negative a, negative b and singular maps, with a closed-form
  (V1) route, an all-members realizer replay and six planted controls;
  verdict refuted-as-stated on two side clauses (the x_W sign remark for
  a < 0; orbit positivity unless a > 0 and a + b > 0), Lemma V and every
  depth clause surviving; eight findings.
tags: []
sources: []
created: 2026-09-18T21:00:00Z
updated: 2026-09-18T21:00:00Z
---

# L93 whole-claim review (refutation charge)

***

## Subject

- **Reviewer:** fresh-context session, Claude Fable 5.1. Independence facts: fresh
  context; read only the frozen extraction, the shared package directory
  `tools/` (not needed: the evidence imports nothing from it) and the law pages
  `wiki/verification.md` and `wiki/anatomy.md` (Tiers) in the read-only
  worktree; no messages received or sent; no delegation; no tree search.
- **Frozen subject revision:** `4b32b39b7` (`4b32b39b725ee42af9a3d2dfdacdfcc00bab1495`,
  confirmed as HEAD of the read-only worktree).
- **Extraction folder:** a frozen extraction folder in scratch, not filed
  (the subject is `git show 4b32b39b7:<path>` for each path below).
- **Repository-relative paths the extraction was cut from** (all under the
  `collatz/` wiki root, as the files name themselves):
  - `collatz/theory/spine_potential/L93_entry_sequence_realizer/_index.md` --
    the `statement:` field, its Conventions paragraph, and the two appended
    scope paragraphs ("The infinite boundary, stated exactly", "Scope honesty")
    -> `statement.md`
  - `collatz/theory/spine_potential/L93_entry_sequence_realizer/_proof.md` ->
    `_proof.md`
  - `collatz/theory/spine_potential/L93_entry_sequence_realizer/evidence/_index.md`
    and `.../evidence/main.py` -> `evidence/`
  - `collatz/theory/spine_potential/L26_schema_v1_reduction/_index.md` statement
    field -> `premises/L26_statement.md` (declared premise)
  - `collatz/theory/spine_potential/L37_vt_transition_structure/_index.md`
    statement field -> `premises/L37_statement.md` (undeclared, proof-cited in
    the Remark only)
  - `collatz/standing.md` rows for L26 and L37 -> `standing_rows.md`
- **Read set:** the seven files above; `wiki/verification.md` (whole);
  `wiki/anatomy.md` section "Tiers"; `git rev-parse HEAD` of the worktree.
- **Not read:** the L93 card outside its statement/conventions/scope paragraphs
  (Standing, Status, History, Roadmap, front-matter tier); any other card,
  research page, `evidence/verify/` folder, review or grade; L26's proof page;
  L62; the live ledger.
- **Reviewer code and rerun:** this record folder,
  `evidence/verify/refutation_review_4b32b39b7/` under the L93 claim folder
  -- `attacks.py` (independent legs A-D, ~9 s; a fifth leg E, a positivity
  witness search that exited 1 on its own assertion, was removed at filing
  under the grade's first condition), `probes2.py` (positivity and gap-word
  probes), `plants.py` (planted controls on the author's `main.py`, read at
  filing from the repository's `evidence/main.py` in place of the review-time
  copy `author_main.py`). Run each with
  `PYTHONDONTWRITEBYTECODE=1 python3 <file>` from this folder; standard library
  only.
- **Author evidence rerun:** from the extraction's `evidence/`,
  `PYTHONDONTWRITEBYTECODE=1 python3 main.py --quick` -> exit 0, 5 legs, 0.08 s
  wall (0.02 s user); `python3 main.py` -> exit 0, 0.09 s wall (0.04 s user).
  Matches the commissioned rerun line and the docstring's timings.

## (a) Restatement

Map: `Syr_{a,b}(n) = (an+b)/2^{v(n)}` on odd `n`, `v(n) = v2(an+b)`, with `a`,
`b` odd integers and no sign or size restriction (the Scope paragraph says
"map-generic (any odd a, b)").

Lemma V, for a finite word `u = (u_1..u_L)` of positive integers, `e(u) = sum u_i`:
(V1) the set of odd integers whose first `L` block valuations are exactly `u` is
exactly one residue class mod `2^{e(u)+1}`, nonempty. (V2) odd 2-adic `y, x`
with the same exact `j`-block word of `e` evens: `Syr^j y - Syr^j x = a^j(y-x)/2^e`.
(V3) if the words agree for `j` blocks (`e` evens) and then differ with
valuations `A != B`: `v2(y-x) = e + min(A,B)` exactly. (V4) `v2(y-x) >= e+1`
(with `e` the evens of `x`'s first `j` blocks) forces `y` to realize `x`'s
`j`-block word.

Realizer (stage 1): for a periodic word with labels `V = (v_1..v_P)`,
`sigma = sum v_i`, expanding (`a^P > 2^sigma`), periodic point
`x_W = rho/(2^sigma - a^P)` (asserted: odd 2-adic unit; negative iff `b > 0`,
"sign not load-bearing"), and ANY depths `d_1 < ... < d_N`: with
`m_i = ceil(d_i/sigma)`, `c = v_1+1`, `U = V^{m_1} c V^{m_2} c ... c V^{m_N}`,
the exact-`U` set is one nonempty class mod `2^{e(U)+1}`, and EVERY positive
odd `n_0` in it has `v2(x_{p_i} - x_W) >= m_i sigma + 1 > d_i` at
`p_i = (m_1+...+m_{i-1})P + (i-1)`, interior entries exactly `m_i sigma + v_1`,
and `v2(x_{q_i} - x_W) = v_1` exactly at `q_i = p_i + m_i P` for `i < N`;
"genuine consecutive re-entries at any finite schedule, all data explicit
positive integers". The proof page's theorem adds (EXPLICITNESS) "every orbit
value is a positive integer". Dual contract: finite fixed-word symbolic chaining
is unobstructed; infinite schedules pin a unique 2-adic limit, not claimed
integral; the only divergence direction claimed is that such an integer, if it
exists, has unbounded re-entry depth at `x_W`. Stage 2 (mixed words) open.

## Attacks run

1. **(V1) by a structurally different route.** Closed form: `n` realizes `u`
   exactly iff `a^L n + rho_L == 2^e (mod 2^{e+1})` (the last condition implies
   all earlier ones by descent, since `rho_k = a rho_{k-1} + b 2^{e_{k-1}}` and
   `-a^{-1} b` is odd), so the class is `a^{-L}(2^e - rho_L) mod 2^{e+1}`.
   Compared with brute-force enumeration over a SYMMETRIC range of odd integers
   (four periods, negatives included) on 16 maps -- `(3,1)`, `(3,-1)`, `(5,1)`,
   `(5,-3)`, `(7,5)`, `(-3,1)`, `(-3,-1)`, `(-5,3)`, `(1,1)`, `(1,-1)`,
   `(-1,1)`, `(3,-3)`, `(3,3)`, `(5,-5)`, `(9,-7)`, `(11,13)` (six of them
   singular: `an+b = 0` at some odd `n`) -- over all words of length <= 3 on
   `{1,2,3,4}`, lopsided words with letters up to 8, and random words of length
   4-6: 1536 (map, word) pairs, all exactly one nonempty class with the
   predicted residue. **Outcome: (V1) survives; the closed form is also an
   independent three-line proof that needs no external affine-form lemma.**
2. **(V1) induction step re-derived by hand** (attack surface a): the map
   `n -> n_{L-1}` on the `2^{u_L}` subclasses of `C` mod `2^{e'+u_L+1}` is
   well defined mod `2^{u_L+1}`, injective (difference `t 2^{e'+1+s}` maps to
   `t a^{L-1} 2^{1+s}`, `1+s <= u_L`), hence bijective by count; the condition
   `a n_{L-1} + b == 2^{u_L} (mod 2^{u_L+1})` is one odd class since
   `2^{u_L} - b` is odd. Base `L = 0`: all odd, modulus 2. Singular maps: a
   singular iterate has infinite valuation, never `== 2^{u_L} mod 2^{u_L+1}`,
   so the exact class contains no orbit that hits the singular point inside its
   window. **Outcome: sound.**
3. **(V2)/(V3)/(V4) on 1800 random pairs** over 6 maps (`(3,1)`, `(3,-1)`,
   `(5,1)`, `(-3,1)`, `(7,-5)`, `(5,3)`), random prefixes of length 0-5 (the
   empty prefix covers EXIT), random `A != B` in `1..6`, random class members
   of both signs, and random `z` with `v2(z-x) >= e+1`. (V3) re-derived by hand
   for `A < B`: `a n_j(y)+b == 2^A`, `a n_j(x)+b == 0 (mod 2^{A+1})`, the
   difference has valuation exactly `A`; symmetric case likewise; `A = infinity`
   (singular) also gives `min`. **Outcome: survive.**
4. **Periodic point grounding** (attack surface e): on 12 maps including
   `a < 0` and `b < -a`, all words of period <= 4 on `{1,2,3}` (1440 pairs):
   `x_W` has odd numerator and denominator and its exact v-word (computed with
   `fractions.Fraction`) is `V` repeated over three periods. Hand check of the
   Conventions: `a rho + b D = b 2^{v_1}(a^{P-1} + even)`, so `v(x_W) = v_1`
   exactly, and the shifted point is the periodic point of the rotated word.
   The 2-adic transfer used by ENTRY is legitimate because exact realization
   of `u` depends only on `n mod 2^{e(u)+1}` (closed form above). **Outcome:
   survive.** The same run tested the sign remark: **155 failures**, all on
   maps with `a < 0`; none with `a > 0` (Finding 1).
5. **Realizer replay, every class member in a window** (attack surfaces c, d,
   f, h, j): 13 (map, word, schedule) cases of my own, including `(3,1)` with
   `V=(1,2)`, `(2,1)`, `(1,1,2)`, `(1,1,1,3)`, `(1,2,1,1,1,2)`; `(3,-1)`,
   `(5,1)`, `(5,3)`, `(7,1)`, `(-3,1)`, `(3,-5)`; and two NON-expanding words.
   For each, the seven members `r + 2^{e(U)+1} k`, `k = -3..3`, were checked
   for class membership, `ENTRY >= m_i sigma + 1 > d_i`, interior exactness
   `m_i sigma + v_1`, last-entry conditional exactness, `EXIT = v_1` exactly,
   and the block indexes `p_i, q_i, p_{i+1} = q_i + 1`; all members share one
   profile. **Outcome: every depth clause survives on every member, including
   negative members and non-expanding words.** Example `(3,1)`, `V=(1,2)`,
   `d=(5,9,14)`: `m=(2,3,5)`, `n_0 = 10579060603` mod `2^35`, entries
   `[7,10,17]`, exits `[1,1]`.
6. **Orbit positivity** (attack surface i): `(-3,1)` makes every positive
   `n_0` negative at block 1; brute-force search over `a > 0`, `b < -a` found
   least-positive members with negative window values (Finding 2).
7. **`d_1 <= v_1` schedule** (attack surface d): `(3,1)`, `V=(2,1)` (`9 > 8`),
   `d=(1,2,5)`: entries `[5,5,9]`, exits `[2,2]` (Finding 3).
8. **Gap-word generalization** (appended paragraph): `(3,1)`, `V=(1,2)`,
   `m=(2,3)`, gap `(1,1)` in place of `c`: first entry depth 8 (not 7), exit
   depth 2 (not `v_1 = 1`); gaps `(2)`, `(3,1)`, `(2,2)` behave as claimed
   (Finding 4).
9. **Dependency use**: L26's statement field (schema-v1 certificate => every
   C-orbit reaches 1, for `(3,1)`) contains no affine-form fact; the fact used
   is elementary and re-derived in attack 1 (Finding 5).
10. **Evidence program** (attack surface j): reran both modes (exit 0); read
    every leg; planted six computational mutations into a copy (P1 connector
    `c = v_1`; P2 floor for `m_i`; P3 wrong `rho`; P4 wrong class residue; P5
    depth sign error; P6 exit read one block early): **all six caught in both
    modes**. A seventh "plant" that weakened the checker's own
    `>= m_i sigma + 1` assertion is not a valid plant (it mutates the oracle,
    and the exact expected entry lists `[13,22,43]`, `[23,34,56,101]` cover
    that clause anyway). The mutation leg (a) is near-tautological
    (`min != max` whenever `A != B`) but each other leg has a failing input.
    Coverage limits: three maps, all with `a > 0` and `b in {1,-1}`; only the
    least positive member is checked; `run_realizer` asserts
    `all(x > 0 for x in orbit)`, so the author harness FAILS with
    `AssertionError: positivity` on the admitted maps `(-3,1)`, `(3,-5)`,
    `(3,-7)` (run in attack 6). The evidence could not pass while Lemma V or
    the depth formulas were false on the tested words; it cannot detect the
    sign or positivity defects because it never leaves `a > 0, a+b > 0`. The
    author's `v2` has no zero guard and would loop forever on a singular map
    (not exercised).

## Findings

1. **False sentence in the statement field: "negative exactly when b > 0".**
   Severity: medium (a false factual clause of the frozen statement, over the
   admitted range `a < 0`). Load-bearing: **no** (the statement says so; no
   proof step reads the sign). Witness: `(a,b) = (-3,1)`, `V = (1,2)`,
   expanding (`(-3)^2 = 9 > 2^3 = 8`), `rho = b(a + 2^{v_1}) = -1`,
   `x_W = -1/(8-9) = +1 > 0` with `b = 1 > 0`; indeed
   `Syr_{-3,1}: 1 -> -1 -> 1` with valuations `(1,2)`. Also `(-3,1)`,
   `V=(1,1)`: `x_W = 1/5`. Cause: the Conventions' "rho shares b's sign" needs
   `a > 0` (the sum `a^{P-1} + a^{P-2} 2^{v_1} + ...` can be negative for
   `a < 0`). With `a > 0` the remark is correct (0 failures on the
   positive-`a` maps). Side symptom: for `a < 0` "expanding" is
   presentation-dependent -- `(1,1)` is expanding as a period-2 word on
   `(-3,1)` while `(1)` is not as period 1.
2. **False conclusion on the proof page (EXPLICITNESS) and unsupported proof
   sentence: "every orbit value is a positive integer" / "Syr preserves
   positivity on positive odd integers".** Severity: medium. Load-bearing:
   **no** for the depth theorem (all depth clauses are sign-blind and hold on
   the witnesses); **yes** for the positivity clause itself, for the
   statement's "all data explicit positive integers" if "data" includes orbit
   values, and for "map-generic (any odd a, b)". Positivity of `Syr` on
   positive odds holds iff `a > 0` and `a + b > 0`; neither hypothesis is
   stated. Witnesses (each the LEAST positive member of its class, each also
   failing the author harness's own `positivity` assertion):
   - `(3,-7)`, `V=(1)` (`3 > 2`), `d=(1,2)`: `U=(1,2,1,1)`, class `3 mod 64`,
     `x_W = 7`, `n_0 = 3`, window orbit `3, 1, -1, -5, -11`; the second ENTRY
     block `p_2 = 2` holds `x_{p_2} = -1 < 0`. Depths `[2,1,3,2,1]` satisfy
     every clause (`2 >= 2 > 1`; exit `1 = v_1`; `3 >= 3 > 2`).
   - `(3,-7)`, `V=(1,2)` (`9 > 8`), `d=(1,)`: class `3 mod 16`, `x_W = 35` (a
     positive-integer 2-cycle `35 -> 49 -> 35`), `n_0 = 3`, orbit `3, 1, -1`.
   - `(3,-5)`, `V=(1)`, `d=(1,)`: class `1 mod 4`, `x_W = 5`, `n_0 = 1`, orbit
     `1, -1`.
   - `(-3,1)`, `V=(1,2)`, `d=(4,9)`: `n_0 = 239489` mod `2^18`; every positive
     `n_0` has `x_1 = (-3 n_0 + 1)/2 < 0`; the orbit alternates sign.
   Repair: state `a > 0, a + b > 0` (or `a, b > 0`) for the positivity
   clause, or delete it; the depth theorem needs no such hypothesis.
3. **Statement gloss broader than the proof's qualifier: "genuine consecutive
   re-entries at any finite schedule".** Severity: minor. Load-bearing: no.
   The proof restricts "GENUINE exit" (exit depth strictly below every entry
   threshold) to `d_1 > v_1`. Witness: `(3,1)`, `V=(2,1)`, `d=(1,2,5)`: exit
   depth `2` is not below `d_1 = 1` or `d_2 = 2`; the orbit never leaves the
   depth-1 or depth-2 shadow. The exact numerical clauses (entries `[5,5,9]`,
   exits `[2,2]`) hold, and the exit depth `v_1` is always strictly below every
   entry depth (`>= sigma + 1 > v_1`), so a weaker reading of "genuine"
   survives.
4. **Appended paragraph over-claims "the construction runs verbatim" for
   arbitrary gap words.** Severity: minor. Load-bearing: no. With a gap word
   whose first letter equals `v_1`, the interior entry exactness and the
   exit-depth-`v_1` clause fail: `(3,1)`, `V=(1,2)`, `m=(2,3)`, gap `(1,1)`:
   first entry depth 8 (formula gives 7), exit depth 2 (not 1). The class
   structure and the `>=` entry bounds do run verbatim.
5. **Citation hygiene: L26 is cited for a fact its statement does not
   contain.** Severity: low. Load-bearing: no after re-derivation. The
   consumed fact (one affine form `n_{L-1} = (a^{L-1} n + rho)/2^{e'}` per exact
   class) is a one-line consequence of the definition of exact realization and
   is proved independently in attack 1 for any odd `(a,b)`; L26's statement
   field is the schema-v1 certificate => convergence claim for `(3,1)`. Whether
   L26's proof page states (B1)/(B2) for general odd `(a,b)` cannot be checked
   from the extraction. The dependency is idle for validity; `depends_on`
   could drop it or the proof could prove the form inline.
6. **Idle hypothesis (informational).** "Expanding" is not used by Lemma V,
   ENTRY, EXIT, ordering or the class structure; `x_W` is well defined
   whenever `2^sigma != a^P`, which holds for every odd `a`. The theorem holds
   verbatim on non-expanding words: `(3,1)`, `V=(2,2)`, `d=(5,9)`: entries
   `[10,15]`, exit `[2]`; `V=(3)`, `d=(4,7)`: entries `[9,10]`, exit `[3]`.
   Expanding enters only the sign remark and the divergence gloss. Not a
   defect.
7. **Dual-contract glosses (informational).** "No impossibility claim may bar
   it; a sound obstruction must read value growth, cross-word handoff, or the
   infinite horizon" is interpretive language with no precise negation; the
   proved content is exactly: every finite schedule on a fixed word is
   realized by a positive integer. "One-directionally linked to divergence"
   has, per the appended paragraph, only the tautological content "such an
   integer has unbounded re-entry depth at `x_W`"; no implication to a
   divergent orbit is claimed or proved. Note that the stronger reading would
   be false on admitted maps: `x_W = 35` for `(3,-7)`, `V=(1,2)` is a
   positive-integer periodic point with infinite re-entry depth and a bounded
   orbit (for `a, b > 0`, `x_W < 0`, and a bounded positive orbit has bounded
   depth by pigeonhole -- an easy argument not on the page). Not a defect.
8. **Singular maps (informational).** For `a + b = 0` and similar (`(3,-3)`,
   `(1,-1)`, ...) `Syr` is undefined at `n = -b/a`. Lemma V survives (attack 1
   includes six singular maps) and the exact-`U` class never contains an orbit
   that hits the singular point inside its window. The statement does not
   mention the partiality.

## (b) Checklist verdicts

- "almost all" -> "all": not applicable (no density statement); "EVERY member"
  holds by (V1).
- Induction presupposing termination: not applicable; (V1)'s induction is on
  finite word length.
- Probabilistic/averaging heuristics as proofs: not applicable.
- Circular use of an equivalent statement: none.
- Exceptional sets dropped: not applicable.
- Finite verification cited as more than base-case coverage: pass; the
  evidence is illustration and its docstring says so; the proof carries the
  claim.
- Convergence of a relaxed system: not applicable.
- Model-class transport: not applicable.
- Uniformity over an infinite family from finitely many instances: **FAIL for
  the side clauses** -- the sign remark and orbit positivity were exercised
  only on `(3,1)`, `(3,-1)`, `(5,1)` and asserted for "any odd a, b" (Findings
  1, 2). Pass for Lemma V and the depth theorem (proved for all odd `a, b`).
- Extremal claims audited in the claim's own units: pass; exactness clauses
  checked as 2-adic valuations on every member.
- Consequence sentences are claim surfaces: attacked separately; sign remark
  fails (Finding 1), "genuine ... any schedule" over-glosses (Finding 3),
  gap-word "verbatim" over-claims (Finding 4), dual contract has no precise
  content (Finding 7).
- Carry hypotheses actually used: **FAIL for positivity** (`a > 0, a+b > 0`
  not carried; Finding 2). Expanding is carried but idle (Finding 6).
- Composition inherits unproved premises: pass; the L26-cited fact is
  re-derived (Finding 5).
- Reproducibility notes are claims: pass; rerun lines reproduce exit 0, 5 legs,
  timings consistent.
- Verifier quotations: outside the reviewer's subject (grader's check).
- Verdict words spelled in full: complied.
- Certified-bracket functions fail loudly: not applicable (exact integer
  arithmetic); note the author's `v2(0)` would hang on singular maps, never
  exercised.
- A harness leg with no failing input is decoration: pass with a note -- six
  plants caught; mutation leg (a) is near-tautological.
- A gate that reads caches: pass; no caches, everything recomputed.
- Collatz-specific, 2-adic conjugacy misuse: pass; the transfer of class
  statements to `x_W` in `Z_2` is legitimate (realization depends only on
  `n mod 2^{e+1}`), and the appended paragraph explicitly refuses integrality
  of the 2-adic limit.

## (c) Weakest steps, re-derived

1. **(V1) induction step.** Re-derived two ways: the author's bijection count
   (attack 2) and my closed form `n == a^{-L}(2^e - rho_L) mod 2^{e+1}` (attack
   1), verified against symmetric brute force on 1536 pairs. Sound.
2. **ENTRY via the 2-adic `x_W`.** Needs: `x_W` realizes `V^{m_i}` exactly
   (Conventions' computation, re-derived: `a rho + b D = b 2^{v_1}(a^{P-1}+even)`,
   then rotation), and (V1) applied to an odd 2-adic integer. Legitimate
   because exact realization is a property of `n mod 2^{e+1}`, so `x_W` and
   any integer congruent to it mod `2^{m_i sigma + 1}` realize the same
   `m_i P`-block word; hence `v2(x_{p_i} - x_W) >= m_i sigma + 1 >= d_i + 1`.
   Sound.
3. **EXIT via (V3) with empty prefix.** At `q_i` the orbit's next letter is
   `c = v_1+1` (construction of `U`) and `x_W`'s first letter is `v_1`;
   `v2(x_{q_i} - x_W) = min(v_1+1, v_1) = v_1`. Interior entry exactness
   likewise: after `m_i P` shared blocks the letters are `v_1+1` vs `v_1`, so
   depth `= m_i sigma + v_1`. Indexes `p_{i+1} = q_i + 1` check out. Sound.

## (d) Strongest attack

Against the core: the all-members, both-signs replay with an independent
closed-form class on maps the author never ran (`a < 0`, `b < -a`, singular
maps, non-expanding words). It found no member of any exact-`U` class violating
an ENTRY, EXIT, exactness or ordering clause, and the closed form gives an
independent proof of (V1); the core is not refutable this way because every
clause is a congruence statement whose truth depends only on residues mod powers
of 2 and on `a` being odd.

Against the statement as frozen: the map-genericity attack succeeded on two side
clauses. Exact witnesses: `(-3,1)`, `V=(1,2)`, `x_W = +1` (sign remark);
`(3,-7)`, `V=(1)`, `d=(1,2)`, `n_0 = 3` with entry-block value `x_{p_2} = -1`
(orbit positivity, with `a > 0`).

## (e) Dependencies

Reading used: the frozen `standing_rows.md` at `4b32b39b7`. The live ledger was
not consulted (outside the read set); the grader should confirm no change.

- **L26** (declared, `depends_on`): proved, tier 1, Lean `Collatz.L26.claim`,
  no stale mark in the frozen rows. Consumed for the affine window forms only;
  that fact is not in L26's statement field and is re-derived here, so validity
  does not rest on L26 (Finding 5). No tier-0 load-bearing citation.
- **L37** (undeclared, proof-cited in the closing Remark and the Scope
  paragraph): proved, tier 0. Cited as context/terminology only ("generalizes
  the landing classes of L37"; "the admissibility constraints of L37 bind the
  joint (v,t) reading"); nothing in the proof consumes it. Not an (e) citation.
- **L62** (Conventions, "existence context only, not load-bearing"): not
  supplied; not consumed by any proof step.

## Verdict

**refuted-as-stated**, confined to two side clauses over the admitted parameter
range; the load-bearing mathematics survived every attack.

- Refuted: the statement field's "negative exactly when b > 0" (false for
  `a < 0`; Finding 1) and the proof page's theorem clause "every orbit value is
  a positive integer" with its justification "Syr preserves positivity on
  positive odd integers" (false whenever `a < 0` or `a + b < 0`, including
  `a = 3`; Finding 2). Both are asserted for "any odd a, b" and both have exact
  witnesses above.
- Survived: Lemma V (V1)-(V4) in full generality (any odd `a, b`, including
  singular maps), the one-nonempty-class structure of `U`, ENTRY (`>=` bound
  and interior exactness), the conditional last-entry exactness, EXIT (`= v_1`
  exactly), the block indexes, the nonemptiness/explicitness of `n_0`, and the
  appended paragraph's 2-adic-limit statements. Nothing a consumer of the depth
  results reads is affected.
- On this record, a statement that restricts the sign remark to `a > 0` and
  the orbit-positivity sentence to `a > 0, a + b > 0` (or drops both), and
  tightens "genuine ... any schedule" and "runs verbatim" (Findings 3, 4),
  would be **refutation-failed**.

## Limitations

- L26's proof page was not readable; whether its (B1)/(B2) forms are stated
  for general odd `(a,b)` or only `(3,1)` is unknown. Immaterial to validity:
  the fact is re-derived here.
- The live ledger at verdict filing was not read; dependency standing is the
  frozen row (L26 tier 1).
- L62 (existence of expanding words in every class) was not supplied; that
  sentence is context only and was not audited.
- Brute-force checks are finite (words with `e(u) <= 15` for the symmetric
  enumeration; periods <= 4; depths <= 30); the general case rests on the
  re-derived proofs, not on the enumerations.
- Whether the statement's "all data explicit positive integers" includes orbit
  values is a reading question; the proof page's EXPLICITNESS clause resolves
  it in the affirmative, and Finding 2 is stated against that clause.

## Independence

Fresh-context session; Claude Fable 5.1. Read only the extraction folder, the
worktree's `tools/` directory (no import needed) and the two law pages; the
frozen commit `4b32b39b7` resolves and is the worktree HEAD; the extraction
files are what was read. No messages received or sent, no delegation, no tree
search, no card/research/`evidence/verify/`/review/grade pages opened. No
excluded content reached this context. Nothing under the worktree or the main
checkout was modified; all reviewer code lived under a scratch `work/` folder
outside the repository at review time and is filed in this record folder.
