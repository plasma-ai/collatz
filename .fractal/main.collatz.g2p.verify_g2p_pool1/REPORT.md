# Frozen-artifact verification report

- **Verify vehicle:** `main.collatz.g2p.verify_g2p_pool1`
- **Branch:** `main.collatz.g2p.verify_g2p_pool1`
- **Frozen branch and commit:** `main.collatz.g2p` at
  `f372071c8d662b6387106d16d5453362d52dcf81`
- **Frozen L581 paths read:**
  `math/g2_divergence/div/L581_supercritical_count_escape/_index.md`,
  `math/g2_divergence/div/L581_supercritical_count_escape/_proof.md`, and the
  complete code tree
  `math/g2_divergence/div/L581_supercritical_count_escape/evidence/`
  (`_index.md`, `main.py`, `capped_stream.py`).
- **Frozen dependency-fit paths read:**
  `math/g2_divergence/div/L325_divclose_equivalence_package/_index.md`,
  `math/g2_divergence/div/L325_divclose_equivalence_package/_proof.md`,
  `math/g2_divergence/div/L326_mod3_sieved_packing_cap/_index.md`, and
  `math/g2_divergence/div/L326_mod3_sieved_packing_cap/_proof.md`.
- **Frozen L571 paths read:**
  `math/wall/wallb/d4_d5/L571_affine_collapse_repair/_index.md`,
  `math/wall/wallb/d4_d5/L571_affine_collapse_repair/_proof.md`, and the
  complete code tree
  `math/wall/wallb/d4_d5/L571_affine_collapse_repair/evidence/`
  (`_index.md`, `main.py`).
- **Frozen L571 dependency-fit paths read:**
  `math/g0_cycles/L167_marf_no_decrease_certificate/_index.md`,
  `math/g0_cycles/L167_marf_no_decrease_certificate/_proof.md`, and its
  complete `evidence/` tree (`_index.md`, `main.py`, `util/marf.py`).
  The frozen `tools/` tree was separately extracted from the same pin solely
  as the runtime dependency of those author drivers.
- **Frozen L564 paths read:**
  `math/wall/wallk/L564_backward_walk_duality_certificates/_index.md`,
  `math/wall/wallk/L564_backward_walk_duality_certificates/_proof.md`, and the
  complete claim-level code tree
  `math/wall/wallk/L564_backward_walk_duality_certificates/evidence/`
  (`_index.md`, `main.py`, `util/census.py`, `util/spotcheck.py`, and both
  generated census tables).  The organizing `leads/_index.md` was read only to
  confirm that the three leads are outside the frozen claim.
- **Frozen L563 paths read:**
  `math/wall/wallk/L563_mirror_calculus_package/_index.md`,
  `math/wall/wallk/L563_mirror_calculus_package/_proof.md`, and the complete
  claim-level code tree
  `math/wall/wallk/L563_mirror_calculus_package/evidence/`
  (`_index.md`, `main.py`, `util/mirror_core.py`,
  `util/gibbs_certificate.py`).  The organizing `leads/_index.md` and its two
  lead cards were read only to confirm that SBC and the departure-chain naming
  remain outside the frozen claim.
- **Frozen Lot 5 paths read:** the complete committed trees
  `math/g2_divergence/L568_coset_minimum_reduction/` and
  `math/g2_divergence/L419_coset_minimum_reduction/` (including each
  `_index.md`, door, lead, route, and evidence file), plus
  `math/g0_cycles/L337_necklace_gcd_package/_index.md`,
  `math/g2_divergence/L545_kernel_exact_aggregate_and_pricing/_index.md`, and
  `math/g2_divergence/_index.md`.  The complete extraction contains 64 files;
  its per-file SHA-256 manifest is
  `tmp/execute/lot5_artifact_sha256.txt`.

All claim and dependency bytes were obtained by `git archive` from the pin.
No `math/` working-tree copy was used.

## Independence

1. **Committed-clean / no merge.** At the isolation check, `git status
   --porcelain=v1` printed only the untracked verifier seed
   `.fractal/main.collatz.g2p.verify_g2p_pool1/`; no tracked path was modified.
   `git rev-parse -q --verify MERGE_HEAD` printed nothing, and
   `git log --merges main.collatz.g2p..HEAD --oneline` printed nothing.
2. **Base invariant.** The recorded first-PREPARE base and the filing-time
   rerun of `git merge-base HEAD main.collatz.g2p` both printed
   `f372071c8d662b6387106d16d5453362d52dcf81`.  The parent branch had advanced
   to `dc7eab8c759a9aad567565a1301e03056373abae` by filing time, but none of it
   was merged; the verifier base remained the frozen pin.
3. **Pin resolves.** `git cat-file -e
   f372071c8d662b6387106d16d5453362d52dcf81` completed and the explicit
   follow-up marker printed `PIN_RESOLVES`.
4. **Committed-byte extraction.** The exact extraction was
   `git archive f372071c8d662b6387106d16d5453362d52dcf81
   math/g2_divergence/div/L581_supercritical_count_escape | tar -x -C
   .fractal/main.collatz.g2p.verify_g2p_pool1/tmp/artifact`.  It printed five
   files, 703 total lines, and a five-entry SHA-256 manifest.  The frozen card
   and the NODE.md statement, after removing only their container indentation,
   had the same SHA-256:
   `7a2db68d9e1eeb9e327f457b5082bccbfd9c6449c7fef29d29cf849d535d3ab7`.

The first-PLAN and filing-time `fractal radio subs --json` outputs were both
`[]`; no subscription was removed or added.  Inbox metadata was listed but no
message body was opened.  The UUID log is empty: both listings reported zero
messages (`[]`).  The inbox seal therefore remained intact.

The Lot 2 continuation repeated all four isolation checks from printed output.
`git status --porcelain=v1` at PREPARE was empty; at filing it named only this
verifier's seed files.  The merge log still had zero rows, the merge-base still
printed `f372071c8d662b6387106d16d5453362d52dcf81`, and the pin still resolved.
Fresh `git archive` extraction produced the complete L571 and L167 trees
(15 files before the separately extracted frozen `tools/` runtime).  The
normalized frozen L571 statement was found verbatim in NODE.md: 5,165
characters with SHA-256
`b030e882e1c22e8c21529b66d3bb6d92b313205eebf9e4b22919d67260b0ed0e`.
The continuation's subscription and inbox metadata outputs were again `[]`;
there are still no inbox UUIDs to log.

The Lot 3 continuation repeated the four isolation checks.  At PREPARE,
`git status` printed “nothing to commit, working tree clean”; there was no
`MERGE_HEAD` and the merge log was empty.  The merge-base remained
`f372071c8d662b6387106d16d5453362d52dcf81`, the pin resolved as a commit, and
a fresh `git archive` extraction enumerated all 16 files under the frozen L564
tree.  The normalized card and seeded Lot 3 statement had identical SHA-256
`dc7dfa7940f2c31ae2e960d88c3518bd2aced2c8cecc57e1a1926ba8a44b1afe`.
Execution-opening and filing-time subscription listings were both `[]`;
inbox metadata was likewise `[]` (zero total), so there are no UUIDs to log and
the inbox seal remains intact.

The Lot 4 continuation repeated the same four checks from printed output.
At PREPARE the worktree was committed-clean with no `MERGE_HEAD` and no merge
commit; the merge-base again printed
`f372071c8d662b6387106d16d5453362d52dcf81`.  The pin resolved, and the
five-lot archive inventory remained 114 entries.  EXECUTE then made a fresh
nine-file L563-only extraction from that pin and recorded every SHA-256; the
normalized frozen card and seeded Lot 4 statement had identical SHA-256
`9b8c8d4eb529ec42f4bc6f94f3be2ddac04f023b4a50a3bba35ccb5e12378c8d`.
PREPARE and EXECUTE subscription listings were both `[]`; inbox metadata was
also `[]` (zero total), so the inbox UUID log remains empty and no message body
was opened.

The Lot 5 continuation repeated the four isolation checks once more.  At
PREPARE, `git status --porcelain` printed nothing, there was no `MERGE_HEAD`,
and the merge log was empty.  The merge-base again printed
`f372071c8d662b6387106d16d5453362d52dcf81`; the pin resolved; the five-lot
archive inventory again contained 114 entries; and
`git diff --stat f372071c8d662b6387106d16d5453362d52dcf81..HEAD -- math wiki
helm lean tools` printed nothing.  EXECUTE made two fresh Lot-5-only
extractions from that pin.  The first contained 64 files with a complete
SHA-256 manifest; the second was used for the aggregate rerun, independently
of the first extraction.  PREPARE and EXECUTE subscription listings were both
`[]`, and both inbox metadata listings were `[]` (zero total).  The inbox UUID
log therefore remains empty; no message body was opened and no subscription
was added.

## Lot 1 (L581) — restatement

The map is the shortcut Collatz map
\[
T(x)=\begin{cases}(3x+1)/2,&x\ \text{odd},\\x/2,&x\ \text{even}.\end{cases}
\]
Fixing a tail time \(r\), let \(w_j\) be the parity at tail time \(j\) and
\(A(N)=3^{O(N)}/2^N\) its multiplicative coefficient.  A time is \(W\)-tame
when \(A(N)\le 2^W\).  At an endpoint \(N\), \(\nu(N)\) counts earlier odd
times \(j\) whose multiplier is strictly smaller than \(A(N)\), and \(S(N)\)
is the corresponding weighted sum.

The principal assertion is: if the positive integer orbit is not eventually
periodic and has infinitely many \(W\)-tame tail times, then \(\nu\), and hence
\(S\), is unbounded along the \((W+1)\)-tame times; consequently the running
maximum \(\Psi^{\mathrm{sc}}_{r,W+1}\) tends to infinity.  The extra width is
explicitly spent when an odd \(W\)-tame time is advanced by one shortcut step.
The orbit-specific input is intended to occur only in the null-limit case via
L326(iii), with L325 supplying the exact odd-point clock bridge.

The statement also includes a corollary about the mechanical parity word
defined by \(e(n)=\max\{j:3^j\le 2^n\}\): it says this word has bounded
multiplier ratio but still has unbounded strict mass at record multipliers, and
that no single positive integer orbit realizes the infinite word.

## Lot 1 (L581) — checklist

1. **“Almost all” upgraded to “all”: not applicable.** No almost-everywhere
   premise occurs.
2. **Induction presupposing termination: passes.** The proof uses no induction
   over a stopping time.  Lemma 0 derives a next odd time from positivity, not
   from eventual arrival at \(1\).
3. **Probabilistic or averaging heuristic as proof: passes.** The principal
   argument is deterministic.
4. **Circular use of a Collatz-equivalent assertion: passes.** L325(c) is an
   identity and L326(iii) is a packing bound on distinct odd values; neither
   assumes orbit termination.
5. **Exceptional sets dropped from density arguments: not applicable.** There
   is no density argument.
6. **2-adic conjugacy misuse: not applicable.** The theorem is explicitly on
   the \(+1\) shortcut map and does not transport an integer conclusion from a
   2-adic conjugate.
7. **Finite verification used beyond base-case coverage: fails.** Frozen
   `evidence/main.py:221-279` fixes `NMAX = 4096` but its B3 output calls a
   finite threshold comparison “S grows unboundedly.”  The proof then cites
   B1–B3 for an infinite record-high assertion
   (`_proof.md:96-108`).  A finite prefix cannot certify either infinitely many
   records or unbounded mass.
8. **Relaxed/averaged convergence substituted for the orbit: passes.** The
   principal theorem returns to an actual integer orbit in Case 2b.  The
   separate mechanical-word corollary fails for lack of proof, not because an
   averaged orbit was silently identified with an integer orbit.
9. **Model-class transport instead of entailment: not applicable.** No
   axiom-system extension is classified.
10. **Infinite-family uniformity from finitely many instances: fails.** B1 is
    explicitly scoped to \(N\le4096\), while B3 and the proof consume
    all-record/unbounded conclusions.  No symbolic argument bridges the finite
    inventory to all mechanical-word positions.
11. **Consequence sentences are claim surfaces: fails.** The corollary sentence
    “a fixed realizer would have \(\Gamma\to\infty\)” is load-bearing and is
    supported only by “evidence B1,” but B1 checks only the multiplier band and
    Part B never computes \(\Gamma\).
12. **Sequence quantifiers carry inventory bounds: fails for the corollary.**
    The main limsup is correctly inventoried by \(T_{W+1}\).  The mechanical
    corollary, however, quantifies through indefinitely many record highs
    without proving that inventory infinite; the evidence inventory stops at
    4096.
13. **Reproducibility notes are claims: fails twice.** The frozen evidence card
    says “15/15 checks,” whereas a rerun prints exactly 14 `[PASS]` rows.  It
    also advertises exact `int`/`Fraction` arithmetic, while B3 converts every
    record mass with `float(S)` and uses those floats in its pass decision
    (`evidence/main.py:264-277`).
14. **Verdict words spelled in full: passes for this report.** The frozen
    mathematical artifact carries no verifier verdict; the required report
    wording appears once in the verdict section below.
15. **Certified-bracket functions fail loudly: not applicable.** No capped
    bracket/enclosure routine is used.
16. **Harness leg with no failing input: fails for frozen B3.** Any two infinite
    schedules sharing the first 4096 symbols receive the same B3 result even if
    one later has bounded mass and the other does not.  Thus B3 cannot go red on
    the asserted infinite property.  By contrast, the verifier harness names
    and runs mutation/boundary inputs for every retained leg.

## Lot 1 (L581) — weakest steps

1. **Odd tame times and the word cases (survived).** A positive integer orbit
   cannot have an all-even tail, since repeated halving would give an infinite
   strictly decreasing sequence of positive integers.  After any \(W\)-tame
   time, the multiplier only halves until the next odd time, so that odd time
   is also \(W\)-tame.  Hence the odd tame inventory \(J=\{j:w_j=1,\,
   A(j)\le2^W\}\) is infinite.  For its multiplier sequence \(a_i\), the three
   alternatives—nonconvergence, convergence to \(L>0\), convergence to
   \(0\)—are exhaustive.  In the first, separated liminf/limsup levels provide
   arbitrarily many strict low indices before later high endpoints.  In the
   second, with \(\varepsilon=L/10\),
   \((3/2)(L-\varepsilon)>L+\varepsilon\), and \(j_i+1\) is
   \((W+1)\)-tame.  In the third, every endpoint in
   \(T_{W+1}\setminus T_W\) strictly dominates all \(a_k\).

2. **Null-limit Case 2b and dependency fit (survived).** Nonperiodicity gives
   distinct orbit values.  L326(iii), applied to the first \(p\) odd points,
   gives an odd index \(j<p\) with
   \[
   R_j\ge
   \frac{3p-5}
   {x_0(10/9)e^{1/3}(3p-2)^{1/9}},
   \]
   whose right side tends to infinity.  Since a fixed \(R_j\) is finite, the
   witnessing indices escape, so \(\limsup R_j=\infty\).  L325's identity
   \(x_j=x_0R_jP_j\), together with shortcut-time accounting, gives
   \(R_j=A_{t_0}(d_j)\) exactly; multiplying by the fixed positive prefix
   transfers unboundedness to \(A_r\).  Alternating arbitrarily late high times
   with the cofinal \(W\)-tame times and taking the last point above
   \(2^{W+1}\) forces a halving step into
   \((2^W,2^{W+1}]\), contradicting finiteness of
   \(T_{W+1}\setminus T_W\).

3. **Mechanical-word corollary (did not survive).** The claimed route is
   \[
   \text{bounded }A+\Gamma\to\infty
   \Longrightarrow x_{r+N}\to\infty
   \Longrightarrow \text{L326 contradiction}.
   \]
   Frozen B1 proves only \(1/3<A(N)<3\) for \(N\le4096\); it contains no
   \(\Gamma\) calculation.  Frozen B3 observes 14 finite record highs and
   threshold growth, using floats.  Missing are an argument that the mechanical
   schedule has infinitely many strict record highs and that their odd
   inventory tends to infinity (which would imply \(S\), hence \(\Gamma\),
   escapes), or a different proof via aperiodicity plus the L326 clock bridge.
   Neither proof is present in the pinned artifact.

## Lot 1 (L581) — strongest attack

The strongest attack was a dynamic/static audit of the exact evidence promise,
preserved as `harness/lot1_l581/scope_audit.py`.  It reruns the frozen author
driver and then inspects only its source, evidence card, and proof.  It
reproduced four independent defects:

- the card's `15/15` claim versus exactly 14 printed `[PASS]` rows;
- an \(N\le4096\) test labeled as unbounded growth;
- floating-point values used in B3's success predicate despite the exact
  arithmetic promise; and
- the proof's citation of B1 for \(\Gamma\to\infty\), although Part B has no
  \(\Gamma\) computation.

The extracted `main.py` rerun printed 14 `[PASS]` rows, the stated 4096 words
and 85,890 supercritical terms, the factor-1.4 mutation witness
`(word=1,W=0,N1=1,N2=2)`, 14 mechanical records, and `OVERALL PASS`.
The extracted `capped_stream.py` rerun printed four `[PASS]` rows:
\((100)^\infty\) multiplier decay, `max S = 1/2`, the \(1/5\) 2-adic
period point, and the hover mutation with `max nu = 253`, then `OVERALL PASS`.
Thus the companion card's `4/4` line reproduces, while the main card's `15/15`
line does not.

The decoration audit of the author legs was:

| Author leg | Input/change that can make it fail | Audit result |
|---|---|---|
| A1 | alter the affine carry update or a parity bit | meaningful; exact identity checked |
| A2–A3 | replace strict \(A(j)<A(N)\), or violate a term bound | meaningful; A6 exercises the zero-mass boundary |
| A5 | alter the \(3/2\) odd multiplier or \(+1/2\) carry | meaningful, though unused by the filed principal proof |
| A7 | narrow the factor-2 band to factor \(7/5\) | meaningful; MC1 prints a counterexample |
| A8–A9 | insert an odd step in the purported even run, or alter \(3/2\) | meaningful; independently reproduced on the multiplier tree |
| A10 | shift the shortcut time exponent by one | meaningful; the verifier prints `(seed,q,dt)=(27,1,1)` |
| B1 | perturb the integer comparison defining \(e(n)\) | meaningful only for the printed finite band |
| B2 | produce a sampled ratio at least \(9\) | meaningful only for the printed finite horizon |
| B3 | change the word after position 4096 | decorative for the infinite claim: its result cannot change |
| MB1 | require every non-record endpoint to count all previous odds | meaningful; the printed deficient endpoint is \(N=3\) |
| C1–C3 | break the period formula, cap, or \(1/5\) orbit | meaningful; exact finite/closed-form checks |
| capped-stream MC | replace the hover schedule by one whose \(\nu\) stays capped | meaningful; the committed hover reaches 253 |

The structurally disjoint reproduction did not find a counterexample to the
principal theorem.  The author enumerates integer masks, bit-lifts each word to
its least positive realizer, and simulates \(T\).  The verifier instead
depth-first traverses the abstract multiplier tree, never constructs an
integer, and updates exact \(3/2\) and \(1/2\) edges.  This removes the author's
realizer-lift, integer-simulation, and mask-order bug classes.  At length 14 it
checked all 16,384 words, 49,152 factor-2 crossings, and 910,781 strict/local
conditions; it then checked 10,000 seeded length-200 words (5,869,936 checks).
The factor-1.4 mutation fired, and the periodic \((100)^\infty\) boundary
showed why nonperiodicity is necessary: on a 600-symbol prefix,
\(\max\nu=1\) and \(\max S=1/2\).

A second exact generator used monotone integer comparisons
\(3^j\le2^n\), not the author's floating logarithm seed.  Through \(N=8192\)
it found 18 finite multiplier records, exact
\(\lfloor S\rfloor=\lfloor\Gamma\rfloor=3576\) at the last, and ratio below
9.  It explicitly declines the infinite conclusion.  Its periodic mutation
also shows that bounded \(A\) alone does not imply \(\Gamma\to\infty\):
\((100)^\infty\) keeps \(\Gamma<1\).

Finally, the dependency-fit attack on four integer orbits produced distinct odd
prefixes of lengths 42, 63, 97, and 130, passed 332 exact L325(c) clock
equalities and 328 exact ninth-power weakenings of L326(iii), and fired both an
off-by-one clock mutation and an omitted-\(x_0\) mutation.  Thus the strongest
attacks on the core implication failed because its strict inequalities and
dependency conventions are coherent; the successful attack is on the
load-bearing corollary and its claimed evidence.

## Lot 1 (L581) — dependency check

At filing time the mandated command was
`git show "${CURRENT_BRANCH%.*}":math/lemmas.md`, with parent head
`dc7eab8c759a9aad567565a1301e03056373abae`.  Its printed rows gave:

- **L325:** `proved`, tier 1, no `standing: stale` mark.  L581 consumes
  distinctness/divergence basics and the exact \(x_j=x_0R_jP_j\) bridge.
- **L326:** `proved`, tier 1, no `standing: stale` mark.  L581 consumes
  corollary (iii), the \(p^{8/9}\) lower bound on an odd-point \(R_j\).

The finite citation-fit harness confirmed the map and clock conventions.  L528
and L568 occur only as the door/target context and are not premises.  There is
no batch-internal dependency in this lot.  Contract part (e) therefore passes;
the failure is an unsupported local infinite-step assertion, not a low-standing
dependency.

## Lot 1 (L581) — verdict

**refuted-as-stated.**  The principal orbit implication survived the attacks,
but the pinned whole statement includes the mechanical-word corollary and the
artifact marks the whole as proved.  Its only offered support for the
load-bearing \(\Gamma\to\infty\) step is a finite B1 computation that never
computes \(\Gamma\); B3 separately promotes a bounded sample to
“unboundedly.”  The frozen reproducibility claims also fail exactly (`15/15`
versus 14 printed checks, and a float-based pass decision under an exact
arithmetic promise).  The statement may be repairable by adding a genuine
irrational-rotation/record proof or by narrowing/removing the corollary, but
that proof is not in the frozen artifact.

## Lot 2 (L571) — restatement

The underlying shortcut family is
\[
T_{q,c}(x)=
\begin{cases}
x/2,&x\text{ even},\\
(qx+c)/2,&x\text{ odd},
\end{cases}
\qquad q\text{ odd},\quad c\in\{-1,+1\},
\]
and its odd-to-odd Syracuse aggregation divides \(qx+c\) by its exact
2-adic valuation.  Clause (i) says that, after \(i\) odd blocks, the exact
affine identity
\[
n_i2^{A_i}=q^i n_0+
c\sum_{j<i}q^{i-1-j}2^{A_j}
\]
makes every odd-modulus orbit label a function of the initial label and the
exact exponent word.  This is explicitly finite-depth and includes negative
odd starts.

Clause (ii) gives a self-contained dyadic price sheet for the CLIMB, DESC,
JUMP_X1, and JUMP_X witness families, including the corrected \(K=1\)
EVEN3X1 member price: at \(T=7\) its union is \(170\bmod512\), density
\(1/512\), and the five-family total is \(13/512\).  Clause (iii) uses CRT to
say an odd-modulus label cannot erase a dyadic AP family, and uses upper
natural density zero to retain arbitrarily large members of every such AP.
Clause (iv) transports the priced families to \(3x-1\) by negation and proves,
separately for each \((q,c)\in\{3,5,9\}\times\{\pm1\}\), that parity words are
in bijection with classes modulo \(2^s\), with all-ones anchor
\(-c(q-2)^{-1}\).

Clause (v) imports the MARF language and Farkas closure of L167.  Thus its
unqualified MARF quantifier inherits L167's arbitrary finite set \(U\) of
legal linear-form observables, while \(K\in\{1,\ldots,12\}\) and
\(m\in\{0,2,4\}\).  It claims that, for both \(3x+1\) and \(3x-1\), no such
MARF decreases uniformly outside any upper-natural-density-zero exceptional
set.  No \(q=5,9\) decrease kill is asserted.

## Lot 2 (L571) — checklist

1. **“Almost all” upgraded to “all”: not applicable.**  The exceptional-set
   hypothesis is explicitly upper natural density zero.  The defect below is
   an incomplete witness-family inventory, not an almost-everywhere premise
   silently removed.
2. **Induction presupposing termination: passes.**  The affine induction is on
   a fixed finite odd-block depth, and no stopping-time induction occurs.
3. **Probabilistic or averaging heuristic as proof: passes.**  Every surviving
   arithmetic clause is deterministic and exact.
4. **Circular use of a Collatz-equivalent assertion: passes.**  L167 is an
   expressiveness theorem about a potential class, not an assumption of orbit
   termination.
5. **Exceptional sets dropped from density arguments: fails at the general-\(U\)
   boundary.**  L571 proves that its four standard AP families and the
   \(K=1\) compound family survive outside \(E\).  L167 explicitly requires
   additional per-form families for window-tuned observables, but L571 neither
   proves those families are positive-density APs nor otherwise proves that
   they retain witnesses outside arbitrary \(E\).
6. **2-adic conjugacy misuse: passes on the stated standard families.**
   Negation is applied to integer residue classes, with residues negated and
   moduli fixed; the direct twin census reproduced it.  The missing
   general-\(U\) survival argument affects both signs rather than validating a
   false conjugacy transport.
7. **Finite verification used beyond base-case coverage: passes for the
   retained clauses.**  The author driver is finite, but the affine, scaling,
   CRT, and density conclusions have symbolic proofs.  It accurately says the
   arbitrary-\(E\) implication is not machine-established.
8. **Relaxed/averaged convergence substituted for the orbit: not applicable.**
   The claim concerns pointwise MARF increments on actual shortcut windows.
9. **Model-class transport instead of entailment: not applicable.**  No
   axiom-system classification is used.
10. **Infinite-family uniformity from finitely many instances: passes for
    clauses (i)–(iv).**  Their all-depth and all-\(s\) assertions are proved
    algebraically, not extrapolated from the evidence bounds.  The verdict
    failure instead comes from a named family class absent from that proof.
11. **Consequence sentences are claim surfaces: fails.**  The sentence
    asserting the s4/s4b BAR conclusion invokes the whole L167 MARF class, but
    its proof's statement that “every inequality” is witnessed off \(E\) is
    unsupported for the window-tuned-\(U\) branch that L167 itself separates.
12. **Sequence quantifiers carry inventory bounds: fails.**  The claim
    inventories only four standard witness families plus EVEN3X1.  Its
    universal MARF quantifier ranges over arbitrary finite \(U\), whose
    window-tuned members require per-form augmented families not present in
    that inventory.
13. **Reproducibility notes are claims: passes.**  Frozen L571 reran with 12
    printed checks; frozen L167 reran with 23, including the stated 32/32
    certificate total.  Exact arithmetic and the reported corrected residue
    and densities reproduced.
14. **Verdict words spelled in full: passes for this report.**  The required
    full wording occurs in the verdict section.
15. **Certified-bracket functions fail loudly: not applicable.**  Neither
    claim-bearing driver uses a capped numerical enclosure routine.
16. **Harness leg with no failing input: passes for the verifier legs.**  The
    affine leg detects a corrupt carry and wrong anchor; the ledger leg detects
    the old compound price, a wrong residue, and a deleted family; the
    citation-fit leg turns red when given a synthetic augmented-family
    AP-survival discharge, a U_PRIMARY scope restriction, or a tuned
    observable offset by one.

## Lot 2 (L571) — weakest steps

1. **Affine collapse and the per-family word bijections (survived).**  The
   recurrence
   \(n_{i+1}2^{A_i+a_i}=q(n_i2^{A_i})+c2^{A_i}\) proves the displayed
   carry identity by induction.  Reduction modulo odd \(M\) is legitimate
   because \(2^{A_i}\) is a unit.  For the shortcut parity map, a length-\(s\)
   word class lifts uniquely: of the two lifts modulo \(2^{r+1}\) of a class
   modulo \(2^r\), exactly one has the next prescribed parity.  The independent
   leg checked 3,072,000 identity/label instances, including negative starts,
   and constructed 24,576 classes by this lifting primitive.  The six maps
   were individually bijective and pairwise distinct.

2. **Price sheet, disjointness, and standard-family survival (survived).**
   Scaling \(y\equiv a\pmod{2^s}\) by \(2^k\) produces one class modulo
   \(2^{k+s}\), so the parameter-to-member factor is unavoidable.  Direct
   complete-period set censuses reproduced every displayed representative
   price, \(170\bmod512\), \(1/512\), and \(13/512\).  Since every recovered
   class has power-of-two step, CRT gives exactly one occurrence of every
   label modulo odd \(M\) in each \(M\)-member block.  If a zero-upper-density
   set contained a tail of one of these APs, its upper density would be at
   least that AP's positive density, a contradiction.  Thus the off-\(E\)
   extension is valid for these inventoried families.

3. **Transporting the whole L167 closure off \(E\) (did not survive).**  L167's
   standard JUMP_X1 family supplies the pure recession inequality C3 only when
   the other reads are pinned as \(t\) varies.  L167 explicitly records that
   this fails for \(u_K(x)=x+2^K\) and invokes a per-form augmented family.
   L571's Theorem 12 instead moves directly from survival of its Lemma 5
   families to “every inequality of L167's system,” without supplying the
   augmented family, its residue class, or its survival outside \(E\).
   L167's tiered no-\(E\) conclusion alone cannot imply the weaker
   off-\(E\) decrease impossibility.

## Lot 2 (L571) — strongest attack

Fix \(K\ge1\), \(t>K\), and
\[
y=2^t(2w+1)-1,\qquad x_0=2^K y.
\]
The standard JUMP_X1 window consists of \(K\) even steps and ends at \(y\).
For the ordinary trailing-ones read,
\[
D_{x+1}=v_2(y+1)-v_2(x_0+1)=t.
\]
Now choose the legal L167 observable \(u_K(x)=x+2^K\).  Directly,
\[
v_2(u_K(x_0))=v_2(2^K(y+1))=K+t,\qquad
v_2(u_K(y))=0,
\]
so
\[
D_{u_K}=-(K+t).
\]
Varying \(t\) therefore gives recession direction
\(e_{x+1}-e_{u_K}\), not \(e_{x+1}\).  In particular
\(\beta_{x+1}=\beta_{u_K}=1\) satisfies the actual slope inequality with
equality, while the pure C3 inference \(\beta_{x+1}\le0\) would reject it.

This is not an invented objection to L167.  Its frozen proof explicitly says
that window-length-tuned forms make the standard generic target impossible,
that the linear program loses C3, and that a per-form family augmentation is
required (`_proof.md:160-170`).  The frozen L167 evidence independently prints
only the exclusion: \(u_K\) reads \(t\)-deep on every JUMP_X1 start.  L571's
off-\(E\) proof, however, names only the standard four AP families and the
\(K=1\) compound family (`_proof.md:311-326`); neither “window-length-tuned”
nor “per-form family augmentation” occurs anywhere in it.

The preserved citation-fit leg constructed 3,072 such windows over
\(K=1,\ldots,12\) and found the exact slope pair \((+1,-1)\) every time.  A
synthetic proof text supplying an AP-tail survival result for the augmented
family made its gap detector fail, a synthetic U_PRIMARY restriction removed
the attacked scope, and changing \(u_K\) to \(x+2^K+1\) destroyed the
collision, so the leg is not decorative.

Thus, even granting L167 in full at its live standing, its theorem rules out a
decrease valid on *all* sufficiently large integers.  L571 claims more:
impossibility after an arbitrary density-zero exceptional set is removed.
That extension requires survival of every witness-family type on which L167's
closure depends.  It is proved for the standard/U_PRIMARY branch and left
unproved for the explicitly separated window-tuned branch.  Restricting \(U\)
to U_PRIMARY (or to L167's scale-independent genericity scope), or proving that
every per-form augmentation contains a positive-density AP tail, would repair
this attack; neither restriction nor proof is in the pin.

## Lot 2 (L571) — dependency check

At filing time the mandated command
`git show "${CURRENT_BRANCH%.*}":math/lemmas.md` read parent commit
`dc7eab8c759a9aad567565a1301e03056373abae`.  Its printed row gives **L167**
status `proved`, tier 1, with no `standing: stale` mark and no dependencies.
L571 consumes L167's MARF definition, witness-system boundary, and Farkas
closure.  L204 is mentioned only to contrast its false parameter price and is
not consumed; L491, L48, and L70 are standing-page corroboration, not proof
premises.  There is no batch-internal dependency in this lot.

Contract part (e) therefore passes without dual reading.  The finding remains:
L167's live theorem has the all-\(x\) quantifier, while L571's new
off-exceptional-set conclusion needs a local witness-family survival argument
that the dependency does not state and L571 does not supply for arbitrary
finite \(U\).

## Lot 2 (L571) — verdict

**refuted-as-stated.**  Clauses (i)–(iv), the corrected compound price, and the
off-\(E\) extension for the standard/U_PRIMARY witness inventory survived.
The whole pinned clause (v), however, quantifies over the unqualified L167 MARF
class and therefore arbitrary finite \(U\).  L167 itself separates
window-tuned forms as requiring augmented witness families; L571 neither
restricts them away nor proves those augmented families survive the removed
density-zero set.  Its assertion that the four/five inventoried families
reassert “every inequality” is consequently an unproved load-bearing step.

## Lot 3 (L564) — restatement

For a binary Syracuse exponent word \(w=(a_1,\ldots,a_\tau)\) in orbit order,
the claim associates the end class
\[
 \gamma_w=c_w2^{-A}\pmod {3^\tau},\qquad
 c_w=\sum_{i=1}^{\tau}3^{\tau-i}2^{A_{i-1}}.
\]
Right extension is inverted by the integer walk
\(W(z)=(2^{e(z)}z-1)/3\), which peels the *last* letter and therefore reads
the word in reverse.  Left extension instead pins the old class modulo
\(3^\tau\); this is the monotonicity used to make threshold pruning
exhaustive.

The two distinguished words at depth \(\tau\) are \(2^\tau\) and
\(2^{\tau-1}1\), with representatives \(1\) and \(2\).  Their non-stem left
children have representatives \(1+3^\tau\) and \(2+2\cdot3^\tau\).
The census assertion says that these are the only classes at or below
\(5\cdot10^9\) from depth \(55\) onward, and that \(55\) is sharp because the
displayed depth-54 word has representative \(971\,546\,410<10^9\).
Finally, clause (5) asserts an exact witnessed least-odd off-stem minimum at
every depth through \(53\), with the \(c_0=2\) prefix-drift restriction changing
exactly depths \(39,\ldots,43\).

## Lot 3 (L564) — checklist

1. **“Almost all” upgraded to “all”: not applicable.**  No measure-one or
   density premise occurs.
2. **Induction presupposing termination: passes.**  The induction is on word
   depth after a finite census, not on an orbit stopping time.  Its printed
   numerical justification contains a false inequality, treated below, but it
   does not assume Collatz termination.
3. **Probabilistic or averaging heuristic as proof: passes.**  All claim-bearing
   steps are deterministic integer identities or exhaustive enumerations.
4. **Circular use of a Collatz-equivalent assertion: passes.**  No Collatz
   convergence statement is imported.
5. **Exceptional sets dropped from density arguments: not applicable.**  There
   is no density argument.
6. **2-adic conjugacy misuse: not applicable.**  The card stays on
   \(M_{3,+1}\), names the \(+1\) sign site, and makes no minus-side transport.
7. **Finite verification used beyond base-case coverage: passes for clause
   (4).**  The finite class census is coupled to a proved left-extension pin
   and explicit stem-child formulas; those formulas carry the depth-55 cutoff
   to all later depths.  The independent class-side leg reproduced the cutoff.
8. **Relaxed/averaged convergence substituted for the orbit: not applicable.**
   No relaxed dynamical system occurs.
9. **Model-class transport instead of entailment: not applicable.**  No
   axiom-system extension is classified.
10. **Infinite-family uniformity from finitely many instances: passes.**  The
    all-\(\tau\ge55\) quantifier follows symbolically once the retained set is
    the two stems.  It is not extrapolated from the table alone.
11. **Consequence sentences are claim surfaces: fails.**  Clause (5)'s
    “with a word witness for every \(\tau\le53\)” is false at \(\tau=1\):
    both one-letter words are excluded stems.  Separately, the literal
    unqualified sentence that representatives \(1,2\) stay “below every
    threshold” fails at the positive threshold \(Y=2\); the intended census
    thresholds are much larger, but that qualifier is absent.
12. **Sequence quantifiers carry inventory bounds: fails.**  Clause (5)
    quantifies through \(\tau=1\) without requiring the off-stem inventory to
    be nonempty.  The required repair is the explicit range
    \(2\le\tau\le53\) (or an explicit empty-row convention without a witness).
13. **Reproducibility notes are claims: fails.**  Both frozen reruns reproduce
    an empty \(\tau=1\) row, yet print “least-positive-odd off-stem minima
    CERTIFIED ... for tau in 1..53 with no gaps” (quick mode analogously says
    \(1..29\)).  The full and quick regenerated tables are byte-identical to
    the committed copies, so this is a reproducible false summary, not output
    drift.
14. **Verdict words spelled in full: passes for this report.**  The required
    wording occurs once in the verdict section.
15. **Certified-bracket functions fail loudly: not applicable.**  No capped
    bracket or enclosure routine occurs.
16. **Harness leg with no failing input: fails at the frozen
    \(\tau=1\) boundary.**  The author code's internal certified set actually
    starts at \(2\), but the printed range is hard-coded to start at \(1\);
    no assertion asks for the promised depth-1 witness.  The verifier scope leg
    goes red when the statement is repaired to \(2\le\tau\le53\), and every
    other verifier leg executes named arithmetic mutations.

## Lot 3 (L564) — weakest steps

1. **Walk duality and the pin (survived).**  Splitting the carry at the last
   letter gives
   \[
   2^{a_\tau}\gamma_w\equiv3\gamma_{w''}+1\pmod {3^\tau}.
   \]
   The residue modulo \(3\) uniquely selects \(a_\tau\in\{1,2\}\), after which
   division by \(3\) recovers the suffix class.  Splitting at the first letter
   instead gives
   \(\gamma_{as}\equiv\gamma_s\pmod {3^{|s|}}\), so the least positive
   representative cannot decrease.  A residue-first walk census through
   \(\tau=12\) inspected 797,160 residue classes, 8,190 words, and 12,282
   lifts; the survivor set, reverse word, pin, monotonicity, and one-dead-lift
   law all agreed.

2. **The infinite cutoff induction (statement survived; frozen proof line did
   not).**  The stem telescopes give representatives \(1,2\), while their other
   children give \(1+3^d\) and \(2+2\cdot3^d\).  The least \(d\) at which both
   latter values exceed \(5\cdot10^9\) is \(21\), so the implication certainly
   holds for every \(d\ge55\).  The frozen proof nevertheless says
   \(3^{19}=1\,162\,261\,467>5\,000\,000\,000\), whose inequality is reversed.
   Replacing \(19\) by \(21\) repairs this local proof defect; the independent
   depth-56 census confirms that it does not falsify clause (4).

3. **Pruned odd minima (survived only from depth 2).**  If a class
   representative \(r>Y\) is pruned, its least odd member is either \(r\) or
   \(r+3^\tau\), hence also exceeds \(Y\).  Thus a witnessed odd minimum at
   most \(Y\) is globally exact.  The disjoint census reproduced every value
   through depth 53 and the restricted-change set
   \(\{39,40,41,42,43\}\).  At depth \(1\), however,
   \[
   \{1,2\}^1=\{(1),(2)\}
     =\{2^{0}1,2^1\},
   \]
   so the off-stem set is empty and the promised minimizer/witness does not
   exist.

## Lot 3 (L564) — strongest attack

The smallest admissible depth is already fatal to the statement.  At
\(\tau=1\), the two stems are \(2^1=(2)\) and \(2^0 1=(1)\), which exhaust the
binary word set.  Therefore the set over which clause (5) asks to minimize is
empty.  Even if one adopts the extended-real convention
\(\min\varnothing=+\infty\), there is no word attaining it, contradicting the
explicit phrase “with a word witness for every \(\tau\le53\).”

The frozen table confirms rather than repairs the counterexample: its first row
prints `>5000000000` in all three off-stem columns and no bracketed word, while
its summary calls the range \(1..53\) certified with no gaps.  The verifier
scope leg enumerates the one-letter inventory directly.  Replacing the claim's
range by \(2\le\tau\le53\) makes that detector fail, so it is sensitive to the
mathematical repair rather than mere phrase presence.

The attack was then checked against the rest of the claim rather than used as
an excuse to stop.  The structurally disjoint class-side breadth-first lift
processed 10,222,500 surviving lift transitions and made 5,144,861 exact
assertions through depth 56.  It cross-checked 32,766 states by raw walks,
matched all 56 frozen retained-count/minimum rows, found only two retained
classes at depths 55 and 56, recovered the depth-54 representative
\(971\,546\,410\), and recovered exactly the five drift-sensitive depths.  The
frozen full driver independently reran 30,726,667 assertions and regenerated a
byte-identical table.  Thus the counterexample is sharply localized:
clauses (1), (2), the displayed algebra in (3), clause (4), and the repaired
range \(2\le\tau\le53\) in (5) survived; the pinned all-depth-through-53
witness statement did not.

## Lot 3 (L564) — dependency check

At filing time the mandated parent-ledger read used
`git show "${CURRENT_BRANCH%.*}":math/lemmas.md` at parent commit
`dc7eab8c759a9aad567565a1301e03056373abae`.  Its L564 row exists with status
`proved`, tier 0, no stale mark, and no dependency column entries.  After
whitespace normalization and only the ledger's escaped-pipe reversal, its
2,651-character statement had the same SHA-256
`597038ba5a6ffeb9d5c6519549d0de9eb0d81f292bb9491b950131cf024a0ce8`
as the frozen card.

L564 consumes no external claim as a proof premise: `depends_on: []` is exact.
The card expressly identifies the source-registry label `L405` as provenance,
not a claim id or theorem used in the proof.  Contract part (e) therefore
passes without a batch ordering or dual reading; L564's own author-recorded
ledger standing is not an imported premise.

## Lot 3 (L564) — verdict

**refuted-as-stated.**  Clause (5) promises a witnessed off-stem minimum for
every depth through \(53\), but at \(\tau=1\) the two named stems exhaust the
binary alphabet, so neither a minimizer nor its promised word witness exists.
The frozen evidence's empty row and false “certified 1..53” summary independently
exhibit the same boundary failure.  A separate false inequality
\(3^{19}>5\cdot10^9\) defects the proof of clause (4), although the corrected
\(3^{21}\) bound and two disjoint census routes preserve that clause.  The
minimal statement repair is to start clause (5) at \(\tau=2\) and to qualify
the stem-threshold consequence by the intended \(Y>2\) range.

## Lot 4 (L563) — restatement

For a Syracuse exponent word \(w=(a_1,\ldots,a_\tau)\), the signed carry is
\[
 c_w=c\sum_{i=1}^{\tau}3^{\tau-i}2^{A_{i-1}},
 \qquad
 \Phi_w(x)=\frac{3^\tau x+c_w}{2^A},
 \qquad c\in\{+1,-1\}.
\]
Clause (a) gives the unique least positive follower class modulo
\(2^{A+1}\), for both signs.  Clause (b) shifts the transfer by one and defines
\(Q_w=c_w+2^A-3^\tau\), asserting a nonnegative carry telescope, an exact
two-logarithm slack identity, and a prefix-subcritical slack window.  Clause
(c) reads the same transfer modulo \(3^\tau\): the endpoint class
\(\gamma_w=c_w2^{-A}\) should recover a binary word by peeling its last
letter, with an excess-pattern repair on wider alphabets.  Clauses (d) and (g)
turn that injection and the slack window into binary and fixed-excess tail
bounds.

Clause (e) parameterizes entries \(x\equiv3\pmod8\) by
\(e=v_2(x+5)\) and \(k=\lfloor(e-1)/3\rfloor\).  Under exact 2-adic
uniformity it asserts the tail \(P(k\ge j)=4\,2^{-3j}\), the fixed-\(k\)
class law \((4/7,1/7,1/7,1/7)\), and the stronger consequence that this law
survives no refinement of the entry stratum.  Clause (f) is an infinite-block
Gibbs bound: on the stated \(G,D_1(a),D_2(a)\) alphabet, nonnegative mean drift
implies \(H/\bar A\le449/1250\), with multiplier
\(\lambda=1997017/500000\).  SBC is explicitly absent and remains a lead.

The map convention is \(M_{3,c}\), odd Syracuse block form, with words in
orbit order.  The card describes \(c=+1\) as the filed side and \(c=-1\) as
its signed mirror; it does not locally restrict clauses (b) or (c) to the plus
side.

## Lot 4 (L563) — checklist

1. **“Almost all” upgraded to “all”: not applicable.**  Clause (e) is an
   exact conditional Haar-law assertion, not an almost-everywhere orbit claim.
2. **Induction presupposing termination: passes.**  Clause (a)'s induction is
   over a fixed finite word, and no Collatz stopping time is assumed.
3. **Probabilistic or averaging heuristic as proof: passes for the core
   laws.**  The departure probabilities are exact cylinder measures, and the
   entropy bound follows from a Gibbs variational inequality with an exact
   certificate.  The no-refinement consequence fails logically, not because a
   heuristic was substituted.
4. **Circular use of a Collatz-equivalent assertion: passes.**  No convergence,
   cycle, or divergence kill is imported.
5. **Exceptional sets dropped from density arguments: not applicable.**  The
   only probability law states its uniform-stratum conditioning.  Its false
   irreducibility consequence is treated separately.
6. **2-adic conjugacy misuse: not applicable as that named mode.**  No
   shift-to-integers conjugacy is invoked.  There is nevertheless a fatal
   signed-mirror transport error: plus-side formulae are copied to \(c=-1\)
   without their required sign-sensitive relabeling.
7. **Finite verification used beyond base-case coverage: fails.**  Four
   modulo-32 rows show that four particular refinements fail; they cannot prove
   the universal sentence that *no* refinement preserves the law.  The
   verifier's proper measurable refinement preserves every cylinder law.
8. **Relaxed/averaged convergence substituted for the orbit: not
   applicable.**  No relaxed dynamical convergence occurs.
9. **Model-class transport instead of entailment: not applicable.**  No
   axiom-system extension or model class is classified.
10. **Infinite-family uniformity from finitely many instances: fails.**  The
    claim and evidence prose infer a statement about all refinements from the
    four residue classes modulo 32.  The inference is false, not merely
    unproved.
11. **Consequence sentences are claim surfaces: fails.**  “No clause is
    sign-blind” is contradicted by the plus-only \(Q\)-telescope and peel.
    “The law survives no refinement” is contradicted by the odd-part-tail-bit
    refinement below.  Both are claim-bearing consequences.
12. **Sequence quantifiers carry inventory bounds: fails.**  The displayed
    \(P(k\ge j)\) formula does not state \(j\in\mathbb Z_{\ge1}\).  At
    \(j=0\) it reads \(P(k\ge0)=4\), impossible for a probability.  The proof
    calculation is valid for integer \(j\ge1\).
13. **Reproducibility notes are claims: fails.**  The evidence documentation
    says the kernel fails on every refinement and that all clauses are
    covered, while `section_nk` tests only the four modulo-32 rows and the SI/EP
    routines use the default \(c=+1\).  The full rerun faithfully reproduces
    1,443,765 assertions but never enters the false signed branches or the
    preserving refinement.
14. **Verdict words spelled in full: passes for this report.**  Exactly one
    required full verdict word appears in the Lot 4 verdict section.
15. **Certified-bracket functions fail loudly: passes.**  The rational Gibbs
    routine returns no certificate when its enclosure exceeds one, and the
    exact target is independently certified by an algebraic route.  No
    cap-exhaustion artifact or period window occurs.
16. **Harness leg with no failing input: fails for the frozen legs, passes for
    the verifier legs.**  Frozen SI/EP cannot fail on a minus-side input they
    never generate, and frozen NK cannot detect a preserving refinement it
    never constructs.  The five verifier legs name and execute their failing
    inputs and mutations.

## Lot 4 (L563) — weakest steps

1. **Signed SI/EP transport (refuted).**  The shifted identity
   \[
   2^A(x_{\rm end}+1)=3^\tau(r_w+1)+Q_w,\qquad
   Q_w=c_w+2^A-3^\tau
   \]
   is sign-valid as an identity.  The next step is not: the nonnegative
   telescope
   \[
   Q_w=\sum_i3^{\tau-i}(2^{a_i}-2)2^{A_{i-1}}
   \]
   is the \(c=+1\) expansion only.  Likewise, splitting the signed carry at
   the last letter gives
   \[
   2^{a_\tau}\gamma_w\equiv c\pmod3,\qquad
   \gamma_{w''}\equiv\frac{2^{a_\tau}\gamma_w-c}{3}
      \pmod {3^{\tau-1}},
   \]
   not the displayed plus-only numerator.  The independent forward leg
   verified these corrected relations on 737,376 signed finite cases plus 512
   deterministic large cases.

2. **Departure irreducibility (core survived; consequence refuted).**  Put
   \(n=(x+5)/8=2^v h\), \(h\) odd.  For fixed \(k\), the valuations
   \(v=3k-2,3k-1,3k\) have weights \(4:2:1\); the middle cell splits by
   \(h\bmod4\), giving class weights \(4:1:1:1\).  This proves the core
   kernel for \(j\ge1\).  Now retain exactly
   \(h\bmod8\in\{1,3\}\).  In L and S this selects half the odd parts; in X
   it selects residue 1 rather than 1/5, and in x residue 3 rather than 3/7.
   Thus it halves every \((k,\text{class})\) cylinder.  It is a proper
   2-adic measurable refinement of measure \(1/2\) and preserves every tail
   and class law, disproving the universal consequence.

3. **Infinite Gibbs alphabet (survived).**  With
   \(s=\theta+\lambda\) and \(t=2^{-s}\), the partition sum reduces exactly to
   \[
   Z=3^{2\lambda}2^{-3s}
     +\frac{3^\lambda2^{-2s}+3^{2\lambda}2^{-4s}}{1-t}.
   \]
   Four dyadic upper enclosures, each checked by a single integer-power
   comparison, give
   \[
   Z\le
   \frac{95813618942951394824975}
        {95814755007508361773056}<1.
   \]
   An explicit rational distribution with denominator \(2^{18}\) has
   \(3^{471190}\ge2^{746818}\) and certified
   \(H/\bar A\ge134125016759/373409000000>0.35919\), so the filed
   \(0.3592\) bound is both independently supported and genuinely tight at the
   fourth decimal place.

## Lot 4 (L563) — strongest attack

The smallest mirror word already refutes two statement clauses.  Take
\[
c=-1,\qquad w=(1),\qquad \tau=A=1.
\]
Then \(c_w=-1\), the follower congruence modulo \(4\) gives \(r_w=1\), and
the endpoint is \(x_{\rm end}=(3-1)/2=1\).  Therefore
\[
Q_w=-1+2-3=-2.
\]
Clause (b) nevertheless asserts both \(Q_w\ge0\) and equality with its
displayed telescope, whose value here is
\((2^1-2)=0\).  These are exact contradictory integers.

The same input refutes clause (c)'s displayed peel.  It has
\[
\gamma_w=c_w2^{-A}\equiv(-1)\cdot2^{-1}\equiv1\pmod3.
\]
The frozen rule therefore selects \(a_\tau=2\), while the actual word has
\(a_\tau=1\).  It also states the smallest wider collision as the residue 2;
on the mirror the two values are both residue 1.  Replacing \(1\) by \(c\) in
the congruence and numerator repairs the reconstruction.

This is not a convention dispute.  The statement opens on \(M_{3,c}\), says
that \(c=-1\) changes the carry's sign, and closes by naming the signed mirror;
only clause (a) says “Both signs” locally, but no intervening text restricts
(b) or (c) to \(c=+1\).  The card's standing prose goes further: “No clause is
sign-blind” and “Every clause ... [has] a complete proof.”  The frozen author
driver checks both signs only in `section_follower`; `section_si` and
`section_ep` call their helpers with the default sign \(+1\).  The independent
leg instead solved the follower and simulated forward for 65,532 signed binary
cases, 671,844 signed wide cases, and 512 large signed cases, reproducing the
counterexample and the sign-corrected formulas.

An independent second attack refuted clause (e)'s no-refinement consequence:
the odd-part refinement above preserved the full law exactly.  The
mod-\(2^{26}\) cylinder counts at \(k=1\) were
\((16777216,4194304,4194304,4194304)\), and the refinement halved each entry.
Thus the verdict does not depend on how narrowly one reads the mirror footer.

The remaining mathematics was still attacked.  The plus-side tail leg checked
2,097,150 binary and 335,922 wide words, including 2,661 tail inequalities;
the algebraic Gibbs leg survived; clause (a) survived both signs; and the
departure core survived after adding \(j\ge1\).  The break is localized to the
as-stated signed formulae, the universal refinement consequence, and the
unstated \(j\)-inventory.

## Lot 4 (L563) — dependency check

At filing time,
`git show "${CURRENT_BRANCH%.*}":math/lemmas.md` read the parent branch at
commit `dc7eab8c759a9aad567565a1301e03056373abae`.  The live L563 row exists
with status `proved`, tier 0, and no stale mark.  Its statement is
whitespace-normalized equal to the frozen card and the seeded statement; the
card/NODE normalized SHA-256 is
`9b8c8d4eb529ec42f4bc6f94f3be2ddac04f023b4a50a3bba35ccb5e12378c8d`.

L563 has `depends_on: []`, and the proof consumes no other claim as a premise.
The mentions of L545/L564 in standing prose are comparisons to neighbours, not
steps used in the proof; the source-registry label is provenance.  Contract
part (e) therefore passes without batch ordering or dual reading.  L563's own
tier-0 row is the object under audit, not an imported premise.

## Lot 4 (L563) — verdict

**refuted-as-stated.**  On the signed mirror \(c=-1\), the one-letter word
\((1)\) gives \(Q_w=-2\), while clause (b) asserts that the same integer is a
nonnegative telescope equal to zero; clause (c)'s displayed peel returns the
wrong letter on the same input.  Independently, a proper 2-adic measurable
refinement that keeps normalized odd part \(1\) or \(3\bmod8\) halves every
\((k,\mathrm{class})\) cylinder and preserves the departure kernel, refuting
the sentence that no refinement does so.  The departure formula also needs the
unstated range \(j\ge1\).

The surviving repair is substantive but short: restrict the SI/tail
development to \(c=+1\) or replace every sign-sensitive telescope/peel by its
correct signed form; weaken the irreducibility sentence to the displayed
modulo-32 refinements (or state a precisely delimited refinement class); and
quantify \(j\in\mathbb Z_{\ge1}\).  Clauses (a), (d), (f), the plus-side
content of (b),(c),(g), and the corrected core of (e) survived the independent
attacks.

## Lot 5 (windowed table) — restatement

The frozen specification is the `windowed_table_pass` door under L568,
together with L568's exactness and recursive-domain clauses.  For the
nine-rung transport spine
\[
(A_k,K_k)=(3,2),(5,3),(8,5),(19,12),(27,17),(46,29),
(65,41),(84,53),(149,94),
\]
put \(D_k=|2^{A_k}-3^{K_k}|\).  At each nondegenerate rung and sign
\(\sigma\in\{+1,-1\}\), the primary anchored row uses
\[
 a_{k,\sigma}\equiv \sigma D_{k-1}^{-1}\pmod {D_k},\qquad
 x_{k,\sigma}(t)=[a_{k,\sigma}2^t]_{D_k},
 \qquad 0\le t<200000,
\]
where brackets mean the representative in \((0,D_k)\).  A chain head is
retained exactly when \(x_{k,\sigma}(t)\) is odd and
\(2x_{k,\sigma}(t)<D_k\); repeated heads are deduplicated.  The row minimum is
the least retained head, with the earliest exponent \(t\) as witness.  If the
doubling period closes before 200000, only its first traversal is retained.
For \(D_1=1\), the unit section is empty and both sign rows are explicit empty
rows.

This interpretation is pinned as follows, all from the frozen archive.

- L568 `_index.md:36-53` identifies maximal runs with “run-closing odd coset
  elements,” specifies them as the odd elements below \(D/2\), and gives the
  rung anchor family \(\pm3^bD_{k-1}^{-1}\langle2\rangle\).
- L568 `evidence/main.py:200-216` instantiates the finite identity leg at
  \(b=0\), namely the two anchors \(\pm D_{k-1}^{-1}\).
- L568 `leads/window_zone_localization/_index.md:22-47` records length
  \(2\cdot10^5\), explicitly distinguishes doubling from halving offsets, and
  says that the consumer-window anchors are still unidentified.
- L568 `routes/descend_to_base_sampling/_index.md:24-39` fixes the worked
  doubling orientation by locating \(1\) at offset \(370\) for \((19,12)\).
  The equivalent halving orientation places that same point at offset \(1335\).

The exact step-error chain in the frozen route forces the displayed spine:
\((3,2)\), not \((2,1)\), is its unit-conductor first rung.  The frozen
alternate route that lists ten approximants and omits \((5,3)\) is not used.
The machine-readable interpretation record, including both conflicts, is
`harness/lot5_windowed_table/convention_ledger.json`.

## Lot 5 (windowed table) — checklist

1. **Almost-all versus all:** not applicable.  The product is an exhaustive
   calculation on 18 explicitly listed finite rows, not an asymptotic claim.
2. **Termination-presupposing induction:** not applicable.  Both legs have the
   command-line bound 200000; the forward leg may stop only after detecting a
   repeated unit state, while the reverse leg always performs the whole bounded
   traversal.
3. **Probabilistic or averaging proof:** absent.  Every reported cell is
   obtained by exact modular arithmetic; the Poisson-scale comment in the
   frozen lead is not used.
4. **Circular Collatz-equivalent premise:** not applicable.  The computation is
   a finite unit-group enumeration.
5. **Dropped exceptional set:** not applicable; no density or exceptional-set
   statement is made.
6. **2-adic conjugacy misuse:** checked rather than assumed.  Doubling and
   digit-stream halving are different offset orientations; their two tables
   differ in 15 of 18 rows and are preserved separately.
7. **Finite verification overreach:** fenced.  The table establishes only the
   displayed rungs, signs, \(b=0\) anchors, and offset interval; it supplies no
   all-conductor or growing-window bound.
8. **Relaxed-system convergence:** not applicable; no relaxation or limiting
   system enters.
9. **Model-class transport:** not applicable.  No syntactic extension or model
   classification is asserted.
10. **Infinite-family uniformity:** absent.  Constants retain their rung and
    window dependence.
11. **Consequence surface:** checked.  Neither the unresolved
    consumer-window identification nor the full index-carrying family is
    inferred from this anchored table; the full-period divisor sieve is also
    not transported to the finite window.
12. **Sequence inventory:** explicit: nine displayed rungs, two signs,
    \(b=0\), and offsets \(0\le t<200000\), with full-cycle truncation only
    after exact period detection.
13. **Reproducibility:** a second fresh `git archive` extraction and fresh
    output directory produced two byte-identical tables and printed
    `LOT5_AGGREGATE PASS`; the common SHA-256 is
    `0a54b76dee8e9d2e541540b56c2757ad07b8fb58300a670d391c037e9684b126`.
14. **Claim-standing words:** not applicable to this commissioned
    computational product; lots 1--4 alone receive claim verdicts.
15. **Certified brackets:** not applicable.  There are no floating-point
    brackets, iteration-derived enclosures, or cap artifacts.
16. **Falsifiable harness legs:** present.  Anchor, last-offset, and sign
    mutations all change an exact output or break the witness congruence.

## Lot 5 (windowed table) — weakest steps

1. **Rung inventory.**  The frozen prose says “nine rungs” but does not put
   their complete list in L568's statement.  Re-deriving the frozen step
   identities gives signed errors
   \(1,-1,-139,13,-7153,-7153,-7153,420491770248316829\), which selects the
   nine-rung spine in the restatement.  A separately retained ten-rung route
   is incompatible with that eight-step inventory.  The product therefore
   names, rather than hides, the selected inventory.
2. **Offset orientation.**  The rational digit recurrence walks by modular
   halving, while the worked window functional and the \(1@370\) example walk
   by doubling.  These are inverse orientations, not equal finite windows.
   The primary table follows the worked doubling offsets; the independently
   generated halving-oriented table is preserved at
   `harness/lot5_windowed_table/alternative_halving.csv`.
3. **Anchor family.**  The general transport form contains \(3^b\), whereas
   the frozen finite identity leg fixes \(b=0\).  At \((149,94)\), the frozen
   route records two \(\langle2\rangle\)-classes per sign indexed by \(b\bmod
   2\).  Thus an 18-row sign/rung table cannot itself be the exhaustive
   index-carrying family.  The present product is explicitly the anchored
   \(b=0\) slice; `indexed_b1_alternative.csv` records the other inexpensive
   reading, and no consumer-window identification is claimed.

## Lot 5 (windowed table) — strongest attack

Leg A starts at the exact anchor and enumerates
\(x\mapsto2x\bmod D\) in increasing exponent order, terminating at a detected
period or the explicit window end.  Leg B jumps directly to exponent 199999
by modular powering and walks exponents downward using the unique section
predecessor
\[
x\longmapsto\begin{cases}x/2,&x\ {\rm even},\\(x+D)/2,&x\ {\rm odd}.
\end{cases}
\]
It scans the full interval and resolves the earliest witness while moving
backward.  The legs share only the re-derived rung input and CSV schema: their
directions, state transitions, loop termination, and minimum-selection code
are different.  They emitted byte-identical 18-row CSV files.

Three attacks demonstrate that agreement is not tautological.

- Adding \(1\) to the deepest \(+\) anchor changes
  \(5130111581206483321944110452938511917@108286\) to
  \(38670678345764250768615151470437896385@13929\), and the mutated witness
  fails the \(b=0\) anchor congruence.
- For \((27,17)\), sign \(-\), the five-offset window has \(33363@4\);
  shortening it to four offsets gives \(319433@0\).
- At \((19,12)\), changing \(+\) to \(-\) changes the full-period result from
  \(1@370\) to \(11@820\).

The exact control record is
`harness/lot5_windowed_table/mutation_results.json`.  The retained author
computations do not enumerate this object by either verifier primitive: the
table-like transport leg scans bounded carry quotients, and the planted route
tests a planted-value census.  The reproduction is therefore structurally
disjoint from both.

The finite consistency rider also caught the exact scope boundary of the
full-period divisor sieve.  At \(D=5077565\), the plus-window minimum is
\(39@143853\), yet \(3\mid39\) and
\(3=2^{942251}\pmod D\).  Dividing gives \(13\) in the same target coset, but
its target offset is \(202742\), outside \([0,200000)\).  Thus the frozen
full-period sieve cannot be used to prune a fixed window without carrying the
offset translation; the table generator does not make that invalid pruning.

For the scale rider, the exact values \(mW/D\) at deep rungs are:

- rung 5: plus \(1560000/1015513\); minus \(4040000/1015513\);
- rung 6: plus \(2042811400000/1738366812781\); minus
  \(3868859000000/1738366812781\);
- rung 7: plus \(711018613183400000/420491770248316829\); minus
  \(491144956386200000/420491770248316829\);
- rung 8: plus
  \(39819419521698545000000/40432553845953101497907\); minus
  \(100410310742824235400000/40432553845953101497907\);
- rung 9: plus
  \(1026022316241296664388822090587702383400000/
  6658797337875234031939788887132653648015943\); minus
  \(3112792385102206243316031162791291764200000/
  6658797337875234031939788887132653648015943\).

These are exact diagnostics, not a Poisson or probability claim.  The
machine-readable calculation is
`harness/lot5_windowed_table/consistency_riders.json`, SHA-256
`c2ea5f2760edfd3d4bed016219c25851b9ce8f0fa3230dfce800200bf02e92b9`.

## Lot 5 (windowed table) — dependency check

At filing time,
`git show main.collatz.g2p:math/lemmas.md` read parent commit
`dc7eab8c759a9aad567565a1301e03056373abae`.  Its exact rows list L568 as
`proved`, tier 0, and the live L568 card has `depends_on: [L545]`; L545 is
likewise listed `proved`, tier 0, with `depends_on: []`.

This product does not consume L545's kernel assertions.  It treats L568 as the
definition of the finite object under recomputation and checks every used
identity directly in integer arithmetic.  Consequently L545 is not a premise
of the table.  Conversely, this finite product neither verifies L568's whole
reduction nor repairs the standing of its load-bearing tier-0 dependency.
There was no in-flight ledger state requiring a second reading.

## Lot 5 (windowed table) — product

The table below is the requested anchored \(b=0\), doubling-offset product.
Each nonempty witness means \(2^t3^0\); the window offset is zero and the
nominal window is \([0,200000)\) in every row.

| rung \((A,K)\) | sign | window offset | minimum | witness exponents |
| --- | ---: | ---: | ---: | --- |
| 1 \((3,2)\) | \(+1\) | 0 | empty | no unit residues (\(D=1\)) |
| 1 \((3,2)\) | \(-1\) | 0 | empty | no unit residues (\(D=1\)) |
| 2 \((5,3)\) | \(+1\) | 0 | 1 | \(2^0 3^0\) |
| 2 \((5,3)\) | \(-1\) | 0 | 1 | \(2^2 3^0\) |
| 3 \((8,5)\) | \(+1\) | 0 | 1 | \(2^9 3^0\) |
| 3 \((8,5)\) | \(-1\) | 0 | 1 | \(2^3 3^0\) |
| 4 \((19,12)\) | \(+1\) | 0 | 1 | \(2^{370}3^0\) |
| 4 \((19,12)\) | \(-1\) | 0 | 11 | \(2^{820}3^0\) |
| 5 \((27,17)\) | \(+1\) | 0 | 39 | \(2^{143853}3^0\) |
| 5 \((27,17)\) | \(-1\) | 0 | 101 | \(2^{191353}3^0\) |
| 6 \((46,29)\) | \(+1\) | 0 | 10214057 | \(2^{63905}3^0\) |
| 6 \((46,29)\) | \(-1\) | 0 | 19344295 | \(2^{71736}3^0\) |
| 7 \((65,41)\) | \(+1\) | 0 | 3555093065917 | \(2^{194712}3^0\) |
| 7 \((65,41)\) | \(-1\) | 0 | 2455724781931 | \(2^{55079}3^0\) |
| 8 \((84,53)\) | \(+1\) | 0 | 199097097608492725 | \(2^{51809}3^0\) |
| 8 \((84,53)\) | \(-1\) | 0 | 502051553714121177 | \(2^{89445}3^0\) |
| 9 \((149,94)\) | \(+1\) | 0 | 5130111581206483321944110452938511917 | \(2^{108286}3^0\) |
| 9 \((149,94)\) | \(-1\) | 0 | 15563961925511031216580155813956458821 | \(2^{159890}3^0\) |

The canonical machine-readable artifact, including \(D,D_{\rm prev}\),
effective window length, detected period, chain count, status, and witnesses,
is `harness/lot5_windowed_table/windowed_table.csv`; its SHA-256 is
`0a54b76dee8e9d2e541540b56c2757ad07b8fb58300a670d391c037e9684b126`.
The two independent generators, dual readings, exact convention ledger, and
firing controls are beside it.  No all-index or consumer-window constant is
asserted.

## Harness index

Bootstrap (from the worktree root):

```sh
NODE=.fractal/main.collatz.g2p.verify_g2p_pool1
python3 -m venv "$NODE/tmp/venv"
mkdir -p "$NODE/tmp/artifact"
git archive f372071c8d662b6387106d16d5453362d52dcf81 \
  math/g2_divergence/div/L581_supercritical_count_escape \
  | tar -x -C "$NODE/tmp/artifact"
```

- `harness/lot1_l581/walk_attack.py`

  ```sh
  NODE=.fractal/main.collatz.g2p.verify_g2p_pool1
  "$NODE/tmp/venv/bin/python" "$NODE/harness/lot1_l581/walk_attack.py" \
    --exhaustive-length 14 --random-cases 10000 --random-length 200 \
    --periodic-length 600 --seed 581326 --widths 0 1 2
  ```

- `harness/lot1_l581/mechanical_attack.py`

  ```sh
  NODE=.fractal/main.collatz.g2p.verify_g2p_pool1
  "$NODE/tmp/venv/bin/python" "$NODE/harness/lot1_l581/mechanical_attack.py" \
    --horizon 8192 --periodic-control-length 600 \
    --minimum-records 10 --minimum-last-s-floor 100
  ```

- `harness/lot1_l581/citation_fit.py`

  ```sh
  NODE=.fractal/main.collatz.g2p.verify_g2p_pool1
  "$NODE/tmp/venv/bin/python" "$NODE/harness/lot1_l581/citation_fit.py" \
    --seeds 27 703 6171 77031 --max-shortcut-steps 200000 \
    --max-odd 256 --minimum-distinct-odd 20
  ```

- `harness/lot1_l581/scope_audit.py`

  ```sh
  NODE=.fractal/main.collatz.g2p.verify_g2p_pool1
  AUTHOR="$NODE/tmp/artifact/math/g2_divergence/div/L581_supercritical_count_escape"
  "$NODE/tmp/venv/bin/python" "$NODE/harness/lot1_l581/scope_audit.py" \
    --author-root "$AUTHOR" --timeout-seconds 30
  ```

- Frozen author evidence reruns:

  ```sh
  NODE=.fractal/main.collatz.g2p.verify_g2p_pool1
  AUTHOR="$NODE/tmp/artifact/math/g2_divergence/div/L581_supercritical_count_escape"
  "$NODE/tmp/venv/bin/python" "$AUTHOR/evidence/main.py"
  "$NODE/tmp/venv/bin/python" "$AUTHOR/evidence/capped_stream.py"
  ```

`harness/lot1_l581/README.md` records disjointness, every failing input, and
the same commands.  `harness/lot1_l581/runtime.txt` records the executed
CPython version and the empty third-party dependency set.

Lot 2 bootstrap (from the worktree root):

```sh
NODE=.fractal/main.collatz.g2p.verify_g2p_pool1
python3 -m venv "$NODE/tmp/venv"
"$NODE/tmp/venv/bin/pip" install \
  'typer==0.27.0' 'plasma-wiki==1.2.0'
mkdir -p "$NODE/tmp/artifact"
git archive f372071c8d662b6387106d16d5453362d52dcf81 \
  math/wall/wallb/d4_d5/L571_affine_collapse_repair \
  math/g0_cycles/L167_marf_no_decrease_certificate \
  tools \
  | tar -x -C "$NODE/tmp/artifact"
```

- `harness/lot2_l571/affine_attack.py`

  ```sh
  NODE=.fractal/main.collatz.g2p.verify_g2p_pool1
  "$NODE/tmp/venv/bin/python" \
    "$NODE/harness/lot2_l571/affine_attack.py" \
    --depth 24 --radius 4095 --lift-depth 12
  ```

- `harness/lot2_l571/ledger_attack.py`

  ```sh
  NODE=.fractal/main.collatz.g2p.verify_g2p_pool1
  "$NODE/tmp/venv/bin/python" \
    "$NODE/harness/lot2_l571/ledger_attack.py" \
    --representative 1 7 --representative 2 8 --representative 4 10 \
    --max-layer-depth 12
  ```

- `harness/lot2_l571/citation_fit_attack.py`

  ```sh
  NODE=.fractal/main.collatz.g2p.verify_g2p_pool1
  ART="$NODE/tmp/artifact"
  "$NODE/tmp/venv/bin/python" \
    "$NODE/harness/lot2_l571/citation_fit_attack.py" \
    --l571-index \
      "$ART/math/wall/wallb/d4_d5/L571_affine_collapse_repair/_index.md" \
    --l571-proof \
      "$ART/math/wall/wallb/d4_d5/L571_affine_collapse_repair/_proof.md" \
    --l167-proof \
      "$ART/math/g0_cycles/L167_marf_no_decrease_certificate/_proof.md" \
    --max-k 12 --t-count 4 --w-count 64
  ```

- Frozen author evidence baselines:

  ```sh
  NODE=.fractal/main.collatz.g2p.verify_g2p_pool1
  ART="$NODE/tmp/artifact"
  PYTHONPATH="$ART/tools" "$NODE/tmp/venv/bin/python" \
    "$ART/math/wall/wallb/d4_d5/L571_affine_collapse_repair/evidence/main.py"
  PYTHONPATH="$ART/tools" "$NODE/tmp/venv/bin/python" \
    "$ART/math/g0_cycles/L167_marf_no_decrease_certificate/evidence/main.py"
  ```

`harness/lot2_l571/README.md` records the independent primitives,
exact-arithmetic discipline, every failing input, and the same commands.
`harness/lot2_l571/runtime.txt` records the executed CPython version and
frozen-author runtime pins.

Lot 3 bootstrap (from the worktree root):

```sh
NODE=.fractal/main.collatz.g2p.verify_g2p_pool1
python3 -m venv "$NODE/tmp/venv_lot3"
ART="$NODE/tmp/artifact_l564_20.3_fresh"
mkdir -p "$ART"
git archive f372071c8d662b6387106d16d5453362d52dcf81 \
  math/wall/wallk/L564_backward_walk_duality_certificates \
  | tar -x -C "$ART"
```

- `harness/lot3_l564/duality_attack.py`

  ```sh
  NODE=.fractal/main.collatz.g2p.verify_g2p_pool1
  "$NODE/tmp/venv_lot3/bin/python" \
    "$NODE/harness/lot3_l564/duality_attack.py" --depth 12
  ```

- `harness/lot3_l564/class_census.py` — the structurally disjoint class-side
  breadth-first reproduction leg:

  ```sh
  NODE=.fractal/main.collatz.g2p.verify_g2p_pool1
  CLAIM="$NODE/tmp/artifact_l564_20.3_fresh/math/wall/wallk/L564_backward_walk_duality_certificates"
  nice -n 5 "$NODE/tmp/venv_lot3/bin/python" \
    "$NODE/harness/lot3_l564/class_census.py" \
    --threshold 5000000000 --depth 56 --raw-cross-check-depth 14 \
    --author-table "$CLAIM/evidence/output/census_table_full.txt" \
    --json-output "$NODE/tmp/execute/lot3_class_census.json"
  ```

- `harness/lot3_l564/closed_form_attack.py`

  ```sh
  NODE=.fractal/main.collatz.g2p.verify_g2p_pool1
  "$NODE/tmp/venv_lot3/bin/python" \
    "$NODE/harness/lot3_l564/closed_form_attack.py" --max-depth 300
  ```

- `harness/lot3_l564/scope_attack.py`

  ```sh
  NODE=.fractal/main.collatz.g2p.verify_g2p_pool1
  CLAIM="$NODE/tmp/artifact_l564_20.3_fresh/math/wall/wallk/L564_backward_walk_duality_certificates"
  "$NODE/tmp/venv_lot3/bin/python" \
    "$NODE/harness/lot3_l564/scope_attack.py" \
    --card "$CLAIM/_index.md" --proof "$CLAIM/_proof.md" \
    --table "$CLAIM/evidence/output/census_table_full.txt" \
    --node "$NODE/NODE.md"
  ```

- Frozen author evidence baselines:

  ```sh
  NODE=.fractal/main.collatz.g2p.verify_g2p_pool1
  CLAIM="$NODE/tmp/artifact_l564_20.3_fresh/math/wall/wallk/L564_backward_walk_duality_certificates"
  cp "$CLAIM/evidence/output/census_table_quick.txt" \
    "$NODE/tmp/execute/author_quick_committed.txt"
  cp "$CLAIM/evidence/output/census_table_full.txt" \
    "$NODE/tmp/execute/author_full_committed.txt"
  "$NODE/tmp/venv_lot3/bin/python" "$CLAIM/evidence/main.py" --quick
  "$NODE/tmp/venv_lot3/bin/python" "$CLAIM/evidence/main.py"
  cmp "$NODE/tmp/execute/author_quick_committed.txt" \
    "$CLAIM/evidence/output/census_table_quick.txt"
  cmp "$NODE/tmp/execute/author_full_committed.txt" \
    "$CLAIM/evidence/output/census_table_full.txt"
  ```

`harness/lot3_l564/README.md` records why class-side lift enumeration is
structurally disjoint from the author's word-side carry DFS, every mutation
control, the exact-arithmetic discipline, and the same bounded commands.
`harness/lot3_l564/runtime.txt` records the executed CPython version, empty
third-party dependency set, and measured bounds.

Lot 4 bootstrap and filing-time ledger input (from the worktree root):

```sh
NODE=.fractal/main.collatz.g2p.verify_g2p_pool1
PIN=f372071c8d662b6387106d16d5453362d52dcf81
ART="$NODE/tmp/artifact_l563_20.4_fresh"
rm -rf "$ART"
mkdir -p "$ART"
git archive "$PIN" math/wall/wallk/L563_mirror_calculus_package \
  | tar -x -C "$ART"
python3 -m venv "$NODE/tmp/venv_l563_20.4"
PY="$NODE/tmp/venv_l563_20.4/bin/python"
CLAIM="$ART/math/wall/wallk/L563_mirror_calculus_package"
git show main.collatz.g2p:math/lemmas.md \
  > "$NODE/tmp/execute/live_lemmas_parent_l563.md"
```

- `harness/lot4_l563/transfer_attack.py` — the structurally disjoint
  follower/sign leg:

  ```sh
  "$PY" "$NODE/harness/lot4_l563/transfer_attack.py" \
    --binary-depth 14 --wide-depth 7 --max-letter 6 --large-cases 256
  ```

- `harness/lot4_l563/tail_attack.py`:

  ```sh
  nice -n 5 "$PY" "$NODE/harness/lot4_l563/tail_attack.py" \
    --binary-depth 20 --wide-depth 7 --max-letter 6
  ```

- `harness/lot4_l563/departure_attack.py` — the disjoint exact-cylinder
  reproduction:

  ```sh
  "$PY" "$NODE/harness/lot4_l563/departure_attack.py" \
    --bits 26 --max-run 7 --measure-cutoff 64
  ```

- `harness/lot4_l563/gibbs_attack.py` — the disjoint algebraic-enclosure
  certificate:

  ```sh
  nice -n 5 "$PY" "$NODE/harness/lot4_l563/gibbs_attack.py"
  ```

- Frozen author baseline and `harness/lot4_l563/scope_attack.py`:

  ```sh
  ( cd "$CLAIM/evidence" && "$OLDPWD/$PY" main.py ) \
    > "$NODE/tmp/execute/author_l563_full_rerun.out"
  "$PY" "$NODE/harness/lot4_l563/scope_attack.py" \
    --card "$CLAIM/_index.md" --proof "$CLAIM/_proof.md" \
    --evidence-card "$CLAIM/evidence/_index.md" \
    --main "$CLAIM/evidence/main.py" \
    --core "$CLAIM/evidence/util/mirror_core.py" \
    --gibbs "$CLAIM/evidence/util/gibbs_certificate.py" \
    --sbc-lead "$CLAIM/leads/sbc_criterion_reconstruction/_index.md" \
    --node "$NODE/NODE.md" \
    --author-output "$NODE/tmp/execute/author_l563_full_rerun.out" \
    --ledger "$NODE/tmp/execute/live_lemmas_parent_l563.md"
  ```

`harness/lot4_l563/README.md` records the three disjoint primitive pairs,
exact-arithmetic discipline, every failing input, and the same commands.
`harness/lot4_l563/runtime.txt` records CPython 3.13.12, the empty
third-party set, exact bounds, assertion counts, and measured runtimes.

Lot 5 bootstrap and exact aggregate rerun (from the worktree root):

```sh
NODE=.fractal/main.collatz.g2p.verify_g2p_pool1
PIN=f372071c8d662b6387106d16d5453362d52dcf81
mkdir -p "$NODE/tmp"
ART="$(mktemp -d "$NODE/tmp/lot5_artifact.XXXXXX")"
git archive "$PIN" \
  math/g2_divergence/L568_coset_minimum_reduction \
  math/g2_divergence/L419_coset_minimum_reduction \
  math/g0_cycles/L337_necklace_gcd_package/_index.md \
  math/g2_divergence/L545_kernel_exact_aggregate_and_pricing/_index.md \
  math/g2_divergence/_index.md \
  | tar -x -C "$ART"
VENV="$(mktemp -d "$NODE/tmp/venv_lot5.XXXXXX")"
python3 -m venv "$VENV"
PY="$VENV/bin/python"
H="$NODE/harness/lot5_windowed_table"
OUT="$(mktemp -d "$NODE/tmp/lot5_rerun.XXXXXX")"
nice -n 5 "$PY" "$H/main.py" \
  --artifact "$ART" \
  --window-offset 0 --window-length 200000 \
  --anchor-three-exponent 0 \
  --expected "$H/windowed_table.csv" \
  --expected-b1 "$H/indexed_b1_alternative.csv" \
  --expected-alternative "$H/alternative_halving.csv" \
  --expected-convention "$H/convention_ledger.json" \
  --expected-mutations "$H/mutation_results.json" \
  --output-dir "$OUT"
"$PY" "$H/consistency_riders.py" \
  --table "$H/windowed_table.csv" \
  --max-modulus 6000000 --max-steps 6000000 --deep-rung-min 5 \
  --output "$H/consistency_riders.json"
```

The aggregate invokes:

- `harness/lot5_windowed_table/convention_audit.py`;
- `harness/lot5_windowed_table/leg_a_doubling_scan.py`;
- `harness/lot5_windowed_table/leg_b_reverse_halving.py`;
- `harness/lot5_windowed_table/alternative_halving_scan.py`; and
- `harness/lot5_windowed_table/mutation_controls.py`.

The separately listed exact consistency rider is
`harness/lot5_windowed_table/consistency_riders.py`.
`harness/lot5_windowed_table/README.md` records the convention pins,
structural disjointness, exact-arithmetic discipline, dual readings, and each
failing input.  `harness/lot5_windowed_table/runtime.txt` records CPython
3.13.12, the empty third-party dependency set, the explicit bounds, and the
measured aggregate runtime.
