---
name: report
desc: |
  Contract-complete adversarial verification report for frozen claims
  L195, L196, and L200.
---

# report

## Header

- Verify vehicle: `main.collatz.verify_wall_roots`
- Branch: `main.collatz.verify_wall_roots`
- Frozen parent branch: `main.collatz`
- Pinned commit:
  `5a653c701af5d55cf8c7e46b001febf8b2d43c72`
- Frozen claim pages, proof pages, and code trees read from that pin:
  - `math/wall/wallb/d2_d3/L195_instrument_crosscheck/`
  - `math/wall/wallb/d2_d3/L196_four_family_farkas/`
  - `math/wall/wallb/d2_d3/L199_depth_budget_law/_index.md`
  - `math/wall/wallb/d2_d3/L199_depth_budget_law/_proof.md`
  - `math/wall/wallb/d2_d3/L199_depth_budget_law/evidence/verify/report.txt`
  - `math/wall/wallb/d2_d3/L200_beyond_horizon/`
  - `math/g0_cycles/L167_marf_no_decrease_certificate/_proof.md`
  - `math/g0_cycles/L167_marf_no_decrease_certificate/evidence/`
  - `math/g0_cycles/_index.md`
  - `tools/`
- Audit canon read from this verifier's branch:
  `wiki/nodes/verify.md`, specifically the exact “Audit checklist — the
  canonical failure modes” and “Report contract” sections.
- The live dependency ledger was read only by
  `git show main.collatz:math/lemmas.md`. Its parent tip at filing was
  `2a737a8be0f9c68becda21d0f5a91597a8bbea9d`.
- All frozen mathematical paths were extracted by `git archive` from the
  pinned commit into
  `.fractal/main.collatz.verify_wall_roots/tmp/pin_tree/`; no claim page,
  proof, or evidence source was read from a working tree.
- Independent keeper candidates are
  `.fractal/main.collatz.verify_wall_roots/memory/harness/verify_l195.py`,
  `verify_l196.py`, and `verify_l200.py`. Exact rerun commands,
  disjointness explanations, failure inputs, and arithmetic discipline are in
  `.fractal/main.collatz.verify_wall_roots/memory/harness/README.md`; frozen
  printed outputs are under `memory/harness/output/`. They are flagged for
  root adoption into the corresponding claims' `evidence/verify/` trees; this
  verifier did not file them there.

## Independence

1. **Committed-clean and no merge.** PREPARE command output showed empty
   porcelain before the node's report/harness writes, no `MERGE_HEAD`, and no
   output from `git log --merges main.collatz..HEAD`. The later writes are
   confined to this verifier's seed and scratch tree. No merge was performed.
2. **Merge-base and its adjudicated movement.** The first freeze record was
   `5a653c701af5d55cf8c7e46b001febf8b2d43c72`; the current command printed
   `9e550734dcb0d1d9aa94bb739a4c13b4c3c5d2ba`. Cause probes showed that the
   parent had merged this verifier's own initialization commit outward, while
   none of this verifier's later work was a parent ancestor. Commissioning
   directive `C74AF749` therefore ordered “proceed; do not reset,” recording
   this outward-integration cause as noncontaminating. Nothing from the moving
   parent was merged into this worktree.
3. **Pin resolution.** `git cat-file -e
   5a653c701af5d55cf8c7e46b001febf8b2d43c72^{commit}` succeeded again before
   extraction.
4. **Committed-byte custody.** A guarded fresh extraction by
   `git archive 5a653c701af5d55cf8c7e46b001febf8b2d43c72 math tools`
   printed 3450 files. Every in-scope artifact read and author rerun used that
   archive; the live ledger was the sole sanctioned parent-branch read.

**Subscription check.** Two automatically wired parent subscriptions
(`public` and `outbox`) were found at the initial isolation check and removed
before any feed was listed or consumed. Every subsequent table, including the
filing pass, printed `[]`. This verifier never subscribed to a channel.

**Sealed-radio log.** `DC55338E` and `5523CAD5` are this verifier's outbound
priority-9 isolation notices, not consumed inbox material. The sole inbound
arrival was `C74AF749`, priority 8, from commissioning parent `main.collatz`;
PREPARE read it under the commissioning-parent-directive exception because it
adjudicated the isolation hold. It contained no mission mathematics. EXECUTE's
passive listing printed one total arrival, zero unread, and no KILL/STOP.
Nothing else arrived, and the inbox remained sealed until this report filed.

## L195

### (a) Restatement in my own words

For the shortcut Collatz map \(T\), L195 claims that a new exact evaluator of
window data over
\[
U_{\rm PRIMARY}=\{x,x+1,x-1,x+3,3x+1\}
\]
uses exact schedules and symbolic \(a+b\log_2 3\) arithmetic, with no
floating-point operation anywhere on a claim-bearing path. It further claims
MATCH-EXACT agreement with L167's runtime-imported evaluator on the exact
corpora of 371 seeded windows and 192 kill-family windows, plus the affine
endpoint identity on every compared random window, and uses that instrument
as the mechanical basis for the door-2 response calculations.

### (b) Audit-checklist verdicts

#### Canonical failure modes

1. **"almost all" quietly upgraded to "all": not applicable.** The
   comparison claim names finite corpora and does not assert agreement on
   untested windows. The skip rationale has a separate false clause, but no
   almost-all statement is promoted to all windows.
2. **induction that presupposes termination: no failure found.** The affine
   endpoint identity is induction over a supplied finite \(k\), not an
   assumption that a Collatz orbit terminates.
3. **probabilistic or averaging heuristics presented as proofs: no failure
   found.** The seeded pseudo-random generator selects a fixed test corpus; no
   probability conclusion is drawn. Its floating-point selection is still a
   literal statement defect under the reproducibility pattern below.
4. **circular use of a statement equivalent to Collatz: not applicable.**
   Every comparison concerns a finite window and assumes no global
   convergence.
5. **exceptional sets dropped from density arguments: not applicable.** No
   density argument occurs. Skipped windows are counted explicitly, although
   their stated singularity rationale is overbroad.
6. **2-adic conjugacy misuse — true-for-the-shift is not true-for-the-integers:
   not applicable.** All starts, endpoints, and valuations are ordinary
   integer data.
7. **finite verification (~2^71) cited as more than base-case coverage: no
   failure on the narrow comparison claim.** The fixed 371/192 battery is
   exactly the statement's comparison surface. The “door verdicts stand on”
   sentence is defensible only as provenance, not as universal correctness of
   every untested window.
8. **convergence of a relaxed or averaged system standing in for the actual orbit:
   not applicable.** Both compared implementations use the stated shortcut map
   on exact integers.

#### Named patterns checked explicitly

1. **Model-class transport instead of entailment: not applicable.** No formal
   extension or model class is classified.
2. **Uniformity over an infinite family asserted from finitely many instances:
   no such inference in the finite MATCH-EXACT clause.** General evaluator
   identities are algebraic; the statement identifies the finite corpus it
   compares. The s2/s2a formulas do have a separate missing integrality fence.
3. **Consequence sentences are claim surfaces: no independent universal
   consequence credited.** The mechanical-gate sentence survives only as a
   data-provenance statement. Reading it as proof that every untested response
   is correct would be unsupported.
4. **Sequence quantifiers carry inventory bounds in the claim text: one
   secondary defect found.** The finite batteries are bounded. But s2 and s2a
   are called schedules without a domain condition making their values
   nonnegative integers: \(x=3,c=1/3\) gives \(k=2/3\), or \(17/3\) after
   \(a=5\). This is not a valid iterate count.
5. **Reproducibility notes are claims: failure found.** The fresh frozen-byte
   rerun printed all 12 advertised checks, the exact 371/192 counts and reach,
   and `EXIT_CODE=0`; the pinned source says `--quick` and full are identical.
   Nevertheless frozen `L195/evidence/main.py:258` executes
   `rng.random() < 0.5` to decide whether each claimed corpus member is even
   or odd. Thus the literal “floats appear nowhere on a claim-bearing path”
   note is false.
6. **Verdict words spelled in full: satisfied.** This report uses
   `refuted-as-stated`, never an ambiguous abbreviation.
7. **Certified-bracket functions fail loudly: satisfied.** The keeper
   re-proved \(2^{84}<3^{53}\) and \(3^{306}<2^{485}\), forced the symbolic
   comparator beyond its bit cap, and observed `OverflowError`, not a returned
   cap artifact.
8. **A harness leg with no failing input is decoration: satisfied.** Every
   keeper leg prints a concrete failure condition. The disjoint comparator
   also rejects an executed \(o+1\) mutation.

Under the pointed evidence-tests-its-own-clauses discipline, the float-free
clause fails its own evidence: the contradicted line selects the corpus whose
371 count and MATCH-EXACT result are checker-asserted content. The clause's
own opening sentence scopes exact arithmetic over the whole evidence calculus,
so corpus selection is not outside the claim-bearing path. The
dedupe-before-testing discipline is not applicable because there is no
statistical significance claim.

### (c) Weakest steps re-derived

1. **Core window data by a disjoint primitive.** The keeper maintains
   \[
   2^i x_i=A_i x_0+C_i.
   \]
   An even letter leaves \((A_i,C_i)\) unchanged; an odd letter sends it to
   \((3A_i,3C_i+2^i)\). Hence parity, odd count, nonnegative remainder, and
   \(x_k=(A_kx_0+C_k)/2^k\) follow without forward orbit iteration.
   Repeated exact division computes every valuation. This route agreed on 898
   independently generated nonsingular windows, up to 335-bit starts and
   \(k=130\), and detected the wrong-\(o\) negative control.
2. **Exact schedule boundary.** A doubling bracket followed by integer
   bisection finds the largest \(K\) with
   \(2^{Kq'}\le x^{p'}\). It agreed in 1944 boundary cases, including 57 exact
   powers and 333-bit starts. In contrast, no such integer exists for the
   displayed nonintegral s2/s2a witness unless an omitted parameter fence is
   supplied.
3. **Skip rationale.** Reconstructing the MT19937 decision from its exact
   53-bit numerator recovered all 29 skips: 16 end at 1, while 13 end at 2
   with nonsingular endpoints. Attempt 18 has
   \((x_0,k,m)=(392,37,4)\), first reaches 1 internally at position 20, and
   ends at 2. Since the window data read only the two endpoints, \(x-1\) is
   391 initially and 1 finally, never 0. All 13 clean skipped windows also
   agree, so the coverage explanation is false although no hidden mismatch was
   found.

### (d) Strongest attack attempted and its result

The strongest attack was source-level falsification of the exact float-free
clause, not a repeat of the author's assertions. It succeeded:
`rng.random() < 0.5` at the frozen line 258 is a binary floating-point
comparison and selects membership in the finite corpus whose identity and
agreement are part of the statement. The independently recomputed core
agreement survived; that does not repair the wider literal clause. Frozen
outputs are `memory/harness/output/author_L195.txt` and
`memory/harness/output/l195_leg_all.txt`.

### (e) Dependency check

The pinned card declares `depends_on: []`, so its formal (e) check is
vacuous. L167 identifies the runtime comparison evaluator but its
no-certificate theorem is not used. On the conservative reading that
evaluator custody consumes L167, the filing-time live ledger shows L167
`proved`, tier 1, with no `standing: stale` mark, so that reading also passes.
This does not repair L195's own false clause.

**Claim verdict: refuted-as-stated.**

## L196

### (a) Restatement in my own words

For each rational \(0<c<1\), L196 asserts that no fixed MARF potential over
\((m,U_{\rm PRIMARY})\), \(m\in\{0,2,4\}\), decreases by a uniform positive
amount along every scheduled window
\(k(x)=\lfloor c\log_2x\rfloor\) above a threshold. Four unbounded families
force two strict and two weak asymptotic rows in
\((\alpha,B_1,B_0)\); two positive Farkas combinations imply both
\(\alpha\le0\) and \(\alpha>0\). The claim is deliberately restricted to
\(U_{\rm PRIMARY}\).

### (b) Audit-checklist verdicts

#### Canonical failure modes

1. **"almost all" quietly upgraded to "all": no failure found.** Assuming a
   certificate valid for every sufficiently large integer, each explicit
   family supplies infinitely many of those integers and forces a necessary
   row. No density-one family is substituted for all starts.
2. **induction that presupposes termination: not applicable.** Every window
   has a prescribed finite length.
3. **probabilistic or averaging heuristics presented as proofs: not
   applicable.** The rows are exact endpoint identities followed by limits of
   deterministic sequences.
4. **circular use of a statement equivalent to Collatz: not applicable.** No
   global orbit assertion is assumed.
5. **exceptional sets dropped from density arguments: not applicable.** No
   density calculation occurs; the floor-period subsequences are explicit
   infinite inventories.
6. **2-adic conjugacy misuse — true-for-the-shift is not true-for-the-integers:
   no failure found.** The family starts and reverse reconstructions are
   positive integers.
7. **finite verification (~2^71) cited as more than base-case coverage: the
   main attack failed.** The author grid checks only \(c=1/2,2/3\), but the
   proof's arbitrary-\(p/q\) carrier is an exact floor-period lemma plus
   symbolic Farkas algebra. The independent extreme-rate sweep is explicitly
   reported only as an attack, not a proof of uniformity.
8. **convergence of a relaxed or averaged system standing in for the actual orbit:
   not applicable.** The asymptotic division by \(t\) extracts necessary
   inequalities from exact scheduled windows; it does not replace their
   dynamics with a relaxed system.

#### Named patterns checked explicitly

1. **Model-class transport instead of entailment: not applicable.** No
   axiom-system extension is classified.
2. **Uniformity over an infinite family asserted from finitely many instances:
   no failure found after adversarial attack.** For arbitrary reduced
   \(c=p/q\), a fixed class of \(t\) modulo
   \(\operatorname{lcm}(2,q)\) has an eventually stable floor phase; this
   proves realization and affineness. The displayed cancellation is an exact
   identity in \(c\), not interpolation from the machine rates.
3. **Consequence sentences are claim surfaces: no false consequence found.**
   The no-certificate conclusion follows from the four necessary rows. The
   \(U_{\rm PRIMARY}+\{x+2\}\) warning is also correct and appropriately
   excluded from the theorem.
4. **Sequence quantifiers carry inventory bounds in the claim text: no
   failure found.** The inventory is rational \(c\in(0,1)\), fixed
   \(m\in\{0,2,4\}\), fixed \(U_{\rm PRIMARY}\), and unbounded explicit
   \(t\)-subsequences. Both \(k(t)\) and \(t-k(t)\) tend to infinity.
5. **Reproducibility notes are claims: satisfied.** The fresh author rerun
   printed every advertised family check, `ALL CHECKS PASS (17 checks)`, and
   `EXIT_CODE=0`; its source states quick and full use the same grid. The
   independent keeper printed 96 exact backward-reconstructed rows and its
   bounds.
6. **Verdict words spelled in full: satisfied.** The content verdict below is
   `refutation-failed`.
7. **Certified-bracket functions fail loudly: satisfied.** Every schedule in
   the keeper is certified by both defining integer-power inequalities after
   a bounded bisection; the \(L_3\) enclosure is rechecked by exact powers.
8. **A harness leg with no failing input is decoration: satisfied.** The
   keeper names missing period blocks, failed inverse branches,
   response/residue/slope discrepancies, nondecreasing correction bounds, and
   failed cancellations as red conditions. A changed ANCHOR letter is
   actually rejected.

Under the pointed evidence-tests-its-own-clauses discipline, the finite author
grid does not by itself test arbitrary \(c\), but the proof and this report
carry the missing quantified derivation. The dedupe-before-testing discipline
is not applicable.

### (c) Weakest steps re-derived

1. **Realization for every rational \(c\).** On a progression fixing
   \(t\bmod\operatorname{lcm}(2,q)\) and the parity choice in JUMP_X, each
   start satisfies
   \[
   \log_2x_0=t+C+\varepsilon_t,\qquad \varepsilon_t\to0.
   \]
   The limiting floor phase is fixed. If nonintegral, its positive distance
   from an integer eventually exceeds \(|c\varepsilon_t|\); if integral, the
   correction has a fixed one-sided sign. Thus \(k(t)\) is eventually affine
   with increment \(p\operatorname{lcm}(2,q)/q\). Because \(0<c<1\), both
   \(k(t)\) and \(t-k(t)\) diverge, proving the claimed words, stable gamma
   endpoints, and members above every \(n_0\).
2. **The four rows.** ANCHOR has
   \(x_k=3^k2^{t-k}-1\), \(D_{x+1}=-k\), all other \(D\)'s zero, and equal
   endpoint residues. JUMP_X1 has
   \(x_k=3^{k-1}2^{t-k+1}-1\) and
   \(D=(-1,t-k+1,1,1,1)\). DESC has endpoint \(2^{t-k}\) and exact response
   \(\Delta R=-k(\alpha+B_0)\). For JUMP_X, choose odd \(w_t\) with
   \(3z=2^{t+1}w_t-1\); after letters \(01\), the point is \(2^tw_t\), so
   \(x_k=2^{t-k+2}w_t\) and
   \(D=(t-k+1,0,0,0,0)\). Dividing the two jump responses by \(t\) yields the
   stated weak rows.
3. **Strict margins and closure.** For ANCHOR,
   \(C_k=3^k-2^k\), so its logarithmic correction is positive and bounded by
   \(2C_k/(3^kx_0)<2/x_0\to0\). Equality
   \(B_1=\alpha(L_3-1)\) would make \(\Delta R\to0\), contradicting a fixed
   \(-\delta\). DESC equality gives \(\Delta R=0\) exactly. Combining
   ANCHOR with JUMP_X1 cancels \(B_1\) and forces
   \(\alpha(L_3-1)\le0\); combining DESC with JUMP_X cancels \(B_0\) and
   forces \(\alpha>0\). Since \(L_3>1\), the system is inconsistent.

### (d) Strongest attack attempted and why it failed

The attack targeted the load-bearing realization quantifier, not the easy
one-line cancellation. `verify_l196.py` uses exact bisection and reconstructs
each claimed start backward from its closed-form endpoint, never implementing
forward \(T\). It tested all four families at
\[
c\in\{1/1000,1/3,1/2,5/7,2/3,999/1000\},
\]
including period blocks as far out as \(t=9000\), all five response fields,
all claimed residues, correction monotonicity, and both cancellations. It
printed `L196 BACKWARD-RECONSTRUCTION LEG PASS` and `EXIT_CODE=0`.

The attack failed because the arbitrary-\(p/q\) floor-period argument above
removes the only plausible gap: every rational rate has an eventual realizing
progression. Frozen output is `memory/harness/output/l196_backward.txt`.

### (e) Dependency check

The frozen L196 card itself lists `depends_on: [L195]`; the docket additionally
directs an L199 check, so both readings are filed.

- L199 is out of batch and the filing-time live ledger shows `proved`, tier 1,
  with no `standing: stale` mark: that leg passes. In the pinned proof L199 is
  explanatory rather than load-bearing, but it also passes if treated as
  consumed.
- L195 is batch-internal and was verified first. Because L195 is
  **refuted-as-stated** in this report, the batch rule makes L196's L195 leg
  fail (e). The mathematical derivation above does not use L195's false float
  or skip clauses, but the declared dependency still blocks promotion.
- Dual reading: if the commissioner rejects the statement-scope finding and
  grades L195's finite evaluator core as passing, L196's L195 leg passes as
  well; L199 already satisfies the external tier/no-stale rule.

**Claim-content verdict: refutation-failed. Dependency-audit result: failed
under this report's L195 verdict, so no tier promotion is warranted.**

## L200

### (a) Restatement in my own words

L200 first states the exact bit-budget fact: a class modulo \(2^B\) pins
exactly \(B\) parity letters, so it cannot pin a scheduled word of length
\(k_0>B\). At \(c=2\), \(k_0(x)=\lfloor2\log_2x\rfloor\) outruns the bit
budget available to a residue class whose population is guaranteed at a
dyadic scale. It then claims two broader consequences: no one-class-per-scale
L7-style attack family with class-forced responses exists, and no symbolic
response exists for the schedule; hence the regime is vacuous-not-live. It
also transfers that verdict to schedules whose excess over \(\log_2x\)
diverges.

### (b) Audit-checklist verdicts

#### Canonical failure modes

1. **"almost all" quietly upgraded to "all": no such density upgrade.** The
   core two-lifts theorem is universal. The failed step is instead a jump from
   guaranteed-population classes to all class families, caught under the named
   consequence and inventory patterns.
2. **induction that presupposes termination: no failure found.** L199's
   induction is finite in the word length.
3. **probabilistic or averaging heuristics presented as proofs: no failure
   found.** The seeded probe is only a reproducibility check and carries no
   theorem.
4. **circular use of a statement equivalent to Collatz: not applicable.** No
   global convergence statement is assumed.
5. **exceptional sets dropped from density arguments: not applicable as a
   density mode.** There is no density argument. However, the broader
   consequences do drop L199's explicitly retained sporadic singleton
   inventory; that failure is recorded below under its exact named patterns.
6. **2-adic conjugacy misuse — true-for-the-shift is not true-for-the-integers:
   no failure in the core law.** The bijection is an exact statement about
   integer residue classes.
7. **finite verification (~2^71) cited as more than base-case coverage: no
   failure in the core law, but evidence does not support the broad
   consequences.** The B=8 and B=30 checks illustrate L199. They cannot prove
   nonexistence of classes with \(B\ge k_0\); the pinned proof must supply that
   inference and does not.
8. **convergence of a relaxed or averaged system standing in for the actual orbit:
   not applicable.** All windows are exact.

#### Named patterns checked explicitly

1. **Model-class transport instead of entailment: not applicable.** No
   axiom-system extension is classified.
2. **Uniformity over an infinite family asserted from finitely many instances:
   failure in the inherited vacuity wording.** The true excess-step budget
   statement is general, but the finite exhibit and L199 do not entail that
   every excess-growth schedule has no symbolic or sporadic class response.
   The explicit family below already breaks that conclusion at \(c=2\).
3. **Consequence sentences are claim surfaces: failure found.** Consequences
   (i) and (ii) are strictly stronger than “a class with \(B<k_0\) cannot pin
   the word.” A class with \(B=k_0+4\) can pin the word and all endpoint data;
   L199 says only that its scale population is sporadic, not nonexistent.
4. **Sequence quantifiers carry inventory bounds in the claim text: failure
   found.** The excluded family is glossed only as “one residue class per
   scale, kill-direction responses forced by the class.” The text omits the
   non-sporadic or \(B\le n-1\) inventory restriction needed for the
   conclusion. Adding that restriction would create a narrower claim.
5. **Reproducibility notes are claims: satisfied for the stated computations.**
   The fresh author rerun printed `ALL CHECKS PASS (6 checks)`,
   `EXIT_CODE=0`, schedules in \([62,65]\), agreement through position 30,
   and first divergence 31. The affine-composition keeper independently
   reproduced exactly 31.
6. **Verdict words spelled in full: satisfied.** The verdict is
   `refuted-as-stated`.
7. **Certified-bracket functions fail loudly: satisfied.** The keeper computes
   \(k=\lfloor\log_2(x^2)\rfloor\) and asserts both exact power inequalities;
   there is no capped bracket returning an artifact.
8. **A harness leg with no failing input is decoration: satisfied.** The
   keeper names schedule, word, endpoint, response, lift-law, gamma-residue,
   singleton, and exhibit-divergence failures. It executes a corrupted
   position-30 negative control.

Under the pointed evidence-tests-its-own-clauses discipline, the author
evidence tests the true budget premise and one low-budget exhibit but has no
leg capable of going red on the two universal vacuity consequences. The
counterexample keeper supplies such a leg and turns red if any component of
the family fails. The dedupe-before-testing discipline is not applicable.

### (c) Weakest steps re-derived

1. **Exact pinning boundary.** A class modulo \(2^B\) has two lifts modulo
   \(2^{B+1}\). L199's bijection gives different length-\(B+1\) words to the
   lifts, while reduction modulo \(2^B\) gives the same first \(B\) letters.
   Thus it pins positions \(0,\ldots,B-1\) and not position \(B\). This part
   survives.
2. **Committed exhibit by a disjoint primitive.** Affine composition of
   \(2^ix_i=A_ix_0+C_i\), without forward \(T\) or residue enumeration,
   gives the exact c=2 schedules for the three stated members, their common
   letters \(0,\ldots,30\), and first divergence at 31. This part survives.
3. **The consequence leap fails at the \(k=B\) boundary.** For every
   \(t\ge5\), define
   \[
   x_t=\begin{cases}
   2^t,&t\ \text{odd},\\
   3\cdot2^{t-1},&t\ \text{even}.
   \end{cases}
   \]
   Since \(8<3^2<16\), its exact scheduled data are
   \[
   (k_t,T^{k_t}(x_t),D)=
   \begin{cases}
   (2t,2,(1-t,0,0,0,0)),&t\ \text{odd},\\
   (2t+1,2,(2-t,0,0,0,0)),&t\ \text{even}.
   \end{cases}
   \]
   The odd case halves to 1 and follows the \(1\leftrightarrow2\) cycle; the
   even case halves to 3 and follows
   \(3,5,8,4,2,1,2,1,\ldots\). Only endpoint potentials are used, and both
   endpoints have every \(U_{\rm PRIMARY}\) form nonzero, so passing through
   1 creates no singular read.

   Put
   \[
   C_t=\{x:x\equiv x_t\pmod {2^{k_t+4}}\}.
   \]
   It meets \([2^t,2^{t+1})\) exactly at \(x_t\). The first \(k_t\) bits pin
   the full word; a lift by \(\ell2^{k_t+4}\) changes the endpoint by
   \(3^o\ell2^4\), so endpoint modulo 16, every \(D\)-field, and gamma
   endpoints for \(m=0,2,4\) are class-forced. Along either parity
   subsequence the complete response is affine and unbounded. This is one
   residue class per scale with an exact kill-row response, precisely the
   sporadic case L199 retains.

   Consequence (ii)'s two-parameter notation is met nondegenerately as well.
   For odd \(t\ge5\), \(w\ge1\), let
   \[
   z_w=\frac{2^{2w}-1}{3},\qquad x_{t,w}=2^t z_w.
   \]
   Here \(z_w\) is odd and \(T(z_w)=2^{2w-1}\). The start lies at scale
   \(s=t+2w-2\), exact squaring gives its own scheduled length
   \(k=2s=2t+4w-4\), and after the preperiod the remaining
   \(t+2w-4\) cycle steps are odd in number. Hence the endpoint is 2 and
   \[
   o=\frac{t+2w-1}{2},\qquad D=(1-t,0,0,0,0).
   \]
   This is a genuine symbolic-in-\((t,w)\) scheduled response, and the same
   modulus \(2^{k+4}\) forces all of its response and gamma data.

### (d) Strongest attack attempted and its result

The strongest attack accepted the true \(k_0>B\) law and tested whether its
two stated consequences survive at the omitted boundary \(B\ge k_0\). It
succeeded. `verify_l200.py` checked the piecewise construction at every
\(t=5,\ldots,201\), its exact schedule, analytic word, endpoint 2, all five
responses, all \(m=0,2,4\) residues, singleton scale intersection, and three
additional lifts of every class. It also checked 3168 cases of the
nondegenerate \((t,w)\) family for \(1\le w\le32\). It printed
`L200 CONSEQUENCE-SENTENCE COUNTEREXAMPLE FAMILY CONFIRMED`,
`HARNESS VERDICT: frozen L200 is refuted-as-stated`, and `EXIT_CODE=0`.

The proof is not merely computational: the two short preperiodic orbit
formulas and the affine lift law establish the family for every \(t\ge5\).
The computation adversarially checks 197 cases. Under a narrower intended
reading requiring a non-sporadic, guaranteed-population class with
\(B\le t\), this attack is excluded and the budget conclusion survives; that
qualifier is absent from the pinned consequence's own parenthetical, so it
cannot repair the statement as written. Frozen output is
`memory/harness/output/l200_counterexample.txt`.

### (e) Dependency check

The pinned card declares `depends_on: [L199, L195]`.

- L199 is out of batch; the filing-time live ledger shows `proved`, tier 1,
  and no `standing: stale` mark, so that leg passes.
- L195 is batch-internal and was verified first. Since L195 is
  **refuted-as-stated** here, L200's L195 leg fails (e) under the batch rule.
- Dual reading: if the commissioner treats L195's finite evaluator core as the
  only consumed premise and grades that core as passing despite the wider
  false clauses, the L195 leg would pass; L199 already passes.

The counterexample itself is independent of L195 and accepts L199's bijection,
but the declared dependency failure is still recorded as required.

**Claim verdict: refuted-as-stated. Dependency-audit result: failed under this
report's L195 verdict.**

## Verdicts

Verification ordering was **L195 first, then L196 and L200**. Every
batch-internal citation is cited-before-citing, and there is no citation
cycle.

- **L195: refuted-as-stated.** A binary floating-point comparison selects the
  exact claimed corpus, contradicting the literal no-floats clause. The
  finite evaluator agreement itself survived a structurally disjoint
  reproduction.
- **L196: refutation-failed** on its mathematical statement. The
  arbitrary-rational realization and Farkas closure survived the strongest
  attacks. Its batch dependency audit nevertheless fails because L195 did not
  pass this report, so L196 is not eligible for promotion on this filing.
- **L200: refuted-as-stated.** Its exact bit-budget premise and committed
  exhibit survive, but the two vacuity consequences omit the sporadic
  singleton inventory and are falsified by an explicit every-scale,
  class-forced symbolic response family. Its L195 dependency leg also fails.
