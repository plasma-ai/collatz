# Verification report — five-lot pooled docket

- **Verify vehicle:** `main.collatz.g2p.verify_g2p_pool4`
- **Frozen branch:** `main.collatz.g2p`
- **Pinned commit:** `97dee8c3ceefca73a2079e4a4250a6d240d02449`
- **Frozen archive root:** `.fractal/main.collatz.g2p.verify_g2p_pool4/tmp/frozen/`
- **Lot 1 frozen claim/proof pages read:**
  - `math/g2_divergence/L393_exact_factorization/_index.md`
  - `math/g2_divergence/L393_exact_factorization/_proof.md`
  - `math/g2_divergence/div/L325_divclose_equivalence_package/_index.md`
  - `math/g2_divergence/div/L325_divclose_equivalence_package/_proof.md`
- **Lot 1 frozen code/evidence tree read:**
  `math/g2_divergence/L393_exact_factorization/evidence/`, including
  `main.py`, `verify/_index.md`, and `verify/verify_l393_ab.py`.
- **Frozen verification contract read:** `wiki/nodes/verify.md`.
- **Frozen provenance source read only for the adopted harness's exact command:**
  `.fractal/main.collatz.verify_l393a/REPORT.md`, via `git show` at the pin.
- **Sanctioned live read:** `math/lemmas.md` from committed
  `main.collatz.g2p` bytes, via `git show`; no merge.

Clauses L393(c) and L393(d) were face-read only. They are not adjudicated or
consumed below.

## Independence

1. **Committed-clean/no-merge check.** At EXECUTE entry, `git status` showed no
   tracked modification and only this verifier's own untracked seed directory.
   `MERGE_HEAD` was absent, and
   `git log --merges main.collatz.g2p..HEAD` printed no merge commit. The same
   outside-node status check after the harness runs printed nothing.
2. **Merge-base check.** `git merge-base HEAD main.collatz.g2p` printed
   `97dee8c3ceefca73a2079e4a4250a6d240d02449`, unchanged from PREPARE and
   exactly equal to the pin. The parent ref had advanced outward to
   `0745ba5658eb08bd22e338986502a5f69ae29144`; the verifier merge-base did not
   move.
3. **Pin-resolution check.** `git cat-file -t
   97dee8c3ceefca73a2079e4a4250a6d240d02449` printed `commit`.
4. **Committed-byte extraction check.** A PREPARE extraction was archived, then
   `git archive 97dee8c3ceefca73a2079e4a4250a6d240d02449 | tar -xf - -C
   .fractal/main.collatz.g2p.verify_g2p_pool4/tmp/frozen` was run afresh.
   SHA-256 values of the L393 card, proof, both evidence programs, and
   `wiki/nodes/verify.md` matched independent `git show` streams byte for byte.
   All adjudicated artifact reads came from that archive or from `git show` at
   the pin, never from a subject working tree.
5. **Subscription independence.** PREPARE found and removed the two auto-wired
   parent subscriptions before consuming any message. PLAN and two EXECUTE
   checks printed the empty table `[]`; no subscription was added.
6. **Inbox UUID log.** PREPARE, PLAN, and both EXECUTE metadata-only listings
   printed zero messages (`[]`). There are no UUIDs to log. No body was opened.

## Harness index

All paths below are relative to the repository root. The captured printed
outputs are under
`.fractal/main.collatz.g2p.verify_g2p_pool4/tmp/execute/`.

1. **Frozen author evidence**
   (`.../tmp/frozen/math/g2_divergence/L393_exact_factorization/evidence/main.py`).
   Exact quick-mode rerun:

   ```sh
   (
     cd .fractal/main.collatz.g2p.verify_g2p_pool4/tmp/frozen/math/g2_divergence/L393_exact_factorization/evidence &&
     PYTHONPATH="$(git rev-parse --show-toplevel)/.fractal/main.collatz.g2p.verify_g2p_pool4/tmp/frozen/tools" \
       "$(git rev-parse --show-toplevel)/.fractal/main.collatz.g2p.verify_g2p_pool4/tmp/venv/bin/python" \
       main.py --quick
   )
   ```

   Full mode is the same command with `--quick` omitted. Each printed twelve
   `[ok]` rows and `ALL CHECKS PASS (12 checks)`.

2. **Adopted pre-repair provenance harness**
   (`.../evidence/verify/verify_l393_ab.py`). Exact bounded rerun:

   ```sh
   .fractal/main.collatz.g2p.verify_g2p_pool4/tmp/venv/bin/python \
     .fractal/main.collatz.g2p.verify_g2p_pool4/tmp/frozen/math/g2_divergence/L393_exact_factorization/evidence/verify/verify_l393_ab.py \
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

   It reproduced the documented hashes/counts and exited 0. All six advertised
   negative controls were also run and failed at their named checks; see
   `tmp/execute/adopted_harness_teeth.txt`.

3. **This verifier's structurally disjoint reproduction**
   (`.fractal/main.collatz.g2p.verify_g2p_pool4/harness/l393/independent_l393.py`).
   Exact bounded rerun:

   ```sh
   python3 .fractal/main.collatz.g2p.verify_g2p_pool4/harness/l393/independent_l393.py \
     --frozen-root .fractal/main.collatz.g2p.verify_g2p_pool4/tmp/frozen \
     --max-depth 6 \
     --max-v 4 \
     --representatives 2 \
     --deep-word-count 64 \
     --deep-depth 40 \
     --word-state 39320260730 \
     --log-sample-cap 128 \
     --log-terms-cap 160 \
     --log-target-denominator 1000000000000000000000000000000 \
     --dip-constant 3 \
     --mutation none
   ```

   This route enumerates typed finite sets rather than occupancy masks, solves
   affine congruences from exponent words rather than iterating seeds forward,
   and uses a positive Mercator series with a proved geometric tail rather than
   the adopted harness's atanh enclosure. It checked 72,958 exact word-first
   rows and printed `ALL DISJOINT L393(a)+(b) CHECKS PASS`. Its seven failing
   inputs and exact substitution instructions are in
   `.fractal/main.collatz.g2p.verify_g2p_pool4/harness/l393/README.md`; all seven
   were run, with printed results in
   `tmp/execute/independent_l393_teeth.txt`.

## Lot 1 (L393(a)+(b) repaired) — restatement

Fix the shortcut map \(T\) and its odd-point Syracuse clock. For a divergent
positive orbit, put

\[
R_p=\frac{3^p}{2^{e_p}},\qquad
P_p=\prod_{j<p}\left(1+\frac1{3x_j}\right).
\]

There are two binary classifications:

- \(R_p\to\infty\), or \(\liminf_pR_p<\infty\) (the latter is cofinal
  tameness);
- \(\sum_j1/x_j<\infty\), or \(\sum_j1/x_j=\infty\).

Clause (a) says that the reciprocal-sum floor is exactly the simultaneous
emptiness of the two infinite-sum cells: the cofinally-tame cell
(`kill(DIV)`) and the \(R_p\to\infty\) cell (`kill(FD)`). These are disjoint
scopes.

Clause (b) says the cofinally-tame/finite-sum cell is empty. This is only the
direction “cofinal tameness implies infinite reciprocal sum” on divergent
orbits; it does not assert the converse. Consequently clause (b) lets the
narrow `kill(DIV)` cell be read as emptiness of the whole cofinally-tame side.
It is not used to prove the displayed factorization: the partition and the
three predicate definitions already prove that equivalence.

Quantitatively, if \(R_p\le 2^W\) and \(x_p\ge2^d\), then

\[
\sum_{j<p}\frac1{x_j}
\ge 3\log 2\,\bigl(d-W-\log_2x_0\bigr).
\]

The map is the positive shortcut \(T\)-map; \(p\) is the odd-point index, and a
fixed \(W\) precedes the infinitely-many quantifier.

## Lot 1 (L393(a)+(b) repaired) — checklist

### Canonical failure modes

1. **“Almost all” upgraded to “all” — not applicable.** The universal
   statements are proved by a partition identity and a pointwise
   transfer/boundedness argument. No density-one premise occurs.
2. **Induction presupposing termination — not applicable.** Neither proof uses
   induction on an orbit's stopping time. Divergent-orbit distinctness is
   imported explicitly from L325(a), not inferred from termination of sampled
   seeds.
3. **Probabilistic or averaging heuristic presented as proof — absent.** The
   deterministic LCG in one harness only chooses finite probes. No sampled
   frequency enters the proof.
4. **Circular use of a Collatz-equivalent statement — absent.** Clause (a) is
   propositional bookkeeping. Clause (b) assumes convergence only for the one
   hypothetical orbit placed in the fake cell, then applies L325(a),(c); it
   never assumes the global FLOOR assertion it is helping classify.
5. **Exceptional set dropped from a density argument — not applicable.** No
   density argument occurs.
6. **2-adic conjugacy misuse — not applicable to the adjudicated clauses.**
   Clause (c), where 2-adic material occurs, is outside this lot.
7. **Finite verification overclaimed — absent.** The frozen page describes
   reference-orbit scans as pointwise machine evidence. The universal result is
   carried by the written derivation, not by the depths or row counts.
8. **Relaxed/averaged convergence substituted for the orbit — absent.** All
   sums and products in the proof are those of the actual odd-point orbit.

### Named patterns

9. **Model-class transport instead of entailment — not applicable.** No
   axiom-system or certificate-class extension is classified.
10. **Infinite-family uniformity from finite instances — absent.** The
    \(W,p,d\) inequality is symbolic and pointwise. The finite evidence states
    its caps; it is not used to infer uniformity.
11. **Consequence sentences audited — survived.** In particular: the two
    factors are disjoint by the first-axis partition; the entire tame-side
    identification uses the fake-cell theorem; the displayed factorization
    uses neither direction of that theorem; and no sentence quietly invokes
    the unclaimed converse.
12. **Sequence inventory and quantifier bounds — survived.** The inventory is
    the odd-point sequence of one divergent positive orbit. Cofinal tameness
    supplies one fixed \(W\) with infinitely many indices. The proof does not
    exchange “some \(W\)” with “all \(W\)”.
13. **Reproducibility notes — survived rerun.** Quick and full author modes
    printed the same twelve successful checks. The adopted command reproduced
    1,568 dip-core checks and 64 certified log checks. Every advertised
    negative control failed at the named site.
14. **Full adjudication-token discipline — satisfied.** The report carries
    exactly one such token, in this lot's final section.
15. **Certified brackets fail loudly — survived.** The adopted atanh routine
    raised at a one-term cap. The independent positive-series routine did the
    same, rather than returning a cap artifact.
16. **Harness legs have failing inputs — survived.** Definition corruption,
    cell overlap, false dependence on clause (b), an affine recurrence
    corruption, an overlarge dip constant, bracket exhaustion, and changed
    frozen bytes all made the relevant leg nonzero.
17. **Generalize every catch — no instance to propagate.** The repaired
    attribution was queried independently on the statement, proof, current
    evidence, and adopted provenance. No surviving failure mode was found.

The two pointed disciplines were checked at their home rules. Merged-orbit
deduplication is not applicable because no ensemble significance claim is
made. The evidence-tests-its-own-clauses rule is met at the relevant granularity:
cell definitions/attribution, transfer, tame bound, dip core, constant, bracket
certification, and frozen-byte identity each have a demonstrated red input.
The finite legs remain support for, not a replacement for, the universal
distinctness/bounded-integer proof.

One limitation was not counted as a defect: after the repair, the adopted
provenance script and current `main.py` both contain a 16-cell Boolean table.
Thus the adopted table alone is not this pass's disjoint reproduction of the
repaired attribution. The frozen page accurately labels its hash leg as
pre-repair provenance, and the raw-\(T\)/atanh part remains algorithmically
different. This verifier therefore supplied and counted the independent
set-semantic/word-first/Mercator route instead.

## Lot 1 (L393(a)+(b) repaired) — weakest steps

### 1. Exhaustiveness and exact factorization

Let \(U\) be the class of divergent positive orbits. Let \(C\subseteq U\) be
the cofinally-tame orbits and \(F\subseteq U\) the finite-reciprocal-sum
orbits. Since \(R_p>0\),

\[
\neg(\liminf R_p<\infty)
\quad\Longleftrightarrow\quad
\liminf R_p=\infty
\quad\Longleftrightarrow\quad
R_p\to\infty.
\]

Thus \(C,C^c\) partition the first axis; positivity of the reciprocal terms
makes \(F,F^c\) the second partition. FLOOR is
\(U\cap F^c=\varnothing\), equivalently both
\(C\cap F^c\) and \(C^c\cap F^c\) are empty. Those are exactly the two
locally defined kills. This derivation uses only the partition and definitions.

If clause (b) gives \(C\cap F=\varnothing\), then
\(C=(C\cap F)\cup(C\cap F^c)=C\cap F^c\), so narrow `kill(DIV)` is equivalent
to \(C=\varnothing\). Conversely, the semantic world whose only occupied cell
is \(C\cap F\) satisfies FLOOR and both narrow kills while violating clause
(b). It is therefore a valid dependency countermodel: exactness does not
consume clause (b).

### 2. Empty fake cell and its quantifiers

Assume, for contradiction, that one divergent orbit has finite reciprocal sum
and is cofinally tame. Cofinal tameness fixes a single \(W\) and supplies
infinitely many \(p\) with \(R_p\le2^W\). L325(c) gives a finite \(P_\infty\)
and the exact identity

\[
x_p=x_0P_pR_p.
\]

Every such tame value therefore satisfies

\[
x_p\le x_0P_\infty2^W.
\]

L325(a) says a divergent orbit has pairwise distinct integer values. Only
finitely many positive integers lie below that fixed bound, contradicting the
infinite set of tame indices. This proves only the advertised direction.

### 3. The coefficient and inequality direction in the dip cost

At a \(W\)-tame index with \(x_p\ge2^d\), the same exact identity gives

\[
P_p=\frac{x_p}{x_0R_p}\ge\frac{2^{d-W}}{x_0}.
\]

For \(t_j=1/(3x_j)>0\), \(\log(1+t_j)\le t_j\); hence

\[
\log P_p\le\frac13\sum_{j<p}\frac1{x_j}.
\]

Monotonicity of \(\log\), followed by multiplication by \(3\), gives precisely
the displayed coefficient and direction. No division by a possibly zero
quantity occurs. If the displayed right side is negative, the inequality is
still valid and simply noninformative.

## Lot 1 (L393(a)+(b) repaired) — strongest attack

The strongest attack had four independent parts.

1. **Search for a third first-axis behavior.** Oscillation with unbounded peaks
   looked like the natural threat. It is already in the tame side whenever its
   liminf is finite; if its liminf is infinite, the definition of extended
   limit gives \(R_p\to\infty\). No third cell exists.
2. **Regression attack on the repaired attribution.** Every subset of a
   four-object semantic universe was evaluated from set predicates. The
   singleton fake-cell world makes clause (b) false while FLOOR, both narrow
   kills, and their equivalence remain true. Mutating the factorization to
   require fake-cell emptiness fails on exactly that world. The repaired prose
   and proof now make the same dependency distinction.
3. **Quantifier/constant attack on clause (b).** Word-first affine congruence
   realization generated 5,462 distinct exponent words, two representatives
   each, and 72,958 exact odd rows without a forward orbit iterator. Transfer,
   recurrence, and the strongest scanned integer choices of \(W,d\) all
   survived. A boundary word gave a positive right side; coefficient 100 was
   certified false there, while coefficient 3 survived an independently
   enclosed logarithm.
4. **Evidence-teeth attack.** Every advertised mutation of the frozen adopted
   harness and every negative control of the new disjoint harness was actually
   run. All failed nontrivially at the intended assertion; cap exhaustion was
   loud.

The attack did not produce a counterexample, a hidden converse, a circular
premise, or an unwatched repaired-attribution sentence. The finite computation
does not establish the theorem; it attacks the same vulnerable identities by
different primitives while the universal derivation above carries the proof.

## Lot 1 (L393(a)+(b) repaired) — dependency check

The scoped proof consumes one external row:

- **L325(a),(c)** supplies divergent-orbit distinctness,
  \(x_p=x_0P_pR_p\), finite reciprocal sum iff finite \(P_\infty\), and
  \(3\log P_p\le\sum_{j<p}1/x_j\). L325(e) supplies the compatible W-tame
  terminology/contrapositive, although the proof re-derives the needed
  odd-clock instance.

At filing time, the committed live ledger row for L325 is `proved`, tier 1,
with no stale standing mark. No L330/L341/L343/L346/L535 result is consumed by
clauses (a)+(b); those rows belong to the out-of-lot clauses. L581 is not cited,
so no dual reading is needed. There is no batch-internal dependency.

## Lot 1 (L393(a)+(b) repaired) — verdict

**refutation-failed**

The repaired attribution, exact factorization, one-way fake-cell theorem, and
quantified dip cost survived the exhibited attacks. This is a scoped Lot 1
finding at tier-0 report language; it makes no tier move and says nothing about
clauses (c) or (d).

## Lot 2 (post_floor_residual) — restatement

PENDING — not yet adjudicated.

## Lot 2 (post_floor_residual) — checklist

PENDING — not yet adjudicated.

## Lot 2 (post_floor_residual) — weakest steps

PENDING — not yet adjudicated.

## Lot 2 (post_floor_residual) — strongest attack

PENDING — not yet adjudicated.

## Lot 2 (post_floor_residual) — dependency check

PENDING — not yet adjudicated.

## Lot 2 (post_floor_residual) — verdict

PENDING — not yet adjudicated.

## Lot 3 (post_floor_counting_fence) — restatement

PENDING — not yet adjudicated.

## Lot 3 (post_floor_counting_fence) — checklist

PENDING — not yet adjudicated.

## Lot 3 (post_floor_counting_fence) — weakest steps

PENDING — not yet adjudicated.

## Lot 3 (post_floor_counting_fence) — strongest attack

PENDING — not yet adjudicated.

## Lot 3 (post_floor_counting_fence) — dependency check

PENDING — not yet adjudicated.

## Lot 3 (post_floor_counting_fence) — verdict

PENDING — not yet adjudicated.

## Lot 4 (diagonal_exposure_wall + anchored_cost_sign_separation) — restatement

PENDING — not yet adjudicated.

## Lot 4 (diagonal_exposure_wall + anchored_cost_sign_separation) — checklist

PENDING — not yet adjudicated.

## Lot 4 (diagonal_exposure_wall + anchored_cost_sign_separation) — weakest steps

PENDING — not yet adjudicated.

## Lot 4 (diagonal_exposure_wall + anchored_cost_sign_separation) — strongest attack

PENDING — not yet adjudicated.

## Lot 4 (diagonal_exposure_wall + anchored_cost_sign_separation) — dependency check

PENDING — not yet adjudicated.

## Lot 4 (diagonal_exposure_wall + anchored_cost_sign_separation) — verdict

PENDING — not yet adjudicated.

## Lot 5 (L582 verification record) — restatement

PENDING — not yet adjudicated.

## Lot 5 (L582 verification record) — checklist

PENDING — not yet adjudicated.

## Lot 5 (L582 verification record) — weakest steps

PENDING — not yet adjudicated.

## Lot 5 (L582 verification record) — strongest attack

PENDING — not yet adjudicated.

## Lot 5 (L582 verification record) — dependency check

PENDING — not yet adjudicated.

## Lot 5 (L582 verification record) — verdict

PENDING — not yet adjudicated.
