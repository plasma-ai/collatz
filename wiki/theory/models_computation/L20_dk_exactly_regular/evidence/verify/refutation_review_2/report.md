---
name: theory/models_computation/L20_dk_exactly_regular/evidence/verify/refutation_review_2/report
title: L20 refutation review 2
desc: |
  Tier-1 refutation-charge whole-claim review of L20, dated 2026-10-07, by a
  fresh-context reviewer (Opus 5.5) on the repaired statement. Attacks: the
  exactness of the threshold union, the per-class collapse and M_c formula,
  the LSB-first comparator and short-word handling, and the minimal-size table
  by a second DFA with Hopcroft minimisation and an automaton-free
  Myhill-Nerode lower bound. Verdict: refutation-failed; two minor findings.
tags: []
sources: []
created: 2026-10-07T21:28:30Z
updated: 2026-10-07T21:28:30Z
---

# L20 refutation review 2

***

## Subject

- **Role and independence.** Reviewer of a tier-1 refutation-charge
  whole-claim review, model Opus 5.5, in a fresh context with no prior
  exposure to L20. The reviewer is not the author of L20 and did not help
  construct it.
- **Frozen subject, as frozen on 2026-10-07.** The `statement:` field, with
  its Conventions and Scope paragraphs, of
  `wiki/theory/models_computation/L20_dk_exactly_regular/_index.md`; the proof
  `wiki/theory/models_computation/L20_dk_exactly_regular/_proof.md`; and the
  evidence program
  `wiki/theory/models_computation/L20_dk_exactly_regular/evidence/main.py`
  with
  `wiki/theory/models_computation/L20_dk_exactly_regular/evidence/util/dk_dfa.py`.
  The commissioner's extraction of this cut is `tmp/review_L20/subject.md`
  (ignored scratch). There are no consumed premises and no library sources.
- **Claim scope and convention.** The shortcut map T(n) = n/2 (n even),
  (3n + 1)/2 (n odd) on Z_{>=1}, step data (3, +1) only; sigma(n) is the
  least j >= 1 with T^j(n) < n; D_k = {n >= 1 : sigma(n) <= k} for fixed
  k >= 1. Encodings are LSB-first canonical base-2 words (last letter 1).
  DFAs are complete over {0, 1}; minimal sizes count the reachable minimal
  complete DFA with its dead state. No assertion about cousin step data or
  about minimal sizes at odd k.
- **Code and rerun.** The independent leg is
  `wiki/theory/models_computation/L20_dk_exactly_regular/evidence/verify/refutation_review_2/review_leg.py`.
  It imports nothing from the repository. Rerun it from the repository root
  with
  `uv run --no-sync python wiki/theory/models_computation/L20_dk_exactly_regular/evidence/verify/refutation_review_2/review_leg.py`;
  it exits 0 iff all checks pass, in about 12 s. The output of the run filed
  with this report, 92 checks with none failing, is `review_leg_output.txt`
  beside it.

## Independence

- **Separation from authorship.** The reviewer received only the
  assignment. It had no contact with the author, the author's plans or any
  earlier review of L20. This is a fresh blind cycle on a repaired
  statement, and no earlier cycle's attacks were supplied.
- **Material read.** The extraction `tmp/review_L20/subject.md`;
  `docs/verification.md` whole; `docs/anatomy.md` section "Tiers"; the
  evidence files `evidence/main.py` and `evidence/util/dk_dfa.py`; and the
  shared-harness helpers that the evidence imports, read only to check what
  the evidence runs: `t_step` in `tools/core/maps.py`, `stopping_time` in
  `tools/core/orbits.py`, and `parity_word`, `word_affine`, `prefix_affine`
  and `class_word` in `tools/core/words.py`. The standing repository
  instructions (`AGENTS.md` at the workspace and repository roots) were in
  context, as always for a session in this repository.
- **Not read.** The card file `_index.md` itself, the evidence index
  `evidence/_index.md`, any file under `evidence/verify/` other than this
  record folder, `wiki/standing.md` and `wiki/lemmas.md`. No row of the
  standing table was read, since no premise is consumed (part (e)).
- **Exposure.** A directory listing of `evidence/` and `evidence/verify/`
  showed the names of the files there (`_index.md`, `dk_lib.py`,
  `l20_check.py`, `run.py` and an earlier `refutation_review` folder). No
  contents were read. The names carry no mathematical content and did not
  direct any attack. No excluded communication was received, and no broad
  search was run.
- **Subject unchanged.** The statement and proof were read as frozen in the
  extraction. The evidence files were read from the tree on 2026-10-07 and
  not edited. Running the evidence created a Python bytecode cache beside
  it, which the reviewer removed; no subject byte changed.

## (a) Restatement

Let T be the shortcut map on positive integers and sigma(n) the first
j >= 1 with T^j(n) < n (undefined at n = 1, whose orbit 1, 2, 1, ... never
drops below 1, so 1 lies in no D_k). Fix any k >= 1 and put
D_k = {n >= 1 : sigma(n) <= k}.

1. The set of LSB-first canonical binary words of the elements of D_k is a
   regular language. This is an exact equality of sets, with no finite
   exceptions, and a complete DFA for it can be computed from k.
2. Per class: write a residue class mod 2^k as {c + m 2^k : m >= 0}. Call a
   level j <= k a dip level of the class when the class's length-j parity
   prefix p, with a_p odd steps, has d_p = 2^j - 3^{a_p} > 0. Then an n in
   the class lies in D_k exactly when the class has a dip level and
   n >= N_c, where N_c is the least of the thresholds
   N_p = floor(rho_p/d_p) + 1 over the dip levels. Equivalently, the high
   part m satisfies m >= M_c = max(0, ceil((N_c - c)/2^k)).
3. For every even k from 2 to 18 and every class with a dip level, M_c is 0
   or 1.
4. For even k = 2, 4, ..., 18 the minimal complete DFA (dead state
   included) has exactly 5, 7, 10, 25, 38, 75, 118, 352, 645 states.

Scope: step data (3, +1) only; nothing about other step data, and nothing
about minimal sizes at odd k.

## (b) Checklist verdicts

- **"Almost all" upgraded to "all": not applicable, pass.** No density or
  "almost all" statement occurs. Every assertion is exact at fixed k.
- **Induction that presupposes termination: pass.** The only induction is
  on the prefix length j in Step 0, over a finite range, and it assumes
  nothing about orbit termination. The oracle in the construction runs
  exactly k steps.
- **Probabilistic or averaging heuristics as proofs: pass.** None is used.
  The growth rate "about x1.8 per two levels" is labelled observed data and
  is not part of the statement.
- **Circular use of a statement equivalent to the claim: pass.** The trie's
  acceptance on short words runs the defining orbit test directly. Nothing
  assumes the regularity or the threshold collapse being proved.
- **Exceptional sets dropped from density arguments: pass, central to this
  claim.** Exactness is the claim's main surface. I checked the boundary
  cases by hand and by code: n = 1 (class 1, N_1 = 2 > 1, rejected); the
  class c = 0, where m = 0 would give n = 0, outside the domain, and
  M_0 = 1 excludes it; members whose encoding is shorter than k letters,
  handled by the trie; non-canonical words, rejected by the last-letter
  condition. Finding F1 notes one loose parenthetical in Step 2 that does
  not affect the result.
- **Finite verification cited as more than base-case coverage: pass.** The
  regularity for every k rests on the proof, not on computation. The two
  computational assertions (M_c in {0, 1}, and the size table) are
  themselves finite statements about even k <= 18. The proved per-class
  collapse reduces each to a finite computation over all 2^k classes, and
  both the author's evidence and my leg do that computation in full.
- **Convergence of a relaxed or averaged system standing in for the actual
  objects: not applicable, pass.** The objects are the integer orbits
  themselves; no relaxed system appears.
- **Model-class transport instead of entailment: not applicable.** No axiom
  system or certificate class is extended.
- **Uniformity asserted from finitely many instances: pass.** The M_c bound
  and the size table are stated only for even k <= 18. The proof's remark
  that thresholds "only bite within one period" is labelled data. The Scope
  paragraph disclaims odd k. (My leg also finds M_c in {0, 1} at odd
  k <= 17, and finds that M_c = 1 occurs only at c = 0 and c = 1 for every
  k <= 18. This is reported as information only.)
- **Extremal claims audited in their own units: pass.** "Minimal" state
  count is an extremal claim. I computed it in its own units: the size of a
  minimised DFA, from a differently built DFA and a different minimisation
  algorithm, and at k <= 8 also as an automaton-free count of distinct
  Myhill-Nerode residuals, which is a lower bound. "Max M_c = 1" was
  computed directly over all classes.
- **Consequence sentences as claim surfaces: pass.** I attacked separately:
  "so no class member descends at step j" (d_p < 0); "the union is finite";
  "each ray is cofinite, hence regular"; "so the encoding language of D_k
  is regular, exactly"; and "no dip level means no member of the class
  qualifies". Each holds; see (c).
- **Carry hypotheses actually used: pass.** The proof uses rho_p >= 0 and
  says that this is where b = +1 enters. The statement and Scope paragraph
  restrict to (3, +1).
- **A composition inherits its unproved premises: pass.** No corpus claim
  is consumed. The outside facts used are standard automata theory: regular
  languages are closed under finite union and intersection, a cofinite
  subset of a regular language is regular, and the minimal complete DFA is
  unique up to isomorphism (Myhill-Nerode).
- **Reproducibility notes are claims: pass.** I reran `evidence/main.py` in
  full mode (44 checks pass, about 8 s) and with `--quick` (22 checks
  pass). The docstring's "~13 s" is an approximate runtime and not a
  mismatch of substance. The proof's "constructed" column (14, 26, 74, 266,
  1034, 4106, 16394, 65546, 262154) was reproduced exactly from the
  author's builder. The figure "n up to ~2.6e8" is correct
  (1000 * 2^18 + c). Finding F2 concerns one unsupported sentence about
  "two independent implementations".
- **Verifier quotations are claims: not applicable to the reviewer.** The
  frozen subject quotes no verifier ruling. The card's standing text is
  outside my subject; the grader checks this item.
- **Verdict words spelled in full: pass.** This report writes
  refutation-failed in full.
- **Certified-bracket functions fail loudly: not applicable.** No numeric
  enclosure is computed; all arithmetic is exact integer arithmetic.
- **A harness leg with no failing input is decoration: pass.** The author's
  evidence includes two mutation probes that its sweep catches. My leg E
  shows its own checks can fail: a threshold moved 0 -> 1 at a top-bit
  class (k = 10, class 512) is caught by the DFA-oracle comparison; a
  threshold moved 1 -> 0 (class 1) and a threshold one period too high both
  fail the threshold-semantics check. Leg E also shows why the DFA
  comparison alone cannot see the 1 -> 0 slip: every M_c = 1 class has
  c < 2^(k-1), so its m = 0 member is decided in the trie. That is why the
  threshold-semantics check (leg B) exists separately.
- **A gate that reads caches instead of re-running: pass.** Both the
  author's evidence and my leg recompute everything from the map on each
  run. Neither reads stored results.
- **2-adic conjugacy misuse (Collatz-specific): pass.** The Terras step is
  proved with integer arithmetic on residues of actual integers (moving n
  by 2^j moves T^j(n) by the odd number 3^a). No shift-to-integer transfer
  is used.

## (c) Weakest steps re-derived

**1. The threshold form of one descent event (Step 1).** Take n with
length-j prefix p. Step 0 gives 2^j T^j(n) = 3^a n + rho with a = a_p and
rho = rho_p. I re-derived the recursion: an even step leaves the numerator
unchanged and doubles the denominator; an odd step sends
(3^a n + rho)/2^j to (3^{a+1} n + 3 rho + 2^j)/2^{j+1}. So rho >= 0, and
rho >= 1 as soon as a >= 1. Multiplying T^j(n) < n by 2^j > 0 gives
n (2^j - 3^a) > rho. Since 2^j = 3^a is impossible for j >= 1,
d = 2^j - 3^a is nonzero. If d < 0, then n d <= d < 0 <= rho, so the
inequality fails for every n >= 1. If d > 0, it holds iff n > rho/d, iff
n >= floor(rho/d) + 1, because n is an integer. Every step is an
equivalence, so Step 2's union {n = s_p mod 2^j, n >= N_p} over dip
prefixes with j <= k equals D_k exactly. N_p >= 1 always, so the union lies
inside Z_{>=1}. My leg A computes rho a different way, as
2^j T^j(r) - 3^a r on the orbit of r = c + 2^k rather than by the
recursion, and gets the same thresholds; leg B confirms each against the
orbit oracle.

**2. The per-class collapse and the M_c formula (Step 3).** The Terras
argument: if n and n' agree mod 2^j they share the length-j prefix, so by
the affine identity T^j(n + 2^j) - T^j(n) = 3^a, which is odd. Hence the
next parity depends only on n mod 2^{j+1}, and the two lifts of a class mod
2^j get different next letters. So for n = c (mod 2^k) and every j <= k,
the length-j prefix of n is that of c. Membership is therefore the
disjunction, over the dip levels of c, of n >= N_p, which is
n >= min N_p = N_c. With no dip level the disjunction is empty. Writing
n = c + m 2^k with 0 <= c < 2^k, the condition is m >= (N_c - c)/2^k, that
is m >= ceil((N_c - c)/2^k), with m >= 0 giving the max(0, .). Leg B
checks, for every class at every k <= 18, that the first member the oracle
accepts is exactly at m = M_c, that members at m = 2^40 + 7 and 2^64 + 3
are accepted, and that dipless classes reject. It also checks upward
closure inside every class for all n <= 2^20 and k <= 12.

**3. The construction and the minimal sizes.** The first k letters read are
the low k bits, so the trie identifies c. A word shorter than k letters,
read to depth i, has value below 2^i; it is canonical iff its top bit is
set, and it is accepted iff its value lies in D_k, decided by running k
orbit steps. A word of length >= k has high part m read LSB-first. The
comparator's update (a newer letter is more significant, so b > mu forces
"greater", b < mu forces "less", and b = mu keeps the relation) is the
correct LSB-first comparison. Acceptance at "equal or greater, all of
M_c's bits consumed" accepts exactly m >= M_c. Sharing the comparator
across classes is sound because membership past the trie depends only on m
and M_c. The equivalent clamped form is immediate: with remaining value
v = b + 2v', v >= t iff v' >= ceil((t - b)/2), so
t' = max(0, ceil((t - b)/2)).

For the sizes, the minimal complete DFA is the residual automaton of the
language, so its size is a property of the language alone. My hand
Myhill-Nerode count at k = 2: D_2 is the even numbers together with the
n = 1 mod 4 with n >= 5. So the language is 0(0|1)*1 united with
10(0|1)*1. Its residuals are those of the empty word (the language
itself), "1" (0(0|1)*1), "0" ((0|1)*1), "01" ((0|1)*1 plus the empty word)
and "11" (empty). That is exactly 5. Leg C builds a different DFA
(per-class unshared states keyed by (c, t, last), with the clamped update)
and minimises it with Hopcroft's algorithm. It matches the oracle on every
n <= 2^16 (2^18 for k >= 16) and on every class at m in
{0, 1, 2, 3, 2^20 + 5}, rejects trailing-zero words and the empty word,
and gives exactly 5, 7, 10, 25, 38, 75, 118, 352, 645. Leg D counts
distinct residual signatures with no automaton at all (prefixes up to
k + 6, k + 5, k + 4, k + 3 letters and suffixes of the same length bound)
and gets 5, 7, 10, 25 at k = 2, 4, 6, 8. That is a lower bound equal to the
Hopcroft count, so these four values are pinned from both sides.

## (d) Strongest attack

The strongest attack went after the claim's most specific surface: the
minimal-size table, together with the exactness of the class thresholds
that the table depends on. An error in a threshold, or in short-word
handling, would change the language and so, in general, the minimal size.
The suspected bug classes were these: an off-by-one in N_p (floor versus
strict inequality); a ceil or floor slip in M_c; wrong handling of the
class c = 0 (where m = 0 is not a positive integer) or of n = 1; members
whose encoding is shorter than k; a comparator direction error in
LSB-first reading; and a minimiser that under- or over-merges.

To avoid sharing the author's route, the attack used a different source
for rho (read off the orbit, not the recursion); a different DFA shape (no
sharing across classes, threshold residuals by ceil-halving instead of
relation states); and a different minimisation primitive (Hopcroft
splitters instead of Moore refinement). At k <= 8 it also used an
independent lower bound that needs no automaton. Every check agreed with
the statement. Leg E showed the attack could have caught a slip, since
moved thresholds are detected. The attack therefore failed: I found no
counterexample and no gap.

A second attack examined whether sharing comparators by M_c, without the
class, could merge states that need to stay apart. It cannot: after the
trie the residual language is {canonical continuations with m >= M_c},
which depends only on M_c and on the last letter. The unshared
construction in leg C, minimised separately, reaches the same counts.

## (e) Dependencies

From the frozen bytes, the statement and proof consume no corpus claim.
L21, L22 and L69 are named in the Conventions paragraph only as pages that
use the same encoding convention. L129 and the `cousin_rig_extension` door
are named in the Scope paragraph only as places this claim does not cover.
L22 appears in the proof's Verification section only in a remark on
observed data. None of these is a premise. This agrees with the
commissioner's list (none), and no consumed row is omitted. The outside
facts used are standard automata theory, listed under (b). Dependency
standing at filing, 2026-10-07: vacuous, with no premise to read in
`wiki/standing.md`.

## Findings

- **F1 (minor, wording; not load-bearing).** Step 2 says each congruence
  class mod 2^j is regular by "fix the low j bits, accept any canonical
  continuation". Read literally, that language misses a class member whose
  canonical word is shorter than j letters. Witness: j = 3, prefix
  p = "010", s_p = 2, N_p = 1. The member 2 has encoding "01", which does
  not start with the low three bits "010". The claim the parenthetical
  supports is still true: the class's encoding set differs from the
  described one by at most the single word of s_p, and a finite change
  keeps a language regular. So Step 2's conclusion stands. The construction
  handles short words separately, through the trie. A wording such as "the
  words of length >= j whose first j letters are s_p's low bits, plus the
  word of s_p if it is shorter" would be exact.
- **F2 (minor, reproducibility note; not load-bearing).** The proof says
  the clamped ceil-halving form is "worth recording because two independent
  implementations of it agree". The frozen evidence holds only the
  relation-state implementation, so this sentence has no support inside the
  subject. The equivalence itself is a one-line identity (re-derived in
  (c), step 3). My leg C is a separate ceil-halving implementation and
  agrees with the oracle and with the size table. The sentence should cite
  a retained implementation or be reworded.

Neither finding touches the statement field, and neither is a failure mode
from the checklist.

## Verdict

**refutation-failed.** The statement survived the commissioned attacks.
The exact regularity holds by a complete proof. The per-class collapse and
M_c formula are re-derived. The M_c bound and the minimal-size table are
reproduced by an independent construction and minimiser, and at k <= 8
they are also pinned from below by an automaton-free Myhill-Nerode count.
There are no consumed premises, so part (e) is satisfied vacuously. Two
minor findings (F1, F2) are proof-text wording points and do not affect
the verdict.
