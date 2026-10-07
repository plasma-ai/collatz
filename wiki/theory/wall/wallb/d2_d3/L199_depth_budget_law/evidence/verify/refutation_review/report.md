---
name: theory/wall/wallb/d2_d3/L199_depth_budget_law/evidence/verify/refutation_review/report
title: L199 refutation review
desc: |
  2026-10-07 tier-1 refutation-charge whole-claim review of L199 by a
  fresh-context reviewer (Opus 5.5). Attacks: the window bijection, the
  membership boundary, the anchor, the c = 1 corollary, the fence and the
  Scope sentences, with four exact legs. Verdict: refuted-as-stated. An
  explicit residue-class family realizes horizon endpoint depth growing
  with the scale, and the fence's open question has a short proof.
tags: []
sources: []
created: 2026-10-07T21:32:41Z
updated: 2026-10-07T22:08:35Z
---

# L199 refutation review

***

## Subject

**Reviewer.** A fresh-context reviewer, model Opus 5.5, charged to refute.
The reviewer is not the author of L199, did not help construct it, and had
no prior context on it. The review ran in isolation from the author's
working context and received only the assignment.

**Frozen subject, frozen on 2026-10-07.** The `statement:` field of
`wiki/theory/wall/wallb/d2_d3/L199_depth_budget_law/_index.md` with its
Conventions and Scope paragraphs; the proof
`wiki/theory/wall/wallb/d2_d3/L199_depth_budget_law/_proof.md`; the
evidence program `wiki/theory/wall/wallb/d2_d3/L199_depth_budget_law/evidence/main.py`
with `evidence/assets/` (the evidence index and `evidence/verify/` are
excluded); the statement field and standing row of the premise L195. The
subject cites no library sources. The reviewer read the commissioner's
extraction of exactly this cut, prepared on 2026-10-07, and examined it on
2026-10-07.

**Claim scope and convention.** q = 3 and T(n) = (3n+1)/2 for odd n, n/2
for even n. Window data and reads are as on L195: the k-window from x has
the parity word of x, T(x), ..., T^(k-1)(x), endpoint T^k(x), and the
schedule s1 is k(x) = floor(c log2 x). The horizon endpoint depth is
nu2(T^(k0)(x) + 1). "Class-guaranteed" means forced by the residue class
of the start alone, uniformly over all its members at all scales. The
claim's parts are the bijection lemma, the budget consequence and its
anchor sharpness, the c = 1 horizon corollary with its L167 consequence,
the c < 1 remark, the fence with its census, and the NOT-claimed list.

**Independent code.** Four legs and their outputs sit in
`wiki/theory/wall/wallb/d2_d3/L199_depth_budget_law/evidence/verify/refutation_review/`:

- `leg_a_lemma_boundary.py`: the lift identity, the bijection for every
  k + d <= 14, the membership boundary at n = 2..16, the anchor and its
  mod 2^(n+e) variant to n = 64, the restricted-reading corollary, and
  the anchor family as a d = 1 family.
- `leg_b_census.py`: the horizon census by a residue-tree walk that never
  iterates a block member, at n = 4..22.
- `leg_c_deep_enders.py`: the deep-ender construction of finding 1 and
  finding 2, for D = 1..80, and the depth-growing residue-class family at
  n = 2..120.
- `leg_d_fixed_vector.py`: the fixed window datum of finding 4 at 200
  scales.

Each `*_output.txt` file holds that leg's output. Run every leg from the
repository root with
`sh wiki/theory/wall/wallb/d2_d3/L199_depth_budget_law/evidence/verify/refutation_review/run_all.sh`,
or one leg with `uv run --no-sync python <leg path>`. All arithmetic is
exact integer arithmetic; the four legs finish in a few seconds. Each leg
exits nonzero on a failed check.

## Independence

The reviewer worked from a fresh context with no part in L199's
construction. Material read:

- the extraction of the frozen subject described above;
- `docs/verification.md` in full and `docs/anatomy.md` section "Tiers";
- the evidence program `evidence/main.py`, run verbatim in full mode
  (17 checks pass, under one second) and with `--quick` (16 checks pass);
- `tools/__init__.py`, only the `Checker` and `evidence_parser` sources,
  to confirm that the program recomputes and reads no cache;
- the metadata of `evidence/assets/`: `frozen_subject/provenance.json`,
  `frozen_author_rerun/README.txt`, `frozen_author_rerun/manifest.json`
  and the archive's member list;
- the header of `wiki/standing.md` and its rows for L167, L195, L196, L200
  and L301; a search of that file for stale marks also showed the rows of
  L302, L303 and L585, which are unrelated.

The subject stayed unchanged. The proof text in the extraction equals the
body of `_proof.md` in the tree, compared by program, and the evidence
program run was the frozen path. The reviewer edited nothing outside the
record folder.

Exposure, disclosed for the grader's materiality ruling:

- The asset metadata state that the snapshots under
  `evidence/assets/frozen_subject/` preserve the pages of a 2026-07-27
  subject reviewed by an earlier fresh-context whole-row verification, and
  that one of its legs ("leg H") reran the author program. The reviewer did
  not read the snapshot pages or extract the archive. No verdict, attack
  or grade text was seen.
- One directory listing of `evidence/verify/` showed file names only:
  `_index.md`, `leg_a_bijection_inverse.py`, `leg_b_budget_floor.py`,
  `leg_c_anchor.py`, `leg_d_horizon_forcing.py`, `leg_e_census_words.py`,
  `leg_f_schedule.py`, `leg_h_author_rerun.sh`, `report.txt`, `run_all.sh`
  and `statement_comparison`. No file in it was opened. The attacks that
  decide this review (the backward deep-ender construction and the fixed
  datum family) are not suggested by these names.

Not read: the card `_index.md` itself, the evidence index, any content
under `evidence/verify/` other than this record folder, the pages of L167,
L196, L200 and L301, and the door page the proof links.

## (a) Restatement

Fix q = 3 and the map T above.

1. **Lemma.** For all integers k, d >= 0, the residue of x mod 2^(k+d)
   determines the k-letter parity word of x and T^k(x) mod 2^d, and this
   map from Z/2^(k+d) to {0,1}^k x Z/2^d is a bijection.
2. **Budget.** A prescribed k-letter word together with a prescribed
   endpoint residue mod 2^d is carried by exactly one class mod 2^(k+d).
   Every class mod 2^(k+d) meets the block [2^(n-1), 2^n) if and only if
   k + d <= n - 1; when k + d > n - 1, each class has at most one member
   in the block.
3. **Sharpness.** The anchor class C_n of 2^n - 1 mod 2^n forces the word
   1^(n-1) and an odd endpoint (k + d = n) and holds exactly one block
   member, 2^n - 1, at every n. The class of 2^n - 1 mod 2^(n+e) forces
   the same word and the endpoint mod 2^(e+1), so the excess e + 1 is
   unbounded while one member remains.
4. **Corollary.** Under s1 with c = 1 the window at scale n is
   k0 = n - 1. Hence class-guaranteed families have zero depth budget:
   no residue-class family realizes horizon endpoint depth that grows with
   the scale. Consequently L167's jump directions +e_(x+1) and +e_x are
   class-unrealizable at c = 1, and the realization hypothesis of L167's
   recession reduction (P7 of its proof) fails for the class-family
   method at that schedule. For c < 1 the budget is about n(1 - c).
5. **Fence.** Only class-guaranteed realization is excluded. Sporadic
   deep-ending windows exist: the exhaustive census at n in {16, 18, 20}
   gives, at n = 18, the depth counts 65359, 33018, 16395 for depths
   0, 1, 2, roughly 2^(n-2-d) at exact depth d (a heuristic), and one
   member at depth 15 = k0 - 2. Existence of such windows at unbounded
   scale is open in both directions, and its proof would re-arm the jump
   directions sporadically.
6. **Not claimed:** sporadic realization at unbounded scale, anything at
   c > 1, and any census beyond the three scales.

The Scope paragraph adds: the corollary and fence consume only the
guaranteed-membership form, and "at c = 1 the window length is tied to
the scale, so no fixed increment vector is realized at arbitrarily large
starts at all".

## (b) Checklist verdicts

- **"Almost all" upgraded to "all":** not applicable. The claim makes no
  density statement; the census heuristic is labeled a heuristic.
- **Induction that presupposes termination:** pass. The lemma's induction
  on k runs over finite residue levels and needs no orbit to terminate.
- **Probabilistic or averaging heuristics presented as proofs:** pass. The
  2^(n-1-d) count is called a heuristic and supports nothing.
- **Circular use of an equivalent statement:** pass. None found.
- **Exceptional sets dropped from density arguments:** not applicable.
- **Finite verification cited as more than base-case coverage:** pass.
  The lemma's machine instances illustrate a proved lemma, and the census
  is stated as exhaustive at three scales only.
- **Convergence of a relaxed or averaged system:** not applicable.
- **Model-class transport instead of entailment:** not applicable. No
  axiom system or certificate class is classified.
- **Uniformity from finitely many instances:** pass. The lemma, the
  boundary and the anchor hold for all parameters by proof; legs A and C
  check instances only.
- **Extremal claims audited in the claim's own units:** pass for the
  sharpness and maximum sentences. Leg A computes per-class block counts
  for every modulus exponent M = 0..n+3 at n = 2..16, and leg B confirms
  that depth 15 is the n = 18 maximum with a single member.
- **Consequence sentences are claim surfaces:** **fail.** "No
  residue-class family realizes endpoint nu2-depth growing with the scale"
  is false (finding 1). The fence's "existence at unbounded scale is OPEN"
  is settled (finding 2). The Scope sentence on fixed increment vectors
  fails under the setting's window data (finding 4).
- **Carry hypotheses actually used:** **fail.** The corollary's proof uses
  the hypothesis that every class of the family's modulus meets the block,
  that is, modulus at most 2^(n-1). The statement does not carry this
  hypothesis, and its own anchor family violates it (finding 3).
- **A composition inherits its unproved premises:** pass, with a limit.
  L195 supplies definitions only (section (e)). The L167-facing sentences
  rely on the proof's paraphrase of P7, which this review could not check
  against L167.
- **Reproducibility notes are claims:** pass. The program's docstring
  promises a full run under 60 s and a `--quick` run without n = 20; both
  reran verbatim and passed (17 and 16 checks).
- **Verifier quotations are claims:** not applicable to the reviewer. The
  subject quotes no verifier; card standing is outside the subject.
- **Verdict words spelled in full:** pass in this report.
- **Certified-bracket functions fail loudly:** not applicable. There are no
  numeric enclosures; `s1_window` is exact and asserts its bracket.
- **A harness leg with no failing input is decoration:** minor finding.
  Every check can fail. However, check 4's label claims "zero depth budget
  for class-guaranteed families" while testing only the s1 window
  arithmetic, and check 2's label claims "(sporadic, not class-forced)"
  while testing only that each class has at most one member (finding 5).
- **A gate that reads caches:** pass. The program recomputes every
  quantity, and `Checker` only records booleans.
- **2-adic conjugacy misuse:** pass. The lemma is used at finite residue
  levels and holds for the integers through the lift identity
  T^k(r + 2^k t) = T^k(r) + 3^o t, which leg A checks on integer lifts.

## (c) Weakest steps re-derived

**1. The bijection lemma (holds).** For x == r mod 2^k, the first k
letters of x and r agree. Each step either halves or applies (3x+1)/2,
so T^k(r + 2^k t) = T^k(r) + 3^o t, where o is the number of odd letters.
Thus a class mod 2^(k+d) (t fixed mod 2^d) fixes the word and T^k mod 2^d.
Two classes that differ mod 2^k have different words: if r and r' agree
mod 2^i but not mod 2^(i+1), with i < k, the lift identity at level i
gives T^i(r') - T^i(r) = 3^(o_i) (r' - r)/2^i, an odd number, so the
i-th letters differ. Two classes that agree mod 2^k differ in t mod 2^d,
and 3^o is a unit mod 2^d, so their endpoints differ mod 2^d. The map is
injective between sets of equal size. The proof's induction on k is also
correct: on odd x = 2s + 1, T(x) = 3s + 2 is a bijection of s mod
2^(N-1). Leg A checks injectivity for every k + d <= 14.

**2. The corollary's step "members guaranteed at every scale forces
k0 + d <= n - 1" (fails as written).** The criterion k + d <= n - 1 holds
exactly when every class of modulus 2^(k+d) meets the block. A single
class of modulus 2^M with M > n - 1 meets the block exactly when its least
residue lies in [2^(n-1), 2^n). The class alone decides this, so when the
member exists it is forced by the class, not sporadic. The anchor C_n is
such a class: d = 1, k0 + d = n, and its member 2^n - 1 lies in every
block. Under the proof's own family description ("one residue class per
scale, members guaranteed at every scale, endpoint nu2-depth at least d"),
the anchor family has d = 1, so "forces d = 0" is false. What the
argument does prove is the restricted statement: no class of modulus at
most 2^(n-1) forces horizon depth >= 1 on all its members. Proof: such a
class contains 2^(n-M) classes mod 2^n. By the lemma (k = n - 1, d = 1),
their (word, endpoint parity) pairs are distinct, but only 2^(n-1-M)
words extend the class's M-letter prefix. So both endpoint parities occur.
This also fills the unargued step "needs its class to guarantee the full
length-k0 word". Leg A checks the restricted statement at n <= 12.

**3. The fence's "existence at unbounded scale is OPEN" (fails).**
Theorem: for every D >= 1 and every residue a mod 2^D there is a start x0
such that, with j = floor(log2 x0), T^j(x0) == a mod 2^D.

Proof. Choose o with 3^o >= 2^(D+3). The interval [5*3^o/4, 2*3^o) has
length at least 6*2^D. It therefore contains three consecutive members of
the class a mod 2^D, which are distinct mod 3, so it contains one, y,
with 3 not dividing y. Now walk backward from v = y. Let a0 in {0, 1}
make 2^(a0) v == 2 mod 3. For a' in {a0, a0 + 2, a0 + 4}, the values
2^(a'+1) v mod 9 are three distinct residues == 1 mod 3. At most one of
them is 1, so some a' <= a0 + 2 <= 3 gives
w = (2^(a'+1) v - 1)/3 not divisible by 3. Then w is odd, T(w) = 2^(a') v,
and a' halvings reach v. Doing this o times gives x0 and
j = sum(a'_i + 1) <= 4o with T^j(x0) = y along a word with o odd letters.
In the forward identity 2^j y = 3^o x0 + c we have
c = sum_r 3^(o-r) 2^(p_r) with p_r <= j - 1 - (o - r), so
0 < c / (3^o 2^j) < (1/2) sum_r 3^(-r) = 1/4. Hence
x0 / 2^j = y / 3^o - c / (3^o 2^j) lies in (1, 2), so
floor(log2 x0) = j and the c = 1 window from x0 is exactly this walk. QED

Doubling keeps the horizon endpoint: T(2x) = x, and floor(log2 2x) =
floor(log2 x) + 1. So the maximum horizon depth M(n) over block n is
nondecreasing, and taking o = floor((n-1)/4) and D = floor(o log2 3) - 3
gives M(n) >= floor(log2 3 * floor((n-1)/4)) - 3: linear growth. Leg C
builds and replays the witnesses for D = 1..80 (for example depth 80 at
n = 116) and the same with a = 0 (nu2(T^k0(x0)) >= D, the x read). Leg B
confirms M(n) is nondecreasing at n = 4..22 (M(22) = 18).

## (d) Strongest attack

The strongest attack builds a residue-class family that realizes horizon
endpoint depth growing with the scale, in exactly the form of the
statement's own anchor family. For each scale n, let x_n be a block-n
start of maximal horizon depth d_n = M(n). Let K_n be its class
mod 2^((n-1)+d_n). By the lemma (k = n - 1, d = d_n), every member of K_n
has the same (n-1)-letter word and an endpoint == -1 mod 2^(d_n): depth
d_n or more, uniformly over all members at all scales. That is the
Conventions paragraph's definition of class-guaranteed. Since
2^((n-1)+d_n) >= 2^n > x_n, x_n is the least residue of K_n, so K_n holds
exactly one block member, and the class decides it. The anchor C_n is the
case d = 1, x_n = 2^n - 1, and the statement says that C_n
"class-guarantees" its word and endpoint. By weakest step 3,
d_n >= floor(log2 3 * floor((n-1)/4)) - 3 grows without bound. Leg C
verifies the family at n = 2..120, with d_n rising from 1 to 80 and the
guarantee checked on lifts up to 2^40 times the modulus.

The attack succeeds against the corollary sentence "class-guaranteed
families have ZERO depth budget: no residue-class family realizes endpoint
nu2-depth growing with the scale". Its exact witness is the family
{K_n} in leg C. The author could defend the corollary only by reading
"class-guaranteed family" as "family whose modulus is at most the block
length", the every-class membership criterion. The Conventions paragraph
does not say this, and the statement itself contradicts it by applying
"class-guarantees" to C_n, one past the boundary. Under that reading the
corollary is true (weakest step 2), but it only restates the definition,
and the fence's open question is then exactly the question weakest step 3
settles.

The attack does not claim that L167's jump directions are re-armed. P7's
full requirements (other reads, the odd count and the window length) lie
outside this review's read set. The statement's own test, that the jump
directions "acquire their growing D-read exactly from endpoint depth
growing with scale", is met by {K_n}: on doubled starts x_n is even, so
D_(x+1) = nu2(T^(n-1)(x_n) + 1) >= d_n. The sentence "class-unrealizable
at c = 1" therefore fails under the same reading as the corollary.

## (e) Dependencies

The standing rows were read in `wiki/standing.md` at verdict filing on
2026-10-07:

| row  | status  | tier | stale mark | role in the subject                   |
| ---- | ------- | ---- | ---------- | ------------------------------------- |
| L195 | proved  | 0    | none       | definitions (setting and window data) |
| L167 | proved  | 0    | none       | target of the corollary's consequence |
| L196 | proved  | 0    | none       | explanatory parenthetical (c < 1)     |
| L200 | proved  | 0    | none       | pointer in the NOT-claimed list       |
| L301 | refuted | 0    | none       | motivational mention in sharpness     |

- **L195** (listed by the commissioner) supplies only definitions: the
  MARF potential, the growing-window certificate, the window data and the
  s1 schedule. Each is an explicit formula that is well defined without
  L195's asserted instrument agreement. The lemma, the budget, the anchor
  and the corollary use none of L195's asserted results. It is
  definitional material, not a load-bearing (e) citation. If the grader
  rules it load-bearing, (e) fails on it, since it stands at tier 0.
- **L167, L196, L200, L301** appear in the frozen bytes but were not
  listed by the commissioner. This review finds none of them consumed as a
  premise of the law's validity. L167 is the target of a consequence
  sentence: its P7 content enters only through the proof's paraphrase,
  which could not be checked within the read set. L196 and L200 are
  pointers. L301 is a motivational mention, and its row stands refuted.
  No assignment defect is claimed; the grader resolves the classification.

The verdict below does not depend on any dependency's standing.

## Findings

1. **Refuted-as-stated: the corollary's consequence sentence (CONFIRMED).**
   "Class-guaranteed families have ZERO depth budget: no residue-class
   family realizes endpoint nu2-depth growing with the scale" is false
   under the Conventions definition of class-guaranteed and the statement's
   own use of it for C_n. Witness: the family {K_n} of section (d), with
   depth at least floor(log2 3 * floor((n-1)/4)) - 3. It is verified
   exactly at n = 2..120 in `leg_c_deep_enders.py`. The dependent sentence
   "L167's JUMP_X1 / JUMP_X recession directions are class-unrealizable at
   c = 1" falls with it under the same reading.
2. **False status: the fence's "existence at unbounded scale is OPEN ...
   (open both ways)" (CONFIRMED).** Horizon deep-enders of every depth
   exist, with maximum depth growing at least linearly in the scale
   (weakest step 3, a complete proof). The same construction gives deep
   x reads (nu2(T^k0(x)) >= D). This holds under either reading of
   "class-guaranteed". The NOT-claimed item "nothing about sporadic
   realization at unbounded scale (open both ways)" is false in the same
   way for the existence direction.
3. **Proof defect: the corollary's derivation applies the every-class
   membership criterion to a single class (CONFIRMED).** The step "members
   guaranteed at every scale ... k0 + d <= n - 1 forces d = 0" is refuted
   by the anchor family (d = 1, its member forced at every scale). The
   Consequence paragraph's "a sporadic member, present or absent according
   to where the class representative happens to fall, never class-forced"
   is false as mathematics, because the class alone decides membership.
   The hypothesis "modulus at most 2^(n-1)" is used but not carried. Under
   that hypothesis, the corrected pigeonhole of weakest step 2 proves the
   restricted corollary.
4. **Scope sentence fails under the setting's window data (PLAUSIBLE).**
   "At c = 1 the window length is tied to the scale, so no fixed increment
   vector is realized at arbitrarily large starts at all." For odd j >= 3,
   x0 = (2^(j+2) - 2)/3 has c = 1 window k0 = j, endpoint 4, and window
   data (o, D_x, D_(x+1), D_(x-1), D_(x+3), D_(3x+1), h0, h1, cp) =
   (1, 1, 0, 0, 0, 0, 10, 4, 2), with h0 and h1 read mod 2^4, at every
   such j. These are the window increment data L195 defines, so one fixed
   datum is realized at arbitrarily large starts (verified to 2^402 in
   `leg_d_fixed_vector.py`).
   The sentence is true only if the window length k or the log increment
   is a coordinate of "increment vector". The subject does not define the
   term, and L167's definition is outside the read set, hence PLAUSIBLE.
   The proof's version ("by any class") is not attacked here.
5. **Evidence labels overclaim (minor).** Check 4 of `evidence/main.py` is
   labeled "zero depth budget for class-guaranteed families" but tests
   only the s1 window values at block endpoints. Check 2 is labeled
   "(sporadic, not class-forced)" but tests only that each class has at
   most one member. The computations are correct, but the labels state
   conclusions the checks do not test, and finding 3 shows one of them is
   false.

**Parts that survive attack.** The lemma (weakest step 1; leg A,
k + d <= 14). The every-class membership boundary and the one-member bound
(leg A, n = 2..16). The anchor's word, endpoint, single member and
mod 2^(n+e) excess (leg A, n <= 64, e <= 20). The c < 1 budget
approximation n - 1 - floor(c log2 x) ~ n(1 - c). The census sentences:
n = 18 leads 65359, 33018, 16395, one member at depth 15 = k0 - 2, and
15 is the maximum. These are reproduced by leg B's residue-tree route,
which shares no iteration code with the author program. The author
program reran verbatim with all checks passing.

## Verdict

**refuted-as-stated.** The frozen statement's corollary sentence "no
residue-class family realizes endpoint nu2-depth growing with the scale"
is false under the statement's own definition of class-guaranteed, with
the explicit witness family of section (d) and leg C. Its fence calls a
question open that has the short proof of weakest step 3. The lemma, the
every-class budget boundary, the anchor sharpness and the census are
correct. A repaired statement would restrict class-guaranteed families to
moduli at most the block length, say so in the Conventions, state the
deep-ender theorem instead of an open question, and settle what
"increment vector" means. Such a statement is a new frozen subject and
needs its own blind review.
