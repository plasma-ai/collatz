---
name: report
title: Garcia–Tal FLOOR verification report
desc: |
  The isolated adversarial report on the frozen Garcia–Tal-to-FLOOR
  composition, including source fidelity, all six attack rungs, the
  canonical checklist, independent exact-arithmetic reproductions, and
  the dependency dual reading.
tags: []
sources: []
created: 2026-07-30T02:29:00Z
updated: 2026-07-30T02:29:00Z
---

# Garcia–Tal FLOOR verification report

## Header

**Vehicle:** `main.collatz.verify_garcia_tal`.

**Branch:** `main.collatz.verify_garcia_tal`.

**Corpus statement pin:** `71976067e392dbeda874cf4c175938d8bd125ee7`.

**Outcome standing:** this is the verifier's author-recorded report.  It does
not promote any claim or assign a tier; grading and any adoption belong to the
commissioning parent.

The rooted worktree and node paths used in this pass were

```text
/Users/aturner/plasma/collatz/.worktrees/main.collatz.verify_garcia_tal
/Users/aturner/plasma/collatz/.worktrees/main.collatz.verify_garcia_tal/.fractal/main.collatz.verify_garcia_tal
```

Writing below `WORKTREE` for the first path and `NODE` for the second, the
files and pages read were:

- governing and working inputs:
  `WORKTREE/README.md`, `NODE/NODE.md`,
  `NODE/plans/2026-07-30T02:08:54.184Z-29.2-gt_floor_iter2_checklist_report_verdict.md`,
  `NODE/skills/fractal/SKILL.md`, `NODE/skills/radio/SKILL.md`,
  `NODE/skills/memory/SKILL.md`, `NODE/skills/wiki/SKILL.md`,
  `NODE/scripts/setup.sh`, `NODE/scripts/test.sh`, `NODE/scripts/lint.sh`,
  `NODE/memory/blind_checks.md`, `NODE/memory/findings.md`, and
  `NODE/memory/audits.md`;
- frozen primary artifact:
  `NODE/frozen/garcia_tal_dossier/MANIFEST.sha256`,
  `NODE/frozen/garcia_tal_dossier/official.pdf`,
  `NODE/frozen/garcia_tal_dossier/page-4.png`,
  `NODE/frozen/garcia_tal_dossier/page-5.png`,
  `NODE/frozen/garcia_tal_dossier/FORMULATION.md`,
  `NODE/frozen/garcia_tal_dossier/AUDIT.md`,
  `NODE/frozen/garcia_tal_dossier/audit.py`, and
  `NODE/frozen/garcia_tal_dossier/audit_output.txt`, together with the other
  manifest-read payloads `heppner_fetch_headers.txt`, `source.pdf`,
  `source.txt`, `source_numbered.txt`, `source_compare.txt`, and
  `source_info.txt` under that same frozen root;
- pages extracted by `git archive` from the corpus pin, never from a working
  tree:
  `NODE/tmp/pin71976067_29_2/wiki/nodes/verify.md`,
  `NODE/tmp/pin71976067_29_2/math/g2_divergence/L393_exact_factorization/_index.md`,
  `NODE/tmp/pin71976067_29_2/math/g2_divergence/L393_exact_factorization/_proof.md`,
  `NODE/tmp/pin71976067_29_2/math/g2_divergence/div/L325_divclose_equivalence_package/_index.md`,
  and
  `NODE/tmp/pin71976067_29_2/math/g2_divergence/div/L325_divclose_equivalence_package/_proof.md`;
- the live ledger, read without a merge as
  `git show main.collatz:math/lemmas.md`, restricted for the L34, L325,
  L393, and L526–L529 rows;
- preserved verifier harness files
  `NODE/memory/harness/{b1_bound_summation,b2_chernoff,d1_reverse_lift,r5_twin}/`,
  in each case `README.md`, `check.py`, `output.txt`, and
  `negative_control.txt`;
- freshly printed verifier artifacts under `NODE/tmp/execute/29.2/`:
  `manifest_check.txt`, `inbox_metadata.json`, `subscriptions.json`,
  `isolation_recheck.txt`, `pin_extracted_files.txt`,
  `official_pdfinfo.txt`, `official_layout.txt`,
  `live_ledger_rows.txt`, `live_ledger_rows_final.txt`,
  `checklist_sweep.md`,
  `b1_bound_summation.txt`, `b2_chernoff.txt`,
  `d1_reverse_lift.txt`, `r5_twin.txt`, their zero-byte diff files,
  `negative_controls/*.txt`, and
  `author_audit/{rerun_output.txt,diff.txt,substantive.diff}`.

The official PDF was read directly through a fresh six-page layout extraction
and visual inspection of source pages 248–249.  The independent theorem
restatement was checked against those glyphs, not inferred from `AUDIT.md`.

The frozen manifest was rerun before the dossier was adjudicated.  Its full
printed result was:

```text
audit_output.txt: OK
AUDIT.md: OK
audit.py: OK
FORMULATION.md: OK
heppner_fetch_headers.txt: OK
official.pdf: OK
page-4.png: OK
page-5.png: OK
source_compare.txt: OK
source_info.txt: OK
source_numbered.txt: OK
source.pdf: OK
source.txt: OK
```

All 13 manifested payloads passed.  The seed description mentions a
`SUMMARY.md` which is absent from both the frozen directory and the manifest;
this is a seed-description defect, not a custody mismatch.  No frozen file was
edited.

The objective explicitly authorizes creating git commits on this node's branch
at the COMMIT step, and mid-iteration when a step calls for it; running git
push yourself is never authorized.

## Independence

The verifier was commissioned blind and remained blind through filing.

- The first PREPARE command record found two automatically wired
  subscriptions, `main.collatz/outbox` and `main.collatz/public`.  Both were
  removed before any feed read; no message was consumed through them.
  Every later `fractal radio subs --json` result, including the execute-time
  result in `NODE/tmp/execute/29.2/subscriptions.json`, was the empty array
  `[]`.  No subscription was added.
- Every passive inbox listing returned zero total messages.  The latest
  `fractal radio messages --json` artifact is
  `NODE/tmp/execute/29.2/inbox_metadata.json` and contains `[]`.  Therefore
  there are no arrival UUIDs to list.  No inbox body, feed, reply, or thread
  was opened, and no KILL/STOP directive arrived.
- The latest PREPARE began committed-clean, with no `MERGE_HEAD`; the branch
  had exactly one ordinary verifier commit beyond its recorded base.  During
  execution, a fresh `git rev-parse -q --verify MERGE_HEAD` again printed
  `absent`.
- `git log --merges main.collatz..HEAD` printed no merge commit.
- The first recorded merge-base against `main.collatz` was
  `d07c755a4423f180552b3d97e12c9ae3c49337fa`.  Both the latest PREPARE and
  the execute-time recheck printed that identical hash.  After EXECUTE
  closed, the commissioning root's own 1.8 PREPARE merged this branch
  outward (`29cf6ae8 merge main.collatz.verify_garcia_tal`, tip
  `a4704788ed8a73ab7c6cef0aa2532ca27a86d24e`), so at audit time
  `git merge-base HEAD main.collatz` prints this branch's own commit
  `c8093002729991a5015e760efc9041ca4ce79ee5`.  Audit-time probes
  established the pre-adjudicated cause exactly: this branch's commits are
  ancestors of the parent, `git log main.collatz..HEAD` is empty (nothing
  upstream entered this blind worktree), and there is no merge commit and
  no `MERGE_HEAD` here.  Per the commissioning parent's standing
  pre-adjudication term the cause is recorded, the base is re-recorded at
  `c8093002729991a5015e760efc9041ca4ce79ee5`, and the pass proceeds
  without a hold.  Nothing read by this verifier changed: the dossier is
  frozen, the pinned pages came from the pin, and both live-ledger reads
  are quoted at their stated tips.
- `git cat-file` resolved both the mandate pin
  `5a653c701af5d55cf8c7e46b001febf8b2d43c72` and the corpus pin
  `71976067e392dbeda874cf4c175938d8bd125ee7` as commits.
- The checklist, L393, and L325 pages were read from a fresh
  `git archive 71976067e392dbeda874cf4c175938d8bd125ee7 ...` extraction stamped
  in `NODE/tmp/pin71976067_29_2/EXTRACTION.txt`, never from their worktree
  copies.  The dossier came only from the verifier's frozen copy.  The scout's
  live scratch was not read.

These facts are recorded from command output in
`NODE/memory/blind_checks.md` and
`NODE/tmp/execute/29.2/isolation_recheck.txt`; they are not retrospective
assumptions.

## GT-FLOOR

### (a) Claim restated in my own words

Fix integers \(d\ge 2\) and \(M>d\) with \((M,d)=1\) and
\(M<d^{d/(d-1)}\), and fix a complete representative system \(R_d\) modulo
\(d\).  Garcia–Tal's Hasse map is

\[
H(x)=
\begin{cases}
x/d,&d\mid x,\\[2mm]
(Mx-\phi(Mx))/d,&d\nmid x,
\end{cases}
\]

where \(\phi\) selects the representative in \(R_d\).  On
\(\mathbb N^*\), define synchronized collision equivalence by

\[
u\sim v\quad\Longleftrightarrow\quad
\exists r\in\mathbb N,\ H^r(u)=H^r(v).
\]

Let \(P\) contain exactly one representative of each equivalence class.
Garcia–Tal Theorem 1, literally, says:

> Every such complete transversal \(P\) has Banach density zero.

The quantitative statement used here is bound (6) in its proof.  Proposition
1 provides \(\delta _1,\delta _2\in(0,1)\), depending only on the fixed
\((M,d)\), and

\[
\begin{aligned}
N(k)&=\lfloor\log_d k\rfloor,\\
g(k)&=\#\{1\le n\le k:H^{N(k)}(n)\ge n k^{-\delta _1}\},\\
g(k)&=O(k^{\delta _2}).
\end{aligned}
\]

Then, for every \(a,k\in\mathbb N^*\) and every complete transversal \(P\),

\[
\tag{GT(6)}
\#\bigl(P\cap\{a,a+1,\ldots,a+k-1\}\bigr)
\le
2(\lfloor\log_d k\rfloor+1)
\bigl(k^{1-\delta _1}+g(k)\bigr).
\]

The implied constant in the \(O\)-bound is map-level: after \(M,d,R_d\) are
fixed it does not depend on \(a,k,P\), an orbit, or its starting height.

The words “for every infinite Collatz orbit” do **not** occur in Theorem 1.
They are the quantitative consequence of Corollary 1.  If an orbit set
\(\mathcal O(n)\) is infinite, two distinct values on it cannot collide after
the same number of further steps: such a collision would make the deterministic
tail periodic and the orbit set finite.  Thus its values lie in distinct
\(\sim\)-classes, and a complete transversal may be chosen with
\(\mathcal O(n)\subseteq P\).  Inclusion transports GT(6), with its same
map-level constants, to this one fixed orbit.

For \(d=2\), \(M=3\), and \(R_2=\{0,-1\}\), \(H\) is exactly

\[
T(x)=
\begin{cases}
x/2,&x\text{ even},\\
(3x+1)/2,&x\text{ odd}.
\end{cases}
\]

The audited composition claims that every divergent positive \(T\)-orbit has

\[
\sum_{y\in\mathcal O_T(n)}\frac1y<\infty.
\]

Its successive odd values \(x_0,x_1,\ldots\) form a subseries, so
\(\sum_p1/x_p<\infty\).  This is FLOOR as defined at the pin in L393.  The
further corpus-coordinate sentence “hence kill(DIV) and kill(FD)” uses
L393(a)'s factorization and is treated under the dual dependency reading in
part (e).

### (b) Item-by-item canonical checklist verdicts

The source of this list is the pinned `wiki/nodes/verify.md`.  It contains
eight canonical bullets and eight named-pattern bullets.  The two neighbouring
disciplines which that page points elsewhere are, per the report contract, not
additional (b) line items.

1. **"almost all" quietly upgraded to "all" — NOT HIT.**  The proof does
   not infer a per-orbit result from an almost-all seed census.  Each fixed
   infinite orbit is embedded whole into a collision-free transversal, and
   GT(6) applies to that transversal in every window.
2. **induction that presupposes termination — NOT HIT.**  Lemma 1 and the
   affine/carry formulas are finite-depth inductions.  No Collatz orbit is
   assumed to terminate.
3. **probabilistic or averaging heuristics presented as proofs — NOT HIT.**
   The binomial tail counts parity words exactly; the word/residue bijection
   turns it into a deterministic integer census, and the exponential bound has
   an exact analytic certificate.
4. **circular use of a statement equivalent to Collatz — NOT HIT.**
   Injectivity follows from determinism conditional on an infinite orbit.  The
   proof establishes sparsity conditional on divergence and never assumes that
   divergent orbits do not exist.
5. **exceptional sets dropped from density arguments — NOT HIT.**  The
   exceptional term \(g(k)\) remains explicit in GT(6).  Its internal proof
   pays both \(n\le k^{4/5}\) and the large-parity-tail family.
6. **2-adic conjugacy misuse — true-for-the-shift is not true-for-the-integers
   — NOT HIT.**  Finite parity words are used only through their exact residue
   classes modulo \(2^N\).  Archimedean seed size and integer translation are
   subsequently essential; no infinite 2-adic itinerary is promoted to an
   integer orbit.
7. **finite verification (~2^71) cited as more than base-case coverage —
   NOT HIT.**  Arbitrary depth is carried by induction and an analytic tail
   inequality.  The finite sweeps are explicitly only checks.
8. **convergence of a relaxed or averaged system standing in for the actual
   orbit — NOT HIT.**  The specialization is the actual shortcut map, and the
   final reciprocal sum is over its actual distinct orbit values.  Word
   averaging is only an exact residue count.
9. **Model-class transport instead of entailment — NOT HIT.**  GT(6)'s
   hypotheses require integer residues, additions by \(2^N\), ordered seed
   sizes, and integer windows.  They do not transport to a ghost extension.
10. **Uniformity over an infinite family asserted from finitely many
    instances — NOT HIT.**  GT(6) is source-uniform in \(a,k,P\); the internal
    bound \(g(k)\le3k^{199/200}\) is proved for every \(k\ge2^{29}\), not
    extrapolated from its census rows.
11. **Consequence sentences are claim surfaces — NOT HIT mathematically.**
    The reciprocal-convergence consequence was re-summed independently with
    every early block paid.  The downstream kill sentence was also attacked;
    its current tier-0 dependency is exposed in (e), not silently treated as
    graded evidence.  A separate false consequence sentence in the pinned
    L393(b) target page is reported exactly in (e); it is not a premise or
    conclusion of the GT-FLOOR composition and does not alter this
    target-scoped verdict.
12. **Sequence quantifiers carry inventory bounds in the claim text — NOT
    HIT.**  The inventories are the actual values of one infinite orbit, a
    containing transversal, every positive window, and all dyadic blocks.
    No statement about an unbounded sequence is inferred from an unnamed
    bounded inventory.
13. **Reproducibility notes are claims — NOT HIT.**  The frozen author
    harness reproduced substantively, and all four keeper commands reproduced
    byte-for-byte.
14. **Verdict words spelled in full — NOT HIT.**  Every verdict-bearing
    surface here uses `refutation-failed` or `refuted-as-stated` in full.
15. **Certified-bracket functions fail loudly — NOT HIT.**  No
    cap-exhaustible numerical enclosure drives the paper proof.  B2's exact
    Taylor/geometric bracket rejects an invalid tail ratio and asserts the
    certified inequality before success.
16. **A harness leg with no failing input is decoration — NOT HIT.**  Fresh
    negative controls made B1, B2, and D1 exit 1 and R5 exit 2 on their named
    mutations.  Each leg also prints its smallest or empty-family boundary.

Checklist total: 16 filed verdicts, no hit and no silence.

### (c) Attack ladder and re-derivations

#### Rung 1 — source fidelity

The paper's Theorem 1 is a theorem about integer-seed transversals, not
literally a theorem about each orbit.  Bound (6), however, is stated in the
proof for **all** positive \(a,k\) and every complete transversal.  Corollary 1
then supplies the orbit-to-transversal embedding.  The theorem, bound, and
corollary are distinct source statements; the dossier's gloss compresses them
but does not change their combined quantifiers.

The constants \(\delta_1,\delta_2\) depend on the fixed Hasse map.  The
constant hidden in \(g(k)=O(k^{\delta_2})\) is also map-level.  None depends
on the window location, the chosen transversal, or the orbit seed.

**RUNG-1 VERDICT: holds.**

#### Rung 2 — the bridge

The historic quantifier-transport attack fails for a precise reason.  If
\(u=T^i(n)\) and \(v=T^j(n)\), \(i<j\), and
\(T^r(u)=T^r(v)\), then
\(T^{i+r}(n)=T^{j+r}(n)\).  The tail is thereafter periodic with period
\(j-i\), so the orbit set is finite.  Therefore all distinct points of an
infinite orbit occupy distinct synchronized classes.  Choosing those values as
their class representatives gives a \(P\) containing the whole orbit, and
GT(6) bounds its occupancy by inclusion.

Now put \(B_j=[2^j,2^{j+1})\), \(a=k=2^j\).  If
\(g(k)\le C_0k^{\delta_2}\) for \(k\ge k_0\), then for every sufficiently
large \(j\),

\[
\begin{aligned}
\sum_{y\in\mathcal O(n)\cap B_j}\frac1y
&\le 2^{-j}\#(\mathcal O(n)\cap B_j)\\
&\le
2(j+1)\left(
2^{-\delta_1j}
+
C_0\,2^{-(1-\delta_2)j}
\right).
\end{aligned}
\]

The plus sign between the two power savings is load-bearing and is retained
here.  Both linear-geometric series converge because
\(\delta_1>0\) and \(1-\delta_2>0\).  Each omitted early block contains at
most \(2^j\) positive integers and contributes at most \(1\), so finitely many
early blocks cost finitely.

A divergent orbit cannot repeat a value, hence its time-indexed reciprocal sum
equals its set sum.  No clock multiplicity is discarded.

Keeper B1 performs this summation with exact integers and
`fractions.Fraction`, using the explicit internal constants
\((\delta_1,\delta_2,C_0)=(1/20,199/200,3)\).  It certifies rational
geometric majorants, pays blocks \(0\) through \(28\), and reconstructs the
entire tail exactly.

**RUNG-2 VERDICT: holds.**

#### Rung 3 — convention seams

For Lemma 3 put
\(\beta=2^{\lfloor\log_2k\rfloor}\), so \(\beta\le k<2\beta\).
The source asks for \(z_1\in\mathbb N^*\) with
\(z_1\beta<x\le(z_1+1)\beta\); this fails when \(1\le x\le\beta\).
The universal choice is

\[
z_1=\left\lfloor\frac{x-1}{\beta}\right\rfloor\in\mathbb N.
\]

For \(y=x+t\), \(0\le t<k\), let \(a=y-z_1\beta\).  Then
\(1\le a\le\beta+k-1\).  If \(a\le k\), the first residual is in
\([1,k]\).  If \(a>k\), then

\[
1\le a-\beta\le k-1,
\]

so the second residual is in \([1,k]\).  This includes \(x=1\),
\(x=\beta\), and \(k=1\).  If the selected translate is \(z=0\),
Proposition 2 already gives the collision, so Lemma 2 needs no extension to a
positive shift of zero.  The printed \(z_1\in\mathbb N^*\) is thus a genuine
boundary typo with a valid minimal repair, not a broken lemma.

The paper's \(d=2,M=3,R_2=\{0,-1\}\) clock is the same shortcut \(T\) as
L325.  If \(x_p\) is odd and \(v_p=v_2(3x_p+1)\), then

\[
x_{p+1}=\frac{3x_p+1}{2^{v_p}}
\]

is reached after exactly \(v_p\) shortcut steps: one shortcut odd step and
\(v_p-1\) even halvings.  Thus the L325 odd-point sequence is literally a
subsequence of the paper orbit.  Convergence of the full distinct-value sum
proves the exact L393 FLOOR sum without a \(v_p\)-weighted substitution.

**RUNG-3 VERDICT: holds.**

#### Rung 4 — Heppner removal

The cited input needed by the paper is an all-\(k\) estimate, not a finite
census:

\[
g(k)=\#\{1\le n\le k:T^{\lfloor\log_2k\rfloor}(n)
\ge nk^{-\delta_1}\}=O(k^{\delta_2}).
\]

The internal replacement proves this strength.  Let
\(N=\lfloor\log_2k\rfloor\), and let \(q\) be the number of odd steps in the
first \(N\) shortcut steps.  Finite induction gives

\[
2^NT^N(n)=3^q n+c,\qquad 0\le c\le3^N-2^N.
\]

Take \(\delta_1=1/20\).  Pay the at most \(k^{4/5}\) values with
\(n\le k^{4/5}\).  If \(n>k^{4/5}\), \(k\ge2^{29}\), and \(n\) is
exceptional, then

\[
\frac c{2^N}<\left(\frac32\right)^N
\le k^{7/10}
\le\frac12k^{3/4}
<\frac12nk^{-1/20}.
\]

Here \(3^{10}<2^{17}\) proves
\(\log_2(3/2)<7/10\), and \(k^{1/20}\ge2\).  Hence

\[
3^q>\frac14k^{19/20}.
\]

If \(q<11N/20\), then \(3^5<2^8\) gives
\(3^q<2^{22N/25}\), whereas the lower bound is at least
\(2^{19N/20-2}\).  These are incompatible for \(N\ge29\), since
\((19/20-22/25)N=7N/100>2\).  Thus every large-\(n\) exception has
\(q\ge11N/20\).

Every length-\(N\) parity word determines one residue modulo \(2^N\):
two inputs with the same word have the same \(q,c\), so
\(2^N\mid3^q(n-n')\) and hence \(n\equiv n'\pmod{2^N}\).  Conversely,
congruent inputs retain congruence modulo one lower power after each equal
parity branch.  With \(2^N\) words and residues this is a bijection.  Because
\(2^N\le k<2^{N+1}\), each residue occurs at most twice in
\(\{1,\ldots,k\}\).

The exact word tail obeys

\[
2^{-N}\sum_{q\ge11N/20}\binom Nq\le e^{-N/200}.
\]

An independent rational certificate takes \(y=11/9\) and

\[
A=\frac{10^{20}}{9^9\,11^{11}}.
\]

The moment bound has twentieth power \(A\), and the exact inequality
\(Ae^{1/10}\le1\) gives the displayed tail for every \(N\).  Therefore the
large-\(n\) exceptions number at most

\[
2^{N+1}e^{-N/200}\le2k^{199/200},
\]

where \(\log k<(N+1)\log2<N\) for \(N\ge29\).  Adding the small-\(n\)
family yields

\[
g(k)\le3k^{199/200}\qquad(k\ge2^{29}).
\]

This discharges the cited proposition at the exact uniform strength used.
The finite census rows are not part of the universal inference.

The frozen `audit.py` was copied to scratch and rerun with the bounded command

```sh
python3 NODE/tmp/execute/29.2/author_audit/audit.py \
  --max-n 700 --max-depth 12 --max-shift 14 \
  --max-k 128 --max-x 512 --census-power 18
```

It printed `OVERALL PASS`, 136500 affine checks, 4096 depth-12 parity words,
and 4227072 translation checks.  Its substantive output matched the frozen
output exactly.

The structurally disjoint leg is
`NODE/memory/harness/d1_reverse_lift/check.py`, rerun as

```sh
python3 NODE/memory/harness/d1_reverse_lift/check.py \
  --max-depth 12 --max-k 128 --max-x 512
```

The author enumerates residues forward while building the affine \((q,c)\)
carrier and loops over every \((k,x,y)\) translation triple.  D1 instead
recursively lifts parity prefixes, never computing a carry, and proves the
translation bounds algebraically while obtaining the count from
\(512\sum_{k=1}^{128}k\).  These routes do not share the author's
affine-carrier or triple-loop bug classes.  D1 reproduced exactly and its
mutated lift multiplier failed.

The other exact keeper commands rerun were:

```sh
python3 NODE/memory/harness/b1_bound_summation/check.py \
  --start-j 29 --partial-end 400
python3 NODE/memory/harness/b2_chernoff/check.py \
  --min-depth 29 --max-depth 200
python3 NODE/memory/harness/r5_twin/check.py \
  --sign -1 --max-n 300 --max-depth 12 --census-power 18
```

All four keeper outputs agreed byte-for-byte with their preserved
`output.txt` files.  They use only exact integers and
`fractions.Fraction`; no floating-point value lies on a pass/fail path.  B1,
B2, D1, and R5 are **flagged as keeper-leg candidates for root adoption**.
This verifier does not adopt or grade them.

**RUNG-4 VERDICT: holds.**

#### Rung 5 — fence duty

The exact Archimedean consumption site is the exceptional-drop census

\[
g(k)=\#\{1\le n\le k:T^{\lfloor\log_2k\rfloor}(n)
\ge nk^{-1/20}\}.
\]

Its load-bearing split \(n\le k^{4/5}\) versus \(n>k^{4/5}\), followed by

\[
\frac c{2^N}<\frac12nk^{-1/20},
\]

compares a parity prefix with the ordered magnitude of its actual integer
representative at interval scale \(k\).  A parity word alone cannot decide
that comparison.  Lemma 3 then uses addition by actual multiples of
\(2^{\lfloor\log_2k\rfloor}\), and the bridge uses actual Archimedean
dyadic windows.  These are explicit consumption sites satisfying the
disjunctive L393(c) fence.

For the twin choose \(R_2=\{0,1\}\).  Then

\[
T_-(n)=
\begin{cases}
n/2,&n\text{ even},\\
(3n-1)/2,&n\text{ odd},
\end{cases}
\]

and the Garcia–Tal hypotheses still hold.  The signed carrier is

\[
2^NT_\pm^N(n)=3^q n\pm c,\qquad0\le c\le3^N-2^N.
\]

For the minus sign, an exceptional non-drop directly implies

\[
\frac{3^qn}{2^N}\ge nk^{-1/20},
\]

because the carry is subtracted.  The same \(q\ge11N/20\) and binomial
tail argument gives

\[
g_-(k)\le2k^{199/200}\qquad(k\ge2^{29})
\]

without a small-\(n\) payment.  Garcia–Tal plus the same bridge therefore
proves reciprocal convergence for every infinite \(3n-1\) shortcut orbit.

This is consistent with L393(c)'s expressly layer-limited
\(+1\)-exclusivity.  At odd-to-odd time,

\[
y_{p+1}-y_p=
\begin{cases}
+1/(3R_p),&3n+1,\\
-1/(3R_p),&3n-1.
\end{cases}
\]

The minus ledger consequently has the automatic positive bound
\(\sum_{q<p}1/R_q=3(x_0-y_p)<3x_0\); the plus ledger banks increasing
surplus.  Garcia–Tal's window sparsity is a different layer and asserts
neither existence nor convergence of an orbit.  There is no twin
contradiction.

**RUNG-5 VERDICT: holds.**

#### Rung 6 — fixture consistency

The terminal implication

\[
\#(\mathcal O\cap[2^j,2^{j+1}))
=O((j+1)2^{\alpha j}),\quad\alpha<1
\quad\Longrightarrow\quad
\sum_{y\in\mathcal O}\frac1y<\infty
\]

is model-agnostic.  Its power-saving premise is not.  Garcia–Tal obtains that
premise only for subsets of \(\mathbb N^*\) under the arithmetic Hasse map.
An L34-style extension \(\mathbb N^*\sqcup G\) gives abstract ghost points no
residue modulo \(2^N\), no operation \(g\mapsto g+r2^N\), and no
Archimedean affine formula.  Lemmas 1–3 and the exceptional seed census
therefore do not give GT(6) for a transversal containing the ghost ray.

The specific L34 geometric ghost already has a convergent reciprocal sum.  A
hypothetical slow divergent ghost with divergent reciprocal sum would have
large dyadic occupancy and violate the power-saving premise; the proof cannot
be run verbatim on it.  Hence the bridge is not class-transportable.

**RUNG-6 VERDICT: holds.**

### (d) Strongest attack attempted

The strongest attack was the historic seed-census-to-single-orbit quantifier
transport.  Banach density zero alone would not suffice: a zero-density set
can still have a divergent reciprocal sum, and a statement about almost all
starting seeds says nothing by itself about one exceptional divergent orbit.
Had the paper supplied only either of those statements, the composition would
have failed.

The attack failed because the source supplies two additional facts:

1. synchronized collision-freedom lets **every fixed infinite orbit** be
   embedded as a subset of a complete transversal; and
2. the proof of Theorem 1 supplies the explicit, window-uniform power-saving
   bound GT(6), not merely its qualitative Banach-density limit.

The containing transversal may depend on the orbit, but the constants do not.
The exact dyadic summation then closes.  Separate attacks on starting-height
uniformity, time multiplicity, the \(z_1=0\) boundary, arbitrary-depth
Chernoff strength, the \(3n-1\) twin, and ghost transport also failed for the
reasons derived above.

### (e) Dependency check and dual reading

The live ledger was read immediately before drafting from the parent branch's
committed bytes.  It printed:

- L34: `status=proved`, `tier=1`;
- L325: `status=proved`, `tier=1`;
- L393: `status=proved`, `tier=0`;
- L526, L527, L528, and L529: `status=open`, `tier=0`.

The parent branch advanced during execution from
`9ed677a6da57bd9e7be4b34bea258fd99f8384c7` to
`a4704788ed8a73ab7c6cef0aa2532ca27a86d24e`.  A final sanctioned ledger read
at the latter commit left every listed status/tier cell unchanged.  It did
change one sentence of L393(b): the pinned page at
`71976067e392dbeda874cf4c175938d8bd125ee7`,
`math/g2_divergence/L393_exact_factorization/_index.md:34`, says that on
divergent orbits “cofinal tameness and divergent reciprocal sum are
equivalent.”  The proof establishes only

\[
\text{cofinally tame}\Longrightarrow\sum_p1/x_p=\infty;
\]

it does not establish the converse, because the \(R_p\to\infty\),
divergent-sum cell is precisely kill(FD)'s possible scope.  The final live row
has the correct repair: it labels this as one direction only and expressly
does not claim the converse.  This is a real defect in the pinned L393(b)
sentence, with the repair shape just stated.  It does **not** affect L393(a)'s
four-cell factorization, L393(c)'s fence, the definition of FLOOR, or any
Garcia–Tal step consumed here.  This verifier made no corpus edit.

L325 is a lawful tier-1 premise for the shared shortcut/Syracuse convention,
divergent-orbit distinctness, and the odd-point reciprocal equivalences.  The
core conclusion needs even less: once the full actual-orbit sum converges, the
odd-point FLOOR sum is directly a positive subseries.

L34 is used only as a fixture to attack transport, not as a premise proving
FLOOR.  L526–L529 are neither cited nor proved; the dossier correctly
disclaims them.

L393 plays two different roles which must not be conflated:

1. Its definition of FLOOR identifies the target and is well-defined from the
   displayed shortcut map and odd-point series.  In that role L393 is quoted
   definitional material, not a load-bearing tier-0 theorem.
2. Its clause (a) is a load-bearing premise for the additional sentence
   “hence kill(DIV) and kill(FD).”

Accordingly the required dual reading is:

- **Current-ledger reading (L393 remains tier 0):** the Garcia–Tal-to-FLOOR
  mathematical composition survives, but the downstream corpus-coordinate
  kill sentence does **not** satisfy report-contract (e) and must not be
  adopted or cited as independently verified through this report.  It awaits
  an independent grade of L393(a), or must be omitted.
- **Pending-tier reading (L393(a) independently reaches tier at least 1 with
  no stale mark):** FLOOR together with the exhaustive partition of divergent
  orbits in L393(a) yields both kill(DIV) and kill(FD), so the whole downstream
  consequence is licensed.

The set-theoretic partition in L393(a) was also checked directly: for a
positive sequence \(R_p\), either \(\liminf R_p<\infty\), equivalently some
\(W\) has infinitely many \(R_p\le2^W\), or \(R_p\to\infty\).  Crossing
that dichotomy with convergence/divergence of \(\sum1/x_p\) makes FLOOR the
emptiness of exactly the two divergent-sum cells.  This confirms the
mathematics expected under the pending reading, but it does not self-promote
the tier-0 corpus row.

The cited Heppner proposition is no longer an unread dependency: the
classical \(3n+1\) instance needed by GT(6) was proved above at full
all-\(k\) strength.  Garcia–Tal Theorem 1 is the primary source under direct
verification, not a corpus row consumed on authority.  No other
load-bearing dossier citation remains.

Novelty was not adjudicated beyond the frozen primary source.  This report
claims no novelty for the reciprocal-sum corollary.

## Verdicts

**GT-FLOOR verdict: refutation-failed.**

No counterexample, unproved load-bearing mathematical step, quantifier drift,
or canonical banned move survived the attacks.  The theorem-to-orbit bridge,
the power-saving summation, both convention seams, the all-depth exceptional
census, the Archimedean fence consumption, the \(3n-1\) twin, and the ghost
transport check all hold.  The result established by the frozen composition
is:

\[
\boxed{\text{Every divergent positive shortcut Collatz orbit has }
\sum_{p\ge0}\frac1{x_p}<\infty.}
\]

This is a refutation-failed verdict on the mathematical FLOOR composition,
not a proof that divergent orbits exist and not a proof of the Collatz
conjecture.

One adjacent corpus defect was found: the pinned L393(b) overstates a
one-way implication as an equivalence.  Its smallest repair is to retain only
“cofinal tameness forces divergent reciprocal sum,” exactly as the final live
ledger now does.  The GT-FLOOR theorem, L393(a)'s partition, and L393(c)'s
fence survive independently of that sentence.

Under the live ledger's current reading, the further words “hence kill(DIV)
and kill(FD)” remain blocked by L393(a)'s tier-0 dependency.  Under the
pending reading in which L393(a) independently passes, that consequence also
survives.  The dependency hold is explicit and does not turn the audited
FLOOR implication into a refuted-as-stated mathematical claim.

Keeper candidates flagged for the commissioning root are B1, B2, D1, and R5
under `NODE/memory/harness/`; D1 is the required structurally disjoint
reproduction.  Adoption, report grading, and any tier change are exclusively
the commissioning parent's acts.
