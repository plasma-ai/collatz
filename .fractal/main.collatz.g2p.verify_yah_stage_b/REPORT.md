# Frozen YAH stage-(b) hostile-audit report

- **Vehicle:** `main.collatz.g2p.verify_yah_stage_b`
- **Commissioning branch:** `main.collatz.g2p`
- **Pinned commit:** `a03277ade1b38b89edc7461f06bce916bc1067aa`
- **Frozen statement page read:** `math/g2_divergence/L568_coset_minimum_reduction/routes/yah_termination_certificates/_index.md`
- **Frozen proof/evidence tree read in full:** `math/g2_divergence/L568_coset_minimum_reduction/routes/yah_termination_certificates/evidence/` (all 35 descendants; together with the route page, 36 files and 169,929 bytes)
- **Audit law read:** `wiki/nodes/verify.md`
- **Live dependency ledger read at filing:** `main.collatz.g2p:math/lemmas.md`

All route bytes came from `git archive`/`git show` at the pin. Nothing in the
author's working tree was read. The stage-(c) SAT question is outside this
report.

## Independence

1. **Committed-clean/no merge at isolation:** `git status --porcelain`
   printed only `?? .fractal/main.collatz.g2p.verify_yah_stage_b/`, the
   spawner-created seed pending its first node commit. There was no `MERGE_HEAD`,
   and `git log --merges main.collatz.g2p..HEAD` printed nothing.
2. **Merge-base:** `git merge-base HEAD main.collatz.g2p` was
   `612956f914b9df5efccc34c33508f15a4df57634`.
3. **Pin:** `git cat-file -e
   a03277ade1b38b89edc7461f06bce916bc1067aa` returned 0.
4. **Artifact isolation:** the named route was extracted with `git archive`
   from that pin into node scratch. It contained exactly 36 files. A separate
   `git show` of `compact_typed_rules.json` and the extracted file both had
   SHA-256
   `54515511e667593e4a88180aef62fcd1bea816a53d46ccead5323a577402cb4a`.

The verifier was auto-wired at spawn to the parent's `public` and `outbox`
channels. PREPARE removed both rows before any body was opened; a metadata-only
feed listing exposed subject lines but marked nothing read. The subscription
table then printed `[]`, and a second check immediately before this audit also
printed `[]`. No subscription was added. Inbox metadata was empty at both
checks: **no inbox UUIDs exist to log**, and no body was opened.

## Lot 1 (encoding_lemma) — restatement

The frozen lead asserts the following deliberately limited encoding surface.
For every well-formed boundary tuple

\[
  D\ge 1,\quad 0<b<3^D,\quad d,\delta\in\{1,2\},\quad c\ge0,
\]

let (D'=D+d), (q=2^{1+\delta}\), and (A=3^d b+1). A finite local
rewrite system chooses the next depth \(\delta\), appends the base-three
digits of the `+1` affine update, and branches over (j\in[0,q)). Exactly the
branch

\[
 j\equiv-A(3^{D'})^{-1}\pmod q
\]

finishes division, producing the (D')-digit canonical representative
(b'=(A+j3^{D'})/q\), its parity, and—only for odd (b')—the capital update
(+581) for \(\delta=2\) or conditional \(-1419\) for \(\delta=1\). The
capital is an unbounded little-endian binary word with at least eleven cells;
there is no bound on (D), (b), or (c). The committed compact inventory is
claimed to contain 223 rules, including the 91-rule binary counter, over a
finite alphabet independent of all three magnitudes, with every left side at
most two tokens. It represents (3^D) by ternary word length and never
constructs `bin(3^D)`.

The frozen text labels the macro-step statement candidate/lead material, not a
termination theorem. It separately labels the converse projection from an
arbitrary malformed infinite rewrite as a candidate proof with interval
isolation still unaudited, and explicitly says that converse is unnecessary
for certificate soundness. The evidence surface nevertheless makes concrete
reproducibility assertions: all committed legs can be freshly run, the source
hash is recoverable, and the rule/proof citations identify the artifacts on
which the stated audit rests.

## Lot 1 (encoding_lemma) — checklist

### Canonical failure modes

1. **“Almost all” upgraded to “all”: not present in the arithmetic lemma.**
   Its universal quantifier is over explicitly well-formed boundary tuples,
   not an orbit-density sample. The arbitrary-string converse is separately
   labeled candidate and is not used to upgrade the legal-boundary direction.
2. **Induction presupposing termination: not present.** The digit-prefix
   induction is finite at fixed word length; each phase has a direction/index
   measure. No Collatz-orbit termination is assumed.
3. **Probabilistic/averaging heuristic as proof: not present.** The 2,360-row
   smoke is finite evidence only. The universal arithmetic step has an exact
   prefix identity. Random controls in the author counter test are not the
   universal justification.
4. **Circular use of a Collatz-equivalent statement: not present.** The macro
   proof is integer long division plus finite-state counter arithmetic. It
   neither assumes L568's conditional reduction nor any kill.
5. **Exceptional sets dropped from density arguments: not applicable.** No
   density argument occurs in this lot.
6. **2-adic conjugacy misuse: not present.** The plus/deposit-minus systems are
   kept distinct; the committed `+1` rules do not transport a twin theorem.
7. **Finite verification cited beyond base coverage: the mathematical scope is
   fenced, but the reproducibility claim fails.** The route normally says
   “registered 2,360-transition domain” and supplies a symbolic general
   invariant; it does not infer the universal lemma from those rows alone.
   However, the claimed fresh rerun surface is not runnable as committed (see
   item 13).
8. **Relaxed/averaged convergence substituted for the orbit: not applicable.**
   No convergence claim is made.

### Named patterns

9. **Model-class transport instead of entailment: not applicable.** No model
   extension is classified by syntactic resemblance.
10. **Uniformity over an infinite family from finite instances: survived the
    mathematical attack.** Uniformity in (D,b,c) follows from a 93-token
    finite alphabet, remainders (0\ldots7), and bitwise fixed-constant
    transducers; it does not require a state per magnitude. The independent
    leg checked 13,088 exhaustive generalized states through (D=7), 5,176
    adversarial states through (D=192), and 8,192 counters plus 2,952
    power-of-two edge values through 256 bits, but those numbers are evidence
    for—not the proof of—the symbolic identities.
11. **Consequence sentences are claim surfaces: one surface fails.** The
    arithmetic consequences (“unique carry”, “canonical output”, “unbounded
    tape”, and “no `bin(3^D)`”) survived. The evidence consequences that the
    fresh wrapper reruns the producer and that the named generated-rule files
    are available do not: `run_fresh_stage_a.py` exits 2, and
    `generated_rules.json`/`typed_rules.json` are absent from the pin.
12. **Sequence quantifiers carry inventory bounds: passes.** The text fences
    well-formed boundaries before quantifying, fixes (d,\delta\in\{1,2\}),
    and makes the unbounded word/counter inventories explicit. The malformed
    all-string direction is not silently consumed.
13. **Reproducibility notes are claims: fails with three exhibits.**

    - Running the committed wrapper from an archived copy gives return code 2.
      It sets `repo = here.parents[4]`, then seeks
      `.../math/g2_divergence/math/g2_divergence/.../encoding_driver.py`.
      The internal log records `[Errno 2] No such file or directory`.
    - `source_sha256.txt` points to
      `.fractal/main.collatz.g2p.scout/tmp/experiment/p3_yah_stage_b/rewriting-collatz.pdf`.
      That prior-node path is neither tracked at the pin nor present in the
      sanctioned read-only main tree, so the asserted digest cannot be
      recomputed from frozen bytes.
    - `ENCODING_LEMMA_AUDIT.md` names `generated_rules.json` and says the
      complete typed rule family and verdict are `typed_rules.json` and
      `typed_verdict.json`. The two rule JSONs are absent at the pin. The
      scripts can regenerate them, but the frozen citations as written do not
      resolve.

    These are artifact-fidelity defects. They do **not** show that the
    long-division or binary-counter equations are false.
14. **Verdict words spelled in full: not applicable to the author's internal
    PASS labels.** This report's lot verdict is spelled in full below.
15. **Certified-bracket functions fail loudly: not applicable.** Lot 1 has no
    capped bracket/enclosure routine. Every verifier search bound was supplied
    on the command line and raises on exhaustion.
16. **Harness decoration: passes for the functioning legs; the wrapper itself
    fails rather than decorates.** The author arithmetic mutations reject an
    output bit, carry, marker, deposit removal, and stale phase. The independent
    harness separately rejected a deposit-digit flip, a subtraction-finish
    index mutation, and delimiter deletion. Each mutation would have passed if
    its corresponding clause were unchecked.

The neighbouring deduplication discipline is irrelevant (no orbit ensemble
statistics). The evidence-tests-its-own-clauses discipline bites at checklist
item 13: the missing/broken reproducibility clauses have no green committed
rerun path.

## Lot 1 (encoding_lemma) — weakest steps

1. **Macro arithmetic.** After the first (k) input ternary digits, direct
   induction on the inventory's division equation gives

   \[
   j3^k+\operatorname{val}_3(a_1\cdots a_k)
   =q\operatorname{val}_3(y_1\cdots y_k)+r_k.
   \]

   Thus a branch reaches the accepting right-end rule exactly when
   (q\mid A+j3^{D'}). Since (q\in\{4,8\}), (3^{D'}) is invertible
   modulo (q), so there is exactly one such (j\). Moreover
   (0<A<3^{D'}) and (0\le j<q), hence
   (0<(A+j3^{D'})/q<3^{D'}). This establishes the unique canonical
   output independently of the sampled rows. Parity is the ternary digit sum
   modulo 2 because (3\equiv1\pmod2).
2. **Binary capital semantics.** For each fixed-constant bit, the 91 rules are
   precisely the four truth-table cases for input bit and live carry/borrow.
   Once the last constant bit is passed, carry propagates to `E` (extending by
   one cell if needed), while borrow clears at the first high `c1` and has no
   `E` rule if it never clears. Consequently addition always returns (c+581)
   and subtraction returns (c-1419) exactly iff (c\ge1419). The independent
   reverse enumeration found no counterexample.
3. **Malformed-string interval isolation.** Rule-by-rule controller and marker
   invariants do not by themselves prove that several controllers cannot
   alternately alter a shared interval forever. The frozen text itself names
   this as an unaudited step and declines to consume it in the one-way legal
   macro expansion. The independent ordered-pair overlap scan found nine
   internal RHS/LHS overlaps and no violation of controller count, delimiter
   multiplicity, alphabet closure, or the two-token left fence, but this finite
   overlap scan is not promoted to a proof of the malformed converse.

## Lot 1 (encoding_lemma) — strongest attack

The strongest mathematical attack ran in the opposite direction from the
author's registered-row producer. Starting from exact generalized canonical
states rather than author rows, it computed (A,q,j,b') with Python integers,
encoded a boundary word, scanned the frozen rule inventory for the licensing
rewrite at every step, and compared the resulting boundary/parity/capital with
the direct integers. It exhausted all 13,088 cases with (1\le D\le7), tested
5,176 boundary/power adversaries for (8\le D\le192), and forced 2,320 wrong
carry branches to block at a nonzero remainder. A separate reverse counter
enumeration checked 0 through 8,191 and 2,952 carry/borrow-chain edge values
near powers of two through 256 bits. It found no arithmetic, fence, or counter
counterexample. The three deliberate mutations were all rejected, so this was
not a decorative pass.

That attack is structurally disjoint: the author generates a fixed random
depth-word carrier and asks its code-derived rules to reproduce those rows;
the verifier derives arbitrary canonical states from the statement, then asks
the frozen JSON inventory to license the independently known successor. The
enumeration direction, input family, and transition oracle differ.

The strongest artifact attack succeeded. All ten committed Python files were
launched from archived bytes. Nine returned 0 and reproduced every pinned
semantic JSON field (ignoring only elapsed time), while the designated fresh
wrapper returned 2 for the duplicated `math/g2_divergence` path. Independent
pin queries then established that the hashed PDF and the two cited generated
rule files are unavailable. The runnable exhibits are indexed below.

## Lot 1 (encoding_lemma) — dependency check

At verdict filing, the live parent ledger says L34 is tier 1, L260/L261 are
tier 2, and L568 is tier 0. None is a load-bearing premise of the macro-step
proof: L34 is a rejected ghost/control, L260/L261 are contextual wall
comparisons, and L568 is the route's identification target expressly not
consumed. L315 and L528 likewise frame the campaign target only. The macro
proof consumes no external claim row, so part (e) passes vacuously; there is no
batch-internal dependency and no in-flight row requiring dual reading. This
does not cure the independent artifact-fidelity findings.

## Lot 1 (encoding_lemma) — verdict

**refuted-as-stated.** The core 223-rule legal-boundary arithmetic and counter
semantics survived the attacks stated above, but the frozen lot includes
auditable reproducibility/evidence assertions that are false at the pin: its
fresh wrapper cannot locate the producer, its source digest has no frozen
source, and two named rule artifacts do not exist. This verdict is limited to
the frozen statement/evidence bundle; it is not a counterexample to the
candidate macro arithmetic and says nothing about stage (c).

## Lot 2 (quota_gap_certificate) — restatement

PENDING under the filed plan.

## Lot 2 (quota_gap_certificate) — checklist

PENDING under the filed plan.

## Lot 2 (quota_gap_certificate) — weakest steps

PENDING under the filed plan.

## Lot 2 (quota_gap_certificate) — strongest attack

PENDING under the filed plan.

## Lot 2 (quota_gap_certificate) — dependency check

PENDING under the filed plan.

## Lot 2 (quota_gap_certificate) — verdict

PENDING under the filed plan; no verdict is filed here.

## Lot 3 (door_bridge) — restatement

PENDING under the filed plan.

## Lot 3 (door_bridge) — checklist

PENDING under the filed plan.

## Lot 3 (door_bridge) — weakest steps

PENDING under the filed plan.

## Lot 3 (door_bridge) — strongest attack

PENDING under the filed plan.

## Lot 3 (door_bridge) — dependency check

PENDING under the filed plan.

## Lot 3 (door_bridge) — verdict

PENDING under the filed plan; no verdict is filed here.

## Harness index

Exact-arithmetic discipline: both keepers use Python arbitrary-precision
integers and exact token lists for every mathematical decision. No floating
point value enters a verdict.

1. **Frozen author rerun:**
   `.fractal/main.collatz.g2p.verify_yah_stage_b/harness/author_rerun.py`

   ```sh
   python3 .fractal/main.collatz.g2p.verify_yah_stage_b/harness/author_rerun.py \
     --timeout-seconds 180 \
     --output-dir .fractal/main.collatz.g2p.verify_yah_stage_b/harness/results/author
   ```

   Runner exit: 0. Summary:
   `.fractal/main.collatz.g2p.verify_yah_stage_b/harness/results/author/summary.json`.
   Per-driver printed logs are in the same directory. The wrapper returned 2;
   its subprocess exhibit is
   `harness/results/author/archived_work/math/g2_divergence/L568_coset_minimum_reduction/routes/yah_termination_certificates/evidence/stage_b/fresh_stage_a.log`.
2. **Independent static/macro/counter attack:**
   `.fractal/main.collatz.g2p.verify_yah_stage_b/harness/independent_lot1.py`

   ```sh
   python3 .fractal/main.collatz.g2p.verify_yah_stage_b/harness/independent_lot1.py \
     --output .fractal/main.collatz.g2p.verify_yah_stage_b/harness/results/lot1_independent.json \
     --max-exhaustive-d 7 --max-orbit-d 192 --counter-max 8191
   ```

   Exit: 0. Printed artifact:
   `.fractal/main.collatz.g2p.verify_yah_stage_b/harness/results/lot1_independent.json`.
3. **Commands and scope:**
   `.fractal/main.collatz.g2p.verify_yah_stage_b/harness/README.md`.
