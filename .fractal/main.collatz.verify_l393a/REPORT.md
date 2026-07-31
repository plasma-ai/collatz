# L393(a)+(b) independent adversarial verification

**Verdict: refuted-as-stated.**

The four-cell partition, the displayed equivalence
\(\mathrm{FLOOR}\iff\mathrm{kill(DIV)}\land\mathrm{kill(FD)}\), the
fake-DIV-cell emptiness, its one-way scope, the dip-cost inequality, and the
L325(c) currency readings all survive. The statement nevertheless falls on its
own consequence sentence: with `kill(DIV)` defined as emptiness of only the
cofinally-tame/divergent-sum cell, clause (b) is not used in either direction
of the displayed equivalence. Thus the assertion that clause (b) “is what makes
the factorization exact, not just sufficient” is false under the page's own
definitions. This is a proof-dependency defect, not a Collatz counterexample.

## Header

- **Verify vehicle:** `main.collatz.verify_l393a`, an isolated verify steward.
- **Vehicle branch:** `main.collatz.verify_l393a`.
- **Frozen source branch:** `main.collatz`.
- **Pinned commit:** `a4704788ed8a73ab7c6cef0aa2532ca27a86d24e`.
- **Adjudicated frozen paths:**
  - `math/g2_divergence/L393_exact_factorization/_index.md`, clauses (a) and
    (b);
  - `math/g2_divergence/L393_exact_factorization/_proof.md`, sections (a) and
    (b);
  - the complete
    `math/g2_divergence/L393_exact_factorization/evidence/` tree:
    `_index.md` and `main.py`.
- **Frozen dependency faces read without adjudication:**
  - `math/g2_divergence/div/L325_divclose_equivalence_package/_index.md` and
    `_proof.md`;
  - `math/g2_divergence/div/L326_mod3_sieved_packing_cap/_index.md` and
    `_proof.md`.
- **Face-read only:** clauses (c) and (d) of the L393 page/proof, solely to
  classify their dependencies in part (e).
- **Live-tier authority:** `math/lemmas.md` from the committed bytes of
  `main.collatz`, read with `git show` and never merged.
- **Independent harness:**
  `.fractal/main.collatz.verify_l393a/scripts/verify_l393_ab.py`.

All adjudicated bytes came from `git archive`/`git show` at the pin, never from
the working-tree copies of the claim.

## (a) Restatement

Use the shortcut Collatz map

\[
T(x)=
\begin{cases}
(3x+1)/2,&x\ \text{odd},\\
x/2,&x\ \text{even},
\end{cases}
\]

on positive integers. For one orbit, let \(x_0,x_1,\ldots\) be its successive
odd values, put \(v_j=v_2(3x_j+1)\),
\(e_p=\sum_{j<p}v_j\),
\(R_p=3^p/2^{e_p}\),
\(P_p=\prod_{j<p}(1+1/(3x_j))\), and \(y_p=x_p/R_p\).
`FLOOR` means that **every** divergent positive \(T\)-orbit has
\(\sum_j1/x_j<\infty\). Orbitwise on a divergent orbit, L325(c) identifies
this with finiteness of \(P_\infty\), \(y_\infty\),
\(\sum_p1/R_p\), and \(\sum_jV_j/2^j\), where \(V_j\) is the dyadic-block
occupancy.

An orbit is cofinally tame when
\(\liminf_{p\to\infty}R_p<\infty\); equivalently, there is a fixed \(W\)
for which \(R_p\le 2^W\) at infinitely many odd indices \(p\).

Clause (a) asserts that every divergent orbit lies in exactly one cell of

\[
\{\text{cofinally tame},\,R_p\to\infty\}
\times
\left\{\sum_j1/x_j<\infty,\,\sum_j1/x_j=\infty\right\}.
\]

It defines

- `kill(DIV)` as emptiness of the **cofinally-tame, divergent-sum** cell; and
- `kill(FD)` as emptiness of the
  **\(R_p\to\infty\), divergent-sum** cell,

and claims
\(\mathrm{FLOOR}\iff\mathrm{kill(DIV)}\land\mathrm{kill(FD)}\).

Clause (b) asserts, for every divergent positive orbit, only the implication

\[
\text{cofinally tame}\quad\Longrightarrow\quad
\sum_j\frac1{x_j}=\infty.
\]

Equivalently, the cofinally-tame/convergent-sum (“fake-DIV”) cell is empty.
The reverse implication is expressly excluded. Quantitatively, for every
\(W,d\) and odd index \(p\) satisfying
\(R_p\le2^W\) and \(x_p\ge2^d\), it asserts

\[
\sum_{j<p}\frac1{x_j}
\ge
3\ln2\left(d-W-\log_2x_0\right).
\]

The derivation works for real \(W,d\), hence also for the usual integer scale
parameters. Finally, the frozen statement adds that the fake-DIV-cell
emptiness is what upgrades the displayed factorization from sufficient to
exact. That last consequence is part of the statement surface and is the
refuted clause.

Clauses (c) and (d), including their \(2\)-adic fence and conditional
two-band reduction, are outside this lot and are not restated as adjudicated
claims.

## (b) Checklist verdicts

### Canonical failure modes

1. **“Almost all” upgraded to “all” — not applicable / no defect.** Clauses
   (a) and (b) use no density theorem or almost-everywhere premise. Their
   universal quantifiers are discharged by set logic and the L325 identities.
2. **Induction presupposing termination — not applicable / no defect.** No
   induction over an orbit to its terminal value occurs. The proof of (b)
   assumes a divergent orbit and argues from infinitely many tame indices to a
   finite-integer pigeonhole contradiction.
3. **Probabilistic or averaging heuristic used as proof — not applicable / no
   defect.** The argument is deterministic. The finite evidence run is not
   cited as the universal proof.
4. **Circular use of a Collatz-equivalent statement — no defect.** Neither
   factorization direction assumes `FLOOR`, except as the antecedent of the
   direction being proved; clause (b) is conditional on a divergent orbit and
   does not assume such an orbit exists.
5. **Exceptional sets dropped from a density argument — not applicable / no
   defect.** There is no density argument in this lot.
6. **2-adic conjugacy misuse — not applicable to (a)+(b).** The \(2\)-adic
   material is confined to excluded clause (c) and is not used by either
   adjudicated clause.
7. **Finite verification overclaimed — no defect in the stated scope.** The
   author evidence describes exactly four reference seeds, \(W=0,\ldots,8\),
   and Terras depths \(8,16,\ldots,200\). The analytic proof, not that finite
   run, carries (a)+(b).
8. **Relaxed/averaged convergence substituted for the actual orbit — not
   applicable / no defect.** All sums, products, and clock ratios are those of
   the actual odd-point orbit.

### Named patterns

1. **Model-class transport instead of entailment — not applicable.** No
   axiom-system or certificate-class classification occurs in (a)+(b).
2. **Infinite-family uniformity inferred from finite instances — no defect.**
   The constants \(3\), \(18/5\), and the tame bound are imported from the
   tier-1 L325 row and used analytically; the reference-orbit run is explicitly
   finite.
3. **Consequence sentences are claim surfaces — defect found.** Frozen
   `_index.md:36-37` says clause (b) makes the factorization exact rather than
   sufficient; frozen `_proof.md:71-74` repeats that dependency. Exhaustive
   cell logic shows that both directions of the displayed equivalence are
   independent of clause (b). This consequence alone forces the verdict
   `refuted-as-stated`.
4. **Sequence quantifiers carry their inventory — no defect.** The sequence is
   the odd-point sequence of one divergent positive \(T\)-orbit; \(p\) ranges
   over its odd indices; \(W\) is fixed before the infinitely-many quantifier.
   No finite inventory is silently globalized.
5. **Reproducibility notes are claims — survived rerun.** Both documented
   author commands (`--quick` and full) printed the same eight `[ok]` lines and
   `ALL CHECKS PASS (8 checks)`. The independent commands and their outputs are
   recorded below.
6. **Verdict words spelled in full — satisfied.** Every verdict-bearing
   surface here uses `refuted-as-stated`.
7. **Certified-bracket functions fail loudly — satisfied by the independent
   leg; not applicable to the author's no-bracket script.** With the verifier
   bracket cap reduced to one term, the harness printed a cap-exhaustion
   failure and exited 2 instead of returning an enclosure.
8. **A harness leg with no failing input — survived teeth tests.** The
   independent legs fail respectively on an overlapping partition, a wrong
   `kill(FD)` cell, the advertised false clause-(b) dependency, dip constant
   \(100\), bracket cap \(1\), or a wrong pin. All five mutation/cap inputs
   were actually run. For the author's eight checks, the failing inputs are,
   respectively: a transfer mismatch; a W-tame row exceeding its tame bound; a
   W-tame row violating the product lower bound; a repeated preterminal odd
   point; a scanned \((W,k)\) with \(3^k\le2^{k+W}\); a depth with no Terras
   class; a residue representative whose parity prefix differs; and two
   successive classes that do not nest.

## (c) Weakest steps re-derived

### 1. The partition and both factorization directions

For the set \(U\) of divergent positive orbits, write

\[
\begin{array}{c|cc}
 & \sum1/x_j<\infty & \sum1/x_j=\infty\\ \hline
\liminf R_p<\infty & A & B\\
R_p\to\infty & C & D .
\end{array}
\]

Because \(R_p>0\), its extended liminf is either finite or \(+\infty\).
Moreover \(\liminf R_p=+\infty\) if and only if \(R_p\to+\infty\):
for every real \(M\), the tail infima eventually exceed \(M\) exactly when
every sufficiently late term exceeds \(M\). If the liminf is finite, choosing
\(W\) with \(2^W\) strictly above it gives infinitely many
\(R_p\le2^W\); conversely such an infinite bounded subsequence makes the
liminf finite. Thus the first axis is exhaustive and disjoint.

The partial sums of the nonnegative series \(\sum1/x_j\) increase to an
extended-real limit, which is either finite or \(+\infty\). Hence the second
axis is also exhaustive and disjoint, and every divergent orbit belongs to
exactly one of \(A,B,C,D\).

Under the frozen definitions,

\[
\mathrm{FLOOR}\iff B=D=\varnothing,\qquad
\mathrm{kill(DIV)}\iff B=\varnothing,\qquad
\mathrm{kill(FD)}\iff D=\varnothing.
\]

Therefore:

- **Forward:** `FLOOR` directly empties both \(B\) and \(D\), hence gives both
  kills.
- **Reverse:** if both kills hold and `FLOOR` failed, a divergent-sum orbit
  would lie, by the first-axis dichotomy, in \(B\) or \(D\), contradicting one
  kill.

Clause (b), namely \(A=\varnothing\), is used in neither direction. It proves
the additional identity
\(\mathrm{kill(DIV)}\iff A=B=\varnothing\), i.e. no divergent orbit is
cofinally tame at all. That is useful but is not what makes the displayed
factorization an equivalence.

### 2. Fake-DIV-cell emptiness and its one-way scope

At a W-tame odd index,

\[
x_p=x_0P_pR_p\le x_0P_p2^W.
\]

Assume the divergent orbit had \(\sum_j1/x_j<\infty\). L325(c) then gives
\(P_\infty<\infty\), so every W-tame value lies below the fixed real bound
\(x_0P_\infty2^W\). L325(a) gives pairwise-distinct values on a divergent
orbit. Only finitely many positive integers lie below the fixed bound, so only
finitely many indices can be W-tame. This contradicts cofinal tameness.

Thus cofinal tameness implies divergent reciprocal sum. Nothing in this
argument, the page prose, or either evidence leg reverses that implication.

### 3. Dip cost and the L325(c) currency reading

If \(R_p\le2^W\) and \(x_p\ge2^d\), then

\[
x_0P_p=\frac{x_p}{R_p}\ge 2^{d-W},
\quad\text{so}\quad
\ln P_p\ge(d-W)\ln2-\ln x_0.
\]

The lower constant in the live L325(c) row is
\(3\ln P_p\le\sum_{j<p}1/x_j\). Hence

\[
\sum_{j<p}\frac1{x_j}
\ge3\bigl((d-W)\ln2-\ln x_0\bigr)
=3\ln2\bigl(d-W-\log_2x_0\bigr).
\]

The direction and constant are therefore correct. The W-tame bridge is also
literal: at odd index \(p\), the elapsed \(T\)-time is \(N=e_p\) and the
number of odd steps is \(O_k=p\), so L325(e)'s
\(3^{O_k}\le2^{N+W}\) is exactly \(R_p\le2^W\).

Finally, L325(c), applied orbitwise using L325(a)'s distinctness for divergent
orbits, gives:

\[
\sum1/x_j<\infty
\iff P_\infty<\infty
\iff y_\infty<\infty
\iff \sum1/R_j<\infty
\iff \sum V_j/2^j<\infty.
\]

Thus all four named alternative formulations of `FLOOR` are faithful to the
live tier-1 L325 row.

## (d) Strongest attack

### Defect and repair shape

The defect is at frozen
`math/g2_divergence/L393_exact_factorization/_index.md:36-37`, repeated in
`_proof.md:71-74`. It is not a failure of the displayed equivalence or of
fake-DIV emptiness. It is the asserted dependency between them.

There are two coherent repairs:

1. **Keep the current definition of `kill(DIV)`.** Replace the false
   dependency sentence by: “The partition alone makes the displayed
   factorization exact; clause (b) additionally identifies `kill(DIV)` with
   emptiness of the whole cofinally-tame side.” Add a truth-table evidence leg
   covering clause (a).
2. **Keep the advertised dependency.** Redefine `kill(DIV)` as emptiness of
   the whole cofinally-tame side \(A\cup B\). Then, and only then, the forward
   implication `FLOOR => kill(DIV)` uses clause (b) to eliminate \(A\);
   `FLOOR => kill(FD)` and the reverse implication remain direct. The
   statement, proof, and evidence would all need to carry that changed
   definition.

No artifact was repaired by this verifier.

### Named check 1 — partition exhaustiveness and disjointness

The extended-liminf proof and monotone-series proof in part (c) establish the
two dichotomies without a missing boundary case. Their Cartesian product gives
exactly four cells. The independent harness exhausts the four Boolean axis
inputs and reports `4/4`; the overlap mutant puts the
`(tame=True, finite=True)` input in two cells and goes red.

### Named check 2 — both directions of the factorization

Both directions were derived separately in part (c). **There is no sentence
where the forward direction consumes clause (b)**: frozen `_proof.md:61-68`
derives the equivalence before `_proof.md:71-74` invokes (b) for the different
identification of `kill(DIV)` with whole-tame-side emptiness. The reverse
direction likewise consumes only the partition and the two kill definitions.
Nothing else is silently consumed. This is the decisive refutation.

### Named check 3 — clause-(b) scope discipline

A frozen-text sweep over the claim page, proof, evidence card, and evidence
script found no use of
“divergent reciprocal sum implies cofinal tameness.” The statement expressly
disclaims it. The proof and evidence use only the allowed direction.
Occurrences of “converse” in excluded clauses (c)/(d) concern
`kill(DIV) => FLOOR`, a different implication. This check survives.

### Named check 4 — quantified dip cost

The exact derivation in part (c) recovers the coefficient \(3\ln2\) and the
`>=` direction. The independent run checks 1,568 exact product/clock instances
and 64 rational-log enclosures; it includes the positive-right-side witness
\((x_0,p,e_p,x_p,W,d)=(31,29,40,2051,6,11)\), where
\(2^{d-W}/x_0=32/31\). Replacing \(3\) by \(100\) gives a certified violation
on that witness. Reducing the atanh cap to one term fails loudly.

### Named check 5 — L325(c) equivalent forms

The item-by-item reading in part (c) matches the live L325 row:
finite \(P_\infty\), finite \(y_\infty\), finite reciprocal-\(R\) sum, and
finite dyadic occupancy are each equivalent to finite reciprocal-\(x\) sum
on divergent orbits. L325 is live at tier 1. It was cited and face-read, not
re-verified.

### Structurally disjoint harness: rerun and printed output

Bootstrap the recorded scratch interpreter:

```sh
python3 -m venv --system-site-packages \
  .fractal/main.collatz.verify_l393a/tmp/venv
```

Then, from the repository root:

```sh
./.fractal/main.collatz.verify_l393a/tmp/venv/bin/python \
  .fractal/main.collatz.verify_l393a/scripts/verify_l393_ab.py \
  --root . \
  --pin a4704788ed8a73ab7c6cef0aa2532ca27a86d24e \
  --seed-count 48 \
  --seed-max 20000 \
  --seed-state 39320260730 \
  --anchor-seed 31 \
  --odd-cap 96 \
  --t-step-cap 20000 \
  --w-max 12 \
  --log-sample-cap 64 \
  --log-terms-cap 100 \
  --log-target-denominator 1000000000000000000000000000000 \
  --dip-constant 3 \
  --mutation none
```

Printed output:

```text
[ok] frozen bytes: claim_sha256=1885e8224360284cf0e077b04fcbad68b827aa07949fd485f0470ae78944bab6; proof_sha256=37b7e1fef175429095c90c127d43b4918ead3480a76395b8a0442df6507bf8c0
[ok] four-cell partition: 4/4 axis inputs land in exactly one cell
[ok] factorization truth table: 16/16 occupancy masks satisfy FLOOR iff kill(DIV) and kill(FD)
[finding] clause-(b) independence witness A,B,C,D=(1, 0, 0, 0): fake-DIV is inhabited, while FLOOR, kill(DIV), kill(FD), and their displayed equivalence are true
[finding] repair diagnostic: redefining kill(DIV) as emptiness of all tame cells makes the A-only witness falsify the forward direction; then clause (b) is exactly the missing premise
[ok] independent orbit/dip leg: seeds=48 seed_sha256=0a66a6291fc66313013a426431d3b1e46ddfb46b545394367ab3944e13a298aa; odd_rows=1568; least-W tame rows within W=0..12: 1568; exact dip-core checks=1568; positive-display-base candidates=1; certified log/display checks=64; max atanh terms used=30/100; dip_constant=3
[teeth] failing inputs: --mutation partition_overlap; --mutation wrong_kill_fd; --mutation assert_b_required; --dip-constant 100; --log-terms-cap 1; or a wrong --pin
ALL INSTRUMENT CHECKS PASS; VERDICT CARRIER: the advertised clause-(b) dependency is refuted by exhaustive cell logic
```

The normal run exited 0. “Instrument checks pass” means the independent
instrument successfully reproduced the true subclaims and detected the stated
dependency defect; it does not mean the frozen claim survived.

Disjointness is structural. The author script calls the repository Syracuse
helper on four author-selected terminating seeds and constructs Terras residue
classes. The verifier harness instead exhausts all 16 abstract occupancy masks,
generates raw one-step-\(T\) prefixes without repository orbit helpers from its
own seed stream, and encloses logarithms through a Fraction-only atanh series
with a proved tail bound.

Actual failing inputs, run by changing only the named option in the command
above:

- `--mutation assert_b_required` printed
  `[FAIL] factorization truth table: advertised dependency is false at
  A,B,C,D=(1, 0, 0, 0)` and exited 1.
- `--mutation partition_overlap` printed
  `[FAIL] four-cell partition: input (tame=True, finite=True) ->
  ['A=tame,finite', 'B=tame,infinite [mutant overlap]']` and exited 1.
- `--mutation wrong_kill_fd` printed failing masks
  `0010, 1010, 0001, 1001` and exited 1.
- `--dip-constant 100` printed a certified violation at
  `seed=31,p=29,W=6,d=11` and exited 1.
- `--log-terms-cap 1` printed
  `log bracket cap exhausted: value=2, cap=1,
  target_width=1/1000000000000000000000000000000` and exited 2.
- A pin whose two frozen hashes differ makes the frozen-byte leg fail.

### Frozen author evidence: rerun and coverage finding

The recorded environment was Python 3.13.12, `collatz-tools=0.1.0` loaded by
explicit tree-under-test `PYTHONPATH`, `plasma-wiki=1.2.0`, and `typer=0.27.0`.
From the frozen evidence directory, the commands were:

```sh
PYTHONPATH="$(git rev-parse --show-toplevel)/tools" \
  "$(git rev-parse --show-toplevel)/.fractal/main.collatz.verify_l393a/tmp/venv/bin/python" \
  main.py --quick

PYTHONPATH="$(git rev-parse --show-toplevel)/tools" \
  "$(git rev-parse --show-toplevel)/.fractal/main.collatz.verify_l393a/tmp/venv/bin/python" \
  main.py
```

Each mode printed:

```text
  [ok] (b) ledger transfer x_p = x_0 P_p R_p, exact
  [ok] (b) tame-value bound x_p <= x_0 P_p 2^W at tame indices
  [ok] (b) dip-cost core P_p >= 2^{d-W}/x_0 at tame indices
  [ok] reference orbits have pairwise distinct odd points
  [ok] all-odd word never-tame past k = 2W+2 (3^k > 2^{k+W}, exact)
  [ok] Terras class exists at every depth N = 8..200
  [ok] genuine integer orbits execute the prefix
  [ok] classes nest (2-adic limit witnessed)
ALL CHECKS PASS (8 checks)
```

The author's run is accurately scoped, but it has no leg for the four-cell
partition, either implication of the displayed factorization, or the assertion
that clause (b) is necessary for exactness. Under the
evidence-tests-its-own-clauses discipline, clause (a) is therefore unwatched;
the omitted logical leg is exactly where the defect survived.

## (e) Dependency check

At verdict filing, the live rows were read with
`git show main.collatz:math/lemmas.md` at parent commit
`15954589c3541fc1fb38d7e903070c0ae51d9196`. None of the rows below carries a
stale status.

| Row | Live status/tier | Role in this report |
| --- | --- | --- |
| L393 | proved, tier 0 | Frozen target; no promotion is asserted. |
| L325 | proved, tier 1 | The sole external premise consumed by (a)+(b): divergent-orbit distinctness, the transfer identities/constants, the five-way equivalence, and the W-tame clock form. Meets the tier floor. |
| L326 | proved, tier 1 | Docket face-read/context only; not consumed by the frozen proof of (a)+(b). |
| L330 | proved, tier 1 | Named only in excluded clause (d)'s conditional reduction cone. |
| L343 | proved, tier 1 | Named only in excluded clause (d)'s conditional reduction cone (and as clause (c) context). |
| L341 | proved, tier 0 | Named only in excluded clause (d)'s explicitly conditional cone; not a defect of (a)+(b). |
| L535 | proved, tier 0 | Named only as excluded clause (d)'s conditional weld; the page correctly says that (d) falls if it falls. |
| L346 | proved, tier 0 | Named only in excluded clause (c); not consumed by (a)+(b). |
| L565 | proved, tier 0 | Identification/target context for excluded clause (d), not an (a)+(b) premise. |

The L393 page's explicit tier language agrees with these live rows: in
particular it calls L535 and L341 tier-0 conditional inputs and keeps L393
itself at tier 0. The tier-0 dependencies in the unadjudicated cone are
reported, not misclassified as defects of this lot.

## Independence

1. **Committed-clean/no-merge state.** At the isolation recheck,
   `git status --short --branch` printed

   ```text
   ## main.collatz.verify_l393a
   ?? .fractal/main.collatz.verify_l393a/
   ```

   The sole untracked path was this node's own not-yet-committed scaffold, the
   recorded fractal exception. `MERGE_HEAD` printed `absent`, and
   `git log --merges main.collatz..HEAD` printed `(none)`. No project path was
   edited.

2. **Invariant merge-base.** The first PREPARE baseline and the adjudication
   recheck both printed

   ```text
   a4704788ed8a73ab7c6cef0aa2532ca27a86d24e
   ```

   for `git merge-base HEAD main.collatz`; `HEAD` also printed that hash at
   adjudication start. No merge or resync occurred.

3. **Resolving pin.**  
   `git cat-file -t a4704788ed8a73ab7c6cef0aa2532ca27a86d24e` printed:

   ```text
   commit
   ```

4. **Pinned archive, not working tree.** The exact command

   ```sh
   git archive a4704788ed8a73ab7c6cef0aa2532ca27a86d24e \
     math/g2_divergence/L393_exact_factorization |
     tar -xf - -C .fractal/main.collatz.verify_l393a/tmp/frozen
   ```

   produced exactly eight frozen files. The adjudicated hashes were
   `1885e8224360284cf0e077b04fcbad68b827aa07949fd485f0470ae78944bab6`
   for `_index.md` and
   `37b7e1fef175429095c90c127d43b4918ead3480a76395b8a0442df6507bf8c0`
   for `_proof.md`; the independent harness re-read the same hashes through
   `git show`.

**Subscription and inbox isolation.** PREPARE found two auto-wired
subscriptions to `main.collatz` (`public` and `outbox`, ids 124 and 123).
Neither had consumed a message; both were removed before adjudication.
The recheck printed only the subscription-table header:

```text
sub_id,node,target,channel,created_at
```

The required inbox listing printed `0 unread (0 total; --all shows
everything)` and `[]`. There were no arrivals and therefore no UUIDs to log.
The inbox was never read; only passive listings were used. The sole
post-freeze external read was the charter-sanctioned, read-only live-ledger
`git show`, never a merge.

**Final verdict: refuted-as-stated.**
