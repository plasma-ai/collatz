---
name: theory/g2_divergence/zeta/L268_chi_completeness_rotation
desc: |
  L268 (chi-completeness with rotation identity): a word W is
  realized by a positive cycle of the Syracuse-form map T_c iff
  sign(2^E - 3^r) = sign(c) and |d| divides |c| R(W); the rotation
  identity 2^{a_1} R(sigma W) = 3 R(W) + d makes the divisibility
  rotation-stable with exact valuations. Plus truncation exactness
  of the atom census: structural exactness unconditionally, and a
  no-near-cycle margin 2^r - 1 conditional on the quoted external
  P1 input. Proved; map: Syracuse-form T_c.
tags: []
sources: []
id: L268
statement: |
  Fix an odd integer c != 0 and let T_c(x) = (3x + c)/2^{v2(3x + c)}
  on odd integers (the Syracuse-form map; v2 is the 2-adic
  valuation). For a word W = (a_1, ..., a_r) of positive integers
  put E = a_1 + ... + a_r, partial sums A_0 = 0 and
  A_i = a_1 + ... + a_i, d(W) = 2^E - 3^r, and
  R(W) = SUM_{i=0}^{r-1} 3^{r-1-i} 2^{A_i}. (a) Chi-completeness:
  W is realized by a positive cycle of T_c (some positive odd
  integer x has T_c-trajectory with exact valuations a_1, ..., a_r
  and T_c^r(x) = x) if and only if sign(d(W)) = sign(c) and |d(W)|
  divides |c| R(W). Under that divisibility every rotation value
  x_j = c R(sigma^j W)/d(W) is a positive odd integer, the orbit of
  x_0 = c R(W)/d(W) follows W letter by letter with exact 2-adic
  valuations, and closes after r steps -- driven by the rotation
  identity 2^{a_1} R(sigma W) = 3 R(W) + d(W); conversely every
  positive cycle of T_c arises this way via the unrolled cycle
  equation x d(W) = c R(W). (b) Truncation exactness of the census:
  (i) unconditionally, membership of each word in the realized set
  is a finite exact integer divisibility decision, so the truncated
  atom set at any depth r <= R* is exact and the truncation error
  of any depth-R* object built on the census is structural (atoms
  with r > R* absent), never arithmetic; (ii) quantitatively,
  conditional on the external adelic-rigidity input P1 (quoted in
  the body), misses overshoot by the certified relative factor
  2^r - 1 at every cell, both twins c = +1 and c = -1: there are no
  near-cycles. [map: Syracuse-form T_c on odd integers; words are
  tuples of per-step 2-adic valuations]
status: proved
tier: 0
depends_on: []
created: 2026-07-23T22:30:00Z
updated: 2026-10-07T19:27:41Z
---

# theory/g2_divergence/zeta/L268_chi_completeness_rotation

[[theory/g2_divergence/zeta/_index|..]]

[[theory/g2_divergence/zeta/L268_chi_completeness_rotation/_proof|_proof]]: Proof of L268: the unrolled cycle equation, the rotation identity
2^{a_1} R(sigma W) = 3 R(W) + d(W), both directions of
chi-completeness, the sector windows as exact integer
comparisons, and truncation exactness of the census.

[[theory/g2_divergence/zeta/L268_chi_completeness_rotation/evidence/_index|evidence/]]: Machine evidence for L268: the rotation identity exhaustively on
small shapes with a corrupted-R probe, the fresh reduced-depth
census from the divisibility criterion alone with every hit
re-verified by exact orbit simulation, an independent odd-x cycle
sweep, the load-bearing sector probe, and the bridge to
tools.realizer.

***

**Significance.** This is the entry point of the realization-zeta
lane: it converts the cycle question for every Syracuse-form map T_c
at once into pure modular arithmetic per word. A word is realized
exactly when one divisibility holds in the right sector, the
divisibility is stable under rotation (so realization is a property
of necklaces, not words), and the witnesses come with exact 2-adic
valuations for free. Consequence: an atom census at any depth is
decided by finitely many exact integer divisions -- no orbit is ever
run to *decide* realization; orbits re-verify hits independently.
The census consumes the exact constant c (same criterion, different
c, different atoms), which is what separates the c = -1 twin's three
known primitive cycles from the c = +1 twin's lone trivial one. The
realization zeta function built on this census, its atomicity, and
its depth-certified product forms are the downstream claims of this
theme (see the [[theory/g2_divergence/zeta/_index|theme chapter]]).

**External input for part (b)(ii) only.** The quantitative
no-near-cycle margin quotes, as a named external input, the
adelic-rigidity dichotomy **P1**, an author-recorded (tier-0-grade)
result of a records lane not yet filed in this corpus: *fix (K, N)
with K >= 1 and a pointed word w with Delta = 2^N - 3^K != 0; the
residue rhat_w is computable by modular arithmetic alone, and
exactly one of (1) |rhat_w| <= B: then the cycle equation closes
exactly and T has a genuine cycle through rhat_w with word w; or
(2) |rhat_w| > B: then no cycle has word w, and in fact
|rhat_w| > (2^K - 1) B -- the interval (B, (2^K - 1) B) contains no
|rhat_w| for any word whatsoever.* Under the frame dictionary
(K, N) = (r, E), S_w = R(W), Delta = d(W), statements transport
verbatim, giving the relative slack factor 2^r - 1. Honesty:
(b)(i) and all of (a) stand alone and are proved here; (b)(ii)
inherits the external input's standing, and nothing downstream in
this theme builds on (b)(ii). When the input is filed as a claim in
this corpus, this paragraph should convert to a dependency edge.

**What the census certifies (recorded data, not part of the claim).**
Running the part-(a) criterion exhaustively gives certified
base-case data quoted by the sibling claims: for c = -1 to depth
r <= 26 the realized words are exactly the rotations of powers of
the three primitive necklaces (1) with cycle {1}, (1, 2) with cycle
{5, 7}, and (1, 1, 1, 2, 1, 1, 4) with cycle
{17, 25, 37, 55, 41, 61, 91} -- 73 words; for c = +1 to r <= 26,
exactly the powers of (2) with cycle {1} -- 26 words; for the
c = +5 control to r <= 8, exactly the rotations of powers of (2)
{5}, (3) {1}, (1, 1, 3) {19, 31, 49}, (1, 2, 2) {23, 29, 37} -- 28
words. These depths are base-case coverage for machine legs, never
evidence toward any infinite statement. The evidence here
re-derives the census freshly at reduced depth; the full depths are
recorded as constants.

**Fence.** Nothing on this page excludes any cycle. The content is
soundness (a divisibility criterion that finds and certifies),
exactness (no analytic or rounding channel in the census), and
bookkeeping; the Collatz-side value of the lane is the downstream
reformulation of the cycle half as a zeta identity, not an
exclusion.

**How to verify.** [_proof.md](_proof.md) is the complete argument:
the unrolled cycle equation, the rotation identity with a
two-line induction, both directions of (a), the sector windows as
exact integer comparisons, and both parts of (b).
`evidence/main.py` re-derives the census at reduced depth from the
part-(a) criterion alone and re-verifies every hit by exact orbit
simulation, checks the rotation identity exhaustively on small
shapes, runs an independent odd-x cycle sweep against the census,
and probes falsifiability (corrupted R, ignored sector); `--quick`
~0.7 s, full ~3.5 s (documented in the script).

**Area frame.** [[theory/g2_divergence/_index|The g2_divergence chapter places
L268, chi-completeness with the rotation identity, on its word/necklace
line, which prices the cycle-divergence boundary arithmetically]].

**Standing.** Proved: part (a) and part (b)(i) for all (r, E) and
all odd c != 0, by the self-contained argument in
[_proof.md](_proof.md); part (b)(ii) is proved conditional on the
quoted external input P1, and is quarantined -- no sibling claim
consumes it. The census data at the stated depths is
recorded as machine-certified by an original certification (three
independent engine families) that is not retained in this
repository; `evidence/main.py` re-derives it freshly at reduced
depth and carries the full-depth counts as constants. The
statement is an expansion of the row of record: the row carries
the chi-completeness content (part (a)); part (b) folds in the old
truncation-exactness companion content of the same lane, and this
sentence declares that fold.

Author-recorded (tier 0): the warrant on this page is the self-contained proof
in [_proof.md](_proof.md) and the machine evidence under `evidence/`. This card
describes a fresh-context refutation review that matched part (a)
clause-by-clause to the row of record and audited part (b) as a faithful fold
of the old truncation-exactness content including the quarantined conditional
margin; re-derived every load-bearing step hostilely (the rotation-identity
reindexing, the gcd arguments, the forward construction's chain of integrality,
oddness, positivity, and exact valuations, the converse via the unrolled cycle
equation, the sector windows, and the 7-cycle trajectory by hand); found both
evidence modes green at documented runtimes with criterion-only enumeration
re-verified by exact orbit simulation, a real negative control, and red mutation
probes; and mounted an original fresh-c attack -- the filed claim quantifies
over ALL odd c but the evidence exercises only three moduli, so the review
attacked eleven fresh moduli (composite and 3-divisible c included) at depths
scaled to the widening window, covering 59 hit-rotations on gcd(|c|, |d|) > 1
cells, with forward realization, necklace closure, a criterion-free converse
sweep, and a sweep-miss leg -- that failed to refute the claim. The fresh-c
harness is preserved verbatim under
[[theory/g2_divergence/zeta/L268_chi_completeness_rotation/evidence/verify/_index|evidence/verify/]]
as a reviewer leg, without a report, grade or subject revision, so it confers
no tier: no verification record of an independent review of this claim is
retained in this repository. As of 2026-09-17 the card read tier 1 on that
description alone.

## Roadmap

- [ ] Tier 1 needs a retained record under `evidence/verify/`: a
  report of an independent fresh-context refutation review naming
  its subject date, paths and verdict, graded by a separate
  grader, and stating how it treats part (b)(ii), which rides the
  unfiled external input P1. The review described in Standing left
  only its harness there.
- [ ] Part (b)(ii) rides the quoted external input P1
  (author-recorded, not filed in this corpus) and is quarantined --
  no sibling claim consumes it.

**Next:**

1. File P1 as a claim of this corpus and convert the (b)(ii)
   quotation into a `depends_on` edge, as the external-input
   paragraph itself directs -- the only move that lifts the
   quarantine.
