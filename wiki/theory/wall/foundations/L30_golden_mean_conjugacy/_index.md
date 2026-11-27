---
name: theory/wall/foundations/L30_golden_mean_conjugacy
desc: |
  L30 (golden-mean conjugacy): the charter map C on Z_2 is
  topologically conjugate to the golden-mean subshift via the
  parity itinerary pi = psi o Q (psi the block substitution 0 -> 0,
  1 -> 10 on the shortcut map's full-shift conjugacy Q); preimage
  counts match. The C-invariant Markov measure with odd-mass 1/3 is
  quarantined shift-side bookkeeping: Z+ is null, and no pointwise
  integer claim may cite it. Proved; map: C on Z_2.
tags: []
sources: []
id: L30
statement: |
  C is the charter map and T the shortcut map (both send even n to
  n/2; C sends odd n to 3n + 1, T to (3n + 1)/2), extended to the
  2-adic integers Z_2 by the same residue-branch formulas; both are
  continuous. Sigma_GM := {s in {0,1}^N : no index k has
  s_k = s_{k+1} = 1} is the golden-mean subshift, sigma the shift.
  pi(x)_k := C^k(x) mod 2 is the C-parity itinerary and
  Q(x)_i := T^i(x) mod 2 the T-parity itinerary. (i) BRANCH
  STRUCTURE: C is continuous and surjective on Z_2; an even point y
  has exactly two C-preimages, 2y and the odd point (y - 1)/3; an
  odd point y has exactly one, 2y. (ii) FULL-SHIFT CONJUGACY
  (classical; proved on-page): for every k the map
  (residue mod 2^k) -> (first k T-parities) is a bijection onto
  {0,1}^k, the first k T-parities of x depend only on x mod 2^k,
  and consequently Q is a homeomorphism Z_2 -> {0,1}^N with
  Q o T = sigma o Q, pushing Haar measure to the uniform
  Bernoulli(1/2, 1/2) measure. (iii) GOLDEN-MEAN CONJUGACY: the
  block substitution psi : {0,1}^N -> Sigma_GM sending the symbol 0
  to the word 0 and the symbol 1 to the word 10 is a homeomorphism,
  and pi = psi o Q; hence pi is a homeomorphism Z_2 -> Sigma_GM
  with pi o C = sigma o pi. (iv) COUNT MATCH: under pi the
  sigma-preimage counts on Sigma_GM (a sequence s has the two
  preimages 0s and 1s in Sigma_GM when s_0 = 0, and only 0s when
  s_0 = 1) match the branch counts of (i): two over evens, one over
  odds. (v) QUARANTINED MEASURE BOOKKEEPING (shift-side only, never
  pointwise): the stationary Markov measure mu_M on Sigma_GM with
  stationary vector (2/3, 1/3) on symbols (0, 1) and transition
  probabilities P(0->0) = P(0->1) = 1/2, P(1->0) = 1 is
  sigma-invariant, so nu := (pi^{-1})_* mu_M is a C-invariant Borel
  probability on Z_2 with nu(odds) = 1/3. nu is nonatomic and Z+ is
  nu-null; Haar measure is T-invariant but NOT C-invariant (the
  defect is 3/2 on even balls inside 2Z_2 and 1/2 on odd balls), so
  nu is the natural C-reference measure and the natural odd-step
  frequency for C is 1/3, not 1/2. No pointwise claim about
  integers follows from (v), by design [map: C on Z_2; shortcut T
  named in the conjugacy factorization]
status: proved
tier: 1
lean: Collatz.L30.claim
depends_on: []
created: 2026-07-23T20:30:00Z
updated: 2026-11-05T19:35:16Z
---

# theory/wall/foundations/L30_golden_mean_conjugacy

[[theory/wall/foundations/_index|..]]

[[theory/wall/foundations/L30_golden_mean_conjugacy/_proof|_proof]]: Proof of L30 (golden-mean conjugacy): (i) by the two affine
branches on their clopen classes, (ii) by induction on the level
(the Terras bijection) and the inverse-limit passage to a
homeomorphism, (iii) by unique block parsing for psi and the
C-time gluing induction for pi = psi o Q, (iv) by inspection,
(v) by exact cylinder arithmetic, with nonatomicity from the
geometric cylinder-mass bound.

[[theory/wall/foundations/L30_golden_mean_conjugacy/evidence/_index|evidence/]]: Machine evidence for L30: the level-k Terras bijection
(exhaustive through k = 14), the substitution round trip and
golden-mean parsing counted against Fibonacci, the itinerary
identity pi = psi o Q with the no-11 certificate, the
preimage-count shadow mod 2^k, the exact-Fraction Markov ledger
with the nonatomicity bound, and the Haar defect counts.

***

**Significance.** The symbolic chart of the charter map: C on Z_2 is,
up to homeomorphism, exactly the golden-mean subshift — the space of
0-1 sequences with no adjacent 1s — with the parity itinerary as the
chart. The factorization pi = psi o Q locates all the content in one
combinatorial move: the shortcut map's itinerary is the full shift
(every 0-1 sequence occurs), and passing from T to C inserts the
forced even step after every odd step, which is precisely the block
substitution 1 -> 10. The count match (iv) is the consistency
certificate that the chart respects the branch structure of
[[theory/wall/foundations/L29_divergence_dichotomy/_index|L29]]'s map. Clause (v) fixes
the reference statistics the family measures against — the natural
odd-step frequency for C is 1/3, not the 1/2 a Haar-minded reader
would guess, because Haar is not C-invariant — and simultaneously
builds the wall that keeps those statistics honest. Clause (ii) is the
classical parity-vector theorem:
[[../library/terras_1976_stopping_time_problem/theorem_1_2|Terras 1976
Theorem 1.2 and Corollary 1.3 give the level-k bijection between residues
mod 2^k and length-k shortcut parity words]], and
[[../library/lagarias_1985_generalizations/_index|Lagarias 1985 Theorem L
(pp. 16-17) gives the 2-adic parity map Q_infinity as a continuous,
one-one, onto, measure-preserving map of Z_2]] — attribution only; nothing
is consumed, and this claim re-proves both on-page.

**Conventions.** C and T are the charter and shortcut maps; the shared
`tools` package fixes the definitions (`collatz_c`, `collatz_t`) and
embodies the level-k Terras bijection of (ii) (`class_word`,
`parity_word`). {0,1}^N carries the product topology. The classical
input — the full-shift conjugacy for T, standard in the 3x+1
literature — is re-proved on-page from the level-k bijection rather
than cited, so the claim is self-contained.

**Scope and wall discipline.** Clauses (i)-(iv) are pointwise
topology; (v) is the only measure statement, and it is quarantined by
construction: Z+ is nu-null (countable, and nu is nonatomic — along
any golden-mean sequence at least one of every two consecutive
transitions leaves state 0 and carries probability 1/2, so cylinder
masses decay geometrically). True-for-the-shift is not
true-for-the-integers: the measure clause may never support a
pointwise integer claim, here or downstream. What (v) legitimately
supplies is the reference frequency 1/3 that pointwise claims are
measured against — never a proof that any orbit attains it.

**Cross-area alias.** Clause (ii)'s level-k bijection is an object
other areas hold under their own names:
[[theory/g0_cycles/L118_joint_local_blindness/_index|L118's class-to-word
bijection, whose joint local system of a circuit pattern is exactly
one parity cylinder]] and, refined by an endpoint congruence mod 2^d,
[[theory/wall/wallb/d2_d3/L199_depth_budget_law/_index|L199's window
bijection (class mod 2^(k+d) = length-k parity word plus endpoint
class, bijectively)]] — the refined form being the 2-adic mixing
recorded as the route on
[[research/wall/wallb/d2_d3/s3_confrontation_l203/doors/general_km_connectivity/_index|L203's
general_km_connectivity door]] for extending its pure-gamma closure
past the committed digraph grid.

**Area frame.** [[theory/wall/_index|The wall chapter frames this claim as
the symbolic chart behind its shift-side grading: the golden-mean
conjugacy is the substrate the chapter's instance-supported
shift-side face reasons in, and the quarantined measure clause is
itself a small wall — the discipline that no shift-side statistic
may leak into a pointwise integer claim]].

**Standing.** Proved (see
[[theory/wall/foundations/L30_golden_mean_conjugacy/_proof|_proof]]); self-contained —
no dependencies (the classical full-shift input is proved on-page).
Machine evidence green in quick and full modes: the level-k Terras
bijection exhaustively through k = 14, the substitution round trip
exhaustively (all inputs through length 14; all golden-mean words
through length 22, counted against Fibonacci), the itinerary identity
pi = psi o Q on exhaustive and large starters, the preimage-count
shadow mod 2^k, the exact Markov-measure ledger (stationarity, total
mass, shift invariance, odd mass 1/3, the nonatomicity bound), and
the Haar defect counts, all in exact integer and Fraction arithmetic.
The declaration named in the `lean:` field, `Collatz.L30.claim`, exists
in the Lean corpus and passes the axiom audit (propext, Classical.choice,
Quot.sound; no sorry, no native_decide). No `Fidelity.lean` pins and no
independent whole-statement fidelity audit of that declaration are
retained, so the tier stays as recorded: tier 1, resting on the
refutation review and grade recorded below.

The whole statement survived an independent fresh-context refutation-charge
review as of 2026-09-18 (reviewer: fresh-context session, Claude
Fable 5.1; verdict **refutation-failed**), graded **PASS** by a separately
spawned fresh-context grader (Claude Fable 5.1), distinct from author and
reviewer; the record is retained under
[[theory/wall/foundations/L30_golden_mean_conjugacy/evidence/verify/refutation_review/_index|evidence/verify/refutation_review/]],
whose filing page names the subject by date and paths (the statement field
with its Conventions and Scope paragraphs, [_proof.md](_proof.md),
`evidence/_index.md`, `evidence/main.py`, this claim's row of
`wiki/standing.md` and `tools/` at that revision), the reviewer and the
grader by role and model, the dependency rows read, and the reviewer's
read-set exposure with the grader's ruling. The review re-derived the three
weakest steps by hand (the passage from the level-k Terras bijections to the
homeomorphism Q, the C-time gluing pi = psi o Q, and the exact Markov
arithmetic of (v) with both cylinder bounds), pressed ten attacks with a
standard-library leg in exact arithmetic -- the inverse Terras map by
backward recursion for every word of length <= 16, backward preimage
enumeration of C mod 2^(k+1) for k <= 12 with the explicit 2-adic points
-1/3 and 1/3, golden-mean counts by transfer matrix for L <= 40, the
itinerary identity on every residue class mod 2^k for k <= 14 (negative and
non-integer 2-adic points included) and on n in [-3000, -1], a closed form
nu(r + 2^k Z_2) = (4/3)2^-k on even classes and (2/3)2^-k on odd classes
checked against the Markov ledger with C-invariance on every class for
k <= 10, the cylinder maxima for m <= 24, the Haar defect on every ball
j <= 10 with T-invariance of Haar, and a periodic-point census
#Fix(C^n) = Lucas(n) for n <= 12 -- reran the author evidence in both modes
(exit 0, 7 checks) and planted seven controls on it, every one caught; the
grader re-derived the C-time gluing and the closed form of (v) by hand,
checked them by a third route on exact rational 2-adic points, reran the
author evidence and the reviewer's leg, inspected every mutant diff and
reran two. Four findings, none a counterexample or an unproved load-bearing
step: the word "natural" in (v)'s last consequence sentence is interpretive,
the provable content being nu(odds) = 1/3, and the pointwise reading is
forbidden by the next sentence and the Scope paragraph (Finding 1, minor, a
wording note under the 2-adic conjugacy item, not a leak); the statement
asserts Haar T-invariant while the proof page derives only the C-defect,
the deduction following in one line from (ii) or from
T^-1(B) = 2B union (2B - 1)/3 (Finding 2, minor); the author evidence checks
a nonatomicity bound weaker than the proof's sharp maximum, and weaker than
its pairing bound for odd m only (the grade's range correction to the
report), and exercises neither on-page bound, both of which the reviewer's
leg checks exactly and finds true (Finding 3, note); the author evidence
touches only positive integers, the `tools` maps raising on n <= 0, while
the proofs are algebraic over Z_2 and the reviewer's leg covers every
residue class (Finding 4, note). The
reviewer read, beyond the commissioned "Tiers" section of
`docs/anatomy.md`, that page's "Collatz-specific" section and heading list,
law text and not claim content, and disclosed it; the grader ruled the
exposure immaterial by the content test (nothing in the report could only
have come from those sections, and neither the direction of any attack nor
the strength of the refutation charge followed them), and the record's
filing page states the ruling. The grade's PASS is the tier-1 acceptance:
this card cites the grade (`grade.md`) and the report (`report.md`) and
asserts no tier of its own. It applies to the statement field with its
Conventions and Scope paragraphs, [_proof.md](_proof.md),
`evidence/_index.md` and `evidence/main.py` as they stood on 2026-09-18,
and the current text is the reviewed text: the statement field,
[_proof.md](_proof.md) and `evidence/main.py` are byte-identical to their
text of 2026-09-18, and every reviewed sentence of
`evidence/_index.md` is unchanged (its `evidence/verify/` link row is new).
The one-line T-invariance deduction (Finding 2) and the tightening of the
"natural" wording (Finding 1) are not made; when either is, this line
discloses it. The proof consumes no claim as a premise (`depends_on: []`,
confirmed by the review's dependency reading), so no premise's later
standing can make this acceptance stale.

An earlier fresh-context refutation review left no retained report, grade
or leg and conferred no tier; the record that does is the one above.

## Roadmap

- [x] Tier 1: filed at `evidence/verify/refutation_review/` --
  the subject revision and paths, the fresh-context reviewer's report with
  its restatement, ten attacks and verdict refutation-failed, the reviewer's
  leg and seven planted controls with their outputs, and the grade PASS by
  a grader distinct from author and reviewer, with its immaterial ruling on
  the reviewer's read-set exposure; the claim consumes no premise.
- [x] Machine evidence green in quick and full modes, exact integer and
  Fraction arithmetic throughout; self-contained — the classical
  full-shift input is proved on-page.
- [x] The measure clause (v) is quarantined by construction —
  shift-side bookkeeping that may never support a pointwise integer
  claim, here or downstream.

Nothing mathematical is open; the chart and its quarantine are
complete, and no door is filed.

## Research

Approaches and exploratory work concerning L30 are collected in
[[research/wall/foundations/golden_mean_conjugacy_l30/_index|its research collection]].
