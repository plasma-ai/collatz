---
name: theory/models_computation/L22_sigma_chi_agreement/evidence/verify/refutation_review_2/report
title: 'L22 (sigma/chi agreement) — refutation-charge whole-claim review 2'
desc: |
  Refutation-charge whole-claim review of the repaired L22 statement as of
  2026-10-07 by a fresh-context session (Claude Opus 5.5): attacks on the
  class enumeration, the margins, the n = 1 exclusion, the count, the
  levels and every consequence sentence, with a whole-number route over
  all n in [1, 2^30] that uses no survivor tree; three minor findings,
  none a counterexample or a gap in a load-bearing step; verdict
  refutation-failed.
tags: []
sources: []
created: 2026-10-07T20:25:00Z
updated: 2026-10-07T20:25:00Z
---

# L22 (sigma/chi agreement) — refutation-charge whole-claim review 2

***

## Subject

- **Reviewer:** fresh-context session, Claude Opus 5.5. Role: independent
  reviewer under the Collatz corpus verification contract
  (`docs/verification.md`), charged to refute. Not the author, not a
  collaborator, no prior contact with L22 or its earlier reviews.
- **Frozen subject, as of 2026-10-07:** the `statement:` field of
  `wiki/theory/models_computation/L22_sigma_chi_agreement/_index.md`;
  `wiki/theory/models_computation/L22_sigma_chi_agreement/_proof.md`; the
  evidence program
  `wiki/theory/models_computation/L22_sigma_chi_agreement/evidence/main.py`
  (the evidence `_index.md` and `evidence/verify/` excluded); the statement
  fields and standing rows of the premises L20 and L21; library sources:
  none. I read these through the commissioner's frozen extraction of this
  cut (a scratch file, not filed). I read `evidence/main.py` and the shared
  modules it imports (`tools/core/orbits.py`, `tools/core/harness.py`)
  directly.
- **Claim scope and convention:** the shortcut map T(n) = n/2 (n even),
  (3n + 1)/2 (n odd) on the positive integers ([map: shortcut T]). sigma
  is the stopping time and chi the coefficient stopping time. The theorem
  is sigma(n) = chi(n) for every n > 1 with chi(n) <= 30, together with
  the statement's count, level, margin, tight-point and context sentences.
- **Independent code:** `whole_number_route.py` in this folder. From the
  repository root, `.venv/bin/python
  wiki/theory/models_computation/L22_sigma_chi_agreement/evidence/verify/refutation_review_2/whole_number_route.py`
  runs the full check (J = 30, about 35 s on the review machine), and
  `--quick` runs J = 20 (under 1 s). Exit 0 iff every check passes. It
  needs numpy, a dependency of the repository environment. All arithmetic
  is exact: int64 with stated headroom, plus a plain Python big-integer
  engine check.

## Independence

- I was separated from authorship. This is a fresh session with no
  context on L22 beyond its assignment, and I had no part in building the
  subject.
- Material read: the frozen extraction; `docs/verification.md` in full;
  `docs/anatomy.md` section "Tiers"; the evidence program and the two
  shared `tools` modules it imports; and the L20 and L21 rows of
  `wiki/standing.md` and `wiki/lemmas.md` (statement text matching the
  extraction). For report format only, I read the frontmatter and headings
  of an unrelated claim's report (L1, in `wiki/theory/g0_cycles/`). It
  carries nothing about L22, L20 or L21.
- Not read: the L22 card `_index.md`, the L22 evidence `_index.md`, any
  file under the L22 `evidence/verify/` other than this folder, and the
  premises' pages and reviews. I did not search the filesystem broadly.
- The subject stayed unchanged. I edited nothing outside this folder.
- No excluded communication or search exposure occurred.

## (a) Restatement

Work with T on the positive integers. For n >= 1, let a_j(n) count the odd
values among n, T(n), ..., T^{j-1}(n). Then chi(n) is the least j >= 1
with 3^{a_j} < 2^j (undefined if there is none), and sigma(n) is the least
j >= 1 with T^j(n) < n (undefined if there is none). The claim: for every
integer n > 1 with chi(n) defined and chi(n) <= 30, sigma(n) is defined
and equals chi(n).

The accompanying assertions, each attacked:

- The parity words that first dip at some j <= 30 give exactly 1,166,059
  residue classes (mod 2^j).
- These classes are spread over exactly the 19 levels 1, 2, 4, 5, 7, 8,
  10, 12, 13, 15, 16, 18, 20, 21, 23, 24, 26, 27, 29, and every level is
  nonempty.
- Each class satisfies n d > rho (d = 2^j - 3^a > 0) at its least member
  exceeding 1, and so at every larger member.
- n = 1 is the only point where n d = rho. It is in the class 1 mod 4 at
  level 2, with d = 1 and rho = 1.
- The result is not the full coefficient stopping time conjecture. That
  conjecture is open, would rule out nontrivial positive cycles, and is not
  known to imply convergence.

The bound 30 is explicit. Nothing is claimed for chi(n) > 30.

## Attacks run

1. **Counterexample search by a different route.** The whole-number route
   iterates the literal map on every n in [1, 2^30], which is a complete
   residue system mod 2^30. It stops at chi(n) or at step 30 and tests
   T^{chi(n)}(n) < n directly. It uses no tree, no (a, rho) state and no
   DP. Every class's least member exceeding 1 lies in [2, 2^j + 1], which
   is inside the scan for j <= 30 (residue 1 dips only at level 2).
   Result: the only n with T^{chi(n)}(n) >= n is n = 1, with margin
   exactly 0. No counterexample.
2. **Count and levels.** The count of scanned n at each level, divided by
   2^{30-j}, divides exactly. The class counts at the 19 Beatty levels are
   1, 1, 1, 2, 3, 7, 12, 30, 85, 173, 476, 961, 2652, 8045, 17637, 51033,
   108950, 312455 and 663535, for a total of 1,166,059. The levels equal
   {bitlength(3^a)} <= 30, which is {floor(a log2 3) + 1}. A DP built in
   my script reproduces the counts, which confirms the proof's
   f_{j-1}(a_j) sentence.
3. **Margins in the claim's own units.** The margin n d - rho equals
   2^j (n - T^j(n)), read directly off the orbit. The per-level minima, in
   level order, are 2, 4, 16, 32, 256, 256, 83968, 438272, 303104,
   1638400, 2228224, 43253760, 122683392, 77594624, 2298478592, 654311424,
   23756537856, 939524096 and 24159191040. Every proof anchor (2, 4,
   438,272, 303,104 and 24,159,191,040) matches, as does the evidence
   anchor 43,253,760 at j = 18. The minima are not monotone: they fall from
   12 to 13, and also from 20 to 21, 23 to 24 and 26 to 27.
4. **The n = 1 boundary.** chi(1) = 2 (parities odd, then even; 3 < 4)
   and T^2(1) = 1, so sigma(1) is undefined and the theorem must exclude
   n = 1. The scan admits n = 1 and finds it as the unique tight point. By
   hand, d = 4 - 3 = 1 and rho = 1. Residue 1 cannot occur at any level
   above 2, because its parity word starts 1, 0 and dips at 2.
5. **Cross-check with L21 (i).** The number of n in [1, 2^30] with
   chi(n) > 20 equals 27,328 * 2^10, which matches N3(20) = 27,328.
6. **Engine check.** At J = 16 the numpy engine agrees with a plain Python
   big-integer loop on every count, every minimum and every
   non-descending n.
7. **Author evidence rerun.** `evidence/main.py --quick` passes 10 checks
   in 0.14 s. The full run passes 12 checks in 5.2 s. Both match the
   stated "about 0.1 s" and "about 6 s". The docstring's
   "13.9-million-node enumeration" equals the number of survivor nodes
   expanded at depths 0 to 29 (13,937,332), counted by a DP. The
   whole-number scan to 2^20 never reaches the 1000-step cap: the maximum
   sigma and the maximum chi are both 183. So the scan cannot pass because
   two capped runs both returned None.
8. **Planted control on the author's mutation leg (a).** See finding 1.
9. **Consequence and context sentences.** Each was attacked separately;
   see (b).

## (b) Checklist verdicts

Canonical failure modes:

- **"Almost all" upgraded to "all":** pass. No density or "almost all"
  statement is used. The result is exact on each class.
- **Induction that presupposes termination:** pass. Step 1 compares
  finitely many iterates. Nothing assumes that an orbit terminates.
- **Probabilistic heuristics as proofs:** pass. None appear.
- **Circular use of an equivalent statement:** pass. The proof never
  assumes the coefficient stopping time conjecture. It proves the bounded
  case by a finite certificate plus monotonicity.
- **Exceptional sets dropped:** pass. The one exceptional point, n = 1, is
  excluded explicitly and shown to be the only one.
- **Finite verification cited as more than base-case coverage:** pass.
  The computation covers finitely many classes. The step to the infinitely
  many integers in those classes is a proof: n d - rho is strictly
  increasing in n because d > 0. The bound chi <= 30 is not extended.
- **Relaxed or averaged system standing in for the objects:** not
  applicable. The objects are the integer orbits themselves.

Named patterns:

- **Model-class transport:** not applicable. No axiom system or
  certificate class is involved.
- **Uniformity from finitely many instances:** pass. At each level the
  family of classes is finite and is enumerated completely, and two routes
  agree. No constant is claimed beyond level 30.
- **Extremal claims in the claim's own units:** pass. The minima and the
  tight-point margin were computed as n d - rho itself, via
  2^j (n - T^j(n)), not through neighbouring quantities.
- **Consequence sentences are claim surfaces:** each was attacked:
  - "Strict monotonicity in n propagates it to every member" is literally
    too broad at n = 1 (finding 3) but harmless in context.
  - "Which is why the statement excludes n = 1" is true.
  - "It would imply no nontrivial positive cycles" is true; see (c)
    step 3.
  - "Is not known to imply convergence" and "remains open" accurately
    describe the state of the literature. A divergent orbit is compatible
    with the conjecture, because it need not contain a point with finite
    chi and infinite sigma.
  - The proof sentence "why no smaller-margin class exists anywhere in
    range" is true: no literal least member has a negative margin.
- **Carry hypotheses actually used:** pass. The one inventory used, the
  finite set of first-dip classes at levels <= 30, is enumerated in full.
  Its completeness is argued in (c) step 2.
- **A composition inherits its unproved premises:** see finding 2. The
  proof takes the affine form, rho >= 0, the Terras correspondence and the
  descent equivalence from L20's proof page, not from its statement. I
  re-derived all four in (c), so no link is missing.
- **Reproducibility notes are claims:** pass. I reran the stated lines
  verbatim (attack 7). The check counts, timings and node figure hold.
- **Verifier quotations are claims:** not applicable. The subject quotes
  no verifier, and the card's standing text is outside my cut.
- **Verdict words spelled in full:** complied with throughout.
- **Certified-bracket functions fail loudly:** not applicable. There are
  no brackets or enclosures. The capped `tools` functions return None when
  the cap runs out, and I checked that the cap is never reached in the
  scanned range.
- **A harness leg with no failing input is decoration:** finding 1, on the
  author's mutation leg (a). The author's other legs and all of mine have
  a named failing input. My descent leg fails on n = 1, which it admits
  and must single out.
- **A gate that reads caches:** pass. Both programs recompute everything
  from scratch and read no stored results.

Collatz-specific item:

- **2-adic conjugacy misuse:** pass. The only correspondence used is the
  finite one between parity words of length j and residues mod 2^j,
  applied to the integers in those residue classes. Nothing is transferred
  from the 2-adic shift to the integers.

Disciplines: no statistical inference is made, so correlated samples do
not apply. The computation's coverage matches what is claimed: every class
that first dips at a level <= 30.

## (c) Weakest steps, re-derived

1. **Affine form and the descent equivalence.** Put T^0(n) = n, a_0 = 0
   and rho_0 = 0. Suppose T^j(n) = (3^{a_j} n + rho_j)/2^j. If T^j(n) is
   even, then T^{j+1}(n) = (3^{a_j} n + rho_j)/2^{j+1}. If it is odd, then
   T^{j+1}(n) = (3^{a_j+1} n + 3 rho_j + 2^j)/2^{j+1}. So rho_j >= 0, and
   rho_j depends only on the parity word. Hence T^j(n) < n iff
   3^{a_j} n + rho_j < 2^j n, iff n (2^j - 3^{a_j}) > rho_j. At
   j = chi(n), d = 2^j - 3^{a_j} > 0, so n d - rho is strictly increasing
   in n.
2. **Sigma >= chi, and completeness of the class set.** For
   1 <= i < chi(n) we have 3^{a_i} > 2^i (equality is impossible for
   i >= 1), so T^i(n) >= (3^{a_i}/2^i) n > n. Next, the parity word is
   determined by the residue, by induction on j. The residues r and
   r + 2^j share their first j parities. Their T^j values differ by
   3^{a_j}, which is odd, so their (j+1)-th parities differ. So the parity
   word of length j depends only on n mod 2^j, and residues mod 2^j
   correspond one to one with words of length j. Hence an n with
   chi(n) = j lies in exactly one level-j first-dip class, and it is at
   least that class's least member exceeding 1. It satisfies the descent
   inequality if that member does. The whole-number route checks every
   such least member directly.
3. **The context sentence on cycles.** Suppose a cycle of T has least
   element m > 1. Then m is odd, since otherwise T(m) < m. The orbit of m
   never goes below m, so sigma(m) is undefined. Let L be the cycle length
   and a its number of odd steps. Then m = (3^a m + rho_L)/2^L with
   rho_L > 0 (because a >= 1), so 3^a < 2^L and chi(m) <= L is defined.
   So sigma(m) != chi(m) for some m > 1, and the conjecture rules out such
   cycles. The same reasoning shows why n = 1, on the trivial cycle 1, 2,
   must be excluded.

## (d) Strongest attack

The strongest attack was a full counterexample search with a different
primitive. Every integer in [1, 2^30] was iterated literally, and the
descent event and margin were read off the orbit value rather than
computed from (a, rho, d). This route shares no enumeration code, no tree
and no affine bookkeeping with the author's program. So a bug in the
author's parity propagation, residue lifting, rho update or least-member
rule could not repeat itself here. The search would find any class whose
least member exceeding 1 fails to descend at its dip level, and it would
miscount any level that the tree skipped.

It failed to refute. The only non-descending integer with chi <= 30 is
n = 1. The class counts and the 19 levels match, the total is 1,166,059,
and every stated margin anchor matches. The step from these least members
to all n > 1 is the monotonicity argument of (c) steps 1 and 2, which I
re-derived without the premises.

## Findings

1. **The author's mutation leg (a) has no failing input.** This is an
   evidence-quality finding and is not load-bearing. In
   `evidence/main.py`, `check_mutations` subtracts 2^j d from each level's
   minimum margin, which tests the inequality at n_min - 2^j. That value
   is at most 1 for every class: it is r - 2^j < 1 for residues r >= 2,
   0 at level 1 and 1 at level 2. So the shifted margin is nonpositive at
   every level; at levels 1 to 10 the terms are 0, 0, -96, -128, -5760,
   -3072 and -218112. A planted control that multiplies every minimum at
   levels >= 2 by 1000 still passes the leg. So the leg cannot catch a
   margin bug. The docstring attributes the violation to "the n = 1
   class", but that is not what makes it pass. The proof's sentence that
   this probe is "caught" is literally true but tests nothing. The claim
   does not rest on this leg, because the main audit and my route both
   check the margins directly. A meaningful probe would plant a wrong
   least-member rule (for example, using the literal least member) and
   require the zero-violation check to fail. The tight-point check already
   implies that it would.
2. **Consumed clauses are cited from a premise's proof page.** This is a
   composition check and leaves no gap. The proof takes the affine form
   with rho >= 0, the Terras correspondence and the descent equivalence
   from L20's proof page, steps 0 to 2. L20's statement does not assert
   these clauses; its per-class collapse implies the descent equivalence
   only for D_k membership. The clauses are elementary, and (c) steps 1
   and 2 supply them in full, so the composition has no missing link.
3. **"Propagates it to every member" is literally too broad.** This is a
   wording finding and is harmless. The statement says that monotonicity
   carries the inequality from the least member exceeding 1 "to every
   member". Read literally, that includes n = 1 in the class 1 mod 4,
   where n d = rho. The next sentence carves out n = 1, and the THEOREM is
   quantified over n > 1, so in context nothing false is asserted. "Every
   larger member" would be exact.

No finding is a counterexample, a disproof, or a gap in a load-bearing
step.

## (e) Dependencies and dependency standing

The consumed rows, derived from the frozen bytes:

- The statement cites no claim by id.
- The proof cites L20 (its proof page, steps 0 to 2: affine form,
  rho >= 0, Terras correspondence, descent equivalence) and L21 (ii) (the
  Beatty dip levels).
- The evidence program cites L21 for the survivor DP.

The list is L20 and L21, which matches the commissioner's list. No
consumed row is omitted. After this review neither premise is strictly
load-bearing: the facts taken from L20 are re-derived in (c), and both
programs verify directly the level set taken from L21 (ii).

Standing read from `wiki/standing.md` at filing, 2026-10-07:

- `| L20 | dk exactly regular | models_computation | proved | 1 |  |`
- `| L21 | fixed level obstruction | models_computation | proved | 1 |  |`

Both stand at tier 1 with no stale mark, so (e) is satisfied.

## Verdict

**refutation-failed.** The theorem sigma(n) = chi(n) for every n > 1 with
chi(n) <= 30 survived every attack, including a full counterexample search
by a structurally different route. Its count, level, margin, tight-point
and context sentences all hold. The three findings concern evidence
quality and wording, not the mathematics.

## Limitations

- The whole-number route checks the finite certificate. The step to all
  n > 1 rests on the monotonicity argument in (c), which is mathematical,
  not computational.
- The sentences on the state of the literature ("remains open", "not known
  to imply convergence") were judged against general knowledge of the
  field. The subject cites no library source for them.
- The timing figures depend on the machine and were read as approximate.
