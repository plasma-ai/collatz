---
name: theory/wall/wallb/d2_d3/L199_depth_budget_law/evidence/verify/statement_comparison/report
title: L199 statement comparison
desc: |
  Blind fresh-context comparison, on 2026-10-02, of the statement the
  acceptance of 2026-07-27 examined (the frozen copy under
  evidence/assets/frozen_subject/) with the card's current statement,
  charged to find any difference in meaning: one phrase differs, the bare
  label L7 replaced by the realization hypothesis of L167's recession
  reduction (P7 of its proof), the referent the corpus of the time
  assigned to that label; every other word identical; verdict identical
  in meaning.
tags: []
sources: []
created: 2026-10-02T23:10:00Z
updated: 2026-10-02T23:11:24Z
---

# L199 statement comparison

Date: 2026-10-02 (UTC)

Repository: the default branch as it stood on 2026-10-02 (read-only).

Subject: the `statement:` frontmatter block of
`collatz/theory/wall/wallb/d2_d3/L199_depth_budget_law/_index.md` (current)
against the `statement:` block of the frozen copy the tier-1 review read,
`collatz/theory/wall/wallb/d2_d3/L199_depth_budget_law/evidence/assets/frozen_subject/_index.md.txt`.

## Verdict

**identical in meaning.** The two blocks differ in exactly one phrase. The
reviewed text says "the L7 realization hypothesis"; the current text says "the
realization hypothesis of L167's recession reduction (P7 of its proof)". Both
denote the hypothesis of the same lemma, P7 of L167's proof ("a family
v_base + s d of increment vectors is realized by windows with arbitrarily
large starts"), and both assert the same thing about it (it "provably fails
for the class-family method at the horizon schedule"). Every other word of
the statement is unchanged; the remaining textual differences are line
re-wrapping. The reasoning and the one residual caveat are in the section
"Verdict reasoning" below.

## 1. The two statement blocks, verbatim

### 1a. Reviewed (frozen copy)

Source: `collatz/theory/wall/wallb/d2_d3/L199_depth_budget_law/evidence/assets/frozen_subject/_index.md.txt`,
`statement:` block. The frozen copy's frontmatter reads
`updated: 2026-07-24T03:17:49Z`, `tier: 0`. The file is byte-identical to
`math/wall/wallb/d2_d3/L199_depth_budget_law/_index.md` at the repository's
initial state of the repository (2026-07-26 UTC); `git diff` between the two is
empty.

```
  q = 3 throughout; T is the 2-branch shortcut map T(n) = (3n+1)/2
  for odd n, n/2 for even n (the shared tools package fixes the map
  definitions). SETTING as on L195 (door 2 of the wallb build): MARF
  potential over template (m, U_PRIMARY); a growing-window
  certificate for a schedule k(.) is (R, delta > 0, n0) with
  R(T^{k(x)}(x)) - R(x) <= -delta for every x >= n0. LEMMA
  (bijection): for every k, d >= 0 the map
  x mod 2^(k+d) |-> (parity word of the k-window from x,
  T^k(x) mod 2^d) is a bijection Z/2^(k+d) -> {0,1}^k x Z/2^d
  (induction on k; each T-branch is an affine bijection on the
  relevant classes; exhaustive machine instances at (k, d) in
  {(6, 4), (10, 6), (12, 4)}). CONSEQUENCE (budget): a residue class
  of starts guaranteeing a fixed length-k parity word AND an endpoint
  congruence mod 2^d is exactly one class mod 2^(k+d);
  k + d <= n - 1 is what GUARANTEED membership at every scale
  requires — every class mod 2^(k+d) meets [2^(n-1), 2^n) iff
  k + d <= n - 1 — and classes with k + d > n - 1 contribute at most
  ONE (sporadic, not class-forced) member per scale. The boundary is
  sharp in exactly this form: the anchor class
  C_n = {x == 2^n - 1 mod 2^n} class-guarantees word 1^(n-1) plus an
  odd endpoint (k + d = n > n - 1) with exactly one member (2^n - 1)
  at every scale, and the mod 2^(n+e) variant makes the excess
  (k + d) - (n - 1) = e + 1 unbounded while still holding its one
  member — so "no members beyond the boundary" would be false, and
  would even forbid the anchor family that the horizon alpha-forcing
  rows (L301) are built on. COROLLARY (the horizon): under s1 with
  c = 1 the window is k0 = n - 1 at scale n, so class-guaranteed
  families have ZERO depth budget: no residue-class family realizes
  endpoint nu2-depth growing with the scale, and L167's JUMP_X1 /
  JUMP_X recession directions (+e_{x+1}, +e_x) are
  class-unrealizable at c = 1 — the L7 realization hypothesis
  provably fails for the class-family method at the horizon
  schedule. For c < 1 the budget is ~n(1-c) > 0 (why L196's jump
  families exist). FENCE: the law kills CLASS-guaranteed realization
  only; sporadic deep-ending windows exist (exhaustive census at n
  in {16, 18, 20}: the n = 18 endpoint-depth histogram leads 65359,
  33018, 16395, consistent with the 2^(n-1-d) heuristic — heuristic,
  not exact — with one member reaching depth 15 = k0 - 2); existence
  at unbounded scale is OPEN, and a proof of it would re-arm the
  jump directions sporadically against c = 1. NOT claimed: nothing
  about sporadic realization at unbounded scale (open both ways),
  nothing at c > 1 (L200's vacuity), and the census is exhaustive at
  three scales only [map: T, q = 3]
```

### 1b. Current (card today)

Source: `collatz/theory/wall/wallb/d2_d3/L199_depth_budget_law/_index.md`,
`statement:` block, on 2026-10-02. Frontmatter reads
`updated: 2026-09-05T00:54:50Z`, `tier: 1`. The rewording landed on 2026-09-17 (UTC) in the change titled "State the mathematics in this repository's words
and adopt two harnesses").

```
  q = 3 throughout; T is the 2-branch shortcut map T(n) = (3n+1)/2
  for odd n, n/2 for even n (the shared tools package fixes the map
  definitions). SETTING as on L195 (door 2 of the wallb build): MARF
  potential over template (m, U_PRIMARY); a growing-window
  certificate for a schedule k(.) is (R, delta > 0, n0) with
  R(T^{k(x)}(x)) - R(x) <= -delta for every x >= n0. LEMMA
  (bijection): for every k, d >= 0 the map
  x mod 2^(k+d) |-> (parity word of the k-window from x,
  T^k(x) mod 2^d) is a bijection Z/2^(k+d) -> {0,1}^k x Z/2^d
  (induction on k; each T-branch is an affine bijection on the
  relevant classes; exhaustive machine instances at (k, d) in
  {(6, 4), (10, 6), (12, 4)}). CONSEQUENCE (budget): a residue class
  of starts guaranteeing a fixed length-k parity word AND an endpoint
  congruence mod 2^d is exactly one class mod 2^(k+d);
  k + d <= n - 1 is what GUARANTEED membership at every scale
  requires — every class mod 2^(k+d) meets [2^(n-1), 2^n) iff
  k + d <= n - 1 — and classes with k + d > n - 1 contribute at most
  ONE (sporadic, not class-forced) member per scale. The boundary is
  sharp in exactly this form: the anchor class
  C_n = {x == 2^n - 1 mod 2^n} class-guarantees word 1^(n-1) plus an
  odd endpoint (k + d = n > n - 1) with exactly one member (2^n - 1)
  at every scale, and the mod 2^(n+e) variant makes the excess
  (k + d) - (n - 1) = e + 1 unbounded while still holding its one
  member — so "no members beyond the boundary" would be false, and
  would even forbid the anchor family that the horizon alpha-forcing
  rows (L301) are built on. COROLLARY (the horizon): under s1 with
  c = 1 the window is k0 = n - 1 at scale n, so class-guaranteed
  families have ZERO depth budget: no residue-class family realizes
  endpoint nu2-depth growing with the scale, and L167's JUMP_X1 /
  JUMP_X recession directions (+e_{x+1}, +e_x) are
  class-unrealizable at c = 1 — the realization hypothesis of
  L167's recession reduction (P7 of its proof) provably fails for
  the class-family method at the horizon schedule. For c < 1 the
  budget is ~n(1-c) > 0 (why L196's jump families exist). FENCE:
  the law kills CLASS-guaranteed realization only; sporadic
  deep-ending windows exist (exhaustive census at n in {16, 18, 20}:
  the n = 18 endpoint-depth histogram leads 65359, 33018, 16395,
  consistent with the 2^(n-1-d) heuristic — heuristic, not exact —
  with one member reaching depth 15 = k0 - 2); existence at
  unbounded scale is OPEN, and a proof of it would re-arm the jump
  directions sporadically against c = 1. NOT claimed: nothing about
  sporadic realization at unbounded scale (open both ways), nothing
  at c > 1 (L200's vacuity), and the census is exhaustive at three
  scales only [map: T, q = 3]
```

## 2. Word-level differences

Both blocks were split on whitespace and aligned as word sequences (486
words reviewed, 493 words current). The alignment has exactly one region
that is not an exact match:

| | Reviewed | Current |
|---|---|---|
| Words 356-358 (reviewed) / 356-365 (current) | `the L7 realization hypothesis` | `the realization hypothesis of L167's recession reduction (P7 of its proof)` |

Decomposed: the word `L7` is deleted, and the eight words
`of L167's recession reduction (P7 of its proof)` are inserted after
`hypothesis`. The sentence is otherwise identical:

- reviewed: "... are class-unrealizable at c = 1 — the L7 realization
  hypothesis provably fails for the class-family method at the horizon
  schedule."
- current: "... are class-unrealizable at c = 1 — the realization hypothesis
  of L167's recession reduction (P7 of its proof) provably fails for the
  class-family method at the horizon schedule."

Every other word, in order, is the same in both blocks. From "For c < 1"
onward the lines are wrapped at different places because the inserted words
pushed the text; that re-wrapping changes no word.

## 3. Resolution of the differing phrase

The question is whether "L7" in the reviewed text and "L167's recession
reduction (P7 of its proof)" in the current text denote the same mathematical
object with the same hypothesis.

### 3a. What "P7 of L167's proof" denotes (today and at the frozen time)

L167 is `collatz/theory/g0_cycles/L167_marf_no_decrease_certificate/`
(before 2026-09-05 at `math/g0_cycles/L167_marf_no_decrease_certificate/`).
Its proof, `_proof.md`, lines 113-120 today (read 2026-10-02):

> **P7 (recession reduction).** If a family v_base + s d (s ranging over the
> naturals) of increment vectors is realized by windows with arbitrarily
> large starts, then any R delta-valid above any n0 satisfies both
> (c, v_base) <= -delta and (c, d) <= 0, where c = (alpha, beta, gamma) acts
> on increment vectors as in the Setup. Proof: every member is realized above
> n0, so (c, v_base) + s (c, d) <= -delta for all s; divide by s and let s
> grow for the direction inequality; take s = 0 for the base.

The same lines in the initial state of the repository (the file `math/g0_cycles/L167_marf_no_decrease_certificate/_proof.md` as of 2026-07-26 UTC) are word-for-word the same text. `git diff` of the proof
from 2026-07-26 to 2026-09-05 (UTC) changes only the `name:`
header, the title line and the parent wikilink path; `git diff` from
2026-09-05 to today is empty. So P7 has been one and the same lemma for the
whole visible history. Its hypothesis, "a family ... of increment vectors is
realized by windows with arbitrarily large starts", is the "realization
hypothesis" of the recession reduction. P7 is the only lemma called a
"recession reduction" in that proof (the word "recession" appears elsewhere
in the proof only inside the K = 1 Farkas combination at line 192 and in the
`desc:` header).

L167's card names this step by exactly the current statement's words. Today,
`_index.md` line 140: "the four families and the recession reduction
(_proof.md, P7) give four linear constraints"; at the initial commit the same
sentence is at line 148. The card's frontmatter at the initial commit reads
`updated: 2026-07-23T17:30:32Z`, which is before the frozen L199 card's
`updated: 2026-07-24T03:17:49Z`, so L167's own card already called the step
"P7" when the reviewed L199 text was last written.

### 3b. What "L7" denoted in the corpus at the frozen time

**No claim L7 existed.** The ledger at the initial commit
(the file `math/lemmas.md` as of 2026-07-26) has no row `| L7 |`; the only ledger
rows containing the whole word `L7` are the L199 and L200 rows, whose own
statements use the label. The same holds in `collatz/lemmas.md` on
2026-09-05 (UTC) and at `HEAD` today.

**A complete whole-word search for `L7` at the initial commit** (every file
in the tree) finds, outside byte matches inside library PDFs and one PNG:

- `math/g0_cycles/_index.md` (two lines, quoted below);
- `math/lemmas.md` (the L199 and L200 rows);
- `math/wall/wallb/d2_d3/L199_depth_budget_law/_index.md` line 46 and
  `_proof.md` line 92 (the subject);
- `math/wall/wallb/d2_d3/L200_beyond_horizon/_index.md` line 34 and
  `_proof.md` line 72 (quoted below);
- `math/models_computation/L496_first_dip_automata/evidence/verify/l436.py`
  line 32, an internal check-leg label ("L7 horizon push ...") in a
  verification script for another claim;
- `tools/tests/test_core/test_ledger.py`, a test fixture `id: L7`.

So at the frozen time the string "L7" named exactly two things in the
corpus's prose: a predecessor registry row and, on the two wall cards, the
lemma of L167's proof. The corpus itself said which is which.

**The corpus's own disambiguation.** `math/g0_cycles/_index.md` at the
initial commit (page frontmatter `updated: 2026-07-25T19:19:48Z`), lines
769-782:

> **The prior registry's unfiled rows.** Twenty-one source-registry rows
> targeting this area carry no claim folder here; each is dispositioned by
> explicit decision, grouped by what it was. *Absorbed in substance — the
> surviving datum already lives on a rebuilt page:* the a2-curve exclusion
> (row L7: every odd-step count k <= 10^5 hosts no nontrivial positive cycle,
> conditional on the external floor H(V)), whose terrain lies strictly inside
> the RC-0 exclusion program of L367 and whose near-miss
> approximation-ladder reading is carried by L188 (the wall pages
> that cite a bare "L7" mean the recession-reduction lemma P7 of
> L167's proof, a name collision repaired on those pages, not this
> row); ...

This passage was still present on 2026-09-05 (UTC) and was
removed on 2026-09-17 (UTC), by the same change that reworded the
L199 statement. It states, in the same tree as the frozen text and before
the review, that a bare "L7" on the wall pages means P7 of L167's proof and
not the predecessor row.

**The sentence's own content.** The reviewed clause reads: "L167's JUMP_X1 /
JUMP_X recession directions (+e_{x+1}, +e_x) are class-unrealizable at c = 1
— the L7 realization hypothesis provably fails for the class-family method
at the horizon schedule." The hypothesis said to fail is that the recession
directions are realized by class families (with members at arbitrarily large
starts), which is precisely P7's hypothesis. The predecessor row L7 (a cycle
exclusion for odd-step counts k <= 10^5, conditional on a floor H(V)) has no
realization hypothesis and nothing to do with recession directions or MARF
certificates; it cannot be the referent of this sentence.

**The frozen proof read alongside the card.** The frozen
`_proof.md.txt` (byte-identical to the initial commit's `_proof.md`), lines
84-95:

> A family of the kind L167's realization step consumes — one residue class
> per scale, members guaranteed at every scale, endpoint nu2-depth at least
> d — needs its class to guarantee the full length-k0 word plus d bits of
> endpoint congruence ... In particular the jump recession directions
> +e_{x+1} and +e_x ... are class-unrealizable at c = 1: the L7 realization
> hypothesis provably fails for the class-family method at the horizon
> schedule.

The proof ties "the L7 realization hypothesis" to "L167's realization step".
The current proof (`_proof.md` lines 93-98, reworded by the same change of
2026-09-17) spells the parenthetical out: "the recession-reduction
realization hypothesis (P7 of L167's proof: a family of increment vectors
realized by windows with arbitrarily large starts)", which is P7's hypothesis
quoted.

**The sibling card of the same time.** `math/wall/wallb/d2_d3/L200_beyond_horizon/_index.md`
at the initial commit, statement line 34: "(i) no L7-style class family (one
residue class per scale, kill-direction responses forced by the class) can be
built AGAINST the schedule"; its `_proof.md` line 72: "an L7-style recession
family must force ...". The same bare label, used for the same kind of family
(a class family realizing kill directions, the input to the recession
reduction). L200's statement today reads "no class family of the kind
consumed by L167's recession reduction (P7 of its proof)".

**Existing corpus vocabulary at the time.** Other wall pages at the initial
commit already used the current statement's explicit form for the same
notion: `math/wall/wallb/d4_d5/L204_exclusion_ledger/_proof.md` line 8, "the
realization hypothesis of the recession reduction (P7 of L167's proof)";
`_index.md` lines 102, 125, 165, "recession reduction (P7 of L167's proof)";
`math/wall/wallb/d4_d5/L205_terras_instrument/_proof.md` line 77, "CLIMB
realization hypothesis (the recession-reduction input, P7 of L167's proof".
The phrase "realization hypothesis" was, in the corpus of that time, the
name for P7's hypothesis.

**The naming rule.** `wiki/anatomy.md` at the initial commit, lines 219-222:
"A claim cited as a **bare id** — the `L<n>` alone, no wikilink — marks a
read or interpretive context rather than a linked proof-chain edge". Under
that rule a reader takes "L7" as a claim id. Since no claim L7 existed, the
reviewed statement's reference was defective as written and recoverable only
through the g0_cycles index note and the sentence's content. The current
text names the referent directly. This is a change in the form of the
reference, not in what is referred to.

### 3c. Other identifiers in the differing phrase

"L167" appears in both versions of the sentence (the reviewed text already
says "L167's JUMP_X1 / JUMP_X recession directions"); it is the same claim
in both trees, at `math/g0_cycles/L167_marf_no_decrease_certificate/` then
and `collatz/theory/g0_cycles/L167_marf_no_decrease_certificate/` now. A
`git diff` of L167's card between the initial commit and today changes its
path header, link rows, `tier:` (1 to 0), `updated:` and Standing prose; its
`statement:` lines are unchanged. L167's tier is not part of L199's
statement.

## 4. Everything else in the statement

Checked word by word (section 2): the setting (q = 3, the shortcut map T,
"SETTING as on L195", the MARF template (m, U_PRIMARY), the growing-window
certificate definition with its quantifier "for every x >= n0"); the LEMMA
with its quantifier "for every k, d >= 0", its map, its codomain and the three
machine instances; the CONSEQUENCE with the criterion k + d <= n - 1, the
"at most ONE (sporadic, not class-forced) member per scale" clause, the
anchor class C_n, the mod 2^(n+e) variant, and the L301 mention; the
COROLLARY with s1, c = 1, k0 = n - 1, the zero budget, the JUMP_X1 / JUMP_X
directions (+e_{x+1}, +e_x) and the c < 1 budget ~n(1-c) with the L196
mention; the FENCE with the census scales {16, 18, 20}, the histogram
65359, 33018, 16395, the 2^(n-1-d) heuristic and depth 15 = k0 - 2; the
OPEN clause; the NOT-claimed clause with "L200's vacuity"; and the trailer
"[map: T, q = 3]". All are identical in both versions. No hypothesis,
constant, range, quantifier or conclusion changed.

## 5. Verdict reasoning

The single difference replaces the label "L7" by the explicit name "L167's
recession reduction (P7 of its proof)". The referent of "P7 of L167's proof"
is fixed and unchanged across the visible history (3a). The referent of the
bare "L7" at the frozen time is established by four independent corpus
facts of that time: the corpus's own note that a bare "L7" on wall pages
means P7 of L167's proof (3b, g0_cycles index); the absence of any claim L7
in the ledger, which rules out the claim-id reading; the content of the
sentence itself, which describes P7's hypothesis and fits no other object;
and the same usage on the sibling card L200 and the explicit form of the
same phrase on L204/L205. The assertion made about the hypothesis is
word-identical in both versions. Therefore every difference is a renaming of
the same object with the same hypothesis, and the verdict is
`identical in meaning`.

Residual caveat, stated for completeness: the repository's history begins
on 2026-07-26 UTC, while L167's proof carries `updated: 2026-07-24T21:55:27Z`,
later than the L199 card's `updated: 2026-07-24T03:17:49Z`. The label
history on L167's own pages before 2026-07-26 therefore cannot be inspected;
if the recession reduction was once labelled "L7" there, that cannot be
confirmed from the tree. This does not affect the verdict: the question is
what the reviewed text referred to at review time, and every corpus text
available then (including L167's card, which already said "P7" before L199's
text was last written) identifies the wall pages' bare "L7" with the
recession-reduction lemma.

One observation outside the question asked: the reviewed statement's "L7"
was, under the corpus's own naming rule, a dangling claim id. The rewording
removed that defect without changing the mathematics.

## 6. Files read

Dates are UTC. "Current" means the working tree on 2026-10-02, read
on 2026-10-02. Historical readings name the commit and its date.

Current tree:

- `collatz/theory/wall/wallb/d2_d3/L199_depth_budget_law/_index.md` (whole file)
- `collatz/theory/wall/wallb/d2_d3/L199_depth_budget_law/_proof.md` (lines 82-112; searched for L7, P7)
- `collatz/theory/wall/wallb/d2_d3/L199_depth_budget_law/evidence/assets/frozen_subject/_index.md.txt` (whole file)
- `collatz/theory/wall/wallb/d2_d3/L199_depth_budget_law/evidence/assets/frozen_subject/_proof.md.txt` (lines 80-108; searched for L7, P7)
- `collatz/theory/wall/wallb/d2_d3/L199_depth_budget_law/evidence/assets/frozen_subject/provenance.json` (whole file)
- `collatz/theory/wall/wallb/d2_d3/L199_depth_budget_law/evidence/assets/frozen_subject/doors__index.md.txt`, `doors_sporadic_deep_enders__index.md.txt`, `evidence__index.md.txt`, `evidence_main.py.txt` (searched for L7, P7 only; no hits)
- `collatz/theory/wall/wallb/d2_d3/L199_depth_budget_law/evidence/verify/_index.md` (frontmatter, lines 1-20, for the review's dates; a search for "P7" surfaced its line 89, which was not read further and was not used)
- `collatz/theory/wall/wallb/d2_d3/L199_depth_budget_law/evidence/verify/report.txt` (not read; a corpus-wide search for "L7" surfaced a few of its lines, which were not used for the verdict; the verdict rests on the primary sources listed here)
- `collatz/theory/g0_cycles/L167_marf_no_decrease_certificate/_proof.md` (lines 95-140; searched for P7, L7, "recession", "realization")
- `collatz/theory/g0_cycles/L167_marf_no_decrease_certificate/_index.md` (lines 130-150; searched for P7, L7, "recession reduction")
- `collatz/theory/g0_cycles/_index.md` (searched for L7; no hits)
- `collatz/theory/wall/wallb/d2_d3/L200_beyond_horizon/_index.md` (lines 31-37 and 167-173, via search)
- `collatz/lemmas.md` (rows L167 and L199; confirmed no L7 row)
- whole-tree whole-word search for `L7` at `HEAD`

Historical, the initial state of the repository (2026-07-26 03:37 UTC):

- `math/wall/wallb/d2_d3/L199_depth_budget_law/_index.md` and `_proof.md` (diffed against the frozen copies: byte-identical; line 46 and line 92 read)
- `math/g0_cycles/L167_marf_no_decrease_certificate/_proof.md` (lines 1-75 and 113-121; searched; diffed to the 2026-09-05 state and to today)
- `math/g0_cycles/L167_marf_no_decrease_certificate/_index.md` (searched for P7, "recession reduction", "realiz", L7; lines 144-154; diffed to `HEAD`)
- `math/g0_cycles/_index.md` (lines 755-800)
- `math/lemmas.md` (lines 1-12; row L167; searched for an L7 row)
- `math/wall/wallb/d2_d3/L200_beyond_horizon/_index.md` (lines 31-37) and `_proof.md` (line 72)
- `math/wall/wallb/d4_d5/L204_exclusion_ledger/_index.md` (lines 102, 125, 165) and `_proof.md` (lines 8, 21, 94, 115); `math/wall/wallb/d4_d5/L205_terras_instrument/_proof.md` (line 77) — search hits for "P7" and "recession reduction"
- `wiki/anatomy.md` (lines 210-226), `wiki/weaving.md` (lines 50-62), `AGENTS.md` (line 67) — the claim-id and bare-id rules
- whole-tree searches: whole-word `L7` (per-file counts over the full tree); "Lemma 7" (hits only in SdW-related g0_cycles pages and L375's proof, none relevant); "realiz" over `math/wall/wallb/d2_d3`; "a2-curve"; "P7" and "recession reduction" over `math/wall`, `math/g0_cycles/_index.md`, `math/research`, `math/_index.md`

Historical, the change of 2026-09-05 01:26 UTC ("Separate mathematical theory and research while preserving evidence"):

- `collatz/lemmas.md` (rows L167; searched for an L7 row)
- `collatz/theory/g0_cycles/L167_marf_no_decrease_certificate/_proof.md` (diff endpoints)
- whole-tree whole-word search for `L7`

The change of 2026-09-17 18:18 UTC ("State the mathematics in this repository's words and adopt two harnesses"):

- commit message and the diff of `collatz/theory/wall/wallb/d2_d3/L199_depth_budget_law/_index.md`
- `git log -S` placements for the L199 proof's "P7 of L167" parenthetical and for the g0_cycles index's bare-"L7" note

Git history listings: `git log` for the L199 card and its frozen copy, for L167's proof (with renames), for the first commit adding `evidence/verify/` (2026-07-28 03:16 UTC), and the repository's first forty commits.
