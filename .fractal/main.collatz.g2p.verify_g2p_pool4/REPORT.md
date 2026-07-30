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
- **Lot 2 frozen lead page read:**
  `math/spine_potential/L528_g2_prime_top_density_kill/leads/post_floor_residual/_index.md`.
- **Lot 2 frozen code/evidence tree read:**
  `math/spine_potential/L528_g2_prime_top_density_kill/leads/post_floor_residual/evidence/`,
  including `_index.md`, `main.py`, `mantissa_clock.py`,
  `q2_clock_ghost.py`, and `out/q2_branch.json`.
- **Lot 3 frozen lead page read:**
  `math/spine_potential/L528_g2_prime_top_density_kill/leads/post_floor_counting_fence/_index.md`.
- **Lot 3 frozen code/evidence tree read:**
  `math/spine_potential/L528_g2_prime_top_density_kill/leads/post_floor_counting_fence/evidence/`,
  including `_index.md`, `main.py`, `word_fence.py`,
  `cocycle_collapse.py`, and all four `out/*.json` artifacts.
- **Lot 3 frozen context read solely to resolve definitions and cited
  attributions:** the cards for `post_floor_residual`,
  `floor_forced_word_law`, `repetition_length_rigidity`,
  `aggregate_clearance_is_ledger_visible`, and `h2_cap_div`, plus
  `repetition_length_rigidity/evidence/{survivor_word.py,sharpened.py}`.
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
   outside-node status check after the harness runs printed nothing. At the
   next PREPARE, before Lot 2 work, `git status --porcelain` was empty,
   `MERGE_HEAD` remained absent, and the merge-log query remained empty. The
   later modifications are confined to this verifier's node seed. Lot 3
   PREPARE again printed an empty porcelain status, no `MERGE_HEAD`, and no
   merge commits between the parent and this branch; EXECUTE found only the
   PLAN/memory edits made inside this node.
2. **Merge-base check.** `git merge-base HEAD main.collatz.g2p` printed
   `97dee8c3ceefca73a2079e4a4250a6d240d02449`, unchanged from PREPARE and
   exactly equal to the pin. The parent ref had advanced outward to
   `0745ba5658eb08bd22e338986502a5f69ae29144`; the verifier merge-base did not
   move. Lot 3 PREPARE and verdict-time EXECUTE both reproduced the same
   merge-base; the parent tip remained
   `0745ba5658eb08bd22e338986502a5f69ae29144`.
3. **Pin-resolution check.** `git cat-file -t
   97dee8c3ceefca73a2079e4a4250a6d240d02449` printed `commit`.
   Lot 3 PREPARE repeated the check successfully.
4. **Committed-byte extraction check.** A PREPARE extraction was archived, then
   `git archive 97dee8c3ceefca73a2079e4a4250a6d240d02449 | tar -xf - -C
   .fractal/main.collatz.g2p.verify_g2p_pool4/tmp/frozen` was run afresh.
   SHA-256 values of the L393 card, proof, both evidence programs, and
   `wiki/nodes/verify.md` matched independent `git show` streams byte for byte.
   All adjudicated artifact reads came from that archive or from `git show` at
   the pin, never from a subject working tree. Before the Lot 2 verdict, fresh
   SHA-256 comparisons between independent `git show` streams and archive
   files matched for its lead card, evidence card, and all three Python legs.
   For Lot 3, the card, evidence card, and three Python legs likewise matched
   independent `git show` streams; the card hash was
   `c7155ce823d261d5681a74b6e2fb78ca9dbc8e626e112b556941565a038ff3b8`.
5. **Subscription independence.** PREPARE found and removed the two auto-wired
   parent subscriptions before consuming any message. PLAN and two EXECUTE
   checks printed the empty table `[]`; no subscription was added. Lot 2
   PREPARE, PLAN, and EXECUTE rechecks also printed `[]`. Lot 3 PREPARE, PLAN,
   and EXECUTE again printed `[]`; no subscription was added.
6. **Inbox UUID log.** PREPARE, PLAN, and both EXECUTE metadata-only listings
   printed zero messages (`[]`). There are no UUIDs to log. No body was opened.
   Lot 2's PREPARE, PLAN, and EXECUTE metadata-only listings were likewise
   empty. Lot 3 PREPARE, PLAN, and EXECUTE also listed zero messages, so the
   UUID log remains empty and no body has been opened.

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

4. **Frozen Lot 2 clock/ghost author legs.** From the frozen evidence
   directory, the wrapper rerun was:

   ```sh
   (
     cd .fractal/main.collatz.g2p.verify_g2p_pool4/tmp/frozen/math/spine_potential/L528_g2_prime_top_density_kill/leads/post_floor_residual/evidence &&
     "$(git rev-parse --show-toplevel)/.fractal/main.collatz.g2p.verify_g2p_pool4/tmp/venv/bin/python" main.py
   )
   ```

   It printed all 15 fixture rows,
   `Q2_BRANCH_CLOCK_IDENTITY_PASS`, and
   `PF_H2_MINUS_CORROBORATION_PASS`. The direct bounded rerun

   ```sh
   .fractal/main.collatz.g2p.verify_g2p_pool4/tmp/venv/bin/python \
     .fractal/main.collatz.g2p.verify_g2p_pool4/tmp/frozen/math/spine_potential/L528_g2_prime_top_density_kill/leads/post_floor_residual/evidence/q2_clock_ghost.py \
     --horizon 600 \
     --output .fractal/main.collatz.g2p.verify_g2p_pool4/tmp/execute/q2_branch_explicit.json
   ```

   reproduced the pinned JSON byte for byte. Captures:
   `tmp/execute/author_residual_main_fresh.txt` and
   `tmp/execute/author_q2_clock_ghost.txt`.

5. **Frozen Lot 2 mantissa author leg.** Exact rerun:

   ```sh
   (
     cd .fractal/main.collatz.g2p.verify_g2p_pool4/tmp/frozen/math/spine_potential/L528_g2_prime_top_density_kill/leads/post_floor_residual/evidence &&
     "$(git rev-parse --show-toplevel)/.fractal/main.collatz.g2p.verify_g2p_pool4/tmp/venv/bin/python" mantissa_clock.py
   )
   ```

   It printed 72,419 bounded-depth pairs, zero violations of the displayed
   bound, 72,419 violations of the dropped-factor mutant, and
   `MANTISSA_CLOCK_PASS`. Capture:
   `tmp/execute/author_mantissa_clock.txt`.

6. **This verifier's structurally disjoint Lot 2 reproduction**
   (`.fractal/main.collatz.g2p.verify_g2p_pool4/harness/residual/independent_residual.py`).
   Exact bounded rerun:

   ```sh
   python3 .fractal/main.collatz.g2p.verify_g2p_pool4/harness/residual/independent_residual.py \
     --frozen-root .fractal/main.collatz.g2p.verify_g2p_pool4/tmp/frozen \
     --max-word-length 11 \
     --representatives 3 \
     --max-block-power 10 \
     --max-scale 64 \
     --max-width 64 \
     --mutation none
   ```

   It solves parity cylinders word-first and evaluates closed affine formulas
   rather than iterating seeds, searches ghost boundaries downward with
   integers rather than upward with a floating logarithm, enumerates Boolean
   models, and constructs exact sequence countermodels. It printed 12,282
   exact segment checks and `RESIDUAL_DISJOINT_PASS`, while exposing the
   instrument and width-zero defects. The seven concrete failing inputs are
   in `harness/residual/README.md`; all seven were run and exited nonzero at
   their named legs. Captures:
   `tmp/execute/independent_residual_normal.txt` and
   `tmp/execute/independent_residual_teeth.txt`.

7. **Frozen Lot 3 periodic-witness author legs.** Exact aggregate rerun:

   ```sh
   (
     cd .fractal/main.collatz.g2p.verify_g2p_pool4/tmp/frozen/math/spine_potential/L528_g2_prime_top_density_kill/leads/post_floor_counting_fence/evidence &&
     "$(git rev-parse --show-toplevel)/.fractal/main.collatz.g2p.verify_g2p_pool4/tmp/venv/bin/python" main.py
   )
   ```

   It regenerated `fence_p60.json`, `fence_p120.json`, and
   `fence_p240.json` byte-identically. At each horizon its driver printed
   `NO_COUNTERMODEL_IN_THIS_FAMILY`; the wrapper then printed
   `POST_FLOOR_COUNTING_FENCE_PASS`. The direct fourth-artifact rerun was:

   ```sh
   (
     cd .fractal/main.collatz.g2p.verify_g2p_pool4/tmp/frozen/math/spine_potential/L528_g2_prime_top_density_kill/leads/post_floor_counting_fence/evidence &&
     "$(git rev-parse --show-toplevel)/.fractal/main.collatz.g2p.verify_g2p_pool4/tmp/venv/bin/python" \
       word_fence.py --m 3 --periods 60 --depth-cap 1 \
       --output "$(git rev-parse --show-toplevel)/.fractal/main.collatz.g2p.verify_g2p_pool4/tmp/execute/word_fence_fresh.json"
   )
   ```

   It again printed `NO_COUNTERMODEL_IN_THIS_FAMILY`, and the fresh JSON was
   byte-identical to committed `fence_m3_p60.json`. Captures:
   `tmp/execute/author_main.txt`, `author_word_fence.txt`,
   `author_out_{before,after}.sha256`, and `word_fence_compare.txt`.

8. **Frozen Lot 3 cocycle author leg.** Exact rerun:

   ```sh
   (
     cd .fractal/main.collatz.g2p.verify_g2p_pool4/tmp/frozen/math/spine_potential/L528_g2_prime_top_density_kill/leads/post_floor_counting_fence/evidence &&
     "$(git rev-parse --show-toplevel)/.fractal/main.collatz.g2p.verify_g2p_pool4/tmp/venv/bin/python" cocycle_collapse.py
   )
   ```

   It printed 244 plus pairs, 8/8 complete telescoping chains, 44,787 genuine
   twin pairs, both sign mutations firing, and `COCYCLE_COLLAPSE_PASS`.
   Capture: `tmp/execute/author_cocycle.txt`.

9. **This verifier's structurally disjoint Lot 3 reproduction**
   (`.fractal/main.collatz.g2p.verify_g2p_pool4/harness/fence/independent_fence.py`).
   Exact bounded rerun:

   ```sh
   python3 .fractal/main.collatz.g2p.verify_g2p_pool4/harness/fence/independent_fence.py \
     --frozen-root .fractal/main.collatz.g2p.verify_g2p_pool4/tmp/frozen \
     --periods 240 \
     --survivor-depth 18 \
     --max-run 12 \
     --mutation none
   ```

   This route uses closed periodic transfers, inverse affine congruences,
   per-bin dynamic programming, and bit-mask square detection rather than the
   author legs' forward schedule, incremental cylinder lift, and sampled
   orbits. It reproduced the last-tame table, exact cocycle identities,
   crossover table, and saturation valuation; enumerated 1,507 early-square
   survivors at code depth 18; and printed three explicit findings followed by
   `FENCE_DISJOINT_AUDIT_PASS`. Its nine mutations and the frozen-card hash
   tooth are specified in `harness/fence/README.md`; all nine mutations were
   run with bounded depth 12 and exited nonzero at their named sites. Captures:
   `tmp/execute/independent_fence_normal.txt`,
   `independent_fence_teeth.txt`, and `tooth_*.txt`.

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

Write

\[
B(n,V):=\operatorname{Div}(n)\wedge H2_V(n),\qquad
E(n):=NT(n)\wedge(F)(n).
\]

The frozen lead makes five groups of assertions.

1. **Residual equivalence.** PF-H2-minus is
   \(\neg\exists n,V\,[B(n,V)\wedge E(n)]\). The page says this is equivalent
   to L528, \(\neg\exists n,V\,B(n,V)\), because L683 and L325(e) make both
   extra conjuncts automatic on divergent positive \(T\)-orbits.
2. **Instrument shape and ranked outs.** Starting from the bounded-depth
   \(pd\)-cell supply, a transfer is said to have exactly three exits:
   contradict \((F)\), contradict \(NT\), or force non-divergence. For the
   first exit the page claims that any cell currency must satisfy
   \(c(\mathrm{cell})\le K/x_{\mathrm{cell}}\), that divergence of the
   currency is therefore *equivalent* to nonsummability of the cells'
   reciprocal mass, and that this in turn is the scale condition
   \(n_j\gtrsim2^j\) infinitely often. It consequently calls this exit merely
   the FLOOR occupancy obligation in new notation and ranks non-divergence
   before failure of \(NT\). The six “what any proof must do” bullets are
   necessity claims attached to this instrument classification.
3. **Datum collapse.** For bounded endpoint depths
   \(d_{k_0},d_{k_1}\le V\), with
   \(m_k=(x_k+1)/2^{d_k}\),

   \[
   A=\frac{3^O}{2^{k_1-k_0}},\qquad
   P=\prod_{k_0\le j<k_1,\;x_j\ {\rm odd}}
        \left(1+\frac1{3x_j}\right),
   \]

   the page asserts

   \[
   2^{-(V+1)}A\le\frac{m_{k_1}}{m_{k_0}}
   \le2^{V+1}PA. \tag{1}
   \]

   On a divergent orbit, \(P\le P_\infty<\infty\), so a fixed-anchor bounded
   mantissa ratio is said to be the tame clock up to a fixed width shift. The
   accompanying table goes further: quantitative mantissa bounds and absolute
   orbit value are declared dead, and stabilization of least
   representatives is declared the sole surviving datum.
4. **Ghost law.** For the all-one L34 ghost,
   \(A(N)=(3/2)^N\); for every fixed width \(W\), its tame set

   \[
   \mathcal T_W=\{N\ge1:3^N\le2^{N+W}\}
   \]

   is finite and is said to have last element
   \(\lfloor W/(\log_2 3-1)\rfloor\). This is used only as a fence: the ghost
   satisfies \(NT\), so a successful mechanism still needs exact
   plus-integrality separation.
5. **(PACKAGE) filing rule.** The forced word package is intentionally not a
   conjunct of PF-H2-minus. Excluding only configurations that also satisfy
   (PACKAGE) is weaker; it implies L528 only after importing the tier-0
   implication from divergence to (PACKAGE). A proof using it must disclose
   that dependency.

The map throughout is the positive shortcut \(T\)-map. Times \(k\) and the
tame-clock exponent \(N\) are shortcut-clock positions, while \(p\) is used
only for successive odd points.

## Lot 2 (post_floor_residual) — checklist

### Canonical failure modes

1. **“Almost all” upgraded to “all” — not the main failure.** No density-one
   theorem is imported. The problem is stronger: the instrument paragraph
   upgrades nonsummability to order-\(2^j\) occupancy infinitely often, which
   is false even for an explicitly specified scale inventory.
2. **Induction presupposing termination — not applicable.** No stopping-time
   induction occurs.
3. **Probabilistic or averaging heuristic presented as proof — absent.** The
   failed occupancy inference is deterministic, not probabilistic.
4. **Circular use of a Collatz-equivalent statement — mixed.** Results 1 and 5
   avoid circularity: L683 and L325(e) are live tier-1 premises, and the
   package dependency is disclosed as conditional. Result 2 correctly warns
   that merely reproving nonsummability would restate the first exit, but its
   claimed pointwise necessity and two equivalences do not follow from that
   warning.
5. **Exceptional sets dropped from density arguments — not applicable.** No
   measure-zero exception is discarded. The sparse scale sequence
   \(n_j=\lceil2^j/j\rceil\) is instead a direct counterexample to the asserted
   count threshold.
6. **2-adic conjugacy misuse — not used in the surviving equivalence or
   bound.** The page appropriately says stabilization, not a bare infinite
   word, is required for a nonnegative integer. Its sweeping “sole survivor”
   classification is unsupported for a different reason.
7. **Finite verification overclaimed — failed on the ghost consequence.**
   The evidence says it verifies an exact last-tame-time law at widths
   \(0,\ldots,8\), but at width zero the set is empty. The program records a
   sentinel as though it were a member. The 72,419 mantissa pairs are
   accurately finite corroboration and are not the proof of (1).
8. **Relaxed/averaged convergence substituted for the orbit — absent.** The
   exact inequality and PF reduction concern actual orbits. The sequence
   countermodels below attack the claimed logical implications themselves,
   not Collatz orbit existence.

### Named patterns

9. **Model-class transport instead of entailment — not applicable.** No
   formal-system extension is classified.
10. **Infinite-family uniformity from finite instances — failed for the datum
    table.** Formula (1) is uniform by algebra, but neither the finite pairs nor
    constant-factor comparison proves that *all* quantitative datum is dead or
    that exactly three candidates exhaust a defined class. No candidate class
    or exhaustiveness lemma is stated.
11. **Consequence sentences audited — failed.** Three consequence surfaces
    fall independently:

    - \(c_j\le Ka_j\) gives only one implication, not equivalence;
    - divergent reciprocal scale mass does not force
      \(n_j\gtrsim2^j\) infinitely often;
    - \(\mathcal T_0=\varnothing\), so it has no last element \(0\).

    The equality \(x_{k_1}/x_{k_0}=AP\) also does not make absolute value
    disappear: \(P\) depends on the values, and a ratio does not determine
    either absolute endpoint.
12. **Sequence inventory and quantifier bounds — failed in two places.** The
    occupancy conclusion omits the possible inventory
    \(n_j\asymp2^j/j\). The mantissa/clock “infinitely many” equivalence is
    correct only when one bounded-depth \(k_0\) is fixed and \(k_1\) varies;
    if both pair endpoints move, \(NT\)'s fixed-tail-base quantifier does not
    follow. The page does not state that anchor in the consequence sentence.
13. **Reproducibility notes — refuted in part.** All three frozen programs
    reran and the regenerated JSON matched committed bytes. That reproduction
    confirms the defect: the printed ghost table says `0` at width zero even
    though its own list is empty. The mantissa count and dropped-factor
    negative control reproduced exactly.
14. **Full adjudication-token discipline — satisfied.** This lot has one
    formal token in its final section.
15. **Certified brackets fail loudly — not applicable.** The ghost program
    uses a floating logarithm only to propose an integer, then checks the two
    adjacent power inequalities exactly. No capped bracket is returned as
    certified. The independent route uses no floating point.
16. **Harness legs have failing inputs — failed for the frozen ghost
    boundary, repaired in the independent leg.** The author code makes
    `last = 0` whenever the tame list is empty, so the false width-zero
    last-element claim cannot make that leg red. The new reverse-boundary
    leg distinguishes `None` from \(0\); omitting width zero makes its
    `erase_ghost_boundary` tooth fail. Six other independent teeth and the
    changed-byte tooth also failed at their named sites.
17. **Generalize every catch — completed on this page's asserted
    surfaces.** The one-sided-implication error was tested both for cell
    currencies and scale counts; the missing-inventory/quantifier error was
    tested on the survivor table and fixed-base claim; and the empty-maximum
    error was checked against every reported ghost width. No other empty tame
    set appears at widths \(1,\ldots,64\).

The two pointed disciplines were also checked. Ensemble deduplication is not
applicable: no significance statistic is reported. The evidence-tests-its-own-
clauses discipline fails for the instrument theorem, exhaustive survivor
table, and filing logic: the frozen legs explicitly corroborate clock
alignment, (1), and the ghost only; they do not test those other universal
clauses. The independent Boolean and sequence legs supply attacks, not a
retroactive warrant for the frozen evidence.

## Lot 2 (post_floor_residual) — weakest steps

### 1. The two Boolean reductions

Let \(B=\operatorname{Div}\wedge H2\) and \(E=(F)\wedge NT\). L683 supplies
\(\operatorname{Div}\Rightarrow(F)\), and L325(e), under exactly L683's global
FLOOR hypothesis, supplies \(\operatorname{Div}\Rightarrow NT\). Hence
\(B\Rightarrow E\). Therefore

\[
\neg\exists B\quad\Longrightarrow\quad\neg\exists(B\wedge E),
\]

and conversely any \(B\)-witness is automatically a \(B\wedge E\)-witness.
This proves the PF-H2-minus equivalence. The independent harness exhausts the
ten admissible one-witness Boolean models. Removing the \(NT\) implication
produces \(B=(F)=1,NT=0\), where PF-H2-minus holds but L528 fails.

For (PACKAGE), put \(G=\mathrm{PACKAGE}\). Without \(B\Rightarrow G\),
\(B=E=1,G=0\) satisfies \(\neg(B\wedge E\wedge G)\) but not \(\neg B\).
With \(B\Rightarrow G\), the earlier \(B\Rightarrow E\) makes the two
exclusions equivalent. That is precisely why the page's filing rule must and
does keep the tier-0 dependency explicit.

### 2. The mantissa inequality and its exact scope

Directly,

\[
\frac{m_{k_1}}{m_{k_0}}
=\frac{x_{k_1}+1}{x_{k_0}+1}\,2^{d_{k_0}-d_{k_1}}
=AP\,
  \frac{1+1/x_{k_1}}{1+1/x_{k_0}}\,
  2^{d_{k_0}-d_{k_1}}.
\]

For positive integers \(x\), \(1\le1+1/x\le2\), so the quotient of the two
parenthesized factors lies in \([1/2,2]\). The endpoint-depth factor lies in
\([2^{-V},2^V]\). Thus

\[
2^{-(V+1)}AP\le\frac{m_{k_1}}{m_{k_0}}
\le2^{V+1}AP.
\]

Since \(P\ge1\), weakening only the lower bound gives exactly (1). On a
divergent orbit L683 and L325(c) give \(P\le P_\infty<\infty\). If one
bounded-depth \(k_0\) is fixed, bounded \(m_{k_1}/m_{k_0}\) implies bounded
\(A\) by the lower inequality, and bounded \(A\) implies bounded mantissa
ratio by the upper inequality. This justifies the boundedness/NT comparison
with a fixed width shift. It does not classify every quantitative statistic,
remove absolute scale, or allow \(k_0\) to vary silently.

### 3. The instrument and ghost boundary implications

Put \(a_j=1/x_j\). A bound \(0\le c_j\le Ka_j\) proves

\[
\sum_j a_j<\infty\quad\Longrightarrow\quad\sum_jc_j<\infty,
\]

whose contrapositive is useful. It does not prove the converse. For
\(a_j=1/j\), \(c_j=1/j^2\), domination holds, \(\sum a_j\) diverges by
dyadic blocks, and
\[
\sum_{j=2}^N\frac1{j^2}
\le\sum_{j=2}^N\frac1{j(j-1)}
=1-\frac1N
\]
shows \(\sum c_j<\infty\).

Likewise, let \(n_j=\lceil2^j/j\rceil\) cells occupy scale
\([2^j,2^{j+1})\). Their reciprocal mass is at least
\(n_j/2^{j+1}\ge1/(2j)\), so the total diverges, while

\[
\frac{n_j}{2^j}\le\frac1j+2^{-j}\longrightarrow0.
\]

For \(j\ge3\), this count is no larger than the inventory of odd integers in
the shell, so even the distinct-odd-value constraint does not repair the
inference.

Thus no fixed positive comparison \(n_j\gtrsim2^j\) occurs eventually or
infinitely often.

Finally, at \(W=0\), \(3^N>2^N\) for every \(N\ge1\). Hence
\(\mathcal T_0=\varnothing\), whereas the displayed floor is zero. The
identity becomes correct as

\[
\max(\mathcal T_W\cup\{0\})
=\left\lfloor\frac{W}{\log_2 3-1}\right\rfloor,
\]

or, for the literal last element of \(\mathcal T_W\), after assuming
\(W\ge1\).

## Lot 2 (post_floor_residual) — strongest attack

The strongest attack combined three disjoint routes.

1. **Exact logical countermodels.** The dominated-series and
   sparse-occupancy families above refute two claimed equivalences for every
   scale, without assuming a divergent Collatz orbit. A third construction
   shows that uniform pointwise domination is not even necessary for equal
   mass: for \(a_j=2^{-j}\), move the mass of each block
   \((2^{k-1},2^k]\) to its right endpoint. The block sums, hence the total
   sums, are identical, but at that endpoint

   \[
   \frac{c_{2^k}}{a_{2^k}}=2^{\,2^{k-1}}-1,
   \]

   so no fixed \(K\) exists. This attacks the page's “needs” quantifier, not
   merely the sufficiency proof. If a currency is required to be strictly
   positive at every cell, retain half of each \(a_j\) in place and regroup
   the other half; block totals remain equal and the endpoint ratios remain
   unbounded.
2. **Reverse ghost boundary.** Instead of using
   \(\log_2(3)\), the independent leg searches downward from \(2W\); the upper
   bound is exact because \(3^2>2^3\). It found no member at \(W=0\) and the
   stated positive-width boundaries through \(W=64\). The frozen program's
   line `tame[-1] if tame else 0` was thereby isolated as a sentinel-to-member
   substitution. The `erase_ghost_boundary` tooth fails if that witness is
   omitted.
3. **Word-first bound audit and datum falsification.** All parity words through
   length 11 were solved as residue cylinders; three representatives were
   evaluated from the affine formula, without a forward iterator. All 12,282
   rows satisfied (1) and \(x_{k_1}/x_{k_0}=AP\). The same run produced 4,094
   pairs of distinct absolute representatives with the same word and clock
   \(A\), directly demonstrating why that identity does not by itself
   eliminate absolute value. Dropping both \(2^{V+1}\) factors fails already
   at `word=(0,), x0=4`.

All three frozen evidence legs nevertheless reran exactly: the JSON was
byte-identical, and the mantissa leg reproduced its 72,419 rows. Thus the
findings are not a stale-output or environment artifact. They are errors in
the asserted inference, exhaustive classification, and width-zero wording
that the existing finite legs do not detect.

## Lot 2 (post_floor_residual) — dependency check

The check is filed per asserted result against committed
`main.collatz.g2p:math/lemmas.md` at verdict time.

1. **PF-H2-minus equivalence.** It consumes L683
   (\(\operatorname{Div}\Rightarrow(F)\)) and L325(e)
   (\(\operatorname{Div}\Rightarrow NT\) under L683's FLOOR hypothesis).
   Both rows are `proved`, tier 1, with no stale mark. L528 is the
   identification target, not a premise; it is correctly `open`.
2. **Instrument shape.** Its lawful FLOOR/NT ground is again L683 and L325(e),
   both tier 1. Those rows do not entail the failed pointwise-necessity,
   equivalence, or occupancy claims. The “must do” inventory additionally
   points to L582 (tier 1) and L260/L261 (tier 2), all non-stale, but those
   rows do not constitute an exhaustiveness theorem for proof instruments.
   The linked L581-ladder leads are tier-0 context and are not consumed here.
3. **Datum collapse.** The exact transfer and \(P_\infty\) bound consume L325(c)
   and L683, both tier 1 and non-stale. The residue-elimination sentence
   explicitly consumes L265(RL1), whose live row is `proved`, tier 0. Thus
   that part fails clause (e) if read as a verified asserted result; leads may
   record it at tier 0, but may not present it as tier-1-ground collapse.
   Independently, the exhaustive survivor conclusion is not entailed by any
   cited row.
4. **Ghost law.** The all-one calculation is elementary and consumes no claim
   row. Its defect is internal at \(W=0\).
5. **(PACKAGE) rule.** The unconditional filing logic consumes only result 1's
   tier-1 ground. The page correctly treats the forced-word law as a tier-0
   conditional premise rather than silently consuming it. The sentence about
   the counting-fence witnesses is an out-of-lot lead cross-reference and was
   not used to validate the rule.

The plus/minus nontransport observations are consistent with live L146/L147,
both `proved`, tier 1, without stale marks; no twin FLOOR theorem is consumed.
There is no L581 row citation in the five results, so the announced dual
reading does not change this lot's findings. There is no batch-internal
citation cycle.

## Lot 2 (post_floor_residual) — verdict

**refuted-as-stated**

Per-result disposition: the PF-H2-minus equivalence survives; the
instrument-shape theorem falls; inequality (1) survives but the exhaustive
datum-collapse/survivor conclusion falls; the ghost's finiteness and
positive-width boundary survive but its stated width-zero last-element law
falls; and the (PACKAGE) filing rule survives. One false asserted result is
enough for the lot-level finding. This is tier-0 report language for a lead,
not a ledger move.

## Lot 3 (post_floor_counting_fence) — restatement

The page records six result clusters, all in the positive shortcut-\(T\)
convention and all at lead tier 0.

1. **Periodic fence and five-clause witness.** The infinite parity word with
   period
   \[
   (1,1),(2,1),(2,1),(2,1),
   \qquad\text{equivalently }10(110)^3,
   \]
   is asserted to have: geometrically growing clock ratio
   \(A(N)=3^{O(N)}/2^N\); finite fixed-width tame sets; summable dyadic
   occupancy, in fact uniformly bounded occupancy counts; average odd-run
   length at least \(1/(\log_2 3-1)\); and depth-one pd times of positive
   density. The consequence is a model fence: the listed word-only
   FLOOR/H2 laws, even with positive-density H2, cannot by themselves prove
   PF-H2-minus.
2. **Forced-package coverage.** The same word is said to satisfy the
   word-visible forced package: every even gap is one, the anchor ledger
   \(\rho\) grows linearly, and the associated series have geometric
   majorants along every finite-cylinder realizer. Thus adding (PACKAGE)
   does not separate the word witness.
3. **Positive entropy and the barrier.** The enemy is asserted to be an
   exponential family, not one periodic accident. The Terras
   word-to-residue bijection then separates abundant length-\(N\) words from
   the much smaller inventory of bounded positive realizers. The page
   concludes that a successful residual proof must cross from word data to
   one fixed integer at unbounded precision; it also reports six
   deterministic pseudo-random examples.
4. **Residue scope.** At any odd point,
   \[
   v_2(x_j+1)=d
   \iff \text{the parity block from \(j\) is }1^d0
   \iff x_j\equiv2^d-1\pmod {2^{d+1}}.
   \]
   Hence furnishing every local \(x+1\) residue and compatible finite
   cylinders adds no information beyond the word.
5. **Cocycle subsumption.** For consecutive depth-one cells, with \(g\)
   intervening zeros and next-run length \(s\), \(x+1=2m\) obeys
   \[
   2^{g+s}m'=3^sm+3^{s-1}(2^g-1),
   \]
   while the \(3x-1\) twin has the opposite sign. Multiplication of
   \(m'=Am+b\), followed by L325's product ledger, gives
   \[
   \prod_{i<q}\left(1-\frac{b_i}{m_{i+1}}\right)
   =\frac{m_0(2m_q-1)}
          {m_q(2m_0-1)P_{0,q}}
   \ge \frac1{2P_\infty}.
   \]
   The precise vanishing-product instrument is therefore subsumed by the
   FLOOR ledger; no twin FLOOR conclusion is claimed.
6. **Repetition restriction and the fixed \(\{P,Q\}\) family.** The page
   imports the repetition demand
   \(L(j-1)\le\log_2\max(x_k,x_{k+L})\), gives four exact abandonment
   indices, and reports the \(P^{40}\) saturation
   \(v_2(x_{25}-x_0)=976\) against demand 975. It then says the law kills
   every witness code with unbounded repetitions, while also naming the
   explicit infinite law-affordable code
   \[
   c=PQQQPQPPPPPP\cdot P^3QP^4QP^5QP^6Q\cdots .
   \]
   Here \(P=B_3B_4\), \(Q=B_4B_3\), \(B_m=10(110)^m\). Every macroletter has
   length 25, 16 ones, and nine depth-one cells. The page places this as a
   subfamily of the earlier \(\{1,2\}\)-depth family, reports an
   early-square survivor fraction near \(0.55\%\), and claims family-wide
   (F) closure, including the measured \(N=600\) cap \(V_j\le47\).

## Lot 3 (post_floor_counting_fence) — checklist

### Canonical failure modes

1. **“Almost all” upgraded to “all” — failed in the survivor paragraph.**
   A finite early-square survivor table plus one infinite branch is reported
   as an essentially full-entropy, law-surviving subfamily. The table counts
   sieve survivors, while the same paragraph admits that the sieve contains
   law-dead \(P\)-padded branches. No argument upgrades that finite/sieve
   inventory to all law-affordable survivors or a positive asymptotic
   fraction.
2. **Induction presupposing termination — not applicable.** The periodic
   and cocycle proofs use closed identities, not stopping-time induction. The
   finite survivor-tree extension was treated only as a bounded computation.
3. **Probabilistic or averaging heuristic presented as proof — failed only
   in the advertised support, not the entropy theorem.** Six unnamed
   “pseudo-random” schedules are not evidence of entropy or of absence of a
   measure-zero artefact. The fixed-length \(P/Q\) code does independently
   prove the core \(2^{\Omega(N)}\) statement, so the finite examples are
   unnecessary but their reproducibility claim remains unsupported.
4. **Circular use of a Collatz-equivalent statement — avoided in the exact
   results.** The page explicitly identifies “one fixed positive integer at
   every precision” as PF-H2-minus itself and does not use that bridge to
   prove the word fence. The broader “no counting proof, however lopsided”
   language is valid only for the stated word-model entailment class; read as
   a theorem about every possible counting argument, that class is undefined.
5. **Exceptional sets dropped from density arguments — failed in result 6.**
   The early-square survivor count includes law-dead branches; the explicit
   \(c\) proves only nonemptiness of the law-affordable set. Removing the
   law-dead part before asserting a \(0.55\%\) law-survivor fraction is a
   load-bearing, unperformed restriction.
6. **2-adic conjugacy misuse — avoided.** The page correctly distinguishes
   finite residue-cylinder realizers from one positive integer realizing the
   infinite word. Neither the periodic word nor \(c\) is called an orbit
   counterexample.
7. **Finite verification overclaimed — failed twice.** The finite survivor
   table does not prove full entropy rate. More concretely, the claimed
   family-wide \(N=600\) certificate \(V_j\le47\) is false: exhaustive
   per-bin dynamic programming finds a 24-macroletter code with \(V_3=48\).
8. **Relaxed/averaged convergence substituted for the actual orbit —
   avoided in the central scope.** The witness is deliberately a word model,
   and the page says it asserts nothing about orbits. The package statement is
   valid only as uniform finite-prefix majorants; it must not be read as the
   existence of an infinite positive realizer.

### Named patterns

9. **Model-class transport instead of entailment — partially failed.** The
   explicit word supplies a genuine countermodel to deductions from its five
   stated word predicates. That is an entailment argument. The stronger
   instrument sentences (“any proof must consume…”, “any bridge whose only
   Archimedean input…”) do not define a formal class of allowed premises and
   therefore do not follow merely from the countermodel or the lower bound on
   one product.
10. **Infinite-family uniformity from finite instances — failed.** The
    \(V_j\le47\) number was measured on unspecified “structurally different”
    codes, then placed in a family-wide closure sentence. The explicit code
    \(P^5Q^3P^{16}\) refutes it. The entropy-rate assertion likewise lacks an
    infinite-family proof for the law-affordable subset.
11. **Consequence sentences audited — failed.** Three independent
    consequence surfaces do not survive:

    - all committed author JSON says no countermodel exists, yet the wrapper
      announces the fence pass;
    - “kills every witness code with unbounded repetitions” contradicts the
      displayed \(c\), whose \(P\)-runs are unbounded and whose whole
      repetition inventory is then called law-affordable;
    - boundedness away from zero kills a product-to-zero mechanism, but does
      not by itself prove that every bridge using the product as an input is
      impossible.

12. **Sequence inventory and quantifier bounds — failed.** Repetition demand
    is relative to the value at the repetition start. “Unbounded
    repetitions” alone omits that supply coordinate: repetitions placed
    quadratically late can all be affordable, exactly as the page's own
    \(c\) illustrates. The \(0.55\%\) sentence also fails to name whether its
    inventory is sieve-surviving or law-affordable.
13. **Reproducibility notes — refuted.** Fresh frozen-byte reruns matched all
    four JSON artifacts, but each artifact has
    `countermodel_exists: false` and each direct driver run prints
    `NO_COUNTERMODEL_IN_THIS_FAMILY`. `main.py` does not read that field and
    still prints its pass marker. Neither the six pseudo-random schedules nor
    the \(V_j\le47\) sample has a named runnable leg in this evidence tree.
14. **Full adjudication-token discipline — satisfied.** This lot carries one
    formal token in its final section.
15. **Certified brackets fail loudly — not applicable.** The exact claims
    reduce to integer power comparisons. The author driver emits two display
    floats, but no capped enclosure is used as a proof; the independent leg
    replaces both thresholds by integer certificates.
16. **Harness legs have failing inputs — mixed.** The cocycle leg has two
    effective sign mutations, and the word driver has the \(m=2\) control.
    The aggregate fence leg nevertheless passes while its own driver verdict
    is false, so it has no effective failing input for the advertised
    “countermodel exists” output. The independent leg has nine demonstrated
    nonzero mutations plus a changed-card hash tooth.
17. **Generalize every catch — completed on the lot surface.** The
    finite-to-uniform, sieve-to-law, start-free repetition, and
    pass-regardless-output patterns were checked against all six result
    clusters. No second numerical family cap was found; the periodic
    \(m=3\) occupancy has a direct uniform bound independent of the finite
    horizon. This verifier owns no corpus row on which to run a promotion
    query.

The two pointed disciplines were also checked. Ensemble deduplication is not
applicable: no orbit-ensemble significance statistic is used. The
evidence-tests-its-own-clauses discipline fails: the frozen legs test the
periodic prefix and cocycle identities, but do not test positive entropy,
residue scope, forced-package coverage, the repetition table, the survivor
classification, or the \(P/Q\) family certificate.

## Lot 3 (post_floor_counting_fence) — weakest steps

### 1. The periodic and positive-entropy word constructions

For \(m=3\), one period is \(10(110)^3\), of length 11 with seven ones
and four maximal odd runs. Its clock multiplier is
\[
f=\frac{3^7}{2^{11}}=\frac{2187}{2048}>1,
\]
whereas \(m=2\) has \(3^5/2^8<1\). Thus at every fixed within-period
offset \(A=f^q a_r\to\infty\), proving NT. Since \(f^{11}\ge2\), at any
one of the seven odd offsets at most 11 period indices can lie in a fixed
dyadic bin. Hence \(V_j\le77\) for every \(j\); after finitely many negative
bins,
\[
\sum_j\frac{V_j}{2^j}\le 77\sum_{j\ge0}2^{-j}<\infty.
\]
The average run is \(7/4\), and
\[
\frac74>\frac1{\log_2 3-1}
\iff 3^7>2^{11}.
\]
Every one of the four run endpoints per period is a depth-one pd cell: the
nearest future depth-two arrival is two steps away and contributes
\(3\cdot2-2\cdot2=2<3\); later depths are still at most two. Thus the exact
density is \(4/11\).

For the entropy family, \(P\ne Q\) are fixed-length 25 words, each with 16
ones and nine runs. Every \(q\)-letter code therefore decodes uniquely,
giving exactly \(2^q\) words of length \(25q\), with common macro multiplier
\(3^{16}/2^{25}>1\) and depth-one pd density \(9/25\). The gap is one
throughout, and
\[
\Delta\rho=16(\log_2 3-1)-9>\frac{19}{53},
\]
equivalent to the recorded certificate \(3^{53}>2^{84}\). This proves the
core positive-entropy and geometric-ledger claims without six sampled
schedules.

The remaining finite-realizer package bounds follow from the same clock
growth, not from existence of an infinite realizer. On any realized prefix,
the exact positive-orbit ledger gives \(x_k=x_0A(k)P(k)\ge A(k)\). Hence
anchor reciprocals are bounded by a geometric sequence. With gap \(g=1\),
L379's inequalities give \(0<u_j<1/x_{r_{j+1}}\) and
\(2^{g_j}/A_j\le2u_j\), so the even-bank and carry series have the same
geometric majorant. This is uniform over finite cylinders and is the precise
word-level sense in which (PACKAGE) adds no separation.

### 2. The cocycle and its exact floor

Starting with \(x=2m-1\), one odd step gives \(3m-1\). After \(g\) even
steps and the first \(s-1\) odd steps of the next run, the next depth-one
cell \(x'=2m'-1\) satisfies
\[
2^{g+s}m'=3^sm+3^{s-1}(2^g-1).
\]
Replacing \(x=2m+1\) and \(3x+1\) by \(3x-1\) changes only the carry sign,
proving the twin formula. Write
\[
A_i=\frac{3^{s_i}}{2^{g_i+s_i}},\qquad
b_i=\frac{3^{s_i-1}(2^{g_i}-1)}{2^{g_i+s_i}}.
\]
Then \(A_im_i=m_{i+1}-b_i\), so multiplication telescopes:
\[
\prod A_i=\frac{m_q}{m_0}
 \prod_i\left(1-\frac{b_i}{m_{i+1}}\right).
\]
L325's exact ledger gives
\(\prod A_i=(2m_q-1)/((2m_0-1)P_{0,q})\), yielding identity (c).
For positive integer \(m_0,m_q\),
\[
\frac{m_0}{2m_0-1}>\frac12,\qquad
\frac{2m_q-1}{m_q}\ge1.
\]
Thus the correction product is at least \(1/(2P_{0,q})\), hence at least
\(1/(2P_\infty)\). This proves the exact identities and the vanishing-route
obstruction, but not the page's undefined universal claim about every
possible use of that bounded product.

### 3. The repetition restriction and its missing coordinate

For a \(j\)-fold repetition of a 25-letter, 16-one macroblock, the page's
affordability condition is exactly
\[
2^S3^{16j}\ge 2^{25j}2^{25(j-1)}.
\]
Checking this inequality at \(j-1\) and its strict failure at \(j\)
reproduces
\[
(S,j)=(64,4),(256,12),(1024,43),(10^6,40585).
\]
An inverse affine congruence for \(P^{40}\), rather than an orbit walk,
gives a 999-bit least residue and
\(v_2(x_{25}-x_0)=976\), one bit above demand 975.

The calculation also exposes the missing quantifier: the demand is compared
with value supply at the repetition's start, not with repetition length
alone. The displayed \(c\) has \(P\)-runs \(4,5,6,\ldots\) after its first
merged run, hence unbounded repetitions, while their start positions grow
quadratically. Calling that same code law-affordable directly contradicts
the unqualified universal kill sentence.

## Lot 3 (post_floor_counting_fence) — strongest attack

The strongest attack combined three exact, structurally independent catches.

1. **An explicit finite counterexample to the family certificate.** At the
   page's \(N=600\) horizon, take the 24-macroletter word
   \[
   P^5Q^3P^{16}
   =\texttt{PPPPPQQQPPPPPPPPPPPPPPPP}.
   \]
   Using the same bin convention as `word_fence.py`,
   \(\lfloor\log_2 A\rfloor\) after odd letters, it has \(V_3=48\), not at
   most 47. Since \(P\) and \(Q\) have the same macro-boundary multiplier,
   choices at different macro positions are independent for any fixed bin.
   Per-bin dynamic programming over all \(2^{24}\) codes proves 48 is the
   exact maximum and reconstructs the displayed maximizer. The direct
   reconstructed-word count agrees.
2. **A statement-level internal contradiction.** The sentence “kills every
   witness code with unbounded repetitions” and the later assertion that
   \(c=PQQQPQPPPPPP\cdot P^3QP^4QP^5Q\cdots\) is an infinite
   law-affordable survivor cannot both hold. The harness parses bounded
   prefixes of the literal formula and exposes runs through \(P^{12}\);
   the ellipsis formula itself supplies all later run lengths. No Collatz
   orbit assumption is involved.
3. **A pass-regardless author leg.** All four committed JSON artifacts
   contain `"countermodel_exists": false`; fresh byte-identical reruns print
   `NO_COUNTERMODEL_IN_THIS_FAMILY`. Inspection shows why:
   `word_fence.py` calls a row “good” only when its visit maximum is at most
   4, although the \(m=3\) rows have maxima 74 or 75. The aggregate wrapper
   never reads this Boolean; it checks only that the maxima stay flat and
   prints its pass marker. The mathematical bounded-occupancy witness
   survives with the direct bound 77, but the advertised evidence verdict
   does not test it coherently.

The independent normal command printed all three catches,
1,507/262,144 early-square survivors at depth 18, the exact cocycle and
crossover reproductions, and its audit-pass marker. All nine mutation inputs
then exited nonzero at their named checks. This is not a discrepancy caused
by stale committed output: the regenerated author JSON matched byte for byte.

## Lot 3 (post_floor_counting_fence) — dependency check

This check uses committed `main.collatz.g2p:math/lemmas.md` at verdict time
(parent tip `0745ba5658eb08bd22e338986502a5f69ae29144`) and is filed per
result.

1. **Periodic fence.** The page cites L265(RL1) for the run/depth
   dictionary. L265 is `proved`, tier 0, non-stale. That citation is lawful
   on a tier-0 lead but cannot support a tier-1 promotion. The dictionary and
   every other five-clause calculation were independently derived above, so
   the mathematical word result does not need to consume L265 in this audit.
2. **Forced package.** The named `floor_forced_word_law` object is itself a
   tier-0 lead, not a ledger row. Its underlying rows used here are L379,
   L325, and L683, all `proved`, tier 1, non-stale; nevertheless the composed
   package remains tier 0 exactly as the page discloses. Result 2 is therefore
   valid lead material, not promotion ground.
3. **Entropy/barrier.** The parity-cylinder bijection citation L260 is
   `proved`, tier 2, non-stale. L582's finite convergent completions are
   `proved`, tier 1, non-stale. The linked `h2_cap_div` door is roadmap
   context, not a premise. The positive-entropy construction was derived
   directly.
4. **Residue extension.** L265(RL1) is again tier 0; L582(iii)-(iv) is tier
   1. Thus the exact residue result is honest at lead level but would fail
   clause (e) if promoted as a verified claim while still consuming L265.
   The elementary closed formula independently proves the equivalence here.
5. **Cocycle.** Identity (c) consumes L325(c), and the uniform
   \(P_\infty\) floor consumes L683; both are `proved`, tier 1, non-stale.
   L146/L147, also `proved`, tier 1, agree with the twin sign reversal but
   are not needed for the displayed algebra.
6. **Repetition restriction.** The target page substantively consumes the
   tier-0 `repetition_length_rigidity` and
   `aggregate_clearance_is_ledger_visible` leads. L11 and L35, both
   `proved`, tier 1, support the basic repetition mechanism, but they do not
   prove the advertised survivor fraction or the full infinite
   law-affordability of \(c\). The latter remains a candidate proof plus
   bounded computation on the cited lead. Therefore result 6 fails the strict
   dependency clause in addition to its internal false sentences.

No asserted result cites the L581 row. The link through `h2_cap_div` is
contextual and consumes no L581 clause, so the announced in-flight dual
reading has no effect. There is no batch-internal citation cycle.

## Lot 3 (post_floor_counting_fence) — verdict

**refuted-as-stated**

Per-result disposition: the five-clause periodic word theorem survives, but
its frozen evidence verdict falls; the direct forced-package majorants
survive at tier-0 lead scope; the \(P/Q\) positive-entropy core survives,
while the six-schedule and law-survivor-rate support is unproved; the local
residue equivalence survives with its tier-0 dependency disclosed; cocycle
(a), the twin sign, identity (c), and the \(1/(2P)\) floor survive, while the
universal instrument consequence outruns them; and the witness-restriction
cluster falls on the unbounded-repetition contradiction, the explicit
\(V_3=48\) counterexample, the sieve/law inventory conflation, and its
tier-0 load-bearing lead. This is a finding on a lead, not a ledger move.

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
