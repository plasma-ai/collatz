---
name: report
desc: Adversarial verification report for the frozen L610--L613 supply package.
tags: []
sources: []
created: 2026-07-30T14:10:33Z
updated: 2026-07-30T16:33:02Z
---

# report

This page is maintained as an exact mirror of `REPORT.md` in the node seed.
The verdict-bearing content is copied below so the memory wiki and the
mandated root report remain independently readable.

## Header

- **Verify vehicle:** `main.collatz.g1.verify_supply_package`.
- **Judged branch:** `main.collatz.g1`.
- **Frozen commit:** `837cce4d04f7ea8f7e5a7578a0c5de1de2d27382`.
- **L610 claim page:** `math/g1_tower/L610_two_run_hop_ceiling/_index.md`
  at the frozen commit. There is no L610 `_proof.md`; the proof is carried in
  the statement field and card prose.
- **L610 code tree:** `math/g1_tower/L610_two_run_hop_ceiling/evidence/`
  at the frozen commit, including `_index.md`, `main.py`,
  `two_run_sweep.py`, and `resolve_recheck.py`.
- **L611 claim page:**
  `math/g1_tower/L611_ess_uniform_count_import_row/_index.md` at the
  frozen commit. There is no L611 `_proof.md`; the statement and all proof,
  source-audit, scope, and provenance notes are carried by the claim page.
- **L611 code tree:**
  `math/g1_tower/L611_ess_uniform_count_import_row/evidence/` at the frozen
  commit, including `_index.md`, `main.py`, `results.json`, and
  `assets/SHA256SUMS`.
- **L611 primary-source tree:**
  `math/library/diophantine/s_unit/_index.md` and
  `math/library/diophantine/s_unit/evertse_schlickewei_schmidt_2002_linear_equations_multiplicative_group.pdf`
  at the frozen commit. The Evertse 2004 carrier and Evertse--Győry 1988
  manifest rows are reference pins, not shelved corpus files. Digest-matching
  copies retrieved for this audit remained under this vehicle's `tmp/`.

- **L612 claim and proof pages:**
  `math/g1_tower/L612_low_low_hop_census/_index.md` and
  `math/g1_tower/L612_low_low_hop_census/_proof.md` at the frozen commit.
- **L612 code tree:**
  `math/g1_tower/L612_low_low_hop_census/evidence/` at the frozen commit,
  including `_index.md`, `main.py`, and `results.json`.
- **L612 dependency pages read at the pin:**
  `math/wall/foundations/L29_divergence_dichotomy/`,
  `math/g1_tower/L379_break_rewrite_dissolved/`,
  `math/g1_tower/L580_bounded_bank_sunit_exclusion/`, and
  `math/g1_tower/L611_ess_uniform_count_import_row/`, including the claim and
  proof pages present in those trees.
- **L613 claim and proof pages:**
  `math/g1_tower/L613_pair_uniform_census_rate/_index.md` and
  `math/g1_tower/L613_pair_uniform_census_rate/_proof.md` at the frozen
  commit.
- **L613 code tree:**
  `math/g1_tower/L613_pair_uniform_census_rate/evidence/` at the frozen
  commit, including `_index.md`, `main.py`, and `results.json`.
- **L613 dependency pages read at the pin:**
  `math/wall/foundations/L29_divergence_dichotomy/`,
  `math/g1_tower/L379_break_rewrite_dissolved/`,
  `math/g1_tower/L580_bounded_bank_sunit_exclusion/`,
  `math/g1_tower/L611_ess_uniform_count_import_row/`, and
  `math/g1_tower/L612_low_low_hop_census/`, including every claim and proof
  page present in those trees.

- **Imported-card read:** `math/g1_tower/L591_linear_forms_import_row/_index.md`
  and its `evidence/_index.md` at the frozen commit, specifically repaired
  clauses (A.4), (C.2), and (C.3).
- **Ledger reads:** `math/lemmas.md` at the frozen commit and the committed
  `main.collatz.g1:math/lemmas.md` at verdict filing.
- **L610 independent harness:**
  `.fractal/main.collatz.g1.verify_supply_package/harness/verify_l610.py`,
  with commands and arithmetic discipline in
  `.fractal/main.collatz.g1.verify_supply_package/harness/README.md`.
- **L611 independent harness:**
  `.fractal/main.collatz.g1.verify_supply_package/harness/verify_l611.py`,
  with exact reruns, named failing inputs, and disjointness in the same
  `harness/README.md`.
- **L612 independent harness:**
  `.fractal/main.collatz.g1.verify_supply_package/harness/verify_l612.py`,
  with exact reruns, four named failing inputs, exact-arithmetic discipline,
  and structural disjointness in the same `harness/README.md`.
- **L613 independent harness:**
  `.fractal/main.collatz.g1.verify_supply_package/harness/verify_l613.py`,
  with exact reruns, six named failing inputs, exact-arithmetic discipline,
  explicit infinite fresh-symbol extensions, and structural disjointness in
  the same `harness/README.md`.
- **Preserved logs:** `.fractal/main.collatz.g1.verify_supply_package/harness/logs/`.
  The 11-file frozen listing is `frozen_listing.txt`; the three author runs
  are `author_main.txt`, `author_two_run_sweep.txt`, and
  `author_resolve_recheck.txt`; the independent green and mutation-red logs
  are named `independent_leg_*`. L611's source audit is
  `l611_source_fidelity.txt`; its author reruns are `author_l611_main.txt` and
  `author_l611_main_all_frozen.txt`, with the pinned-output comparison in
  `author_l611_json_cmp.txt`; its independent outputs are
  `independent_l611_green.txt` and the three `independent_l611_*_red.txt`
  files. L612's archive listings are `frozen_listing_l612.txt` and
  `frozen_l612_dependency_listing.txt`; its author output is
  `author_l612_main.txt`; its independent outputs are
  `independent_l612_green.txt` and the four
  `independent_l612_<mutation>.txt` files; its exact density-scale
  refutation is `l612_density_scale_finding.txt`. L613's archive listings
  are `frozen_listing_l613.txt` and
  `frozen_l613_dependency_listing.txt`; its author output and byte comparison
  are `author_l613_main.txt` and `author_l613_json_cmp.txt`; its independent
  outputs are `independent_l613_green.txt` and the six
  `independent_l613_<break>.txt` files. Its finding records are
  `l613_check_count_finding.txt`, `l613_eulerian_scope_finding.txt`,
  `l613_vertical_check_decoration.txt`,
  `l613_exactness_note_finding.txt`, and
  `l613_even_threshold_finding.txt`.

The filed subjects are the complete pinned L610, L611, L612, and L613
`statement:` fields, all notes on the pinned cards, their evidence notes, and
every `_proof.md` present (L612 and L613 have one; L610 and L611 do not).

## Independence

The L610, L611, L612, and L613 filing-time command outputs are preserved
respectively
in `harness/logs/filing_isolation.txt`,
`harness/logs/filing_isolation_l611.txt`, and
`harness/logs/filing_isolation_l612.txt`, and
`harness/logs/filing_isolation_l613.txt`.

1. **Committed-clean isolation.** L613's final
   `git status --short --branch` printed only this authorized seed's report,
   harness/log, README, and plan changes; no path outside
   `.fractal/main.collatz.g1.verify_supply_package/` was modified.
   `git log --merges main.collatz.g1..HEAD --oneline` printed no commit. Thus
   the committed project baseline is clean, the in-progress writes are
   seed-confined, and the branch contains no merge commit.
2. **Unmoved merge-base.** Both the initial and filing-time
   `git merge-base HEAD main.collatz.g1` are
   `4baa7f02ed7c86a9e66dea1b93b5f1f499e5e4d9`. At L611 filing, `HEAD` was the
   prior L610 report commit
   `6745f4ee6abf07d8bb302e314256cf758957002a`; the parent tip read for the
   dependency filing was `cb89e6c3f02b6c8ac7b224321f5bde607701fdcc`.
   At L612 filing, `HEAD` was the prior L611 report commit
   `14d23049655569aaf41e91195e9f6fd0b4c3aa7e`, and the parent tip was still
   `cb89e6c3f02b6c8ac7b224321f5bde607701fdcc`. At L613 filing, `HEAD` was
   the prior L612 report commit
   `ce179cf4a9ca5cfa2fa29e4cc0d0b08c16d73db2`; the merge base and parent
   tip were unchanged.
3. **Resolving pin.** `git cat-file -e
   837cce4d04f7ea8f7e5a7578a0c5de1de2d27382^{commit}` succeeded.
4. **Archived artifact.** L610 used a fresh `git archive` of its claim tree,
   repaired L591 tree, and ledger. L611 used a separate fresh `git archive` of
   its five-file claim/evidence tree, the pinned ESS PDF, the library index,
   and the ledger. L612 used a fresh archive of its claim/proof/evidence tree
   and ledger, plus a separate pinned archive of L29, L379, L580, and L611 for
   the premise audit. L613 used a fresh archive of its claim/proof/evidence
   tree and ledger, plus a separate pinned archive of L29, L379, L580, L611,
   and L612 for the premise audit. The sorted listings are preserved in
   `frozen_listing.txt`, `filing_isolation_l611.txt`,
   `frozen_listing_l612.txt`, and
   `frozen_l612_dependency_listing.txt`, `frozen_listing_l613.txt`, and
   `frozen_l613_dependency_listing.txt`. Every judged corpus byte was read
   from an archive of the frozen pin, never from a claim working tree.

After the L613 verdict was filed, the final gate detected a parent advance
from `cb89e6c3f02b6c8ac7b224321f5bde607701fdcc` to
`0cf09ed5a783f1c286abeb5065dd58ad2fa94b2d`.  The corresponding merge-base
advanced from `4baa7f02ed7c86a9e66dea1b93b5f1f499e5e4d9` to this vehicle's unchanged
HEAD `ce179cf4a9ca5cfa2fa29e4cc0d0b08c16d73db2`.  Direct ancestry and graph
checks show that parent merge `acebacb8` integrated this vehicle's already
committed L610--L612 iterations outward; `HEAD` is now an ancestor of the
parent, no parent commit entered this worktree, there is no `MERGE_HEAD`, and
the frozen pin still resolves.  This is exactly the standing pre-adjudicated
outward-integration case, so it creates no hold and does not retroactively
change the filing-time dependency read.  The printed proof is
`harness/logs/post_filing_parent_integration_l613.txt`.

`fractal radio subs --json` printed `[]`. No subscription was created.
Passive inbox listings showed UUIDs `9D82A4D4`, `2CA15BF1`, and
`B47D6761`, all from the commissioning parent (`9D82A4D4` and `2CA15BF1`
at priority 7, `B47D6761` at priority 5). None had a
KILL/STOP subject, so no body was opened. No agent was spawned and no upstream
branch was merged, pulled, rebased, or checked out.

## L610 (a) Restatement

For a plus-lane L379 anchor hop
\[
x=2^d m-1\longmapsto x'=2^{d'}m'-1,\qquad
g=v_2(3^dm-1),\quad A=d'+g,
\]
L610 first asserts the exact identity
\[
m'2^A=3^dm+(2^g-1),
\]
its positive logarithmic form, and the exact binary concatenation
\[
3^dm=[\operatorname{bits}(m'-1)]\,[1^{d'}]\,[0^{g-1}]\,[1].
\]
It then combines repaired L591(A.4) on the unequal reduced-ratio face,
L328 on the equal face, and repaired L591(C.2)/(C.3) on the independent
and power-of-three carry faces to obtain \(d\log 3<R_M(d)\).

For \(m,m'\le M\), the claimed consequences are:

- the unrestricted displayed ceiling
  \[
  d\le\Psi_0(M)=
  \left\lfloor4c_M(11+\log\lambda_M+\log c_M)^2\right\rfloor,
  \quad
  c_M=\frac{2\lambda_M(A_2\log2+K)}{\log3};
  \]
- for \(M\le10^{100}\), the sharper
  \(d\le9.4\cdot10^{13}\lambda_M\);
- monotone envelope refinement from \(\Psi_0\);
- on a divergent positive shortcut orbit, at most
  \(\lceil M/2\rceil\Psi_0(M)\) such hops ever occur and their source
  anchors are below \(2^{\Psi_0(M)}M\).

The card also proves the precise charter-to-shortcut subsequence,
unboundedness, distinctness, and escape bridge used in that count. For a hop
with \(m'\le M'\) and \(m\ne m'\), it asserts the general source floor (5.2)
and, for \(d\le10^{100}\), the first-power-log floor
\[
\log m\ge
\frac{d}{2.4\cdot10^{12}\log(6ed)}-\log\max(M',2)-1.
\]
It explicitly denies any recurrence time, frequency law, or low-landing
onset.

The accompanying card/evidence notes additionally claim that all three
author programs reproduce the stated counts and that their interval
comparisons certify the displayed envelope/fixpoint constants. They record
the former sign-reversed logarithmic display as false and the former
\(7.5\cdot10^{13}\) calibration as not closed by this envelope, while making
no claim that the latter certificate is an actual Collatz-hop
counterexample.

## L610 (b) Checklist

- **"almost all" quietly upgraded to "all": cleared.** The universal hop
  clauses follow from imported uniform inequalities and monotone envelopes,
  not from the finite sweeps. The finite refinement sentence is expressly
  limited to tested conductors.
- **induction that presupposes termination: cleared.** The C-to-T induction
  is for each finite \(k\); it neither assumes orbit termination nor assumes
  Collatz. The independent raw-state walk separately checked the indexing.
- **probabilistic or averaging heuristics presented as proofs:
  not-applicable.** No probabilistic or averaging step occurs.
- **circular use of a statement equivalent to Collatz: cleared.** L29's
  elementary bounded/eventually-periodic dichotomy, L379's exact hop
  identity, and the cited Diophantine inequalities are not the conjecture.
- **exceptional sets dropped from density arguments: not-applicable.** The
  card makes an integer count, not a density inference; unequal/equal reduced
  ratios and independent/power-of-three sources are all retained.
- **2-adic conjugacy misuse — true-for-the-shift is not
  true-for-the-integers: not-applicable.** Every valuation is taken on an
  explicit positive integer, and the map transfer is computed directly.
- **finite verification (~2^71) cited as more than base-case coverage:
  cleared.** The finite orbit battery is described as a falsifier/control.
  Uniformity comes from the analytic endpoint and derivative arguments.
- **convergence of a relaxed or averaged system standing in for the actual
  orbit: not-applicable.** The orbit leg advances the actual shortcut map.
- **Model-class transport instead of entailment: not-applicable.** No
  axiom-system or certificate-class extension is classified.
- **Uniformity over an infinite family asserted from finitely many
  instances: cleared for the mathematics.** Leg A re-certified the
  \(M\)-uniform endpoint split and slope at \(9.4\cdot10^{13}\), and the
  endpoint/derivative proof for the \(d\)-uniform epsilon bound. No sampled
  conductor carries either quantifier.
- **Consequence sentences are claim surfaces: cleared for the mathematical
  consequences.** The bit-run count, (4.1), (4.2), the C-to-T clauses, and
  the two floors were attacked separately. The scope sentences do not
  upgrade the result to recurrence or frequency.
- **Sequence quantifiers carry inventory bounds in the claim text:
  cleared.** Bounded-bank hops are fenced by \(m,m'\le M\); the counting
  sentence is fenced by a single divergent positive orbit; the floor is
  fenced by \(m'\le M'\), \(m\ne m'\), and its explicit \(d\)-range where
  used.
- **Reproducibility notes are claims: refuted.** The printed outputs and
  counts reproduce exactly, but the claimed certification scope does not.
  In pinned `evidence/main.py`, `c_hi_at_1` is formed from upper numerator
  bounds and a lower denominator bound, then lines 234--236 use it to claim
  lower bounds \(c_M\ge e^{11}\) and
  \(11+\log\lambda_M+\log c_M\ge21\).
  `resolve_recheck.py` lines 253--257 repeats the same direction with
  `c1_hi`. An upper enclosure crossing a threshold cannot certify that the
  exact displayed \(c_M\) crosses it. Thus the card's statement that those
  scripts certify the displayed fixpoint side conditions is false. Leg A
  repairs the direction with lower enclosures and shows that the theorem
  itself still holds.
- **Verdict words spelled in full: cleared.** This report uses
  `refuted-as-stated`.
- **Certified-bracket functions fail loudly: cleared.** Finite series have
  explicit tails; the bounded gamma search raises at its ceiling; the
  sweep raises on its step cap. No cap artifact is returned as certified.
- **A harness leg with no failing input is decoration: cleared.** The
  independent failures are the \(7.5\cdot10^{13}\) point mutation, reversed
  Mersenne carry, and one-step odd charter index. Their logs print
  `RESULT FAIL` and exit 1, while the corresponding green logs exit 0.

## L610 (c) Weakest steps

1. **Pinch and degenerate faces.** Let \(h=(m,m')\),
   \(a=m/h\), \(b=m'/h\). Then \(h\mid2^g-1\). If \(a\ne b\),
   repaired L591(A.4), \(H(a,b)\le\lambda_M\), and
   \(\max(d,A)<2d+2+\lambda_M/\log2\) give
   \[
   \log f>
   \exp\{-K\lambda_M\log(eB_M(d))\}.
   \]
   Combining this with
   \(\log f<2^g/(3^dm)\) yields (2.2). If \(a=b\), then \(m=m'\) and
   L328 with \(q=d,p=A\), after multiplication by \(d\), gives (2.3).
   Repaired L591(C.2) bounds \(g\) when \(m\) is not a power of 3;
   repaired (C.3) evaluates the omitted dependent face exactly. No face is
   discarded.

2. **Displayed ceilings.** The four elementary envelope inequalities reduce
   the pinch to \(t<c(A+\log t)^2\), with \(A\ge10\). The author-code
   direction error was attacked first. With lower enclosures instead,
   Leg A proves \(\log c\ge11\), hence \(v=A+\log c\ge21\), and
   \(21\ge\log4+2\log21\). Since
   \(u/(A+\log u)^2\) is increasing once \(A+\log u>2\), assuming
   \(u\ge4c(A+\log c)^2\) contradicts
   \(u<c(A+\log u)^2\). This establishes the exact displayed \(\Psi_0\).
   For the linear ceiling, \(R_\lambda(\gamma\lambda)/\lambda\) splits into
   pieces increasing and decreasing in \(\lambda\); the latter has form
   \((c_0+14.3\log\lambda)/\lambda\) with \(c_0\ge20\). Leg A proves the
   endpoint comparison and the uniform derivative bound
   \[
   \frac{2A_2\log2\,P(\gamma\lambda)}{\gamma}
   +\frac{14.3}{\gamma\lambda}+\frac K\gamma<\log3
   \]
   at \(\gamma=9.4\cdot10^{13}\).

3. **One-sided floor and orbit count.** With
   \(y=\log\max(m,2)\), the independent carry face contributes
   \(A_2yP(d)^2\); on the power-of-three face,
   \(2\log2+\log(d+y/\log3)\le3\log2+\log d\) when \(y\le d\).
   The reduced A.4 height is at most \(y+\lambda'\), giving (5.2).
   If \(y>d\), \(C(d)>\log3\) and \(Z(d)\le d\log3\) make the same
   inequality automatic. Exact endpoint/derivative checks give
   \(\epsilon<1.4\cdot10^{-8}\), the tail below \(10^{-12}\), and (5.3).
   Separately, \(x\leftrightarrow(d,m)\) is injective; L29 plus the proved
   C-to-T block decomposition makes divergent anchor values distinct, so
   there are at most \(\lceil M/2\rceil\Psi_0(M)\) pairs.

## L610 (d) Strongest attack

The strongest audit attack succeeded twice.

First, the author-code certificate was inspected by interval direction rather
than by its green line. The `c_hi_at_1`/`c1_hi` use described in part (b)
refutes the card's reproducibility claim. This is not a theorem
counterexample: the structurally independent Leg A uses lower enclosures and
certifies the missing side conditions.

Second, the live-ledger dependency attack in part (e) succeeds independently:
the load-bearing L591 row does not meet the external-premise threshold required
by the report contract.

The strongest mathematical counterexample attacks failed:

- Leg A's independent exact-rational route gave 27 passes at
  \(9.4\cdot10^{13}\); replacing it by \(7.5\cdot10^{13}\) made the point
  check fail. A lower enclosure of \(R_3(t)\) truly exceeds
  \(t\log3\) just above that old line. This proves only that the displayed
  envelope does not close the old calibration, exactly the limited meaning
  the repaired card assigns it.
- Leg B generated 2,711 unique hops by elementary T-state walking, rather
  than by the author's algebraic anchor jump. All identities, both ceilings,
  both floor forms, gcd/carry reduction, and direct C-to-T indices survived.
  Reversing the carry sign made the leg fail.
- Leg C checked 48 hops from \(2^N-1,2^N-3,2^N-5\) for
  \(N\in\{64,257,1024,2000\}\), including \(m=1,d=N\). Advancing only one
  C-index at an odd T-value made the transfer leg fail.

The exact rerun commands and the distinction between the author atanh
brackets/algebraic jump and the independent Mercator/raw-state routes are in
`harness/README.md`.

## L610 (e) Dependencies

The filing-time committed ledger read gives:

- L29: proved, ledger tier column `1`, no `standing: stale`;
- L328: proved, ledger tier column `1`, no `standing: stale`;
- L379: proved, ledger tier column `1`, no `standing: stale`;
- L591: proved, ledger tier column `0`, no `standing: stale`;
- L580: proved, ledger tier column `0`, no `standing: stale`.

The hypotheses of the first three are met. L379 supplies exactly the plus-lane
anchor convention and THEOREM U. L328 is used with integer \(p=A\) and
\(q=d\ge1\), yielding the exponent \(133/10\) after multiplying its
irrationality measure by \(d\). L29(i) is applied only to a positive
unbounded charter orbit after the explicit C-to-T equivalence.

The repaired pinned and live L591 cards are byte-identical over the checked
pin-to-live diff. Their (A.4) has integer \(A_j\), first-power
\(\log(eB)\), and the corrected \(b/a\) sign; (C.2) is the
multiplicatively-independent \(v_2(3^dm-1)\) face; (C.3) is the exact
power-of-three LTE face. L610 genuinely consumes all three as premises.
L591 is not in this batch, and it is not merely terminology or quoted
definitional material. Therefore report-contract part (e) fails outright at
the live ledger state.

L580 is only the identification/positioning target whose qualitative
bounded-endpoint face L610 makes effective; L610 does not use L580's
conclusion as a premise. Its ledger value therefore does not create a second
part-(e) edge. The L591/L580 cards did not move between the frozen pin and the
filing read, so no moved-card dual reading is needed.

## L610 Verdict

**refuted-as-stated**

Two independent defects suffice: the pinned card overstates what its author
scripts certify, and its load-bearing external L591 citation fails the
live-ledger dependency rule. The mathematical two-run ceiling, corrected sign,
orbit count, C-to-T bridge, and first-power-log floor survived the independent
attacks conditional on repaired L591(A.4)/(C.2)/(C.3).

## L611 (a) Restatement

For an algebraically closed characteristic-zero field \(K\), an integer
\(n\ge1\), a subgroup \(\Gamma\le(K^\times)^n\) of finite rank \(r\), and
nonzero coefficients \(a_i\), L611 imports the Evertse--Schlickewei--Schmidt
bound
\[
 \#\left\{x\in\Gamma:
   \sum_{i=1}^{n}a_ix_i=1,\quad
   \sum_{i\in I}a_ix_i\ne0\ \text{for every }\varnothing\ne I\subseteq
   \{1,\ldots,n\}\right\}
 \le \exp\!\left((6n)^{3n}(r+1)\right).
\]
The bound is uniform in the coefficient tuple, but depends on \(n\) and the
rank bound \(r\).

Separately, for \(F/\mathbb Q\) finitely generated and
\(G\le F^\times\) finitely generated, the card imports the
Evertse--Győry coefficient-uniform bound \(C_1(n,G)\) for nondegenerate
solutions in \(G^n\). It records that the general \(n>2\) result is not
explicit. It does not conflate this product-group precursor with the general
ESS subgroup.

For a downstream \(W\)-hop bridge, L611 makes only the numerical
specialization
\[
 n=r=2W+1,\qquad
 B_W=\exp\!\left((6(2W+1))^{3(2W+1)}(2W+2)\right),
\]
and hence \(B_1=\exp(4\cdot18^9)\). The consumer, not L611, must separately
prove that its tuple lies in a fixed group of rank at most \(2W+1\), is
nondegenerate in the displayed sense, and is injected by its word. No imported
bound controls coordinate heights, a last solution, an onset index, or the
location of an exceptional solution.

The card's accompanying notes make additional auditable assertions:

- the shelved ESS PDF and all three manifest rows have the stated digests;
  without `--frozen`, the author driver checks the ESS bytes and honestly
  reports the two unshelved reference pins as skipped, while `--frozen`
  authenticates all three;
- the ESS theorem, its algebraic-closure normalization, the \(n=1\) and
  \(n=2\) faces, and coefficient-uniformity have been transcribed without
  changing a hypothesis;
- the Evertse 2004 carrier gives the same ESS formula and the same
  nondegeneracy convention, so that no formula or hypothesis discrepancy
  remains;
- the finite evidence checks source identity, exact specialization constants,
  normalized bridge-shaped examples, and negative controls, but does not prove
  either imported theorem;
- L591 supplies provenance discipline only and contributes no mathematical
  premise;
- coefficient-uniformity is only at fixed \((n,r)\): the cited lower-bound
  examples prevent removing rank dependence, and the named Rémond improvement
  is not imported because its primary source is not pinned; and
- neither novelty nor a cycle-side S-unit emptiness conclusion is claimed, so
  the cited L5 wall is not reopened.

## L611 (b) Checklist

- **"almost all" quietly upgraded to "all": cleared.** ESS Theorem 1.1 is
  itself universal over all nonzero coefficient tuples at fixed \(n\) and
  rank \(r\). The card does not infer that theorem from the sampled bridge
  tuples. The carrier's separate “outside finitely many equivalence classes”
  discussion is not imported as an all-coefficients statement.
- **induction that presupposes termination: not applicable.** No Collatz
  termination induction occurs. ESS's published proof uses induction on
  \(n\), explicitly treating \(n=1\); L611 imports rather than reproves it.
- **probabilistic or averaging heuristics presented as proofs: not applicable.**
  All asserted bounds are imported deterministic theorems or exact integer
  substitutions.
- **circular use of a statement equivalent to Collatz: not applicable.**
  L611 is a Diophantine count interface and derives no orbit-termination
  statement.
- **exceptional sets dropped from density arguments: not applicable.** The
  row contains no density argument. It expressly refuses to locate the
  finitely many counted solutions.
- **2-adic conjugacy misuse — true-for-the-shift is not true-for-the-integers: not applicable.**
  No 2-adic conjugacy or shift-model transport is used.
- **finite verification (~2^71) cited as more than base-case coverage: cleared.**
  The card expressly says its finite evidence does not prove the imported
  theorems. The theorem authority is the authenticated primary source, not the
  3,106 sampled hops.
- **convergence of a relaxed or averaged system standing in for the actual orbit: not applicable.**
  No relaxed system, limit, or convergence claim occurs.
- **Model-class transport instead of entailment: not applicable.** The row
  neither classifies an axiom extension nor transfers a result by syntactic
  analogy.
- **Uniformity over an infinite family asserted from finitely many instances: cleared.**
  Coefficient-uniformity is source-literal in ESS and Evertse--Győry, and the
  dependence on \(n,r\), or \(G\) remains explicit. The \(W\)-formula is a
  symbolic substitution, not an extrapolation from checked values of \(W\).
- **Consequence sentences are claim surfaces: refuted.** The card says that
  the authenticated Evertse 2004 carrier gives “the same ... nondegeneracy
  convention” and concludes that no hypothesis discrepancy remains. On PDF
  page 2, equation (1.3) literally quantifies nonempty
  \(I\subseteq\{1,\ldots,r\}\), whereas ESS and L611 require
  \(I\subseteq\{1,\ldots,n\}\). This is an evident source typo, not a
  counterexample to ESS, but silently repairing it makes the card's
  source-fidelity consequence false as written.
- **Sequence quantifiers carry inventory bounds in the claim text: cleared.**
  The imported variables \(n,r,W\) and every dependence are explicit. The
  infinite family of consumer words is not claimed admissible here; fixed
  group, rank, nondegeneracy, and injection are explicitly left as consumer
  obligations.
- **Reproducibility notes are claims: cleared.** The default frozen author run
  printed nine passes and the two optional-source checks as skipped, produced
  JSON byte-for-byte equal to the pinned `results.json`, and reported 3,106
  hops and \(\log B_1=793437161472\). Supplying the three independently
  digest-authenticated files printed ten passes including the all-source
  digest check.
- **Verdict words spelled in full: cleared.** This report uses
  `refuted-as-stated`.
- **Certified-bracket functions fail loudly: not applicable.** L611's
  evidence uses exact integer and rational arithmetic and contains no
  capped enclosure or bracket routine.
- **A harness leg with no failing input is decoration: cleared.** The
  independent leg turns red on each named mutation: advertising rank two at
  \(W=1\), imposing \(n\ge3\), or reversing the normalized carry sign. Every
  mutation still traverses the standing \(2^N-1,2^N-3,2^N-5\) family.

## L611 (c) Weakest steps

1. **Primary-source quantifiers.** The shelved 33-page ESS PDF was read
   page-by-page. Its pages 1--2 give the exact field, group, coefficient,
   nondegeneracy, formula, and coefficient-uniformity clauses. Page 3 treats
   \(n=2\) and rank zero as covered cases; page 4's \(n\ge3,r\ge1\) sentence
   describes what was new; and page 12 explicitly begins the proof with the
   \(n=1\) case. Thus no hidden \(n\ge3\) theorem restriction exists.
   The digest-matching Evertse--Győry PDF separately gives \(C_1(n,G)\) in
   precisely the stated \(F,G\) setting. The weakest source sentence instead
   fails at the Evertse 2004 carrier's printed \(r/n\) index seam.
2. **Specialization and rank bookkeeping.** Substituting
   \(n=r=2W+1\) into \((6n)^{3n}(r+1)\) gives exactly
   \[
   \log B_W=(6(2W+1))^{3(2W+1)}(2W+2).
   \]
   At \(W=1\), this is
   \(4\cdot18^9=793437161472=2^{11}3^{18}\). The disjoint harness reconstructs
   the values through prime factorization and balanced products. Its exact
   valuation matrix for the displayed \(W=1\) tuple family has rank three,
   and the rank-two mutation is rejected. This does not prove L612's
   all-\(W\) normalization obligations; L611 correctly leaves those to the
   consumer.
3. **Uniformity and scope.** ESS bounds the number for fixed \(n\) and rank
   \(r\), uniformly in coefficients; Evertse--Győry fixes \(n,G\). Neither
   theorem bounds heights or positions. The rank-dependent lower bounds cited
   on ESS page 3 and carrier pages 2--3 are consistent with, and fence, that
   scope. The card names but does not consume the sharper Rémond result. Thus
   no count-to-onset inference is hidden in this row.

## L611 (d) Strongest attack

The strongest attack succeeded. I authenticated the two unshelved manifest
pins independently, then read the Evertse 2004 carrier rather than accepting
the card's reconciliation. Its page 2, equation (1.3), prints
\(\{1,\ldots,r\}\) as the index set for subsums of an \(n\)-term equation.
The intended \(\{1,\ldots,n\}\) is forced by the sum itself and is printed
correctly in ESS, so the defect is almost certainly typographical. It
nevertheless refutes the pinned consequence that the carrier gives the same
convention and that no formula or hypothesis discrepancy remains.
`harness/logs/l611_source_fidelity.txt` preserves the page-by-page audit.

The attacks on the mathematical import did not produce a counterexample. The
alleged \(n\ge3\) restriction is contradicted by ESS's theorem statement,
covered-case discussion, and explicit \(n=1\) base case. The coefficient
uniformity sentence is source-literal. Evertse--Győry's repaired \(F/G\)
formulation matches its authenticated primary. Both author runs reproduce
their claimed outputs.

The structurally disjoint reproduction is
`harness/verify_l611.py`, rerun as documented in `harness/README.md`. It uses
prime-factor synthesis and a balanced product tree rather than the author's
direct power, fraction-free rank elimination rather than a planted rank
constant, and closed-form algebraic anchor generation rather than shortcut
orbit traversal. With exact integers and `Fraction`, it passed all nine green
checks on the standing boundary family for
\(N\in\{64,257,1024,2000\}\). Its rank-two, \(n\ge3\), and carry-sign inputs
each printed `RESULT FAIL` and exited nonzero.

## L611 (e) Dependencies

The filing-time live-ledger read is preserved in
`harness/logs/live_dependency_check_l611.txt`. L611's `depends_on` list is
empty, and its pinned card has no mathematical premise from another corpus
claim. ESS, Evertse--Győry, and the carrier are published cited sources rather
than ledger rows. L591 is explicitly a provenance-discipline model only; L580
is a source-lead mention; L5 supplies standing-wall context. None contributes
an assertion on which the imported count depends.

The pinned and live L611 cards were identical under the checked pin-to-live
diff. Therefore part (e) is satisfied vacuously: there is no external corpus
premise to grade and no moved-card dual reading. L612's later citation of L611
is an outgoing edge and cannot rescue L612 through the batch-internal rule
because L611 does not pass this report as stated.

## L611 Verdict

**refuted-as-stated**

The full pinned subject falls on the false source-fidelity consequence about
the Evertse 2004 carrier's nondegeneracy convention. This verdict does not
refute ESS Theorem 1.1, the Evertse--Győry precursor, the displayed
\(B_W\) specialization, or the row's count-only scope; those survived the
stated attacks.

## L612 (a) Restatement

Fix a divergent positive shortcut-\(T\) orbit and enumerate its L379 anchors
in all-anchor order.  At anchor \(k\), write
\(x_k+1=2^{d_k}m_k\), with \(m_k\) positive and odd.  For integers
\(M,K\ge1\), L612 sets
\[
 q_M=\left\lceil\frac M2\right\rceil,\qquad
 B_W=\exp\!\left((6(2W+1))^{3(2W+1)}(2W+2)\right),
\]
\[
 C_M(K)=q_M^2\sum_{W=1}^{K}B_W.
\]

For every fixed span \(W\ge1\), the claim bounds the total number, over the
whole orbit, of ordered pairs \((k,k+W)\) with both mantissas at most \(M\)
by \(q_M^2B_W\).  Summing in \(W\) bounds all low-low pairs of anchor
distance at most \(K\) by \(C_M(K)\); in particular, adjacent low-low hops
number at most \(q_M^2\exp(4\cdot18^9)\).

The global pair budget is then asserted uniformly in every window of \(N\)
consecutive anchor indices, regardless of its starting index.  Partitioning
the window into blocks of length at most \(K+1\) is claimed to give
\[
 \#\{k\text{ in the window}:m_k\le M\}
 \le \left\lceil\frac{N}{K+1}\right\rceil+C_M(K).
\]
Thus, with the quantifiers in the order
\[
 \forall \epsilon\in(0,1]\ \exists K_\epsilon,N_\epsilon\
 \forall s\ \forall N\ge N_\epsilon,
\]
where
\[
 K_\epsilon=\lceil2/\epsilon\rceil,\qquad
 N_\epsilon=
 \left\lceil\frac{2(C_M(K_\epsilon)+1)}{\epsilon}\right\rceil,
\]
every length-\(N\) window starting at \(s\) has low-bank fraction strictly
below \(\epsilon\).  This is uniform upper Banach density zero for each
fixed \(M\), not merely zero density along initial prefixes.

If \(\ell_1<\ell_2<\cdots\) are the low-bank anchor ordinals, the claim
also bounds the number of the first \(R\) consecutive return gaps at most
\(K\) by \(C_M(K)\).  Hence at least a \(1-\delta\) fraction exceed the
largest \(K\) satisfying \(C_M(K)\le\delta R\), and that quantile threshold
tends to infinity when infinitely many low-bank anchors exist.  The row
expressly refuses a last-exception index, a moving-bank statement, a
height or location bound, and any transfer to the pd substream.

The accompanying card notes additionally claim that
\(\log B_1=4\cdot18^9=793437161472\) makes
\(C_M(1)\) approximately \(\exp(7.9\cdot10^{11})\) and that the displayed
density modulus “first bites” at that same anchor scale.  Those quantitative
consequence sentences are part of the pinned subject.

## L612 (b) Checklist

- **"almost all" quietly upgraded to "all": cleared.**  The count is a
  whole-orbit injection into all nondegenerate ESS solutions for each fixed
  endpoint pair.  The window conclusion retains the entire global exception
  budget; it is not inferred from an almost-everywhere orbit statement.
- **induction that presupposes termination: not applicable.**  The only
  induction is the finite algebraic iteration of THEOREM U through a prescribed
  \(W\)-hop chain.  No Collatz orbit is assumed to terminate.
- **probabilistic or averaging heuristics presented as proofs: not applicable.**
  The ESS input is a deterministic count theorem, and the remaining arguments
  are exact injections and finite block packing.
- **circular use of a statement equivalent to Collatz: not applicable.**
  Divergence is a stated conditional hypothesis.  L612 neither proves nor
  assumes that every positive orbit terminates.
- **exceptional sets dropped from density arguments: cleared.**  Every
  exceptional close pair remains in \(C_M(K)\), which is carried unchanged
  into both the window inequality and the return-gap bound.  No onset is
  inferred from the finite exception count.
- **2-adic conjugacy misuse — true-for-the-shift is not true-for-the-integers: not applicable.**
  No shift conjugacy is used; the algebra is performed on positive integer
  shortcut-\(T\) anchors.
- **finite verification (~2^71) cited as more than base-case coverage: cleared.**
  The card says explicitly that its finite evidence checks only algebraic and
  combinatorial seams and proves neither ESS nor the divergent-orbit
  quantifier.
- **convergence of a relaxed or averaged system standing in for the actual orbit: not applicable.**
  No relaxed dynamics is introduced.  The density limit follows from an exact
  global pair budget on the stated anchor stream.
- **Model-class transport instead of entailment: not applicable.**  No
  axiom-system or certificate-class extension is classified by analogy.
- **Uniformity over an infinite family asserted from finitely many instances: cleared.**
  The proof treats symbolic \(W\), with \(B_W\) depending explicitly on \(W\),
  and treats each fixed \(M\) separately.  The author evidence checks only
  \(W\le4\), but the claim rests on the all-\(W\) exponent formulas and ESS,
  not extrapolation from those samples.
- **Consequence sentences are claim surfaces: refuted.**  At the largest
  allowed \(\epsilon=1\), the card's own formula gives
  \(K_\epsilon=2\), not \(1\).  Therefore
  \[
    N_1=\left\lceil2\bigl(q_M^2(B_1+B_2)+1\bigr)\right\rceil
        >2\exp(6\cdot30^{15}),
  \]
  where
  \(6\cdot30^{15}=86093442000000000000000\).
  It cannot first bite near
  \(\exp(4\cdot18^9)\), whose logarithmic exponent is only
  \(793437161472\).  Moreover
  \(C_M(1)=q_M^2B_1\), so the unqualified approximation by \(B_1\)
  suppresses arbitrary \(M\)-dependence.
- **Sequence quantifiers carry inventory bounds in the claim text: cleared.**
  \(M\) is fixed before the density limit, every window start is quantified
  after \(N_\epsilon\), and the return-gap limit is expressly conditional on
  an infinite low-bank inventory.  The sparse-growing-block attack confirms
  why swapping initial-prefix density for the stated uniform-window order
  would be invalid.
- **Reproducibility notes are claims: cleared.**  The frozen author driver
  freshly printed all 12 named checks as passes, with 8,000 windows at each
  \(W=1,\ldots,4\), full-subsum counts
  \(5000,5000,1000,500\), and late-exception index 1000.  Its generated JSON
  is byte-for-byte equal to the pinned `results.json`.
- **Verdict words spelled in full: cleared.**  This report uses
  `refuted-as-stated`.
- **Certified-bracket functions fail loudly: not applicable.**  The evidence
  uses exact integers and `Fraction`; it has no capped bracket routine.
- **A harness leg with no failing input is decoration: cleared.**  The
  independent leg turns red on four named inputs: reversed carry, replacing
  \(\lceil M/2\rceil\) by the floor, swapping uniform-window and prefix
  quantifiers, and shrinking the \(\epsilon=1\) budget from \(B_2\) to
  \(B_1\).  Every run still exercises
  \(2^N-1,2^N-3,2^N-5\) for
  \(N\in\{64,257,1024,2000\}\).

## L612 (c) Weakest steps

1. **Fixed-group ESS normalization and occurrence injection.**  After dividing
   L580(b)'s \(2W+2\)-term bridge by
   \(m_03^{D_0}\), the \(2W+1\) left variables are
   \(x_*,x_i^+,x_i^-\).  Their exponent tuple is the image of
   \(z=(d_0,\ldots,d_W,g_0,\ldots,g_{W-1})\in\mathbb Z^{2W+1}\).
   The identities
   \[
   x_0^+=3^{-d_0},\quad
   x_i^-/x_i^+=2^{g_i},\quad
   x_{i+1}^+/x_i^-=(2/3)^{d_{i+1}},\quad
   x_*/x_{W-1}^-=2^{d_W}
   \]
   give a left inverse, so the group has rank \(2W+1\) and distinct words
   give distinct ESS tuples.  L580's proper-subsum nondegeneracy is equivalent
   to ESS nondegeneracy by taking complements when the normalized-away term is
   selected.  ESS therefore gives at most \(B_W\) words for each ordered
   endpoint pair.  There are exactly \(q_M^2\) such pairs, and
   word plus \(m_0\) fixes the source anchor; L29(i)'s distinctness allows one
   occurrence.  The algebraic part survived direct re-derivation.
2. **From the global budget to the uniform window modulus.**  In a partition
   into \(\lceil N/(K+1)\rceil\) blocks, a block containing \(r_b\) low
   anchors contributes all \(\binom{r_b}{2}\) of its pairs to the global
   distance-\(\le K\) budget, and
   \(r_b\le{\bf1}_{r_b>0}+\binom{r_b}{2}\).  Summing proves the displayed
   window inequality.  For
   \(K_\epsilon=\lceil2/\epsilon\rceil\),
   \(1/(K_\epsilon+1)<\epsilon/2\); for
   \(N\ge N_\epsilon\),
   \((C_M(K_\epsilon)+1)/N\le\epsilon/2\).
   Their sum is strictly below \(\epsilon\), uniformly in the start.
   The proof and quantifier order are correct.  The card's subsequent claim
   about the numerical scale is not: even \(\epsilon=1\) invokes \(B_2\).
3. **Return gaps versus onset.**  Every consecutive low-bank return gap at
   most \(K\) is one distinct globally counted low-low pair, so at most
   \(C_M(K)\) occur.  Since \(C_M(K)\) is finite for each fixed \(K\), the
   maximum \(K\) with \(C_M(K)\le\delta R\) tends to infinity.  This controls
   a quantile but not the ordinal position of the last short gap: gaps of
   length \(3\) repeated arbitrarily often and followed by one gap of length
   \(1\) retain a one-exception budget.  Thus the negative onset cut is honest.

## L612 (d) Strongest attack

The strongest mathematical attacks on the theorem display failed.  The
normalization has the right \(2W+1\) variables and rank, complement-side
nondegeneracy is valid, \(q_M=\lceil M/2\rceil\) has no parity off-by-one,
the block inequality is prefix-free, and the density quantifiers have the
uniform order.  The return-gap argument controls a distribution and does not
smuggle in an onset.

The strongest card-surface attack succeeded.  The significance note derives
the density-modulus scale from \(B_1\), but its own prescribed
\(K_\epsilon=\lceil2/\epsilon\rceil\) never equals \(1\) on
\(0<\epsilon\le1\).  At the first endpoint \(\epsilon=1\), it equals \(2\),
so \(N_1\) contains \(B_2\) and has logarithmic scale exceeding
\[
 \log B_2=6\cdot30^{15}=86093442000000000000000,
\]
not
\(\log B_1=4\cdot18^9=793437161472\).
`harness/logs/l612_density_scale_finding.txt` reproduces this contradiction
using exact integers.  This falsifies a consequence sentence in the pinned
subject while leaving the displayed modulus formula intact.

A second attack succeeds under the report contract: L580(b) is an
out-of-batch, load-bearing premise whose live row does not meet part (e), and
L611 is a batch-internal premise that does not pass this report as pinned.
The survival of the particular bridge and \(B_W\) fragments does not turn
either failed citation into a passing dependency.

The structurally disjoint reproduction is `harness/verify_l612.py`, with exact
commands in `harness/README.md`.  The author walks raw shortcut-\(T\) states,
uses rational Gaussian rank elimination, and enumerates binary window masks.
The verifier instead jumps by the closed anchor endpoint formula, certifies
rank through a valuation left inverse, and enumerates low-position subsets by
cardinality.  It printed 12/12 and `RESULT PASS` using only exact integers and
`Fraction`: 48 boundary-family hops, 48 bridge prefixes, 24 rank-basis
certificates, 131,064 packing cases, and 24 exact modulus checks.  Carry-sign,
drop-ceiling, quantifier-swap, and shrink-modulus each printed 11/12,
`RESULT FAIL`, and exited nonzero.

## L612 (e) Dependencies

The filing-time parent-ledger read and pin-to-live card comparisons are
preserved in `harness/logs/live_dependency_check_l612.txt`.  The parent tip was
`cb89e6c3f02b6c8ac7b224321f5bde607701fdcc`; none of the L29, L379, L580,
L611, or L612 cards differed from the frozen pin.

L612 declares exactly `[L29, L379, L580, L611]`.

- **L29(i): satisfied.**  Its pairwise-distinctness clause is consumed at the
  one-visit occurrence injection, and its live ledger row meets the external
  dependency threshold with no stale mark.
- **L379: satisfied.**  Its positive shortcut-\(T\) anchor convention and
  THEOREM U are consumed, and its live ledger row meets the threshold with no
  stale mark.
- **L580(b): failed.**  The bridge identity, nondegeneracy, ratio recovery, and
  visit-once assembly are explicitly cited rather than reproved.  L580 is
  outside this four-row batch and its live row is tier 0.  The contract says an
  out-of-batch tier-0 load-bearing citation fails part (e) outright.  L580's
  earlier refuted-as-stated adjudication left this particular mathematics
  standing, but fragment survival is not the external dependency rule.
- **L611: failed under the batch rule.**  Its coefficient-uniform ESS theorem
  and \(B_W\) specialization are load-bearing.  A batch-internal citation
  satisfies part (e) if and only if the cited row passes earlier in this
  report.  L611 was verified before L612 but was filed
  `refuted-as-stated`; therefore the edge is not satisfied.  The ESS theorem
  and \(B_W\) fragment survived that source-fidelity refutation, but the pinned
  L611 row did not pass.  A future repaired and independently passing L611
  would change this reading; no such state existed at filing.

L610 supplies positioning context only; L591 is explicitly disclaimed; L600
is an obstruction-class comparison.  None is a hidden premise.  The published
ESS source is literature carried through L611, not an additional ledger row.
Thus part (e) fails independently at both L580 and L611.

## L612 Verdict

**refuted-as-stated**

The full pinned subject falls independently on its false density-scale
consequence and on two load-bearing dependency failures.  The fixed-span
count, cumulative census, uniform upper-Banach-density-zero theorem with its
actual \(B_{K_\epsilon}\) modulus, return-gap quantile, and no-onset cut
survived the stated mathematical attacks conditional on repaired, passing
L580(b) and L611 carriers.

## L613 (a) Restatement

In L379's positive shortcut-\(T\) anchor coordinates, write an anchor as
\(2^d m-1\), where \(d\ge1\) and \(m\) is odd, and put
\[
B_W=\exp\!\left((6(2W+1))^{3(2W+1)}(2W+2)\right),\qquad
B_1=\exp(4\cdot18^9).
\]
The full pinned statement and its proof assert:

- **Orbit-free word count.**  For every \(W\ge1\) and every ordered pair of
  odd positive endpoint mantissas \((a,b)\), at most \(B_W\) positive
  exponent words
  \[
  (d_0,\ldots,d_W,g_0,\ldots,g_{W-1})
  \]
  satisfy L580(b)'s endpoint-only bridge identity.  Consequently, for fixed
  \(a,b,W\), at most \(B_W\) source depths \(d\) have \(W\)-th anchor
  successor mantissa \(b\), without an orbit, divergence, or bank
  hypothesis.  Summing over odd \(b\le M\) gives at most
  \(\lceil M/2\rceil B_W\) such depths, uniformly in \(a\).
- **Orbit census.**  On a divergent positive \(T\)-orbit, every ordered
  mantissa pair \((a,b)\) at span \(W\) occurs at most \(B_W\) times.
  Divergence is said to enter only through L29(i)'s pairwise distinctness,
  which injects orbit occurrences into exponent words.
- **Diversity and record laws.**  If \(D\) is the number of distinct
  mantissas among
  \(m_t,\ldots,m_{t+N+W-1}\), then
  \(N\le D^2B_W\), and the \(W=1\) specialization gives
  \(D\ge\sqrt{N/B_1}\).  Every \(N+1\)-anchor window therefore has record
  at least
  \[
  2\left\lceil\sqrt{N/B_1}\right\rceil-1,
  \]
  uniformly in \(t\).
- **Eulerian rate ceiling.**  For every \(D,B\ge1\), a word of length
  \(D^2B+1\) over \(D\) symbols realizes every ordered pair exactly \(B\)
  times.  This is obtained from an Eulerian circuit in the complete directed
  multigraph with loops and \(B\) copies of every edge.  The card concludes
  that pair multiplicity alone cannot force diversity, and hence an
  odd-mantissa record, to grow faster than the square-root rate; it further
  says rotation prevents this currency from producing an onset index or
  forcing a mantissa to be rare.
- **Price and scope.**  The exact logarithmic price is
  \(\log B_1=4\cdot18^9=793437161472\), with the displayed decimal
  \(\log_2B_1=1.144688\cdot10^{12}\).  The card says display (d) forces a
  mantissa exceeding \(M\) “only once,” and the proof says “i.e. as soon
  as,”
  \[
  \log_2N\ge\log_2B_1+
     2\log_2\!\left(\frac{M+1}{2}\right).
  \]
  It explicitly confines the no-go to counts and rates purchased solely
  with the ordered-pair multiplicity bound: no claim is made about height,
  location, moving banks, the pd substream, recurrence, or a mechanism
  carrying extra orbit structure.

The card notes additionally compare the square-root law with L579 and other
standing rows, disclaim novelty, and claim that its deterministic
standard-library evidence driver is exact and performs thirteen checks in
three parts plus the price display.  The proof's finite scan and histogram
are expressly descriptive rather than a proof of any infinite-orbit
quantifier.

## L613 (b) Checklist

- **"almost all" quietly upgraded to "all": cleared.**  The universal
  endpoint-pair count is derived from coefficient-uniform ESS, not from the
  finite scan.  No almost-all premise is promoted.
- **induction that presupposes termination: not-applicable.**  No
  termination induction occurs.
- **probabilistic or averaging heuristics presented as proofs:
  not-applicable.**  The count and pigeonhole are deterministic.  The
  histogram is explicitly barred from supporting an inference.
- **circular use of a statement equivalent to Collatz: cleared.**  The only
  orbit input is conditional divergence plus L29(i)'s distinctness; the
  claim does not assume that every orbit terminates.
- **exceptional sets dropped from density arguments: not-applicable.**  No
  density theorem or exceptional set is used.
- **2-adic conjugacy misuse — true-for-the-shift is not true-for-the-integers:
  cleared.**  The valuation ladder is applied to the
  explicit integer bridge terms, and the dynamic implication is by L379's
  integer anchor map.
- **finite verification (~2^71) cited as more than base-case coverage:
  cleared.**  The mathematical uniformity rests on the imported theorem and
  an exact proof.  The finite author battery is identified as a seam check
  only.
- **convergence of a relaxed or averaged system standing in for the actual orbit:
  not-applicable.**  No relaxed dynamics or convergence claim occurs.
- **Model-class transport instead of entailment: not-applicable.**  No
  certificate or axiom model is transported to a stronger class.  The
  finite-to-infinite problem in (e) is instead a missing model construction,
  recorded under consequence surfaces below.
- **Uniformity over an infinite family asserted from finitely many instances:
  cleared for the mathematical clause.**  Uniformity in
  \(a,b,d,t\) comes from the coefficient-uniform ESS statement and whole-orbit
  pair bound, not from the finite depth scan.  This clearance is conditional
  on the cited import carriers; part (e) separately fails those dependency
  edges.
- **Consequence sentences are claim surfaces: refuted.**  Clause (f)'s
  “only once” and the proof's “i.e. as soon as” identify a false threshold
  for every even \(M\).  Also, rotating a finite Eulerian word does not by
  itself prove the global infinite-sequence onset/rarity conclusions drawn
  in (e).
- **Sequence quantifiers carry inventory bounds in the claim text:
  cleared.**  The relevant quantifiers \(W,N,t,D,B\), the \(N+W\) inventory,
  and the finite Eulerian word length are stated.  The scope paragraph
  explicitly restricts the no-go to pair-multiplicity currency.
- **Reproducibility notes are claims: refuted.**  Fresh output contains
  fourteen, not thirteen, PASS rows, and the driver is not wholly exact:
  its price leg uses binary floating `math.log(2)` and `math.log2`.
- **Verdict words spelled in full: cleared.**  The verdict below uses the
  required full word.
- **Certified-bracket functions fail loudly: not-applicable.**  The author
  driver supplies no certified bracket function.  The independent
  verifier's rational logarithm enclosure checks its ordering explicitly.
- **A harness leg with no failing input is decoration: refuted.**  The author
  check `Cp_vertical_family_low_landings_are_few` counts at most 260 sampled
  depths and then tests only that this count is at most 260.  It still
  passes when every sampled depth is declared a low landing, so it has no
  failing input for the advertised vertical-family behavior.

The neighboring orbit-statistics/deduplication discipline is
not-applicable: the finite orbit scan is not used as a probability law.
The neighboring evidence-must-test-its-own-clauses discipline fails for the
decorative vertical-family check and for the inaccurate check-count and
exactness notes.

## L613 (c) Weakest steps

1. **Uniform word count.**  After fixing \(a,b,W\), the bridge has two odd
   terms and \(2W\) even terms whose positive 2-adic valuations are strictly
   increasing.  A vanishing proper subsum cannot contain zero or one odd
   term; if it contains both, its nonempty all-even complement would vanish,
   again impossible by the unique least valuation.  This last case correctly
   uses the full bridge identity.  Normalization gives \(2W+1\) nonconstant
   coordinates in a group independent of \(a,b\); ratio recovery supplies a
   valuation left inverse and hence injectivity and rank \(2W+1\).  L611's
   coefficient-uniform ESS bound then gives \(B_W\).  Distinct initial
   depths give distinct words.  These steps survived direct symbolic and
   exact-arithmetic attack, conditional on L580(b), L611, and L612.
2. **Occurrence injection and window pigeonhole.**  L29(i) makes distinct
   orbit positions distinct anchors, so two occurrences with the same
   source mantissa and exponent word cannot coincide.  Among \(N\) span-\(W\)
   pairs there are at most \(D^2\) ordered values, each occurring at most
   \(B_W\) times, giving \(N\le D^2B_W\).  The pinned proof's sentence
   “\(B_W\) increases in \(W\), so \(W=1\) is best” omits one necessary
   move: apply the \(W=1\) bound to the first \(N+1\) anchors inside the
   stated \(N+W\) window.  That subset argument repairs the line and yields
   \(D\ge\sqrt{N/B_1}\).  Since \(D\) distinct positive odds have maximum at
   least \(2D-1\), the record display follows.
3. **Sharpness and its scope.**  The finite rate ceiling is exact.  A
   structurally disjoint construction concatenates, in FKM order, the
   length-one and length-two Lyndon words over \(D\) symbols to form an
   order-two de Bruijn cycle; repeating it \(B\) times and closing it gives
   the required \(D^2B+1\)-letter word.  Direct pair counting confirms each
   ordered pair exactly \(B\) times.  This proves that the finite
   pair-inventory pigeonhole cannot improve on square-root diversity.  It
   does not, without an additional extension argument and a definition of
   the proposed onset, justify every infinite-sequence consequence appended
   in the pinned proof.

## L613 (d) Strongest attack

The strongest attack succeeds directly against clause (f).  Let \(M=2h\)
be even.  The record display in (d) exceeds \(M\) exactly when
\[
2\left\lceil\sqrt{N/B_1}\right\rceil-1>2h,
\]
equivalently \(\sqrt{N/B_1}>h\), not only when
\(\sqrt{N/B_1}\ge h+\tfrac12\).  For the card's inventory value
\(M=1000\), choose an integer \(N\) with
\[
250000\,B_1<N<\left(\frac{1001}{2}\right)^2B_1.
\]
Such an integer exists because the interval has length
\(\frac{2001}{4}B_1>1\).  Then (d) already forces a record at least 1001,
while \(N\) remains below clause (f)'s asserted threshold.  Thus the
threshold is exact for odd \(M\) (up to the immaterial unattainable equality)
but only sufficient for even \(M\); “only once” and “i.e. as soon as” are
false.  The exact derivation is preserved in
`harness/logs/l613_even_threshold_finding.txt`.

A second attack finds a load-bearing gap in the negative content of (e).
The Eulerian construction produces a finite word.  No infinite word over
the same \(D\)-symbol alphabet can obey a finite global cap on every ordered
pair: among infinitely many adjacent pairs, one of the \(D^2\) pair types
must occur infinitely often.  Therefore rotation of the finite word is not
itself a model of the infinite-sequence premise and does not prove the
stated onset and rarity conclusions.  Limited versions are repairable:
surrounding any finite admissible block by never-reused fresh symbols embeds
it arbitrarily far into an infinite pair-cap word, and
\[
a,b_1,a,b_2,a,b_3,\ldots
\]
with all \(b_i\) fresh has pair multiplicity one while \(a\) has density
\(1/2\).  These constructions support specific no-position and no-rarity
statements, but the pinned proof neither gives them nor defines which onset
property its universal no-go excludes.  The finite square-root rate ceiling
itself survives, and the card correctly does **not** extend that ceiling to
mechanisms carrying more than pair multiplicity.  The audit record is
`harness/logs/l613_eulerian_scope_finding.txt`.

Fresh execution of the frozen author driver printed fourteen PASS rows,
`FAILURES: none`, exited zero, and produced a byte-identical `results.json`
(SHA-256
`50308b7c398870c46603162639ba480e406402f248896986dcc4b6f5f51b9b9e`).
That run also exposes three evidence-surface failures: the evidence index
says thirteen checks; its “exact” price calculation uses binary floats; and
`Cp_vertical_family_low_landings_are_few` is the tautology
`max_vertical <= DMAX`.  The corresponding logs are
`author_l613_main.txt`, `author_l613_json_cmp.txt`,
`l613_check_count_finding.txt`, `l613_exactness_note_finding.txt`, and
`l613_vertical_check_decoration.txt`.

The independent exact rerun was:

```sh
python3 .fractal/main.collatz.g1.verify_supply_package/harness/verify_l613.py \
  --saturation-max-n 2000 --max-anchor-hops 160 --max-span 3 \
  --max-window-n 50 --max-word-parameter 5 --max-word-depth 40 \
  --fresh-symbol-count 500 --log-terms 128
```

It printed 24/24 checks and `RESULT PASS` in
`harness/logs/independent_l613_green.txt`.  Every decision used `int` or
`Fraction`; the \(\log2\) price was enclosed by exact rational partial sums.
The structurally disjoint reproduction leg used FKM Lyndon concatenation,
not the author's Hierholzer adjacency-stack walk.  It also directly
enumerated exponent words, recovered rank by a valuation left inverse,
generated real anchors algebraically rather than by the author's
enumeration route, checked bounded windows, and constructed the fresh-symbol
infinite extensions.

Six bounded mutations—`drop-loops`, `word-length`, `force-faster`,
`swap-d2`, `drop-distinctness`, and `drop-odd-step`—each printed a named
failure and `RESULT FAIL` and exited nonzero.  The real `swap-d2` witness is
the \(2^{64}-1\), \(W=1\), \(N=50\), \(t=80\) window with
\(D=47,B=1\); the real `drop-distinctness` witness repeats source anchor 1
at indices 129 and 130.  Every run included
\(2^n-1,2^n-3,2^n-5\) for \(n=64,257,1024,2000\).  Commands, failing
inputs, disjointness, and exactness are preserved in `harness/README.md`;
all seven outputs are under `harness/logs/independent_l613_*`.

## L613 (e) Dependencies

The filing-time parent-ledger read and pin-to-live comparisons are preserved
in `harness/logs/live_dependency_check_l613.txt`.  The parent tip was
`cb89e6c3f02b6c8ac7b224321f5bde607701fdcc`.  L29, L379, L580, L611, and
L612 were byte-identical between the frozen pin and live parent.  L613's
live card differed only in its `updated` metadata and a roadmap link to
L614; its statement, proof, evidence, and declared dependencies were
unchanged.  Accordingly the frozen and live dependency readings below are
the same; the roadmap-only move creates no hold.

L613 declares exactly `[L29, L379, L580, L611, L612]`.

- **L29(i): satisfied.**  Its pairwise-distinctness clause is used exactly
  at the orbit-occurrence injection, and its live ledger row meets the
  external dependency threshold with no stale mark.
- **L379: satisfied.**  Its positive shortcut-\(T\) anchor coordinates and
  THEOREM U carry the dynamical form, and its live ledger row meets the
  threshold with no stale mark.
- **L580(b): failed.**  The endpoint-only bridge identity is load-bearing
  and is cited rather than reproved.  L580 is outside this four-row batch and
  its live row is tier 0, so the contract makes this edge fail outright.
  L580's earlier refuted-as-stated adjudication left the particular bridge
  algebra standing, but fragment survival does not satisfy the external
  dependency rule.
- **L611: failed under the batch rule.**  Coefficient-uniform ESS and the
  \(B_W\) specialization are load-bearing.  L611 was audited earlier in this
  report and filed `refuted-as-stated`; hence the cited row did not pass.
  Its ESS theorem and \(B_W\) specialization survived that refutation, but
  the frozen row as a whole did not.
- **L612: failed under the batch rule.**  Its normalization, fixed
  rank-\(2W+1\) group, nondegeneracy transfer, and visit-once assembly are
  explicitly imported.  L612 was audited immediately before L613 and filed
  `refuted-as-stated`; hence this batch-internal edge also does not pass.
  The cited algebraic fragments survived, but that does not change the
  row-level rule.

The published ESS theorem is literature carried through L611, not a separate
ledger row.  There is no citation cycle.  Part (e) therefore fails
independently at L580, L611, and L612 under both the frozen and live-card
readings.

## L613 Verdict

**refuted-as-stated**

The full pinned subject is false because clause (f) states an incorrect exact
threshold for every even \(M\).  Independently, the pinned proof does not
entail the infinite-sequence onset/rarity no-go from its finite Eulerian word,
three evidence notes/checks fail their own claims, and three load-bearing
dependency edges fail part (e).  Conditional on repaired, passing L580(b),
L611, and L612 carriers, the orbit-free pair count, vertical-family bound,
orbit census, diversity inequality, window-record law, finite Eulerian
sharpness construction, and square-root ceiling survived the strongest
attacks.  The no-go's stated restriction to pair-multiplicity currency also
survived; no ceiling on richer mechanisms was claimed.

## Batch ordering

The binding order was L610, L611, L612, L613, and all four rows are now filed
in that order as `refuted-as-stated`.  L612's L611 citation and L613's
L611/L612 citations are batch-internal and would satisfy part (e) only when
the earlier cited row passed; none did.  L591 and L580 are outside this
batch, so the batch-internal rule cannot repair those external edges.  There
are no citation cycles and no docket row remains undischarged.

***
