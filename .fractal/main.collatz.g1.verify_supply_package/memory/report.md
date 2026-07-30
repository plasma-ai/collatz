---
name: report
desc: Adversarial verification report for the frozen L610--L613 supply package.
tags: []
sources: []
created: 2026-07-30T14:10:33Z
updated: 2026-07-30T14:10:33Z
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
- **Imported-card read:** `math/g1_tower/L591_linear_forms_import_row/_index.md`
  and its `evidence/_index.md` at the frozen commit, specifically repaired
  clauses (A.4), (C.2), and (C.3).
- **Ledger reads:** `math/lemmas.md` at the frozen commit and the committed
  `main.collatz.g1:math/lemmas.md` at verdict filing.
- **Independent harness:**
  `.fractal/main.collatz.g1.verify_supply_package/harness/verify_l610.py`,
  with commands and arithmetic discipline in
  `.fractal/main.collatz.g1.verify_supply_package/harness/README.md`.
- **Preserved logs:** `.fractal/main.collatz.g1.verify_supply_package/harness/logs/`.
  The 11-file frozen listing is `frozen_listing.txt`; the three author runs
  are `author_main.txt`, `author_two_run_sweep.txt`, and
  `author_resolve_recheck.txt`; the independent green and mutation-red logs
  are named `independent_leg_*`.

The verification subject is the complete pinned L610 `statement:` field and
all pinned card/evidence notes. L611--L613 are pending in the binding order
below.

## Independence

The filing-time command output is preserved in
`harness/logs/filing_isolation.txt`.

1. **Committed-clean isolation.** `git status --short --branch` printed only
   the authorized first-commit seed directory
   `.fractal/main.collatz.g1.verify_supply_package/`; no project path outside
   that seed was modified. `git log --merges main.collatz.g1..HEAD` printed
   nothing. Thus the committed project baseline is clean and the branch has
   no merge commit.
2. **Unmoved merge-base.** Both the initial and filing-time
   `git merge-base HEAD main.collatz.g1` are
   `4baa7f02ed7c86a9e66dea1b93b5f1f499e5e4d9`; `HEAD` is that same commit.
   The parent tip read for the dependency filing was
   `cb89e6c3f02b6c8ac7b224321f5bde607701fdcc`.
3. **Resolving pin.** `git cat-file -e
   837cce4d04f7ea8f7e5a7578a0c5de1de2d27382^{commit}` succeeded.
4. **Archived artifact.** A fresh `git archive` of the L610 tree, repaired
   L591 tree, and pinned ledger produced 11 files; its sorted listing matched
   `harness/logs/frozen_listing.txt` exactly. Every judged byte was read from
   this archive, never from a claim working tree.

`fractal radio subs --json` printed `[]`. No subscription was created.
Passive inbox listings showed UUIDs `9D82A4D4` and `2CA15BF1`, both from the
commissioning parent at priority 7. Neither subject was KILL/STOP, so neither
body was opened. No agent was spawned and no upstream branch was merged,
pulled, rebased, or checked out.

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

Pending in docket order.

## L611 (b) Checklist

Pending in docket order.

## L611 (c) Weakest steps

Pending in docket order.

## L611 (d) Strongest attack

Pending in docket order.

## L611 (e) Dependencies

Pending in docket order.

## L611 Verdict

Pending in docket order.

## L612 (a) Restatement

Pending after L611.

## L612 (b) Checklist

Pending after L611.

## L612 (c) Weakest steps

Pending after L611.

## L612 (d) Strongest attack

Pending after L611.

## L612 (e) Dependencies

Pending after L611.

## L612 Verdict

Pending after L611.

## L613 (a) Restatement

Pending after L612.

## L613 (b) Checklist

Pending after L612.

## L613 (c) Weakest steps

Pending after L612.

## L613 (d) Strongest attack

Pending after L612.

## L613 (e) Dependencies

Pending after L612.

## L613 Verdict

Pending after L612.

## Batch ordering

The binding order is L610, L611, L612, L613. L610 is filed first. L611 is
next; L612 is audited only after L611 because its L611 citation is
batch-internal and satisfies part (e) if and only if L611 itself passes this
report. L613 is last. L591 is outside this batch, so L610 cannot use the
batch-internal rule for it.

***
