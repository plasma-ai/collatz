---
name: theory/wall/wallb/d4_d5/L571_affine_collapse_repair/evidence/verify/refutation_review/report
title: L571 refutation-charge review
desc: |
  Tier-1 refutation-charge whole-claim review of L571 on 2026-10-07 by a
  fresh-context independent reviewer (Claude Opus 5.5). Attacks: exact
  re-derivation of (i)-(iv), an independent leg at all 36 template cells,
  literal-scope tests, and the off-E transfer of L167's closure. Verdict:
  refuted-as-stated on two scope sentences, and part (v) proof defective
  with its statement unresolved: it rests on L167 at tier 0.
tags: []
sources: []
created: 2026-10-07T21:27:46Z
updated: 2026-10-07T21:27:46Z
---

# L571 refutation-charge review

***

## Subject

- **Reviewer.** Independent reviewer charged to refute, model Claude Opus 5.5,
  fresh context. The reviewer is not the author of L571, did not help construct
  it, and had no earlier context on it, its predecessors or its reviews.
- **Frozen subject, frozen on 2026-10-07.** The `statement:` field of
  `wiki/theory/wall/wallb/d4_d5/L571_affine_collapse_repair/_index.md` (the
  card has no Conventions or Scope paragraphs) and
  `wiki/theory/wall/wallb/d4_d5/L571_affine_collapse_repair/_proof.md`, with the
  evidence program
  `wiki/theory/wall/wallb/d4_d5/L571_affine_collapse_repair/evidence/main.py`
  (the evidence `_index.md` and `evidence/verify/` excluded), the statement
  field and standing row of the premise L167, and no library sources. Read
  through the commissioner's extraction `tmp/review_L571/subject.md` (ignored
  scratch) and, for the program, its path in the tree. Examined 2026-10-07.
- **Claim scope and convention.** Shortcut map `T_{q,c}(n) = n/2` (n even),
  `(q n + c)/2` (n odd), q odd, c = +-1; Syracuse aggregation for orbits of odd
  terms; committed instance (3, +1), twin (3, -1), family axis q in {3, 5, 9};
  templates (K, m) with K in {1, ..., 12}, m in {0, 2, 4},
  t_min = K + m + 6; density means natural density. Parts (i)-(v) of the
  statement, all of them.
- **Code.** `review_legs.py` in this folder, standard library only, exact
  arithmetic, seeded. It runs in under a second and exits nonzero if any
  checked fact or reported witness fails. Its output on 2026-10-07 is
  `review_legs_output.txt` here. Rerun from the repository root:

  ```sh
  python3 wiki/theory/wall/wallb/d4_d5/L571_affine_collapse_repair/evidence/verify/refutation_review/review_legs.py
  ```

## Independence

The reviewer was given only the assignment. Material read: the frozen
extraction named above; `docs/verification.md` whole; `docs/anatomy.md`
section "Tiers"; the evidence program `evidence/main.py`; the L167 row of
`wiki/standing.md`; the repository instructions loaded with the worktree; and
the location of the `Checker` helper in `tools/` (to run the program). Not
read: the L571 card file itself, its evidence `_index.md`, anything under its
`evidence/verify/` other than this folder (which did not exist and was created
here), any earlier review or grade, L167's card body or proof, L204, and any
predecessor of L571. Two exposures, both judged immaterial: a directory
listing of the L571 folder showed file names and sizes only; a `grep` for the
L571 row of `wiki/standing.md` was cut to its first 60 characters, which show
the id and the start of the path and no tier or standing. No message carried
mathematical content. The subject did not change during the review: the
program was run as found, and nothing in the subject paths was edited.

## (a) Restatement

Fix q odd >= 3 and c = +-1.

(i) For an odd integer n_0 of either sign with odd Syracuse terms n_i,
valuations a_i and partial sums A_i, the integer identity
n_i 2^(A_i) = q^i n_0 + c sum_(j<i) q^(i-1-j) 2^(A_j) holds for every i. For
odd M >= 3, n_i mod M is therefore an affine image of n_0 mod M fixed by the
valuation word. So, at any finite depth, any predicate on the sequence of
labels mod M and the word defines the same set of starts as a predicate on
(n_0 mod M, word). No density claim at infinite horizon is made.

(ii) For a template (K, m) and T >= t_min: the depth-t CLIMB layer
{v_2(x + 1) = t} is one class mod 2^(t+1); the CLIMB, DESC, JUMP_X1 and JUMP_X
unions over t >= T are single classes mod 2^T, 2^T, 2^(K+T), 2^(K+T); the
JUMP_X depth-t layer is 2^(K-1) times the class z_t mod 2^(t+2); multiplying
a class mod 2^s by 2^k gives a class mod 2^(k+s). At K = 1 the compound
family {2z : v_2(3z + 1) = t + 1} has depth-t member class mod 2^(t+3) and
depth >= T union -2 inv(3) mod 2^(T+2) (170 mod 512 at T = 7). The four unions
are pairwise disjoint, the compound family is disjoint from them, and the
totals are 2^(1-T) + 2^(1-(K+T)) and, at K = 1 with the compound family,
3 * 2^-T + 2^-(T+2) (13/512 at T = 7).

(iii) Each layer is an arithmetic progression with 2-power step, so it meets
every class mod odd M in share 1/M. A set E with no AP-tail leaves every AP
unbounded outside E, and a set of upper natural density 0 has no AP-tail.

(iv) Negation maps the (3, +1) layers and compound family onto the (3, -1)
ones with residues negated and moduli and densities equal. For each of the six
(q, c) with q in {3, 5, 9}, the parity word of length s is a bijection from
Z/2^s onto {0,1}^s whose all-ones class is -c inv(q - 2) mod 2^s; the six maps
are not the same map, since their anchors differ. No decrease kill at
q = 5, 9 is claimed.

(v) At (3, +1) and (3, -1), for each grid template and every E of upper
natural density 0, no MARF drawn from the witnessed closure inventory has
delta > 0 and n_0 with R(T^K x) - R(x) <= -delta for all x >= n_0 outside E.
Readers outside the inventory are not excluded. Within that scope no s4 or
s4b statement supports a decrease; the argument uses (i)-(iv) and L167's
Farkas closure, cited at tier 0.

## (b) Checklist verdicts

Canonical failure modes:

- **"Almost all" upgraded to "all".** Not found. Part (v) carries the
  exceptional set E with its upper-density-0 quantifier, and Lemma 11 is
  correct as stated.
- **Induction presupposing termination.** Not found. Lemma 1 inducts on the
  step index over a finite depth, Lemma 8(a) on the window s; neither assumes an
  orbit terminates.
- **Probabilistic or averaging heuristics as proofs.** Not found. Every
  density is the exact natural density of a residue class or a finite union.
- **Circular use of an equivalent statement.** Not found. L167 is a premise,
  not a statement equivalent to (v): its statement has no exceptional set, and
  (v) needs a version with one (finding F2).
- **Exceptional sets dropped from density arguments.** No set is dropped:
  Lemmas 10-11 carry E correctly. The transfer of L167's closure to the
  complement of E is unproved in the subject (F2), which is filed under the
  composition pattern below.
- **Finite verification cited as more than base-case coverage.** Not found in
  L571: its proofs of (i)-(iv) are general and its evidence is described as
  checks. L167's statement records a finite mechanical grid (K in {1, 2, 3, 4,
  6, 8, 10, 12}) while (v) uses K in {1, ..., 12}; (v) therefore relies on
  L167's general prose-level theorem, which is a tier-0 premise (F1).
- **Relaxed or averaged system standing in for the actual objects.** Not
  decidable in the subject: the Farkas closure, a linear system of limiting
  inequalities, is L167's and is not stated here. Whether its limit
  inequalities are realized by the actual integers off E is exactly F2.
- **2-adic conjugacy misuse (Collatz item).** Not found. The twin transport
  uses the integer conjugacy T_{3,-1}(-x) = -T_{3,+1}(x) on Z (checked in Leg
  F) and moves only residue classes mod 2^e and their natural densities, which
  negation preserves on the positive integers. Lemma 8's anchor is a fixed
  point mod 2^s, a finite statement.

Named patterns:

- **Model-class transport instead of entailment.** Not found in a form that
  breaks the claim. The s4b extension (a general residue alphabet) is reduced
  to s4 by content (Corollary 3 for odd moduli; for 2-power moduli, Lemma 8
  makes residues word data at a deeper window), not by syntactic analogy. The
  definition of s4/s4b is only parenthetical (F5).
- **Uniformity from finitely many instances.** Not found in L571's own
  lemmas: Lemmas 4-9 are proved for all t, K, T and every odd q. The
  dependence on L167 for unlisted K is F1.
- **Extremal claims in the claim's own units.** The only extremal sentences
  are "positive for every finite T, arbitrarily small as T grows" for
  2^(1-T) + 2^(1-(K+T)); both are immediate in these units. Pass.
- **Consequence sentences are claim surfaces.** Each attacked separately.
  Pass: "hence for EVERY predicate Phi ... exact set equality" (given that Phi
  reads only labels mod M and the word); "can never remove a family"; "every E
  of upper natural density 0 contains no AP-tail"; "the corrected compound row
  transports verbatim to (3, -1)"; "every word-defined family has the same
  class count". Fail: "the six bijections are NOT the same map -- their
  all-ones anchors already differ" is false at s = 1 (F3); "the K = 1 compound
  family is disjoint from all four" is false read literally (F4). Unresolved:
  "no statement of shape s4 or s4b supports a decrease" (F1, F2, F5).
- **Carry hypotheses actually used.** Fail (F2, F5). The off-E argument uses
  a property of L167's closure (its inequalities are limits along the AP
  layers with pinned reads) that is neither stated as a hypothesis nor
  proved; and the inventory that scopes (v) does not determine which MARFs
  (which reading sets U) are covered.
- **A composition inherits its unproved premises.** Fail (F1, F2). The
  verdict (v) composes (i)-(iv) with L167's closure; L167 stands at tier 0
  and its statement does not assert the off-E clause (v) consumes.
- **Reproducibility notes are claims.** Rerun on 2026-10-07 from the
  committed bytes: `evidence/main.py` printed `ALL CHECKS PASS (12 checks)` in
  both modes, in 0.36 s (full) and 0.11 s (`--quick`), matching its stated
  runtimes. The proof's sentence that Lemma 8 is "verified exhaustively through
  s = 13 for all six (q, c)" matches the full-mode call. One docstring line
  overstates coverage (F6).
- **Verifier quotations are claims.** Inapplicable to this reviewer: the
  card's standing text is outside the subject. The proof's remark that L204 is
  "refuted as stated" was not checked; L204 is outside the read set and is not
  consumed.
- **Verdict words spelled in full.** The subject writes "refuted as stated"
  in full; this report writes every verdict in full. Pass.
- **Certified-bracket functions fail loudly.** Inapplicable: the L571
  program uses exact integers and Fractions and no enclosures. The enclosure of
  log2 3 in L167's statement belongs to L167.
- **A harness leg with no failing input is decoration.** Partial fail (F6):
  three author legs cannot fail. Every leg of this review names its failing
  input under (d) and in the code: a wrong class, a near-miss member, a
  disjointness clash, a wrong total, or a reported witness that does not hold.
- **A gate that reads caches.** Not found. The program recomputes every
  object on each run and reads no stored output.

## (c) Weakest steps, re-derived

**1. Moving L167's closure off E (Theorem 12, last paragraph).** The decrease
hypothesis is assumed only for x >= n_0 outside E. A Farkas closure combines
finitely many limiting inequalities, each obtained by evaluating R(T^K x) - R(x)
along a sequence of x tending to infinity. The transfer works only if every such
sequence can be taken inside a set that E cannot exhaust. Lemmas 10-11 give this
for arithmetic progressions: if E has upper density 0, each AP has infinitely
many members outside E. So the step is sound when every inequality of L167's
system is the limit of R(T^K x) - R(x) along an AP on which all reads
nu_2(u(x)), nu_2(u(T^K x)), x mod 2^m and T^K x mod 2^m are constant. I checked
by hand that this holds on the depth-t CLIMB layer for the reads
U = {x, x + 1, x - 1, x + 3, 3x + 1} once t >= K + m + 2: there x + 1 = 2^t u
with u odd, T^K x + 1 = 3^K (x + 1)/2^K has valuation t - K, T^K x is odd, every
other read of x and of T^K x equals 0 or 1, both x and T^K x are -1 mod 2^m, and
the log2 term tends to K (log2 3 - 1). The subject, however, does not state
L167's inequality system (C1)-(C4), the definitions it uses for CLIMB, DESC,
JUMP_X1 and JUMP_X, or the sequences along which L167 takes its limits; L167's
statement field shows none of them. The step therefore rests on L167's unstated
internals, at tier 0. If any L167 inequality were witnessed only along a sparse
sequence, such as the all-ones starts x = 2^t - 1, a set E of density 0 could
contain all of those witnesses, and the transfer would fail.

**2. Disjointness at K = 1 (Lemma 6).** For T >= 2 the four unions at depth
at least T are classes; CLIMB members x satisfy x = -1 mod 2^T, so
3x + 1 = -2 mod 2^T and v_2(3x + 1) = 1, while odd JUMP_X members have
v_2(3x + 1) >= T + 1; DESC has v_2 >= T > 1; JUMP_X1 at K = 1 has v_2 = 1 with
parameter y = -1 mod 2^T, so v_2(3y + 1) = 1, while the compound union's
parameter has v_2(3z + 1) >= T + 1. All five unions are pairwise disjoint,
and Leg B confirms this by class intersection at all 36 cells and T in
{t_min, t_min + 3, t_min + 11}. The same computation shows that the compound
family's depth-0 layer (v_2(3z + 1) = 1) contains all of JUMP_X1 at K = 1,
so the sentence holds only for the compound union at depth >= T (F4).

**3. Lemma 8 (anchor sheet).** If x = y mod 2^s, then the shortcut images
agree mod 2^(s-1), so the length-s word depends only on x mod 2^s. If two
classes have the same word, their images agree mod 2^(s-1) by induction, and
inverting the branch (multiply by 2, subtract c, multiply by q^-1 mod 2^s)
gives x = y mod 2^s. With 2^s classes and 2^s words the map is a bijection.
The odd-branch fixed point xi = -c/(q - 2) mod 2^s has iterates congruent to
xi mod 2^(s-j), so they are all odd and its word is all ones. This is right
for every s >= 1. The six anchors -c inv(q - 2) coincide in pairs when
q - 2 = +-(q' - 2) mod 2^s, that is 3 = +-1, 7 = +-1 or 7 = +-3 mod 2^s, so
they are pairwise distinct only for s >= 4. Leg E tabulates s = 1..10: the
number of distinct maps is 1, 2, 6, 6, ... and of distinct anchors 1, 2, 4,
6, ...

## (d) Strongest attack

**The attack.** Part (v) is stronger than L167's statement: L167 says no MARF
decreases at every x >= n_0, while (v) says none decreases at every
x >= n_0 outside an arbitrary E of upper natural density 0. As a black box,
the first does not imply the second. The question is whether the subject
proves the second. The proof's route is: the killer layers are APs (Lemma 5),
E cannot contain an AP-tail (Lemma 11), so each layer has members off E
above every threshold (Lemma 10), and "L167's Farkas combination ... closes
on those witnesses". I tried to complete or break this from the subject alone.

**Result.** The AP half holds: Legs B, C and G confirm every layer is the
stated class at the real cells, and the AP survival argument is correct.
The other half cannot be completed from the subject, because the inequality
system, the families' L167 definitions and the witness sequences are not in
it. The sparse-witness scenario in (c) step 1 shows the gap is real and not a
formality: a density-0 set such as {2^t - 1 : t >= 1} would remove an
all-ones witness sequence while leaving every AP layer intact. Whether L167's
closure uses such sequences is a fact about L167's proof, and L167 stands at
tier 0. So the attack does not refute (v) but shows that its proof is
incomplete in the subject (F1, F2). I found no counterexample to (v): on the
depth-t CLIMB layers I checked, every read is constant, which supports the
expected transfer.

**Other attacks, all failed except the two literal-scope findings.**
(i) at random odd starts of both signs below 2^200, 25 odd steps, all six
(q, c), all odd M from 3 to 51, run on the shortcut map rather than on
valuations (Leg A). (ii) at every one of the 36 cells and three depths, with
classes derived by 2-adic algebra and tested against the valuation
predicates on random members and random near-misses (Legs B, C). (iii) for
every layer AP with K up to 12, t up to 16 and odd M up to 45 (Leg G). (iv)
twin conjugacy on |x| < 5000 and negated compound residues for t up to 11
(Leg F). Literal readings of the scope sentences (Legs D, E) gave F3 and F4.
Each leg fails on a wrong class, a near-miss that satisfies the predicate, a
class clash, a wrong total, or a reported witness that does not hold.

## (e) Dependencies

Consumed rows, derived again from the frozen bytes: **L167** only. L167 is
consumed by (v) and Theorem 12 (the Farkas closure, including its K = 1
compound closure and its twin mirror) and supplies the MARF definition and
the names of the killer families and of the system (C1)-(C4). L204 is named
only as the predecessor whose row is repaired, with the dependency
explicitly declined, so it is not an (e) citation. No other ledger row is
named. This matches the commissioner's list; no consumed row is omitted.

Standing read at filing, from `wiki/standing.md` on 2026-10-07:

```text
| L167 | marf no decrease certificate | g0_cycles | proved | 0 |  |
```

(The link in the second column is shortened to its text; the row is otherwise
as read.)

L167 stands at tier 0 with no stale mark. It is load-bearing for (v), so (e)
**fails**. Parts (i)-(iv) consume no premise. MARF is defined in L167's
statement field and is well-defined from it. The families are defined
explicitly in L571's Lemma 5, so (ii)-(iv) stand without L167. Statement (v)
is not phrased as conditional on L167: it states the verdict outright and
cites L167 at tier 0, so the conditional-hypothesis exception does not apply.

## Findings

**F1. Tier-0 load-bearing premise (fails (e)).** Part (v) and Theorem 12
rest on L167's Farkas closure, which stands at tier 0 (author-recorded). The
subject says so itself ("cited at tier 0"). Under the report contract, a
tier-0 load-bearing citation fails the audit. Status of (v): **proof
defective; statement unresolved**.

**F2. The clause consumed from L167 is not in L167's statement (unproved
load-bearing step).** L167's statement asserts no MARF decreases at all
x >= n_0. Theorem 12 needs the stronger claim that the closure still holds
when the inequalities are required only off a set E of upper density 0. That
follows only if each of L167's inequalities is a limit along an AP layer with
constant reads, which neither L167's statement nor L571's subject states or
proves; (C1)-(C4) do not appear in the subject. Repair: state and prove the
off-E closure here (list the limiting inequalities, show each is a limit along
an AP layer with pinned reads, and give the Farkas combination), or make (v)
explicitly conditional on that clause.

**F3. Refuted-as-stated: the distinctness sentence in (iv) at small windows.**
The statement asserts, with the window s unrestricted, that "the six
bijections are NOT the same map -- their all-ones anchors already differ".
Witness: at s = 1 every one of the six maps sends x mod 2 to its parity, so
they are one map, and all six anchors equal 1 mod 2. The anchors are not
pairwise distinct at s = 2 or 3 either (2 and 4 distinct values; Leg E). The
proof's Lemma 8 covers s >= 1 and asserts anchor distinctness only for s >= 4,
but the statement carries no floor. Not load-bearing for (v). Repair: restrict
the sentence to s >= 4 (or say the maps are pairwise distinct for s >= 3 and
the anchors for s >= 4).

**F4. Refuted-as-stated: "the K = 1 compound family is disjoint from all
four" read literally.** In (ii) the compound family is defined for all depths
t, and only its union at depth >= T is disjoint from the four unions.
Witness: at K = 1, T = 7, x = 254 = 2 * 127 lies in JUMP_X1 at depth >= 7
(v_2(127 + 1) = 7) and in the compound family at depth t = 0
(3 * 127 + 1 = 382 = 2 * 191). In fact every JUMP_X1 member at K = 1 lies in
the compound depth-0 layer (Leg D, overlap density 2^-8 at T = 7). The proof
(Lemma 6) uses the union at depth >= T, which is correct. Repair: say "the
K = 1 compound union at depth >= T".

**F5. The scope of (v) is not well-defined.** A MARF is a function fixed by
a template (K, m, U) and its coefficients. The statement quantifies over a
"MARF R drawn from the witnessed closure inventory", where the inventory is a
list of residue-class families, and fixes templates as (K, m) with no U. The
statement therefore does not say which reading sets U the verdict covers. The
consequence "no statement of shape s4 or s4b supports a decrease" defines s4
and s4b only by parenthetical names and holds only under the upper-density-0
quantifier of the frame; an exceptional set of small positive density (the
priced word-side eating of (ii)) is not covered. Repair: name the covered U
(for example L167's primary set and K = 1 set, with scale-independent forms)
and tie the s4/s4b sentence to the density-0 quantifier.

**F6. Evidence harness overstates coverage, with decoration legs.** In
`evidence/main.py`, docstring item 5 says the four unions are "pairwise
disjoint ... on all 36 (K, m) cells", but `ledger_totals_ok` only compares two
algebraic forms of the same closed-form total, which cannot fail; disjointness
is enumerated only at K = 1, T = 7 (`five_family_census_ok`). The second test in
`joint_reconstruction_ok` compares a word with itself, and
`ap_tail_instances_ok` cannot fail at its parameters. The mathematics is
unaffected: Lemma 6 is proved in general, and Leg B checks all 36 cells
independently. Repair: delete or replace the tautological legs and correct the
docstring.

## Verdict

The refutation charge **succeeds**; the claim is not warranted at tier 1.

- **(v):** proof defective; statement unresolved. It rests on L167 at tier 0
  (F1), through a clause L167's statement does not assert (F2), with an
  undetermined scope (F5). No counterexample to (v) was found.
- **(iv), anchor distinctness sentence, and (ii), compound disjointness
  sentence:** refuted-as-stated as literally scoped, with exact witnesses
  (s = 1; x = 254). Both are precision defects that the proof's own
  restrictions repair, and neither is load-bearing (F3, F4).
- **(i), (iii), and the rest of (ii) and (iv):** survived every attack,
  including an independent check at all 36 template cells.

The frozen statement as a whole is therefore refuted-as-stated on the two
narrow sentences of F3 and F4, and its verdict part (v) is proof defective
with its statement unresolved. A repaired statement would need the two
window and depth floors, a determined scope for (v), and either a proof
here of the off-E closure or a tier-1 premise that asserts it, followed by a
fresh blind review.
