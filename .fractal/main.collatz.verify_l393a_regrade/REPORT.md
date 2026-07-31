# Repaired L393(a)+(b): fresh-context adversarial verification

**Outcome — Partial result.** The complete bounded docket, L393(a)+(b) at the
freeze below, survived the attacks in this report. The mathematical verdict is
**refutation-failed**. This report does not adjudicate L393(c), L393(d), L683,
or any consumer, and it asserts no tier.

## Header block

- **Verify vehicle:** `main.collatz.verify_l393a_regrade`
- **Frozen branch:** `main.collatz`
- **Pinned commit:** `363fde285d4b853069cfe1c820ea5d7b50278498`
- **Frozen extraction:** `git archive` of the pin, never a claim working tree.
- **Frozen claim/ledger pages and code read:**
  `math/lemmas.md`;
  `math/g2_divergence/L393_exact_factorization/_index.md`;
  `math/g2_divergence/L393_exact_factorization/_proof.md`;
  `math/g2_divergence/L393_exact_factorization/doors/_index.md`;
  `math/g2_divergence/L393_exact_factorization/doors/two_band_residual/_index.md`;
  `math/g2_divergence/L393_exact_factorization/evidence/_index.md`;
  `math/g2_divergence/L393_exact_factorization/evidence/main.py`;
  `math/g2_divergence/L393_exact_factorization/evidence/verify/_index.md`;
  `math/g2_divergence/L393_exact_factorization/evidence/verify/verify_l393_ab.py`;
  `math/g2_divergence/L393_exact_factorization/leads/_index.md`;
  `math/g2_divergence/L393_exact_factorization/leads/short_b_derivation/_index.md`;
  and `tools/pyproject.toml`. The frozen `tools/tools/` package tree was the
  imported code tree for the primary evidence run.
- **Live governing/context pages read:**
  `README.md`; `wiki/anatomy.md`; `helm/orders.md`;
  `wiki/nodes/verify.md`; `wiki/nodes/node_types.md`;
  `wiki/nodes/node_authoring.md`; `wiki/nodes/steps.md`;
  `wiki/nodes/steward/_index.md`;
  `wiki/nodes/steward/steward__profiles.md`;
  `wiki/nodes/steward/steward__00_prepare.md` through
  `wiki/nodes/steward/steward__04_commit.md`;
  `helm/chart.md`; and `wiki/approach_vetting.md`.
- **Node-local instructions/state/code read:**
  `.fractal/main.collatz.verify_l393a_regrade/NODE.md`;
  `.fractal/main.collatz.verify_l393a_regrade/config.json`;
  `.fractal/main.collatz.verify_l393a_regrade/plans/2026-07-30T19:10:50.387Z-56.1-l393ab_regrade_full_docket.md`;
  `.fractal/main.collatz.verify_l393a_regrade/memory/isolation.md`;
  `.fractal/main.collatz.verify_l393a_regrade/tmp/prepare_notes.md`;
  `.fractal/main.collatz.verify_l393a_regrade/steps/03-AUDIT.md`;
  `.fractal/main.collatz.verify_l393a_regrade/steps/04-COMMIT.md`;
  `.fractal/main.collatz.verify_l393a_regrade/scripts/setup.sh`;
  `.fractal/main.collatz.verify_l393a_regrade/scripts/test.sh`;
  `.fractal/main.collatz.verify_l393a_regrade/scripts/lint.sh`;
  the `fractal`, `radio`, `wiki`, and `memory` `SKILL.md` files under this
  node's `skills/`; and
  `.fractal/main.collatz.verify_l393a_regrade/harness/README.md` plus
  `harness/verify_l393_repaired.py`.
- **No contaminated reads:** no other `.fractal` node directory, no feed, and
  no author plan, memory, report, or scratch was read. The pinned lot contains
  no `audit.md`.

## (a) Restatement

### Named check 1 — whole-statement restatement

The map is \(T(x)=(3x+1)/2\) at odd \(x\) and \(T(x)=x/2\) at even
\(x\), on positive integers. For the successive odd points
\(x_0,x_1,\ldots\), write the Syracuse valuations \(v_j\),
\[
e_p=\sum_{j<p}v_j,\qquad
R_p=\frac{3^p}{2^{e_p}},\qquad
P_p=\prod_{j<p}\left(1+\frac1{3x_j}\right),\qquad
y_p=\frac{x_p}{R_p}.
\]
`FLOOR` means that **every** divergent positive \(T\)-orbit has
\(\sum_j1/x_j<\infty\); L325(c) gives the equivalent finite-\(P_\infty\),
finite-\(y_\infty\), reciprocal-\(R\), and dyadic-occupancy formulations.
An orbit is cofinally tame precisely when
\(\liminf_pR_p<\infty\), equivalently when there is some fixed \(W\) for
which infinitely many odd indices are \(W\)-tame in L325(e)'s sense.

Clause **(a)** partitions every divergent orbit by the two exhaustive axes
\[
R_p\to\infty\ \text{ versus }\ \liminf_pR_p<\infty,
\qquad
\sum_j1/x_j<\infty\ \text{ versus }\ \sum_j1/x_j=\infty.
\]
It defines `kill(DIV)` narrowly as emptiness of the cofinally-tame,
divergent-reciprocal-sum cell and `kill(FD)` as absence of any divergent orbit
in the \(R_p\to\infty\), divergent-reciprocal-sum cell. Its conclusion is
\[
\mathrm{FLOOR}\quad\Longleftrightarrow\quad
\mathrm{kill(DIV)}\ \wedge\ \mathrm{kill(FD)},
\]
with the factors having disjoint cell scopes.

Clause **(b)** says that the other tame cell is empty: no divergent orbit is
both cofinally tame and of convergent reciprocal sum. This is only the
implication “cofinally tame \(\Rightarrow\) divergent reciprocal sum” on
divergent orbits; the converse is explicitly not claimed. The four-cell
partition alone makes clause (a)'s displayed factorization exact. Clause (b)
has the separate effect of making the narrow `kill(DIV)` equivalent to
emptiness of the whole cofinally-tame side. Quantitatively, for every applicable
\(W\)-tame odd index \(p\) and scale \(d\) with \(x_p\ge2^d\),
\[
\sum_{j<p}\frac1{x_j}
\ \ge\ 3\log 2\,\bigl(d-W-\log_2x_0\bigr).
\]

For whole-row fidelity only, the pinned row continues as follows; these clauses
are outside this verdict. Clause **(c)** says that an absolute counterexample
to `kill(DIV) => FLOOR` would itself be a divergent orbit, so only a relative
underivability result is available short of refuting Collatz. At word level the
converse is false over \(\mathbb Z_2\): for every finite depth \(N\), Terras
lifting realizes every length-\(N\) prefix of a never-tame word by a full class
modulo \(2^N\), these classes nest, and they determine a 2-adic limit point.
Thus a word-level, 2-adically stable, or finite-depth-3-adic argument cannot
close the converse. The fence is disjunctive: Archimedean seed-size input, as
in L346's Proposition U, is the stated escape. The claimed \(3n-1\) contrast is
only at the deficit-ledger layer.

Clause **(d)** conditionally routes the \(R_p\to\infty\), divergent-sum cell to
the corridor-middle and far-band residuals, up to a summable remainder.
Closing both at the \(2^j/j^{2+\varepsilon}\) count shape yields FLOOR through
L343's single-residual reduction and L330's run-mass identity; no additional
residual is claimed, and tame-consuming routes are vacuous on this cell. Its
explicit cone is L330, L343, L341, and L535, the latter relocating the L357
weld at tier 0. If that weld falls, (d) falls; the row expressly says (a)–(c)
do not.

The normalized pinned frontmatter statement and pinned L393 ledger statement
both have length 3042 and compare byte-for-byte after whitespace normalization
and Markdown-table pipe unescaping.

## (b) Checklist verdicts

The eight canonical modes and eight named patterns from
`wiki/nodes/verify.md` were each adjudicated:

1. **“Almost all” upgraded to “all” — PASS.** Clauses (a) and (b) quantify
   over every divergent orbit from the outset; neither uses an almost-everywhere
   premise.
2. **Induction presupposing termination — NOT APPLICABLE.** Neither derivation
   is inductive.
3. **Probabilistic or averaging heuristic sold as proof — NOT APPLICABLE.**
   The proof is set logic plus exact identities and inequalities.
4. **Circular use of a Collatz-equivalent statement — PASS.** Divergence is a
   conditional orbit class, not an assumed counterexample. Clause (b) derives a
   property of any such orbit without assuming termination.
5. **Exceptional sets dropped from density arguments — NOT APPLICABLE.** No
   density argument occurs in (a) or (b).
6. **2-adic conjugacy misuse — NOT APPLICABLE TO THIS DOCKET.** The 2-adic
   material is confined to unadjudicated clause (c) and is not a premise of
   (a) or (b).
7. **Finite verification overreach — PASS.** The universal conclusions ride
   the derivations in section (c), not the finite orbit samples. Every recorded
   computational count is reported with its finite bounds.
8. **Relaxed/averaged convergence substituted for actual orbits — NOT
   APPLICABLE.** The sum and product are those of the actual odd-point orbit.
9. **Model-class transport instead of entailment — NOT APPLICABLE.** No
   axiom-system extension or model classification occurs.
10. **Infinite-family uniformity from finitely many instances — PASS.** The
    bound is derived for arbitrary \(W,p,d\); the sampled \(W\)-ranges are
    evidence only and are not promoted to the theorem.
11. **Consequence sentences as claim surfaces — PASS, with the old defect
    attacked first.** The current card says the partition alone establishes
    exactness (`_index.md:36`), and the proof says clause (b) is used in neither
    direction (`_proof.md:70-77`). The only old causal sentence is quoted at
    `_index.md:193-200` inside an explicit record that it was refuted. The
    post-L683 consequence was checked separately in named check 6.
12. **Sequence quantifiers missing inventory bounds — PASS.** \(p\) ranges
    over odd indices of one fixed positive orbit, cofinal tameness fixes one
    \(W\) before requiring infinitely many indices, and both partition axes are
    explicit in the claim text.
13. **Reproducibility notes — DEFECT FOUND (non-refuting).** Every stated
    numerical claim reproduced: primary quick and full commands
    reproduced the advertised identical twelve checks. The adopted script
    reproduced all advertised partial parameters and mutation behavior.
    However, `evidence/verify/_index.md` contains only ellipses and
    `evidence/_index.md:59-63` points to a prior steward report while giving
    only part of the required command line. The frozen lot therefore does not
    itself preserve the exact original seed-state, seed maximum, anchor,
    T-step cap, log-sample cap, or bracket precision. Repair shape: put the full
    invocation, with every required argument, directly in
    `evidence/verify/_index.md`. This prevents exact replay of the *original*
    finite sample but does not bear on the repaired mathematical statement or
    this report's independent current-pin leg.
14. **Verdict words spelled in full — PASS.** This report uses
    `refutation-failed` and, when recounting the old repair, only the full
    opposite word `refuted-as-stated`.
15. **Certified-bracket functions fail loudly — PASS.** The adopted harness
    with `--log-terms-cap 1` printed
    `log bracket cap exhausted: value=2, cap=1` and returned nonzero.
16. **Harness leg with no failing input — PASS.** Every leg's falsifying input
    is named below, and all advertised/current mutation controls were actually
    run.

The two pointed-elsewhere disciplines were also checked at their own rules,
not counted as checklist items. Dedupe-before-testing is inapplicable because
no ensemble statistic or significance claim is made. Evidence-tests-its-own-
clauses is satisfied by the primary factorization/transfer/dip legs, the
adopted historical mutation controls, and the current-pin disjoint leg; the
missing self-contained adopted-command documentation is the defect just filed.

## (c) Weakest steps re-derived

The three weakest steps are: (1) exhaustiveness of the \(R_p\) axis and the
resulting set identity; (2) the product/value bound that excludes the fake-DIV
cell; and (3) the logarithmic constant and boundary signs in the quantified dip
cost.

### Named check 2 — clause (a), exact factorization

For a divergent orbit, let
\[
\begin{array}{ll}
A=\{\text{cofinally tame, finite sum}\},&
B=\{\text{cofinally tame, infinite sum}\},\\
C=\{R_p\to\infty,\text{ finite sum}\},&
D=\{R_p\to\infty,\text{ infinite sum}\}.
\end{array}
\]
For a positive sequence, \(\liminf R_p=\infty\) is equivalent to
\(R_p\to\infty\); hence the first axis is exclusive and exhaustive. The
partial sums of \(\sum1/x_j\) are increasing and therefore have either a finite
limit or limit \(+\infty\); hence the second axis is exclusive and exhaustive.
Thus \(A,B,C,D\) partition the divergent-orbit class.

By definition,
\[
\mathrm{FLOOR}\iff B=D=\varnothing,\qquad
\mathrm{kill(DIV)}\iff B=\varnothing,\qquad
\mathrm{kill(FD)}\iff D=\varnothing.
\]
Substitution gives the displayed biconditional in both directions, without any
use of \(A=\varnothing\). In particular, the abstract occupancy
\((A,B,C,D)=(1,0,0,0)\) falsifies clause (b) while satisfying FLOOR,
`kill(DIV)`, `kill(FD)`, and their equivalence. This is the decisive
countermodel to the old attribution and the decisive survival test for the
repair.

### Named check 3 — clause (b), strongest-form attack and derivation

The odd-to-odd recurrence is
\[
x_{j+1}
=\frac{3x_j+1}{2^{v_j}}
=\frac{3x_j}{2^{v_j}}\left(1+\frac1{3x_j}\right).
\]
Multiplying for \(j<p\) gives, exactly,
\[
x_p=x_0R_pP_p.
\]
If \(\sum_j1/x_j<\infty\), then
\[
\log P_p=\sum_{j<p}\log\left(1+\frac1{3x_j}\right)
\le \frac13\sum_{j<p}\frac1{x_j}
\]
is uniformly bounded, so the increasing \(P_p\) has a finite limit. At a
\(W\)-tame index,
\[
x_p=x_0P_pR_p\le x_0P_\infty2^W.
\]
If a divergent orbit had infinitely many such indices, infinitely many odd
values would lie in a fixed finite set of positive integers. Two equal odd
values force the deterministic orbit to be eventually periodic and bounded;
equivalently L325(a) supplies pairwise distinctness on divergent orbits. This
contradiction proves \(A=\varnothing\). It proves only the claimed direction.

For the quantitative statement, \(x_p\ge2^d\) and \(R_p\le2^W\) imply
\[
P_p=\frac{x_p}{x_0R_p}\ge\frac{2^{d-W}}{x_0}.
\]
Since \(\log(1+t)\le t\) for \(t\ge0\),
\[
\sum_{j<p}\frac1{x_j}\ge3\log P_p
\ge3\log2\,(d-W-\log_2x_0).
\]
No sign reversal occurs when the final parenthesis is negative; the conclusion
then merely has a nonpositive lower bound. Equality \(R_p=2^W\), \(p=0\),
and \(x_p=2^d\) all preserve the non-strict inequalities, and \(x_0>0\)
precludes division by zero.

The first-hunted excised defect is absent from every current load path:
`_index.md:25-40`, `_proof.md:59-80`, `evidence/_index.md:23-37`,
`evidence/main.py:74-109`, and the adopted verifier all separate partition
exactness from \(A=\varnothing\). The historical quotation at
`_index.md:193-200` is explicitly negated, not consumed.

## (d) Strongest attack

### Named check 4 — evidence legs, mutation teeth, and disjoint reproduction

The strongest logical attack was to force the excised premise false:
\((A,B,C,D)=(1,0,0,0)\). It still makes both sides of clause (a) true. A
path-scoped search over all ten lot files found no current assertion that
\(A=\varnothing\) is needed for exactness; it found only the explicitly
refuted historical quotation and current statements of independence.

The primary frozen leg was run in both modes with these exact repo-relative
commands:

```sh
PYTHONPATH=.fractal/main.collatz.verify_l393a_regrade/tmp/frozen/tools \
  .fractal/main.collatz.verify_l393a_regrade/tmp/venv/bin/python \
  .fractal/main.collatz.verify_l393a_regrade/tmp/frozen/math/g2_divergence/L393_exact_factorization/evidence/main.py --quick
PYTHONPATH=.fractal/main.collatz.verify_l393a_regrade/tmp/frozen/tools \
  .fractal/main.collatz.verify_l393a_regrade/tmp/venv/bin/python \
  .fractal/main.collatz.verify_l393a_regrade/tmp/frozen/math/g2_divergence/L393_exact_factorization/evidence/main.py
```

Both printed the same twelve check lines:

```text
[ok] (a) four-cell partition: 4/4 axis inputs land in one cell
[ok] (a) FLOOR iff kill(DIV) and kill(FD): 16/16 masks, computed
[ok] (b) whole-side identification kill(DIV) iff A u B empty, under (b)
[ok] (a) independence witness (1,0,0,0): fake-DIV inhabited, equivalence holds
[ok] (b) ledger transfer x_p = x_0 P_p R_p, exact
[ok] (b) tame-value bound x_p <= x_0 P_p 2^W at tame indices
[ok] (b) dip-cost core P_p >= 2^{d-W}/x_0 at tame indices
[ok] reference orbits have pairwise distinct odd points
[ok] all-odd word never-tame past k = 2W+2 (3^k > 2^{k+W}, exact)
[ok] Terras class exists at every depth N = 8..200
[ok] genuine integer orbits execute the prefix
[ok] classes nest (2-adic limit witnessed)
ALL CHECKS PASS (12 checks)
```

Scratch mutations changed each of the two occurrences of
`floor = not (b or d)` to `floor = not (a or b or d)`, then separately each
`kill_div = not b` to `kill_div = not (a or b)`. Each run printed failures for
the 16/16 factorization and A-only witness and ended
`FAILURES (2 of 12 checks)`.

The adopted frozen harness was rerun at its stated pre-repair pin. Because the
current page does not preserve all original argument values, the unspecified
bounded values below are this pass's explicit reproduction parameters:

```sh
.fractal/main.collatz.verify_l393a_regrade/tmp/venv/bin/python \
  .fractal/main.collatz.verify_l393a_regrade/tmp/frozen/math/g2_divergence/L393_exact_factorization/evidence/verify/verify_l393_ab.py \
  --root . --pin a4704788ed8a73ab7c6cef0aa2532ca27a86d24e \
  --seed-count 48 --seed-max 1000001 --seed-state 20260730 \
  --anchor-seed 31 --odd-cap 96 --t-step-cap 8192 --w-max 12 \
  --log-sample-cap 256 --log-terms-cap 512 \
  --log-target-denominator 1000000000000000000000000 \
  --dip-constant 3
```

Its printed result was:

```text
[ok] frozen bytes: claim_sha256=1885e8224360284cf0e077b04fcbad68b827aa07949fd485f0470ae78944bab6; proof_sha256=37b7e1fef175429095c90c127d43b4918ead3480a76395b8a0442df6507bf8c0
[ok] four-cell partition: 4/4 axis inputs land in exactly one cell
[ok] factorization truth table: 16/16 occupancy masks satisfy FLOOR iff kill(DIV) and kill(FD)
[finding] clause-(b) independence witness A,B,C,D=(1, 0, 0, 0): fake-DIV is inhabited, while FLOOR, kill(DIV), kill(FD), and their displayed equivalence are true
[finding] repair diagnostic: redefining kill(DIV) as emptiness of all tame cells makes the A-only witness falsify the forward direction; then clause (b) is exactly the missing premise
[ok] independent orbit/dip leg: seeds=48 seed_sha256=f25d4a6fceb6093e894cb31d2b423e3f663d46f7d6f2e91b6464ae4646386c2b; odd_rows=2255; least-W tame rows within W=0..12: 2255; exact dip-core checks=2255; positive-display-base candidates=1; certified log/display checks=256; max atanh terms used=24/512; dip_constant=3
[teeth] failing inputs: --mutation partition_overlap; --mutation wrong_kill_fd; --mutation assert_b_required; --dip-constant 100; --log-terms-cap 1; or a wrong --pin
ALL INSTRUMENT CHECKS PASS; VERDICT CARRIER: the advertised clause-(b) dependency is refuted by exhaustive cell logic
```

That final carrier sentence concerns the pre-repair pin and is treated only as
historical provenance here. All six teeth fired from printed output:
`partition_overlap` gave the overlap \(T=F=1\); `wrong_kill_fd` gave masks
`0010`, `1010`, `0001`, `1001`; `assert_b_required` failed at A-only;
`--dip-constant 100` produced a certified violation at
`seed=31,p=29,W=6,d=11`; `--log-terms-cap 1` raised cap exhaustion; and the
repaired pin produced the expected hash mismatch.

The mandatory current-pin, structurally disjoint leg is
`.fractal/main.collatz.verify_l393a_regrade/harness/verify_l393_repaired.py`.
The artifact route uses a 16-mask loop, the multiplicative \(P_p\) recurrence,
the repository Syracuse helper, and four fixed seeds; the adopted route uses
another mask loop, raw one-step \(T\), an LCG seed stream, and Fraction atanh
brackets. The new route instead canonicalizes formulas as ROBDDs without mask
enumeration, composes the odd affine maps additively,
\[
2^{e_p}x_p=3^px_0+\sum_{j<p}3^{p-1-j}2^{e_j},
\]
clears every denominator before integer comparison, generates its own seeds by
a SHA-256 counter stream, and reads the repaired hashes. Therefore a shared
mask-enumeration, product-update, logarithm-bracket, or repository-helper bug
cannot make all routes agree.

Exact rerun command:

```sh
.fractal/main.collatz.verify_l393a_regrade/tmp/venv/bin/python \
  .fractal/main.collatz.verify_l393a_regrade/harness/verify_l393_repaired.py \
  --root . --pin 363fde285d4b853069cfe1c820ea5d7b50278498 \
  --seed-state 39320260730 --seed-count 80 --seed-max 1000001 \
  --odd-cap 96 --t-step-cap 4096 --w-max 12 --max-bits 4096
```

Printed output:

```text
[PASS] pinned repaired inputs: claim_sha256=9a6e974cb56923d26b1d550672288e4b75ac46200d581f39a5f20051423c12a0 proof_sha256=42ba0161e6b97f375c137e27e6569879ad74fdcb56eac373b291490c20d08274
[PASS] ROBDD partition/factorization: partition_root=TRUE canonical_nodes=9; factorization_roots=8,8 support=('B', 'D') canonical_nodes=8; whole_side_identification_under_b=TRUE; b_independence_witness={'A': 1, 'B': 0, 'C': 0, 'D': 0}
[PASS] additive affine/orbit inequalities: seeds=80; seed_sha256=ac63a0890f04f235ad01bf528d5768270125adda7f083dbf3ba0d3308417d37e; odd_rows=3578; odd_transitions=3500; affine_transfer_checks=3578; tame_bound_checks=45472; dip_core_checks=45472; tame_equalities=80
[TEETH] logic failing inputs: --mutation partition_overlap; --mutation wrong_kill_fd; --mutation assert_b_required
[TEETH] affine/dip failing inputs: --mutation offset_recurrence; --mutation dip_shift
[TEETH] provenance failing input: --pin a4704788ed8a73ab7c6cef0aa2532ca27a86d24e
ALL DISJOINT REPRODUCTION LEGS PASS
```

Every leg has a failing input. For the primary code: overlapping axis
membership fails the partition; a FLOOR or `kill(DIV)` definition containing
\(A\) fails the factorization and A-only leg; a row violating
\(x_p=x_0P_pR_p\), the tame inequality, or the dip inequality fails its named
check; a repeated nonterminal odd value fails distinctness; any advertised
\((k,W)\) with \(3^k\le2^{k+W}\) fails never-tameness; a missing Terras class,
prefix-disagreeing representative, or non-nesting residue fails the three fence
checks respectively. For the adopted code, the six actual command-line teeth
above are failing inputs. For the disjoint code, the five actual mutations and
wrong pin printed their failures: partition counterexample \(T=F=1\);
factorization counterexample \(A=B=D=0,C=1\); false-dependency counterexample
A-only; additive-transfer failure beginning at `seed=192469,p=1`; and shifted
dip failure beginning at `seed=1,p=0,W=0`.

## (e) Dependency check

### Named check 5 — live dependency rows

At verdict filing, `git show main.collatz:math/lemmas.md` was read from parent
head `77fe4b8304f45bb94eb23b21da2a21d18b096cc3`; no merge was performed.

| Row | Live tier | `stale` | Role in this docket |
| --- | ---: | --- | --- |
| L325 | 1 | absent | Sole substantive premise of (a)+(b): map/odd-point definitions, distinctness, product-sum/value equivalences, and tameness bridge. |
| L260, L261 | 2 | absent | Named map-convention context only; not a premise of the derivation. |
| L683 | 1 | absent | Downstream FLOOR antecedent only; not used to prove L393(a) or (b). |
| L330, L343 | 1 | absent | Consumed only by out-of-docket clause (d). |
| L341, L346, L535 | 0 | absent | Consumed only by out-of-docket (c)/(d) material. |
| L393 | 0 | absent | Subject row; no tier change is asserted here. |

Thus the clause-level dependency check for the commissioned (a)+(b) lot passes:
its only load-bearing external row is L325 at tier at least 1, with no stale
mark. Under the disclosed whole-card metadata reading, the page's
`depends_on` list also contains tier-0 L341, L346, and L535; this report neither
hides nor clears that fact. Those rows bear on (c)/(d), which this commission
expressly restates but does not adjudicate.

### Named check 6 — downstream gate

The repaired clause (a) **does carry** the dependency-held L683 sentence
“hence kill(DIV) and kill(FD)” as stated. L683's live row gives every divergent
positive orbit a convergent odd-point reciprocal sum and names that assertion
FLOOR under the same \(T\) convention. The forward implication of pinned
L393(a) is exactly
\[
\mathrm{FLOOR}\ \Longrightarrow\
\mathrm{kill(DIV)}\wedge\mathrm{kill(FD)}.
\]
No clause-(b) premise enters this interface. This paragraph checks only
statement compatibility and implication direction; it does not adjudicate
L683 or add the consequence to L683's own claim surface.

## Independence

The four isolation checks were re-run from command output and agree with the
first-PREPARE baseline:

1. **Committed-clean/no merge.** `git status --short --branch` printed branch
   `main.collatz.verify_l393a_regrade` and only
   `?? .fractal/main.collatz.verify_l393a_regrade/`, this vehicle's own seed
   surface. `MERGE_HEAD` was absent, `git ls-files -u` printed nothing, and
   `git log --merges --oneline main.collatz..HEAD` printed nothing.
2. **Invariant base.** `git merge-base HEAD main.collatz` printed
   `363fde285d4b853069cfe1c820ea5d7b50278498`, exactly the PREPARE baseline and
   freeze pin.
3. **Resolving pin and archive-only claim read.**
   `git cat-file -e 363fde285d4b853069cfe1c820ea5d7b50278498` was followed by
   the explicit print
   `PIN_RESOLVES 363fde285d4b853069cfe1c820ea5d7b50278498`.
   The lot and ledger were extracted with
   `git archive 363fde285d4b853069cfe1c820ea5d7b50278498 -- math/g2_divergence/L393_exact_factorization math/lemmas.md tools`;
   the pinned claim/proof hashes reproduced as
   `9a6e974c...c12a0` and `42ba0161...274`.
4. **Blind communications.** `fractal radio subs` printed only its header
   `sub_id,node,target,channel,created_at`. PREPARE recorded that the two
   auto-wired subscriptions were removed before any feed read and that zero
   feed messages were consumed. The inbox listing at EXECUTE start printed
   `0 unread (0 total; --all shows everything)` and `[]`; no UUID arrived and
   no inbox body was opened. The final EXECUTE listing printed the same zero
   counts and empty JSON array.

## Verdict

For repaired L393(a)+(b) at
`363fde285d4b853069cfe1c820ea5d7b50278498`, the verdict is
**refutation-failed**.

The exact factorization, the fact that its exactness is partition-only, the
one-way fake-DIV emptiness statement, the whole-side identification under that
statement, and the quantified dip cost all survived. The one finding is a
non-refuting reproducibility-documentation defect: the adopted historical
harness lacks a complete command in the frozen lot. The commissioner owns any
grade or tier action.
