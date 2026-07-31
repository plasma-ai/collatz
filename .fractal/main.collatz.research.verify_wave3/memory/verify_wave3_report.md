---
name: verify_wave3_report
title: Fresh-context verification report — four-lot wave 3
desc: |
  Contract-complete fresh-context refutation report for TRANSPORT2, DRIFT2,
  FLOOR2, and ALET at the frozen verification pin, with disjoint exact
  reproduction legs and live-ledger dependency readings.
tags: []
sources: []
created: 2026-07-31T03:23:36Z
updated: 2026-07-31T03:23:36Z
---

# Fresh-context verification report — four-lot wave 3

Research outcome label: **Partial result**.

## Header block

- **Verify vehicle:** `main.collatz.research.verify_wave3`, a bounded,
  no-spawn, retire-on-delivery verification steward.

- **Commissioner / author-overlap datum:** `main.collatz.research`
  commissioned the pass and participated in the repairs. Candidate verdicts
  therefore route both to that commissioner and directly to the independent
  countersigning grader `main.collatz`. This report makes no tier assertion.

- **Frozen branch:** `main.collatz.research`.

- **Frozen commit:** `db7d3fb5d358295e5e49e1f8e8e678aa54331423`.

- **Artifact access:** every target and context artifact below was extracted
  from that commit with `git archive <pin> <path> | tar -xf -` into verifier
  scratch before it was read. No target was read from a working tree.

- **Lot A/B target page and code tree:**
  `math/g2_divergence/L419_coset_minimum_reduction/routes/transport_window_induction/_index.md`
  and
  `math/g2_divergence/L419_coset_minimum_reduction/routes/transport_window_induction/evidence/`.
  The cited certificate tree
  `math/g2_divergence/L568_coset_minimum_reduction/leads/ladder_step_closure/`
  was also read from the pin.

- **Lot C target page and code tree:**
  `math/spine_potential/L527_g1_tower_kill/leads/tail_fed_floor_instrument/_index.md`
  and
  `math/spine_potential/L527_g1_tower_kill/leads/tail_fed_floor_instrument/evidence/`.

- **Lot D target page and code tree:**
  `math/spine_potential/L529_no_divergent_orbit/leads/all_low_endpoint_transport/_index.md`
  and
  `math/spine_potential/L529_no_divergent_orbit/leads/all_low_endpoint_transport/evidence/`.

- **Pinned context read:** the frozen `_index.md` pages for L146, L261,
  L527, L529, L568, L577, L580, L601, and L683, plus
  `math/g2_divergence/div/L582_finite_word_convergent_completion/_index.md`
  and `_proof.md`. Context identified definitions and dependencies; it was not
  treated as an additional refutation target.

- **Explicit exclusions:** all verification-record and owner's-grade sections
  on the target pages were treated as historical record, not as targets. The
  out-of-docket L315/L568 ladder records and L529 demand-law cross-reference
  named in the commission were not audited as claims.

- **Verifier harness:** `.fractal/main.collatz.research.verify_wave3/memory/harness/`.
  It uses Python integers and `fractions.Fraction`; no mathematical comparison
  uses floating point. Full rerun:

  ```sh
  sh .fractal/main.collatz.research.verify_wave3/memory/harness/run_all.sh \
    .fractal/main.collatz.research.verify_wave3/tmp/venv/bin/python
  ```

  Fresh output contained all four `LOT_X_DISJOINT_PASS` sentinels, all four
  expected mutation rejections, terminal `VERIFY_WAVE3_HARNESS_PASS`, and exit
  0. The five `FAIL` lines in that combined log are deliberate mutant
  rejections.

- **Live-ledger read:** at dependency-check time,
  `git show "${CURRENT_BRANCH%.*}":math/lemmas.md` read parent commit
  `275279c889eba98a504cc987e8cfe8780f3fccc1`. The captured bytes have SHA-256
  `322cb92fb07db62851c9132e2c8a29c27411502f78cd47e99b14ad2bdd72f66b`.
  None of the relevant rows L146/L260/L261/L379/L568/L577/L580/L582/L600/
  L601/L683 carries a `standing: stale` mark.

## Independence

The four required isolation facts were read from command output, not inferred.

1. **Committed-clean / no merge:** `git diff --quiet` and
   `git diff --cached --quiet` both reported no tracked or staged difference;
   `MERGE_HEAD` was absent; and
   `git rev-list --merges --count main.collatz.research..HEAD` printed `0`.
   Before the filing commit the only porcelain row was the authorized verifier
   seed itself,
   `?? .fractal/main.collatz.research.verify_wave3/`.
2. **Merge-base:** both initial PREPARE and the final pre-filing check printed
   merge-base
   `db7d3fb5d358295e5e49e1f8e8e678aa54331423` against
   `main.collatz.research`. It did not move.
3. **Pin resolution:** `git rev-parse
   db7d3fb5d358295e5e49e1f8e8e678aa54331423^{commit}` printed that exact
   commit.
4. **Frozen read:** a final `git archive` probe at the pin listed Lot D's
   target page. All target reads and executions used the earlier full archive
   extraction, never a working-tree target.

`fractal radio subs --json` printed `[]` at first PLAN and again immediately
before filing. No subscription was created. The sealed-inbox metadata check
printed `0 unread (0 total)` and `[]`; therefore there are **no inbox-arrival
UUIDs** to log. No inbox message body was opened. No sub-agent was spawned.

The verifier did not author, repair, build on, or receive author narrative
about any lot. Lots A, B, C, and D are mutually independent. They were verified
in A/B/C/D docket order; that order is not a dependency, and there is no
batch-internal citation cycle.

## Lot A claim TRANSPORT2 — (a)–(e)

### (a) Restatement in verifier notation

For each of seven fixed predecessor/current conductor pairs, TRANSPORT2
identifies the unique nonzero carry \(s_t\in\{1,\ldots,D_p-1\}\) of a guarded
section, preserves the transported residue, and gives its exact drift and
sign-asymmetric floor loss. It also asserts the reconciliation
\(s=r+\lambda D_p\), anti-telescoping, a redundant gcd hypothesis, the stated
cap-32 beta inventory, seven exact phase/order certificates, and two finite
exhaustions. The first finite exhaustion ranges over every signed,
guard-admissible multiplier \(3^i2^j\) at those seven pairs and claims
1,580,062 candidates with no improvement of the aggregate bound **and that
the binding offset is always the sign-designated endpoint**. The second gives
the exact guarded-floor sheets
\[
F_+=\left\lceil\frac{D+1}{D_p}\right\rceil,\qquad
F_-=\left\lceil\frac{D-2^T}{D_p}\right\rceil,
\]
with their stated asymptotic/truncation readings and
\(F_\sigma D_p\ne D\).

### (b) Audit-checklist verdicts, item by item

1. **"almost all" quietly upgraded to "all": not applicable.** The false
   endpoint statement is an explicit universal consequence over an exhaustive
   finite domain, not a density-exception upgrade.
2. **induction that presupposes termination: not applicable.** The transport
   induction is over a finite offset window and uses no orbit termination.
3. **probabilistic or averaging heuristics presented as proofs: not
   applicable.** Every census and certificate is exact.
4. **circular use of a statement equivalent to Collatz: not applicable.**
   The package is local conductor algebra and makes no Collatz conclusion.
5. **exceptional sets dropped from density arguments: not applicable.** No
   density argument occurs.
6. **2-adic conjugacy misuse — true-for-the-shift is not true-for-the-integers:
   not applicable.** The claim concerns finite modular representatives only.
7. **finite verification (~2^71) cited as more than base-case coverage:
   refutation-failed.** The 1,580,062 census is expressly restricted to the
   seven pairs and the signed guarded multiplier family. No all-conductor
   inference is made.
8. **convergence of a relaxed or averaged system standing in for the actual orbit: not applicable.**
9. **Model-class transport instead of entailment: not applicable.** No
   axiom-system classification is used.
10. **Uniformity over an infinite family asserted from finitely many instances: refutation-failed.** The census ceiling is scoped to the seven
    pairs; the general transport and floor formulas have algebraic proofs
    independent of the finite table.
11. **Consequence sentences are claim surfaces: refuted-as-stated.** At
    \((A_p,K_p)=(5,3)\to(A,K)=(8,5)\), with
    \(D_p=5,D=13,\sigma=+1,T=3\), the admissible multiplier \(3\) gives
    \(z=[3D_p]_{13}=2\) at \(t=0\) and the tight lower bound
    \(\lceil(13+3)/2\rceil=8=y_0\). The optimized aggregate remains \(3\),
    but it binds at the interior offset \(t=1\), not at \(t=0\). Thus the
    page's “binding offset is always \(t=0\) on the plus sheet” consequence is
    false even though its zero-improvement count is true.
12. **Sequence quantifiers carry inventory bounds: refutation-failed.** The
    cap, pair list, sign list, offset guard, and multiplier guard are all
    explicit.
13. **Reproducibility notes are claims: refutation-failed for Lot A's own
    notes.** Fresh runs reproduced 68/68 aggregate checks, 1,580,062
    denominator candidates, the cap-32 36-cell beta census, 43 floor checks,
    and the seven phase/order certificates. Lot B's stale shared-tree note is
    adjudicated under Lot B.
14. **Verdict words spelled in full: refutation-failed.** This report uses
    `refuted-as-stated` and `refutation-failed` without abbreviations.
15. **Certified-bracket functions fail loudly: not applicable.** No
    step-capped numerical bracketing routine certifies a TRANSPORT2 statement.
16. **A harness leg with no failing input is decoration:
    refutation-failed.** Deleting the negative multiplier halves the seven
    counts to a total of 790,028, prints a named failure, and exits nonzero.

The neighbouring evidence-tests-its-own-clauses discipline bites: the author
census checked aggregate minima but did not check the claimed location of an
argmin. No orbit-ensemble statistics occur, so deduplication is not applicable.

### (c) Weakest steps re-derived

1. **Endpoint-binder rider.** For the first pair, the unmodified denominator
   \(z=D_p=5\) gives the baseline window values \(3\) at both \(t=0\) and
   \(t=1\). Multiplying by \(3\) is guard-admissible:
   \(3\cdot2^0<13\), and \(z=[15]_{13}=2\). It lifts the \(t=0\) bound from
   \(3\) to \(8\) but leaves the aggregate \(3\), now achieved at \(t=1\).
   This is an exact counterexample to the rider.
2. **Canonical transport.** Reducing the predecessor section modulo \(D_p\)
   and choosing the least nonzero residue makes
   \(1\le s_t<D_p\). Replacing the unreduced representative \(r\) by this
   residue gives a unique integer \(\lambda\) with
   \(s_t=r+\lambda D_p\). Multiplication by the unit \(2^t\), together with
   the displayed drift unit, preserves the section; taking the chosen
   representative on each sign sheet yields the asymmetric floors. The fresh
   generic box checked 604,108 guarded cells.
3. **Two-sheet floor.** On the plus sheet the smallest positive numerator at
   \(t=0\) is \(1\), so the least integral multiplier is
   \(\lceil(D+1)/D_p\rceil\). On the minus sheet the last offset subtracts
   \(2^T\), giving \(\lceil(D-2^T)/D_p\rceil\). Since \(D\) is odd and
   \(D_p\) is odd while the sheet numerators have the stated strict guard,
   equality \(F_\sigma D_p=D\) is impossible. Direct brute windows agreed at
   all fourteen cells.

### (d) Strongest attack

The strongest attack was to retain every candidate's **argmin set**, rather
than only its minimum value. It did not fail: it produced the exact
\((5,3)\to(8,5)\) counterexample above and refuted the package. Attempts to
break the 1,580,062 count, the zero aggregate-improvement result, transport
congruence, beta inventory, phase orders, or two-sheet formulas failed under
independent exact recomputation.

### (e) Dependency check

The live ledger records L261 at tier 2 and L146 at tier 1; their
certified-convergent and orientation-atom uses clear (e). L568 is tier 0.
Under the coordinate-only reading actually used here, \(D,D_p\), the signed
cosets, and rung names are well-defined notation and no unproved L568
exhaustivity is consumed, so (e) passes. Under the required dual reading, any
attempt to consume L568's conditional all-geometry inventory or transfer
theorem beyond coordinates fails (e) at its current tier. The target page
expressly disclaims that reading and expressly disclaims L580 as a premise.
There is no batch-internal dependency.

## Lot A — disjoint reproduction leg

- **Author route:** nested exponent enumeration independently at every offset,
  primewise phase certificates, and the aggregate minimum only.
- **Verifier route:** `memory/harness/lot_a/verify_transport.py` heap-generates
  and deduplicates the \(2,3\)-semigroup once, traverses offsets in reverse,
  retains argmins, uses a direct Cartesian beta census, and strips factors
  from the composite order directly.
- **Why disjoint:** a missed exponent bound or offset-reset error in the
  author's nested loops is not shared by the heap frontier/reverse scan; a
  prime-factor certificate error is not shared by composite order stripping.
- **Fresh result:** seven default PASS rows, 604,108 generic guarded cells,
  exact agreement on 1,580,062 census candidates, and
  `LOT_A_DISJOINT_PASS`. The negative-sign deletion mutant failed as required.

## Lot A — verdicts

- Transport, reconciliation, gcd redundancy, beta inventory, phase/order
  certificates, scoped census counts, zero aggregate improvement, and the
  two-sheet closed form: **refutation-failed** as individual fragments.
- Endpoint-binder consequence: **refuted-as-stated**.
- Candidate verdict on TRANSPORT2 as one filed package:
  **refuted-as-stated**. No tier action is asserted.

## Lot B claim DRIFT2 — (a)–(e)

### (a) Restatement in verifier notation

At a turn \(u+r=mv\), DRIFT2 asserts
\(\Delta=(m+1)A_p-R\) and therefore
\[
2^{-\Delta}\equiv
3^{-(m+1)K_p}2^R\pmod {D_p};
\]
at a straight step the corresponding power is
\(3^{-(n+1)K_p}\). A separate section shift transports
\(\beta\) to \(\beta'=\beta+S\), and combining it with the drift gives
\[
s_t=\left[
\sigma'3^{\beta+S}D_{pp}^{-1}2^t(\mathrm{drift})
\right]_{D_p}.
\]
The package says this was checked on all 718 guarded cells and, after repair,
that the separate turn equality is now an exit-determining check.

### (b) Audit-checklist verdicts, item by item

1. **"almost all" quietly upgraded to "all": refutation-failed.** All 718
   guarded cells and all three turns are explicitly covered.
2. **induction that presupposes termination: not applicable.**
3. **probabilistic or averaging heuristics presented as proofs: not
   applicable.**
4. **circular use of a statement equivalent to Collatz: not applicable.**
5. **exceptional sets dropped from density arguments: not applicable.**
6. **2-adic conjugacy misuse — true-for-the-shift is not true-for-the-integers:
   not applicable.** Only finite unit congruences are used.
7. **finite verification (~2^71) cited as more than base-case coverage:
   refutation-failed.** The 718-cell statement is exactly the advertised
   finite guarded inventory, while the displayed congruences are algebraic.
8. **convergence of a relaxed or averaged system standing in for the actual orbit: not applicable.**
9. **Model-class transport instead of entailment: not applicable.**
10. **Uniformity over an infinite family asserted from finitely many instances: refutation-failed.** The cell coverage and general congruence
    are distinguished.
11. **Consequence sentences are claim surfaces: refutation-failed.** The
    corrected \(m+1\), straight analogue, beta shift, and combined formula
    survived direct re-derivation.
12. **Sequence quantifiers carry inventory bounds: refutation-failed.** The
    guarded-cell inventory and three turns are named.
13. **Reproducibility notes are claims: refuted-as-stated.** The pinned
    evidence index says `three_twist.py` has “4 named checks” at lines 96–102.
    The repaired pinned script makes five calls and the fresh run printed five
    PASS rows — N2(i), new N2(i-b), N2(ii), N2(iii), N2(iv) — followed by
    `CHECKS=5 FAILURES=0`. The repair added the separate check without updating
    the claimed count.
14. **Verdict words spelled in full: refutation-failed.** Full words are used
    here.
15. **Certified-bracket functions fail loudly: not applicable.**
16. **A harness leg with no failing input is decoration:
    refutation-failed.** Replacing \(m+1\) by \(m\) makes both the separate
    display and combined carry checks fail and exits nonzero.

The evidence-tests-its-own-clauses discipline is satisfied for the repaired
equality itself, but the evidence index's count was not repaired. No ensemble
statistics occur.

### (c) Weakest steps re-derived

1. **Turn exponent.** From
   \(\Delta=(m+1)A_p-R\),
   \[
   2^{-\Delta}=2^R(2^{A_p})^{-(m+1)}
   \equiv2^R3^{-(m+1)K_p}\pmod {D_p},
   \]
   using \(2^{A_p}\equiv3^{K_p}\pmod {D_p}\). The old exponent \(m\)
   omits one full conductor power and is false at all three turn witnesses.
2. **Straight exponent.** The same calculation with
   \(\Delta=(n+1)A_p\) gives
   \(2^{-\Delta}\equiv3^{-(n+1)K_p}\). No erased period is needed.
3. **Beta and carry.** Transport through \(S\) additional 3-powers changes
   the section factor from \(3^\beta\) to \(3^{\beta+S}\). Multiplying the
   transported section unit, \(D_{pp}^{-1}\), \(2^t\), and the just-derived
   drift, then reducing to the canonical nonzero residue, yields the displayed
   carry. Denominator-cleared comparison agreed at 718 beta-zero and 2,740
   general-beta stress cells.

### (d) Strongest attack

The strongest mathematical attack was to clear every negative \(2\)- and
\(3\)-power and compare the resulting integers, avoiding the script's modular
inverse expression. It failed to refute the repaired mathematics; the
\(m+1\) exponent was necessary and sufficient. The separate reproduction-note
attack did not fail: it found the exact four-versus-five mismatch and therefore
refuted the filed package.

### (e) Dependency check

L261 is live tier 2 and L146 live tier 1. L568 is live tier 0. As for Lot A,
the elementary determinant/conductor coordinates are definitional, so the
coordinate-only reading passes (e); a reading that consumes L568's unproved
inventory/exhaustivity would fail (e). The page disclaims the latter and L580.
DRIFT2 does not consume TRANSPORT2 as a batch premise; their shared page and
notation do not create a dependency.

## Lot B — disjoint reproduction leg

- **Author route:** direct evaluation of modular inverse powers and a
  separately coded combined carry.
- **Verifier route:** `memory/harness/lot_b/verify_drift.py` classifies straight
  and turn modes from determinant relations, generates \(2^k\) by repeated
  doubling, and clears all negative \(2/3\)-powers before equality comparison.
- **Why disjoint:** inverse-direction, exponent-sign, or modular-inversion bugs
  in the author expression do not survive integer denominator clearing.
- **Fresh result:** modes and drifts, three turn displays, 718 beta-zero cells,
  and 2,740 general-beta cells passed; terminal `LOT_B_DISJOINT_PASS`. The old
  \(m\)-power mutation failed two named legs and exited nonzero.

## Lot B — verdicts

- Corrected turn/straight displays, separate beta transport, and combined carry:
  **refutation-failed** as mathematical fragments.
- Claimed `three_twist.py` check count: **refuted-as-stated**.
- Candidate verdict on DRIFT2 as one filed package:
  **refuted-as-stated**. No tier action is asserted.

## Lot C claim FLOOR2 — (a)–(e)

### (a) Restatement in verifier notation

FLOOR2 identifies the Bernstein parity series simultaneously as a convergent
\(2\)-adic cylinder limit and, when FLOOR holds, a convergent real series. It
asserts the Archimedean consequence, an L683-conditional Abel–Dini ceiling,
an exact aperiodic critical pair \(w_1,w_2\), finite-change washout and the
two stated rung censuses, and an F-TIF equivalence conditional on L601/L683.
Its repaired obstruction is deliberately narrower: natural partial sums have
denominator \(3^{p+1}\) and poor natural tails, and each fixed level has one
cylinder per integer target, but neither fact excludes general auxiliary
approximants or coherent infinite chains. The sparse \(110/101\) word,
\[
B=5+\frac29\sum_{j\ge1}(8/9)^{M_j},
\quad M_1=1,\quad M_{j+1}=100(j+1)M_j,
\]
is asserted to have rational approximants of exact denominator
\(q_j=9^{M_j+1}\) with
\(0<B-r_j<q_j^{-j}\), making \(B\) irrational and Liouville; no H1 claim is
made for that witness.

### (b) Audit-checklist verdicts, item by item

1. **"almost all" quietly upgraded to "all": refutation-failed.** Universal
   statements have direct algebraic proofs; the two enumerated rung counts
   remain explicitly two rungs.
2. **induction that presupposes termination: not applicable.**
3. **probabilistic or averaging heuristics presented as proofs: not
   applicable.** The “uniform” census is a bijection/counting identity.
4. **circular use of a statement equivalent to Collatz: refutation-failed.**
   F-TIF is called an equivalence, never a reduction or proof, and is
   conditional on the named L601/L683 interfaces.
5. **exceptional sets dropped from density arguments: not applicable.**
6. **2-adic conjugacy misuse — true-for-the-shift is not true-for-the-integers:
   refutation-failed.** VII′ is only a levelwise prefix-multiplicity statement
   and expressly does not infer an integer target or rule out a coherent
   infinite H1 chain.
7. **finite verification (~2^71) cited as more than base-case coverage:
   refutation-failed.** Infinite claims are proved symbolically; the exact
   \(2^8\) and \(2^{19}\) censuses are stated at those rungs.
8. **convergence of a relaxed or averaged system standing in for the actual orbit: refutation-failed.** Real-series convergence is a word condition;
   the step to an actual hypothetical divergent orbit is fenced through L683.
9. **Model-class transport instead of entailment: not applicable.**
10. **Uniformity over an infinite family asserted from finitely many instances: refutation-failed.** The critical pair's all-\(i\) brackets and
    the Liouville all-\(j\) estimate have quantified algebraic derivations;
    finite script ranges are corroboration.
11. **Consequence sentences are claim surfaces: refutation-failed.** The
    repaired obituary closes only natural partial sums and levelwise counts,
    declares general approximation quality open, and labels the grammar steer
    prose judgment.
12. **Sequence quantifiers carry inventory bounds: refutation-failed.** Natural
    partial sums, auxiliary periodic-tail approximants, prefix levels, two
    censused rungs, and the H1-conditioned class are not conflated.
13. **Reproducibility notes are claims: refuted-as-stated.** The pinned target
    page says, without an environment qualification, “Full run under ten
    seconds” at line 419, and the pinned aggregate driver says “well under a
    minute” at line 36. The mandated frozen-byte rerun printed the advertised
    218/285/38/11/12/6 PASS counts and `RESULT PASS`, but `/usr/bin/time -p`
    printed `real 171.56`, `user 145.41`, `sys 0.47` in this verifier
    environment. The count/coverage notes are correct; both filed runtime
    notes fail their stated bounds.
14. **Verdict words spelled in full: refutation-failed.**
15. **Certified-bracket functions fail loudly: refutation-failed.** Exact
    floor-log routines assert both adjacent power inequalities and raise when
    no bracket is found; no cap artifact is returned.
16. **A harness leg with no failing input is decoration:
    refutation-failed.** Omitting the negative conductor sheet halves the
    \((19,12)\) sheet to 1,705 residues and 124,982 prefixes, prints failure,
    and exits nonzero.

The evidence-tests-its-own-clauses discipline caught the runtime note but found
the repaired scopes covered. No orbit-ensemble significance claim occurs.

### (c) Weakest steps re-derived

1. **Critical pair.** The defining floor for \(G_i\) gives
   \[
   ((i+2)/2)^c\le R_i<2((i+2)/2)^c.
   \]
   A run contributes
   \(R_i^{-1}\sum_{q<d_i}(2/3)^q\in[R_i^{-1},3R_i^{-1})\).
   Hence the series has the same convergence classification as
   \(\sum(i+2)^{-c}\): divergent at \(c=1\), convergent at \(c=2\).
   Exact growth inequalities also give \(1\le g_i\le d_i\), decreasing anchor
   scores, and growing clearance, subject to the named H1 interface.
2. **Natural denominators and sparse witness.** In the \(p\)-th natural sum,
   the numerator over \(3^{p+1}\) is congruent to \(2^{e_p}\not\equiv0\pmod3\);
   its denominator is exactly \(3^{p+1}\). For the sparse periodic-tail
   approximant, the newest correction contributes
   \(2\cdot8^{M_j}\), also prime to 3, at denominator \(9^{M_j+1}\).
   Thus \(q_j\) is exact.
3. **All-\(j\) Liouville bound.** The tail is at most
   \(2(8/9)^{M_{j+1}}\). Using \(2(8/9)^6<1\), \(9<2^4\), and
   \(\lfloor M_{j+1}/6\rfloor\ge16(j+1)M_j\), a sufficient binary exponent is
   \[
   1-(12j+16)M_j+4j.
   \]
   It decreases in \(M_j\ge1\) and at \(M_j=1\) is \(-15-8j<0\). Hence the
   bound holds for every \(j\). If \(B=a/b\) were rational, distinct
   \(r_j\) would satisfy \(|B-r_j|\ge1/(bq_j)\), contradicting
   \(q_j^{-j}\) for large \(j\); therefore \(B\) is irrational and Liouville.

### (d) Strongest attack

The strongest mathematical attack tried to falsify the sparse witness by
checking its sign, exact reduction, tail domination, and the all-\(j\)
exponent. It failed for the derivation above. Analytic quotient/remainder
counts also reproduced both rung censuses without generating any word. The
reproduction attack did not fail: the full author driver took 171.56 seconds,
so the unqualified under-ten-seconds sentence refutes the package as filed.

### (e) Dependency check

The live ledger has L683 at tier 1, L577 at tier 1, L600 at tier 0, and L601
at tier 0. The elementary Bernstein regrouping was independently derived, so
the credited classical interface need not be consumed as an unverified
black box. The Abel–Dini ceiling consumes L683 and clears (e). F-TIF is
explicitly **conditional** on L601 and L683; H1, finite-change weld, and
levelwise-cylinder statements keep the L577/tape-weld/L600 interfaces as
named conditions rather than silently consuming a tier-0 premise as tier 1.
Under an unconditional reading with L601 or L600 assumed proved, (e) would
fail; that reading is expressly disclaimed. L527 is an open target/context,
not a premise. There is no batch-internal dependency.

## Lot C — disjoint reproduction leg

- **Author route:** enumerate all parity prefixes forward, all seeds backward,
  and compare the two \(2^A\)-element lists.
- **Verifier route:** `memory/harness/lot_c/verify_floor.py` enumerates neither
  list. It calculates the number of \(x\in[0,2^A)\) in each class \(r\bmod D\)
  as \(1+\lfloor(2^A-1-r)/D\rfloor\), then sums those multiplicities over the
  signed sheet.
- **Why disjoint:** parity recursion, seed iteration, inverse-residue, or
  bijection-enumeration bugs cannot occur in a closed interval-count formula.
- **Fresh result:** residue profiles \(9\times20+4\times19\) and
  \(2119\times74+5034\times73\), sheet counts 236 and 249,944, direct sparse
  block identity through 500 blocks, exact \(j=1,2\) cross-bounds, 256 symbolic
  margins, and natural-partial invariants through \(p=518\); 270 PASS rows,
  `LOT_C_DISJOINT_PASS`. The one-sheet mutation failed.

## Lot C — verdicts

- Classical/Archimedean interface, conditional Abel–Dini bound, critical pair,
  washout and two censuses, conditional F-TIF, repaired VII/VII′ scopes, and
  sparse Liouville witness: **refutation-failed** as mathematical fragments.
- Unqualified under-ten-seconds / under-one-minute reproducibility sentences:
  **refuted-as-stated**.
- Candidate verdict on FLOOR2 as one filed package:
  **refuted-as-stated**. No tier action is asserted.

## Lot D claim ALET — (a)–(e)

### (a) Restatement in verifier notation

For every finite parity prefix, let \(R_N\in[0,2^N)\) be its unique realizing
residue and
\[
a_N=\frac{3^{O_N}R_N+C_N}{2^N}=T^N(R_N).
\]
ALET asserts \(0\le a_N<3^{O_N}\), hence \(a_N\) is always the low canonical
representative. It gives an exact dictionary from anchor carry/residue
coordinates to the tape residue, uses it to confine the anchor high branch to
one boundary, and proves that boundary forces
\(2\cdot3^{d_{N-1}-1}\mid g_{N-1}\). Since the cited transfer-page scope has
odd \(g_{N-1}\), Corollary 5 empties that branch within that scope. Finally,
the newly exposed binary digit is
\[
\operatorname{bit}_N(\nu(w))=(a_N+\omega_N)\bmod2,
\]
so, conditional on L601's TIF* interface, the moving-modulus demand is
\(a_N\not\equiv\omega_N\pmod2\) infinitely often.

### (b) Audit-checklist verdicts, item by item

1. **"almost all" quietly upgraded to "all": refutation-failed.** Theorem 1
   has a direct induction for every prefix; Corollary 5 is explicitly limited
   to the cited page's scope.
2. **induction that presupposes termination: refutation-failed.** Theorem 1
   inducts on finite prefix length and never assumes an orbit terminates.
3. **probabilistic or averaging heuristics presented as proofs: not
   applicable.**
4. **circular use of a statement equivalent to Collatz: refutation-failed.**
   The TIF* line is a conditional restatement and the page expressly proves no
   exclusion.
5. **exceptional sets dropped from density arguments: not applicable.**
6. **2-adic conjugacy misuse — true-for-the-shift is not true-for-the-integers:
   refutation-failed.** Theorem D is a finite compatible-residue identity; the
   only infinite-integer consequence is explicitly conditional on L601.
7. **finite verification (~2^71) cited as more than base-case coverage:
   refutation-failed.** The finite census is evidence and counterexample data;
   the universal theorems have written algebraic proofs.
8. **convergence of a relaxed or averaged system standing in for the actual orbit: not applicable.**
9. **Model-class transport instead of entailment: not applicable.**
10. **Uniformity over an infinite family asserted from finitely many instances: refutation-failed.** The all-word and all-stage implications are
    proved; finite ranges are not their warrant.
11. **Consequence sentences are claim surfaces: refutation-failed.** The
    one-sided dichotomy, boundary necessity, non-converse, scope-fenced
    Corollary 5, and digit corollary all survived attack at their stated
    strengths.
12. **Sequence quantifiers carry inventory bounds: refutation-failed.**
    Prefix length, anchor stage, preceding run/gap, and “infinitely many \(N\)”
    inventories are explicit.
13. **Reproducibility notes are claims: refutation-failed.** The fresh author
    run printed 17 PASS rows and the exact close
    `words=8190 stage_cases=54486 boundary=4974`; its `results.json` was
    byte-identical to the pinned file.
14. **Verdict words spelled in full: refutation-failed.**
15. **Certified-bracket functions fail loudly: not applicable.**
16. **A harness leg with no failing input is decoration:
    refutation-failed.** Deleting \(\omega_N\) from the digit formula creates
    255 failures by length 8 and exits nonzero.

The evidence-tests-its-own-clauses check found a firing mutation for every
driver leg. No ensemble statistics occur.

### (c) Weakest steps re-derived

1. **All-low induction.** The two lifts of \(R_N\) have endpoints \(a_N\) and
   \(a_N+A_N\). Since \(A_N\) is odd, exactly one has parity \(\omega_N\); call
   it \(e_N\), so \(0\le e_N<2A_N\). If \(\omega_N=0\), the next endpoint is
   \(e_N/2<A_N=A_{N+1}\). If \(\omega_N=1\), then
   \(e_N\le2A_N-1\) and
   \((3e_N+1)/2\le3A_N-1<A_{N+1}\). This uses only finite-prefix parity,
   not termination.
2. **Boundary law.** For deficit \(\delta=A-a\), a one-letter high lift maps
   it to \((3\delta-1)/2\), while a low lift maps it to
   \((3A+3\delta-1)/2\). Thus final deficit one propagates uniquely backward
   as deficit one through the whole one-run. Reversing the preceding zero-run
   and using the block-exit residue \(-1\bmod3^d\) gives
   \(2^g\equiv1\bmod3^d\). L582(ii)'s order
   \(2\cdot3^{d-1}\) divides \(g\), so \(g\) is even.
3. **Moving-modulus digit.** The lift is high exactly when \(a_N\) and
   \(\omega_N\) have opposite parity, because adding odd \(A_N\) flips endpoint
   parity. The lift indicator is also
   \((R_{N+1}-R_N)/2^N\), the \(N\)-th digit of the compatible 2-adic residue.
   Hence it equals \((a_N+\omega_N)\bmod2\).

### (d) Strongest attack

The strongest attack targeted the boundary proof's backward propagation:
if either endpoint lift admitted output deficit one from another input, the
order conclusion would collapse. Solving the two exact affine equations shows
the low case is impossible and the high case forces \(\delta=1\), so the
attack failed. A broader endpoint-state sweep checked 262,142 prefix
extensions and 173,766 anchor stage-cases, including 15,954 boundaries and
20,541 divisible non-boundaries; no counterexample appeared. This computation
is corroboration, not the universal proof.

### (e) Dependency check

The live ledger records L260 at tier 2, L582 at tier 1, and L577 at tier 1.
They clear the parity-vector uniqueness, primitive-root, and block-exit uses.
The anchor dictionary and Corollary 5 are statements **inside the cited
tier-0 transfer-page setting/scope**; that interface is retained as an
explicit condition, not silently consumed as an independently proved premise.
The final TIF* consequence is explicitly conditional on L601, live tier 0.
Under an unconditional reading of either tier-0 interface, (e) would fail;
the package does not take that reading. L529 is only the open shell/context.
There is no batch-internal dependency.

## Lot D — disjoint reproduction leg

- **Author route:** for every word, test both candidate seed lifts by replaying
  the shortcut orbit and select the one realizing the word.
- **Verifier route:** `memory/harness/lot_d/verify_endpoint.py` propagates a
  shared state graph \((N,A_N,C_N,R_N,a_N)\) once per prefix and chooses the
  lift directly from endpoint parity; anchor words are then generated from
  that state machine.
- **Why disjoint:** repeated-orbit parity, candidate-lift, and duplicated-prefix
  bugs in the author search are absent from the endpoint automaton; conversely,
  the author does not assume the endpoint transition used by the verifier.
- **Fresh result:** 262,142 prefix extensions through length 17, 173,766 anchor
  stage-cases, 15,954 boundaries, 36,495 divisibility cases, and 20,541 false
  converses; six PASS rows and `LOT_D_DISJOINT_PASS`. The dropped-letter
  mutation failed.

## Lot D — verdicts

- Theorem 1 and its low-branch consequence, dictionary and endpoint ceiling,
  boundary law, scope-fenced Corollary 5, Theorem D, and digit formula:
  **refutation-failed** at their stated unconditional/conditional scopes.
- Candidate verdict on ALET as one filed package: **refutation-failed**.
  This is only a verifier candidate verdict; no tier action is asserted.

## Attacks that failed

- Recomputed both TRANSPORT2 sheet floors from interval brackets and tried all
  fourteen cells; the formulas and \(F_\sigma D_p\ne D\) survived.
- Recomputed all 1,580,062 denominator candidates by a semigroup heap; the
  counts and zero aggregate improvements survived, although retaining argmins
  exposed Lot A's false endpoint consequence.
- Replaced DRIFT2's inverse-power evaluation with denominator clearing; all
  corrected displays and 718 carries survived, while the old \(m\) exponent
  failed.
- Tried to invalidate FLOOR2's critical pair at gap positivity, pd-score,
  clearance, and \(p\)-series comparisons; the exact inequalities survived.
- Tried to invalidate the sparse witness through sign, block indexing, reduced
  denominators, geometric tail domination, irrationality, and the all-\(j\)
  exponent; all survived.
- Replaced both FLOOR2 prefix enumerations by closed residue multiplicities;
  the 236 and 249,944 counts survived.
- Tried to falsify ALET at all-zero/all-one words, the modulus-one boundary,
  run boundaries, large order gaps, the converse direction, and moving
  conductors. The universal algebra survived, and the known converse witness
  was reproduced.

## Verdict summary

| lot | claim | candidate package verdict | exact finding |
|---|---|---|---|
| A | TRANSPORT2 | **refuted-as-stated** | optimized plus-sheet denominator bound can bind at interior \(t=1\), contradicting “always endpoint \(t=0\)” |
| B | DRIFT2 | **refuted-as-stated** | evidence index claims four `three_twist.py` checks; repaired script executes five |
| C | FLOOR2 | **refuted-as-stated** | unqualified under-ten-seconds and under-one-minute notes took 171.56 seconds in the mandated frozen-byte verifier run |
| D | ALET | **refutation-failed** | strongest algebraic and disjoint computational attacks found no error at the filed scopes |

The strongest verified mathematical finding is Lot A's explicit finite
counterexample to a load-bearing consequence sentence. Lots B and C fall as
filed on reproducibility-note claims while their mathematical cores survived.
Lot D survived whole. These are candidate verdicts for the commissioner and
root countersigner; this verifier neither promotes nor demotes any tier.
