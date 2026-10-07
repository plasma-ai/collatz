---
name: theory/models_computation/L115_bounded_excess_fragments/evidence/verify/refutation_review_4/report
title: L115 refutation review 4 (repaired statement)
desc: |
  2026-10-07. Fresh-context tier-1 refutation-charge reviewer (Opus 5.5)
  of the whole L115 statement. Attacks: window certificates rebuilt from
  actual driving-word windows by forward matrix products, all-k bounds
  tested to k = 6000, the J1 crossing and share algebra re-derived,
  negative-representative class counts, and the open and vacuity
  sentences read in exact units. Verdict: refutation-failed, with five
  non-load-bearing wording findings.
tags: []
sources: []
created: 2026-10-07T20:03:35Z
updated: 2026-10-07T20:03:35Z
---

# L115 refutation review 4 (repaired statement)

***

## Subject

- **Reviewer.** Independent tier-1 reviewer under a refutation charge,
  model Opus 5.5, in a fresh context with no prior exposure to L115. The
  reviewer is not the author and did not help construct the subject. This
  is a fresh blind cycle on a repaired statement: no earlier cycle's
  attacks were supplied or read.
- **Frozen subject, 2026-10-07.** The `statement:` field of
  `wiki/theory/models_computation/L115_bounded_excess_fragments/_index.md`
  with its in-statement convention, read from the commissioner's frozen
  extraction (not from the card);
  `wiki/theory/models_computation/L115_bounded_excess_fragments/_proof.md`;
  the evidence program
  `wiki/theory/models_computation/L115_bounded_excess_fragments/evidence/main.py`
  and
  `wiki/theory/models_computation/L115_bounded_excess_fragments/evidence/util/fragments.py`;
  the statement fields and standing rows of L47, L497 and L498. Library
  sources: none. Examined 2026-10-07.
- **Claim scope and convention.** m in {3, 5}, shortcut map T(n) = n/2
  (n even), (m n + b)/2 (n odd), every object b-blind; parity words are
  read least-significant bit first; nu_m(j) = least a with m^a > 2^j;
  excess e_j = a_j - nu_m(j); base g_1 = [1] at excess 0.
- **Independent code.** In this folder. Rerun each from the repository
  root with `uv run --no-sync python <path>`; each exits 0 iff all its
  checks pass. Outputs of the filed run are kept beside them as `.out`
  files.
  - `r4_windows.py` (about 50 s): leg W, the part (ii) certificates.
  - `r4_bounds.py` (about 5 s; numpy for B5 only): legs B1 to B6.
  - `r4_vacuity.py` (a few seconds; imports `r4_windows.py`): leg V,
    finding F2.

## Independence

- **Separation from authorship.** The reviewer wrote no part of L115, its
  proof or its evidence, and received no author plans, motivation,
  sibling verdicts or earlier reports.
- **Material read.** The frozen extraction
  `tmp/review_L115/subject.md` (statement, proof, premise statements and
  rows); `docs/verification.md` whole; `docs/anatomy.md` section "Tiers";
  the two evidence files named above; `_proof.md` itself, to confirm it is
  byte-identical (blank lines aside) to the extraction's proof section,
  which it is; in `wiki/standing.md` the header and the rows of L47, L497
  and L498; in `wiki/lemmas.md` the header and the leading part of the
  L47, L497 and L498 rows; and the `status`, `tier` and `standing`
  frontmatter keys of the three premise cards (no `standing` key is
  present).
- **Subject unchanged.** The extraction's proof matches `_proof.md`, and
  the evidence files carry the freeze date's modification time. The
  reviewer did not edit any subject file. Evidence runs wrote no tracked
  files.
- **Exposures, disclosed for the grader's ruling.**
  1. The command that printed the premise rows of `wiki/standing.md` also
     printed L115's own row (status proved, tier 1). That is the card's
     current tier, which is outside the subject. It carries no
     mathematical content, and it reached the reviewer after the
     independent legs were designed.
  2. A directory listing of `evidence/` showed the names of the three
     earlier review folders under `evidence/verify/` and their file names
     (for example `a1_blocks.py`, `grade.md`). No contents were opened.
  3. The first lines of `wiki/lemmas.md` showed the start of the
     unrelated L1 and L2 statements.
  4. A `git status` call was issued by mistake inside a shell pipeline,
     against the host rule. Its output was discarded unread, and nothing
     was staged or changed.

## (a) Restatement

For m = 3 and m = 5, and any odd b, consider binary parity words. The
excess of a word after j letters is (number of ones so far) minus nu_m(j).
A level j >= 2 is a jump when nu_m(j) = nu_m(j-1) + 1. For each height
E >= 0, run the (E+1)-state count from one word at excess 0 at level 1:

- at non-jump levels, each word branches to excess e and e+1, and words
  reaching E+1 are discarded (Esc_E);
- at jump levels, each word branches to excess e and e-1, and words
  reaching -1 are discarded (Shed_E).

S_E(k) is the surviving count at level k.

- **(i)** S_E(k) is exactly the number of length-k words whose excess
  stays in [0, E] at every level. By the Terras bijection it is also the
  number of residue classes mod 2^k with that history. The ledger is
  S_E(j) = 2 S_E(j-1) - Shed_E(j) - Esc_E(j), with only one loss type at
  each level. S_E(k) is nondecreasing in k and in E, is at most N_m(k)
  (the never-dip count), and equals N_m(k) once E >= k - nu_m(k).
- **(ii)** Fix a window length L and the L+1 interval blocks B of L497(i).
  Let mincol_E and maxcol_E be the extreme column sums of the truncated
  L-step products over B and over starting excess 0..E. Then for every
  k >= 1:
  - if num/den > 1 and mincol_E den^L > num^L, then
    S_E(k) >= (num/den)^(k-L);
  - if 1 < num/den <= 2 and maxcol_E den^L < num^L, then
    S_E(k) <= (2 den/num)^L (num/den)^k.

  The listed rationals pass at the listed (m, L, E).

- **(iii)** Only m = 3. Assume L497's floor N_3(k) >= (19/10)^(k-512)
  and L498's bound N_3(k)/2^k <= (483/500)^k. Then the integer predicate
  P(J) holds exactly from J1 = 18409 on. For every J >= J1 some jump j in
  (J, 2J] has g_(j-1)(0)/2^j >= (c/2) u^J / J. At that same j, every
  E in {2, 4, 5, 6} has share Shed_E(j)/g_(j-1)(0) bounded by
  (2 den/num)^512 (19/10)^512 J (10 num/(19 den))^J, which tends to 0.
  E = 12 already carries the lower rate 19/10, so the mechanism cannot
  reach E >= 12 against that constant. Anti-coverage for all E is open,
  E = 7..11 are not asserted, and nothing is claimed for m = 5.
- **(iv)** The balanced ray (1, s_2, s_3, ...) has excess 0 at every
  level, so it lies in every fragment and never dips. It is realized by
  exactly one class mod 2^k in each of the four rigs. The all-ones word
  never dips but its excess grows without bound, so it leaves every
  fragment.
- **(v)** Nothing depends on b. The semantic recounts at k <= 14 (m = 3)
  and k <= 12 (m = 5) agree for b = +1 and b = -1.

## (b) Checklist verdicts

**Canonical failure modes:**

- *"Almost all" upgraded to "all":* pass. There is no density
  statement. The (iii) conclusion is stated only along a subsequence and
  only for the certified set.
- *Induction presupposing termination:* pass. All inductions run over
  the level k from the base g_1. Nothing assumes that an orbit ends.
- *Probabilistic or averaging heuristics as proofs:* pass. The (*) step
  is the deterministic fact that a maximum is at least the mean of at
  most J nonnegative terms whose sum is bounded below. The m = 5
  paragraph of the proof is heuristic in tone (F3) but carries no claim.
- *Circular use:* pass. L497 and L498 bound N_3 independently of the
  fragments. Nothing in L115 feeds back into them.
- *Exceptional sets dropped:* pass. E = 7..11, E >= 12 and m = 5 are
  excluded explicitly, and the subsequence restriction is stated.
- *Finite verification cited beyond base cases:* pass. The certificates
  are finite integer facts that feed all-k implications proved in (ii).
  The Terras bijection rests on L47(iii) (all k, all odd b), not on the
  instances. The semantic re-verification ranges are stated as such.
- *Relaxed or averaged system standing in for the actual objects:* pass.
  The truncation is exact for the confined word set (part (i)), and the
  rate inputs of (iii) are about the actual N_3.
- *2-adic conjugacy misuse (Collatz-specific):* pass. Every class
  statement is a mod 2^k statement transported by the Terras bijection,
  which is a theorem about integers. Leg B2 checks it on negative
  representatives. The balanced ray is never claimed to be one integer's
  orbit, and "every class in the fragment dips is false" is a
  finite-level class statement (S_E(k) >= 1 at every k).

**Named patterns:**

- *Model-class transport:* inapplicable. No axiom-system classification
  occurs.
- *Uniformity from finitely many instances:* pass. No uniform-in-E bound
  is asserted, and the (iii) constants depend on E through its
  certificate, explicitly. "Uniform-in-E" is not defined, however
  (F1).
- *Extremal claims in the claim's own units:* one finding (F2). The
  recorded certificates were re-derived exactly by a disjoint route
  (leg W), and the extreme rates mincol^(1/L) and maxcol^(1/L) are
  printed. The E0 = 12 crossing holds in the claim's units:
  mincol_12^(1/512) = 1.902376 > 19/10. The m = 5, E = 32 sentence
  "L = 256 is too short to separate from 2" is false in exact units and
  true only at the ladder's resolution.
- *Consequence sentences as claim surfaces:* attacked one by one; see
  (d) and F1, F4 and F5. All of these survive:
  - "so 'every class in the fragment dips' is false";
  - "fragment coverage of survivors fails absolutely";
  - "no upper certificate at any L can place S_12 strictly below 19/10";
  - "cannot extend the certified set to E >= 12";
  - "-> 0 exponentially".
- *Carry hypotheses:* pass. The upper theorem carries
  1 < num/den <= 2, and the counterexample to dropping it is given in
  the proof. Part (iii) is labelled conditional on L497 and L498.
- *Composition inherits unproved premises:* pass. Each consumed clause
  (L47(iii) and (iv), L497(i) and (iii), L498(b) and (c)) is asserted
  by its source statement, and each source stands at tier 1.
- *Reproducibility notes:* pass.
  - The evidence reran from committed bytes: 37 checks pass in full
    mode (about 3.2 s) and 20 in `--quick` (about 0.3 s, including
    `uv` start-up).
  - The statement's ranges (k <= 14 and k <= 12) match evidence leg 6.
  - The proof's "k = 40 instance" matches leg 8.
- *Verifier quotations:* inapplicable to the reviewer. The card's
  standing text is outside the subject.
- *Verdict words in full:* complied with throughout.
- *Certified-bracket functions:* inapplicable. No capped enclosure
  routine is used. Leg B5 is floating point and is labelled
  illustrative, not certifying.
- *Harness leg with no failing input:* pass for the claim, with one
  observation on the evidence.
  - In `--quick` mode, evidence leg 3's certified-set and crossing
    checks compare hard-coded constants with each other, so they can
    fail only if the constants are edited inconsistently. Full-mode
    leg 7 recomputes them.
  - The all-ones escape-monotonicity check can fail only if nu is
    miscomputed.
  - Each reviewer leg has a failing input. In B1, an upper certificate
    of 15/8 at m = 3, E = 6 is violated before k = 6000, because the
    empirical rate is 1.8917 and the prefactor is about e^33. Leg W
    fails if any recorded rational does not pass. B3 fails for any
    other J1. B6 fails if the gate is wrong.
- *Gate reading caches:* pass. The evidence regenerates every table and
  certificate. It reads no stored output.

## (c) Weakest steps re-derived

1. **The (ii) upper chain and its remainder.**
   - Write k - 1 = tL + r with 0 <= r < L.
   - Start at level 1 + r, where S_E(1+r) <= 2^r because each level at
     most doubles. Apply t windows; each multiplies the mass by at most
     maxcol_E, since the vector is nonnegative and every window starting
     at a level j >= 1 lies in B (L497(i)).
   - This gives S_E(k) <= maxcol_E^t 2^r < (num/den)^(tL) 2^r.
   - With q = num/den, (num/den)^(tL) = q^(k-1-r). So
     q^(k-1-r) 2^r = q^k (2/q)^r q^(-1) <= q^k (2/q)^L, using q > 1,
     2/q >= 1 and r < L.
   - The hypothesis q <= 2 is exactly what makes (2/q)^r <= (2/q)^L.
   - Leg B1 tests both theorems on the actual sequences at every
     k <= 6000 for all 16 recorded certificates. All hold.
   - Leg W found exactly L+1 distinct windows in the actual driving word
     (513 for m = 3, 257 for m = 5), and a doubled scan added none. So
     the actual window set equals B, and the min and max over B are
     attained by real windows.
2. **The (iii) share algebra.**
   - At the witnessed jump j, Shed_E(j) is the excess-0 entry of the
     truncated vector at level j-1, so it is at most S_E(j-1). That is
     at most (2/q)^512 q^(j-1) by (ii) with L = 512.
   - Divide by (*), g_(j-1)(0) >= 2^j (c/2) u^J / J, with
     c = (10/19)^512 and u = 19/20.
   - This gives (2/q)^512 (19/10)^512 J (q/2)^(j-1) (20/19)^J.
   - Since q/2 <= 1 and j-1 >= J, (q/2)^(j-1) <= (q/2)^J, and
     (q/2)(20/19) = 10q/19. That is the stated form.
   - The pigeonhole needs at most J jump levels in (J, 2J] (true: J
     integers) and a positive sum (true: the sum is at least
     (c/2) u^J > 0).
   - Leg B4 checks the inequality exactly with Fractions for every j in
     (J, 2J] at sampled J and all four rates.
   - Leg B3 re-derives J1 = 18409 by exact binary search on the integer
     predicate, checks the step factor 19 * 500^2 > 20 * 483^2, and
     checks 1932/2000 = 483/500 together with the L498 constant.
   - Leg B5 (floating point, illustrative) finds the largest jump term
     at J = J1 to be e^-653.6, far above the guaranteed e^-1283.4. The
     realized shares there are e^-1854, e^-718, e^-508 and e^-377 for
     E = 2, 4, 5 and 6.
3. **The class-level reading (Terras lift).**
   - For n' = n + 2^k t, induction on i <= k gives
     T^i(n') = T^i(n) + m^(a_i) 2^(k-i) t. Both branches preserve the
     form, because m and b are odd and the added term is even while
     i < k.
   - So the first k parities depend only on n mod 2^k. At step k the
     added term is m^(a_k) t, which flips the parity of the next letter
     when t is odd.
   - Induction on k then makes class -> word a bijection for every odd
     b, on all of Z. This is L47(iii).
   - Leg B2 confirms it on the representatives [-2^(k-1), 2^(k-1)) for
     k <= 11 in all four rigs, together with equality of the confined
     class counts with the DP. The evidence uses only nonnegative
     representatives.

## (d) Strongest attack

The strongest attack aimed at the load-bearing numbers behind (iii) and
at the status sentences around them, in the claim's own units.

1. **The certificates.** A wrong block set or a transposed product
   would silently move mincol and maxcol, and with them the certified
   set and E0. Leg W shares no code or primitive with the evidence:
   - the driving word comes from bit lengths of powers of m, not from
     nu iteration;
   - the blocks are the windows actually observed, not a sorted
     circle partition;
   - the products are full forward matrix products, not one backward
     row vector.

   Every recorded rational at every (m, E) passed. The certified set
   {2, 4, 5, 6} (upper < 19/10) and E0 = 12 (first lower reaching
   19/10) came out the same. The margins at the boundary are thin but
   genuine:

   - E = 6: maxcol^(1/512) = 1.896229, against 243/128 = 1.8984375 and
     19/10;
   - E = 12: mincol^(1/512) = 1.902376 > 1.9.

   This attack failed.
2. **The literal reading of the status sentences.** It succeeded on the
   wording only.
   - Under the standard meaning of "uniform", the uniform-in-E
     statement is refuted by the claim's own gate. Leg B6 shows that at
     every jump j <= 200, height E = (j-1) - nu(j-1) sheds every first
     dip, so the share is 1 (F1).
   - The m = 5, E = 32 vacuity sentence is false in exact units: the
     2/1 certificate passing already means maxcol < 2^256, and 1999/1000
     also passes (leg V, F2).

   Each sentence has a contextual reading that is true, and neither
   carries any part of the theorems. So neither defeats the claim.
   Both should be reworded.

## (e) Dependencies

The consumed rows were derived again from the frozen bytes:

- **L47:**
  - the objects nu_m, the driving word, the cocycle g_j and N_m;
  - (i) s_j in {0, 1}, used in the gate's monotonicity of i - nu(i);
  - (iii) the Terras bijection, used for the class-level reading and
    the witnesses;
  - (iv) the jump-level death ledger, used for the telescoped sum in
    (iii).
- **L497:**
  - (i) the interval-block superset B, used in (ii);
  - (iii) the floor N_3(k) >= (19/10)^(k-512), used in (iii).
- **L498:** (b) and (c), giving N_3(k)/2^k < (966/1000)^k, used in
  (iii).

This agrees with the commissioner's list. L48 appears only inside the
L497 and L498 statements. L115 proves its own b-blindness in (v) and
does not consume L48. No omitted row, so there is no assignment defect.

Standing read at filing, 2026-10-07T19:58Z, from `wiki/standing.md`, and
for stale marks from the premise cards' frontmatter:

| premise | status | tier | stale mark |
| ------- | ------ | ---- | ---------- |
| L47     | proved | 1    | none       |
| L497    | proved | 1    | none       |
| L498    | proved | 1    | none       |

Each stands at tier at least 1 with no stale mark, so (e) is met.

## Findings

None of these findings is load-bearing for parts (i) to (v). Each is a
wording repair recommended to the integrator.

- **F1. "Uniform-in-E" is undefined in (iii).**
  - The statement calls "the uniform-in-E anti-coverage statement" OPEN
    and "not refuted".
  - Read in the standard way, with one decay bound valid for all E at
    once, it is false by part (i) itself. For E >= (j-1) - nu(j-1),
    Shed_E(j) = g_(j-1)(0), so the share is 1 at every jump level.
    Leg B6 shows this exactly at every jump j <= 200 for both
    multipliers.
  - The surrounding text ("extend the certified set") shows that the
    intended meaning is "for every fixed E, the share tends to 0". Under
    that meaning OPEN is accurate.
  - Repair: say "for every E >= 0 (with E-dependent constants)" and
    note that a bound with E-independent constants fails by the gate.
- **F2. The m = 5, E = 32 vacuity sentence fails in the claim's own
  units.**
  - "L = 256 is too short to separate from 2" is false as written. The
    recorded 2/1 certificate passing means maxcol_32 < 2^256 strictly,
    with maxcol_32^(1/256) = 1.99850942.
  - 1999/1000 also passes. By (ii) this gives the non-vacuous bound
    S_32(k) <= (2000/1999)^256 (1999/1000)^k (leg V, exact).
  - The sentence is true only at the threshold ladder's resolution: the
    next rung, 511/256, fails.
  - Repair: "vacuous: no rung of the threshold ladder below 2 passes at
    L = 256".
- **F3. The proof's m = 5 paragraph is unsupported but carries no
  claim.**
  - It asserts that lim N_5(k)/2^k > 0 ("keeps positive mass in the
    limit") without proof in the subject.
  - The fact is true (log_5 2 < 1/2 gives the never-dip walk a
    positive drift), but the statement makes no m = 5 anti-coverage
    claim. So nothing rests on it.
- **F4. The "reopen" remark is ill-posed.**
  - The statement's parenthetical says a certified full-family lower
    rate strictly above sup_E of the fragment rates "would reopen" the
    uniform statement. The proof says such a rate "would need" to
    exist.
  - "Fragment rates" is undefined.
  - At fixed L the window mechanism's own lower rates rise to the
    full-family window rate: mincol_E^(1/512) = 1.905252 at E = 32 and
    48. Any full-family rate certified by the same windows therefore
    cannot exceed sup_E of the fragment lower rates.
  - Necessity is also overstated: extending to a single E needs only a
    full-family rate above that E's upper certificate.
  - Read as a sufficient condition, the sentence is not false. But it
    likely names an unattainable route.
- **F5. "Explicit" overstates what is constructed.**
  - The subsequence is defined by an argmax over the jumps in (J, 2J]
    for each J >= J1. It is computable and infinite (j > J), but it is
    not given in closed form.
  - "Computable" or "the maximizing jump for each J" would be
    accurate.

## Verdict

**refutation-failed.** Parts (i) to (v) survive every attack:

- re-derivation of the encoding, the ledger, the gate and the window
  theorems;
- a structurally disjoint recomputation of all 16 window certificates
  and of the certified set and the crossing;
- exact re-derivation of the J1 crossing and of the share algebra;
- negative-representative class recounts;
- sampled all-k bound tests.

The five findings above are wording defects in non-load-bearing
explanatory sentences. F1 and F2 are false under their most literal
reading and true under their contextual one. The reviewer recommends
repairing them. Any repair inside the `statement:` field makes a new
frozen subject under `docs/verification.md` "Grading and claim
standing".
