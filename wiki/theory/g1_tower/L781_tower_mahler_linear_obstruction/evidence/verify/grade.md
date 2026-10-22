---
name: theory/g1_tower/L781_tower_mahler_linear_obstruction/evidence/verify/grade
desc: "Complete independent PASS grade of the frozen L781 review."
created: 2026-10-20T17:44:40Z
updated: 2026-10-20T17:44:40Z
---

# theory/g1_tower/L781_tower_mahler_linear_obstruction/evidence/verify/grade

**Disposition: pass for the entire frozen review and for each conclusion
listed below.** Its mathematical verdict **refutation-failed** is supported
under the complete report contract. No counterexample to the frozen statement
or unproved load-bearing inference was found. Neither **refuted-as-stated**
nor **proof defective; statement unresolved** describes the findings.
This grade covers the old subject and its exact complement; it establishes
no irrationality or nonintegrality of the tower seed.

**Subject and roles.** The grading date is 2026-10-20 UTC. The grader is an
independent contract grader using the configured gpt-6-astra model, in a fresh
context distinct from the mathematical author, original reviewer, and packet
preparer. The grader neither constructed, previously reviewed, nor previously
built on the subject. The original report identifies an independent adversarial
reviewer using gpt-6-astra. The mathematics is credited to Plasma AI.
Agreement with either author or reviewer is not an acceptance condition.

The exact assessed report is preserved unchanged at
[assets/review/report.md](../assets/verification_2026_10_20/assets/review/report.md), together with its
[keeper](../assets/verification_2026_10_20/assets/review/independent.py),
[rerun directions](../assets/verification_2026_10_20/assets/review/README.md), and six subject snapshots.
Both the review and its mathematical subject were frozen on 2026-10-20 UTC.
The complete snapshot-to-source map, including the evidence description's
partial-line cuts, is
[assets/review/assets/subject/provenance.json](../assets/verification_2026_10_20/assets/review/assets/subject/provenance.json).
The repository-relative mathematical sources are:

| Source | Exact assessed scope |
| --- | --- |
| `wiki/theory/g1_tower/L781_tower_mahler_linear_obstruction/_index.md` | Statement, Conventions and scope, and complement; original lines 12–40, 58–86, 99–101. |
| `wiki/theory/g1_tower/L781_tower_mahler_linear_obstruction/_proof.md` | Whole supplied mathematical proof; original lines 1–16 and 19–228. |
| `wiki/research/spine_potential/g1_tower_kill_l527/doors/digit_forcing/tower_mahler_obstruction/_index.md` | Exact complement, original lines 258–264. |
| The same obstruction directory's `evidence/_index.md` | Only the execution, domain, witness, and limitation text retained by the provenance map. |
| The same obstruction directory's `evidence/main.py` | Entire 397-line supplied program. |
| The same obstruction directory's `evidence/assets/witnesses.json` | Entire exact witness input. |

The retained extraction identifies the subject; the source paths do not grant
coverage of omitted text or subsequent edits. This grade also examines every
additional conclusion actually made in the frozen review, including its
finite diagnostics and its rational-value counterexample to an overextension.
The reasoning below grades the existing arguments. It is not a new review of
a repaired theorem.

## Restatement and separate dispositions

For each \(i\geq1\), let \(L_i=2^{i+4}\), \(\kappa_i=25(i+1)\), and
\(u_0=3L_i\). While \(u_{h-1}>\kappa_i\), take
\[
D_h=\left\lfloor (u_{h-1}-3)/5\right\rfloor,\qquad
u_h=u_{h-1}-2D_h-2.
\]
Concatenate \((D_{r_i},\ldots,D_1,L_i)\) after each finite stopping index
\(r_i\), obtaining \(d_0,d_1,\ldots\). Set \(S_{-1}=0\),
\(S_j=\sum_{h=0}^j d_h\), and \(H_*(x)=\sum_{j\geq0}2^j x^{S_j}\).

The general assertion concerns any strictly increasing positive integer
support \(S_j\) with gaps tending to infinity and **one** sequence
\(k_i\to\infty\) such that \(S_{k_i+R}/S_{k_i}\to1\) for **every fixed**
integer \(R\geq0\). For every integer \(b\geq2\), finite integer \(m\geq0\),
and \(P_0,\ldots,P_m,Q\in\mathbb Q[x]\),
\[
\sum_{a=0}^{m}P_a(x)H(x^{b^a})=Q(x)
\quad\Longrightarrow\quad P_0=\cdots=P_m=Q=0.
\]
The assertion is about formal coefficients. It has no uniform finite
threshold over all coefficient valuations, polynomial degrees, or orders.
The literal tower is asserted to satisfy all support hypotheses.

For any finite dimension \(d\), the resulting exclusion is of identities
\[
G(x)=P(x)+A(x)G(x^b),\qquad
H_*(x)=r(x)+R(x)G(x),
\]
where \(G\in\mathbb Q((x))^d\) and all coefficients are rational functions.
Singular matrices, zero matrices, poles at zero, affine outputs, and \(d=0\)
are included. Finitely many positive powers \(b,\ldots,b^K\) of one fixed
base are included by state enlargement. An unconstrained identity-base
equation or unrelated multiple bases is not included.

For first and last run indices \(a_i,b_i\) of block \(i\), put
\[
F_i=\sum_{j=a_i}^{b_i}2^j(x^{S_{j-1}}-x^{S_j}).
\]
For each fixed \(q\geq1\), each \(1\leq a\leq q\), and consecutive groups
\(B_m=\sum_{i=a+mq}^{a+(m+1)q-1}F_i\), their total is
\[
T_a=\sum_{m\geq0}B_m=1+H_*-\sum_{i<a}F_i .
\]
Only a finite common-base affine grammar with the stated rational-affine
output and these signed coefficients is excluded.

The literal word is \(\prod_{j\geq0}0\,1^{d_j}\). With \(C_0=O_0=0\),
\(O_N=\sum_{p<N}w_p\), and
\(C_{N+1}=3^{w_N}C_N+w_N2^N\), the seed is
\(\nu=-\lim_N C_N/3^{O_N}\) in \(\mathbb Q_2\), and
\[
-\nu/2-1=H_*(2/3).
\]
Formal limits and this evaluated 2-adic limit are separate assertions.

| Frozen conclusion surface | Grade and exact reason |
| --- | --- |
| General support separation, all stated quantifiers | **pass**. Eventual isolation at the largest dilation and a unique least 2-adic coefficient valuation handle every proposed finite relation, including arbitrary degree of \(Q\). |
| Literal tower application | **pass**. Termination, diverging gaps, and one block-start subsequence with every fixed-\(R\) limit follow from the displayed recurrence. The finite block-10 exception is preserved. |
| Finite rational-affine Mahler systems | **pass**. Forward elimination uses no matrix inverse, works over formal Laurent series, and clears denominators on both sides without killing a nonzero coefficient tuple. The finite-power conversion is explicit. |
| Every fixed consecutive-block grouping and residue-class start | **pass**. The exact telescope supplies the signed output identity; its finite polynomial correction preserves the rational-affine output class. The prefix-sign wording is adjudicated below. |
| Literal seed identity and carry interface | **pass**. The finite endpoint formula retains its terminal term, and the whole normalized carry sequence converges. Parity realization is only in \(\mathbb Z_2\). |
| Exact complement and rational-value control | **pass**. The review expressly retains all representation restrictions. Its additional control refutes a general implication from formal obstruction to a value theorem, without asserting the actual seed is rational or integral. |
| Finite diagnostic and reproduction assertions | **pass at their stated finite domains**. Fresh executions reproduce the numerical content; distinct reconstruction routes, exact inputs, failure controls, and executable keepers are retained. The permitted launcher substitution and runtime limits are stated below. |

## Complete report-contract table

The grading standard is the complete supplied current `docs/verification.md`,
including its Collatz-specific addition, and its current workflow adapter.
The historical assignment and historical operating documents establish what
the reviewer was actually instructed to do; they do not replace the current
grading standard.

| Contract requirement | Frozen report evidence and grading decision |
| --- | --- |
| Eligible reviewer and independent grader | **pass**. The role declarations, separate prepared extraction, original assignment/configuration, custody and communication evidence support eligibility. The record-based materiality ruling is below. Neither this grader nor the reviewer prepared the mathematical subject for their own examination. |
| Refutation charge and exact assignment | **pass**. The actual launched commission requires whole-conclusion adversarial examination, not author agreement. The review exhibits serious attempts at cancellation, singular-state escape, threshold failure, and invalid value inference. |
| Subject opening: role, date, paths, convention, reasoning and code | **pass**. The opening subject table, restatement, snapshot map, keeper link, and README supply each part. The original report's scope matches its preserved inputs. |
| Proper extraction and input integrity | **pass within the supplied custody evidence**. The original extraction excludes standing and prior-verifier material, contains the full mathematical proof and evidence, and names its runtime closure. Six retained subject snapshots match that extraction. The complete supplied custody census reports unchanged packet files through settlement. Uncut pages are an explicit unexamined boundary, not substituted inputs. |
| Independence section and actual reading account | **pass**. The review names allowed and actually read material, reading depth, no discovery reads, runtime-only imports, unchanged subject, and absence of excluded exposure. Primary records are assessed separately below rather than treating its declarations as a ruling. |
| (a) Full restatement | **pass**. It preserves all support quantifiers, every integer base, finite order and degree, rational coefficients, Laurent convention, finite-state and grouping scope, carry normalization, and value complement. |
| (b) Every canonical mode and named pattern | **pass**. All 20 required items have explicit verdicts, with inapplicable modes labeled. This grade independently checks their substance in the table below. |
| Adjacent sample-correlation and evidence-coverage disciplines | **pass**. Overlapping factors and nested kernels are not statistical samples; finite checks and universal proofs are separated by exact domain. |
| (c) Up to three weakest steps | **pass**. The three identified derivations address support collisions/valuations, literal tower thresholds, and singular-system elimination. They are substantive and correct at their stated quantifiers. |
| (d) Strongest attempted attack and result | **pass**. Fixed but arbitrarily large coefficient valuation differences are tested against bounded-index cancellation. The proof explains why clustering defeats it. Exact weakened-hypothesis counterexamples are also retained. |
| (e) Consumed premises and reading at verdict filing | **pass**. Re-derivation from the frozen bytes confirms an empty consumed project/external theorem set. The review records its 2026-10-20 dependency assessment. The grader reconfirmed it on the grading date; no live standing row or pending promotion is required. |
| Consequence sentences examined separately | **pass**. Singular and zero matrices, \(d=0\), poles, finite base powers, signed regrouping, carry limits, and the scope complement each have their own attacks or derivations. |
| Computational batch: structurally different route | **pass**. Reverse whole-run inversion, literal factor windows, transposed elimination, run-score maxima, and direct monomial/coefficient evaluation differ from the producer's primitives. Shared specification and Python arithmetic remain explicit common assumptions. |
| Second independent cycle | **inapplicable**. The assessed product is the original review; this assignment grades it. Replaying its keeper is not represented as a second disjoint review cycle. |
| Exact code, necessary inputs, rerun instructions, failing inputs | **pass**. The complete movable ten-file delivery is preserved, including the full seed, all factor witnesses and matrix rows. Its 18 controls execute; a separate corrupted-seed process fails under optimization. The grade adds the exact mutation script. |
| Re-execution and fidelity of reproduction claims | **pass under the actual commissions**. Both original modes and both keeper modes were freshly executed through the required isolating runner. Original unisolated examples were expressly superseded; no claim is made that this grader ran those lines verbatim. No cached summary supplies a warrant. |
| Precise verdict and preserved useful findings | **pass**. The report says refutation-failed in full, retains failed attacks and limits, and makes neither a self-grade nor a tier assertion. Its conclusions do not cover a later correction or theorem. |
| Durable mathematical package and handoff boundary | **pass as a completed private grading product**. Exact subject, review, independent code, required witness and directions are included. The parent must place the accepted record at its durable home before using it; this handoff performs no corpus filing or tier edit. |

## Independence, source exposure, and materiality ruling

The grader read the complete frozen report and keeper source, the full supplied
statement/proof/complement, the entire producer source and evidence description,
and the full witness as data followed by reconstruction. The supplied manifests,
original launched commission, source map, historical custody accounts, primary
communication records, and current neutral rules were also examined.
The mathematical source set was not enlarged. The 25 listed repository modules
were imported as runtime only, not read as mathematical source; environment
files were identity data. Current operating identities matched before use.

The original reviewer's declarations of fresh-context separation, bounded reads,
empty boundary subscriptions, and a sealed empty inbox are consistent with the
supplied records. They remain declarations with supporting evidence, not
independent observations of every historical read. In particular:

- Both primary communication captures contain zero outbox rows and **one
  direct outbound delivery**. That message reports the completed review, its
  verdict, evidence, controls, and limits. An empty outbox therefore cannot be
  described as an absence of all communication.
- The separately supplied commissioner-to-reviewer records contain zero
  exact-recipient messages in both captures. No pre-verdict mathematical
  instruction, reply, reconciliation, encouragement, or sibling verdict is
  present in those records.
- The primary empty subscription observations were made after the review.
  They establish those later instants only. The earlier three boundary
  checks and sealed inbox observation are attributed to the reviewer's own
  account, not inferred backward from the later table.
- The complete supplied changed-path census contains only 14 additions
  within the reviewer's private delivery, continuation, and plan surfaces.
  The supplied custody comparison lists 37 unchanged original packet files.
  The grade's own identity comparisons found no disagreement in the delivered
  sources or operating inputs.

**Materiality ruling:** no received excluded content is identified in the
supplied record, and no contrary source exposure was found. The sole recorded
direct message is outbound completion reporting and cannot itself feed
mathematical advice into the earlier review. The review's arguments and attack
choices are accounted for by the allowed subject and its own derivations.
There is no demonstrated contamination requiring a fresh reviewer.
This is a content-based judgment on the actual supplied evidence, not a claim
that blind/sealed flags, empty tables, or a clean path census prove all
historical reading.

The grader's own PREPARE, ATTACK, and COMMIT boundary subscription checks were
empty. No inbox body, other live channel, author memory, sibling material,
parent mathematical assessment, live ledger, original uncut corpus page,
external source, or later tower theorem was read. There was no accidental
excluded exposure to adjudicate and no substantive incoming communication.
The full private reading-depth and custody accounts remain separate from
this mathematical record.

The historical guide's insufficient suggestion to rely on `-I` or `-P`
alone did not govern the actual replay: the original launched commission
expressly required a launcher removing the editable checkout before repository
imports. The current commission requires its own such launcher. Its preflight
resolved the declared 25 modules inside the frozen runtime. Old administrative
launchers and decoded historical steering were not executed.

The missing comparisons are explicit: neither original uncut source pages nor
a complete historical tool-read transcript was supplied as an authorized
source. The grade does not certify those absent materials. The exact extraction,
primary communication content, custody census, and attributed reviewer account
suffice for this record-based eligibility judgment; none of the absent page
portions is consumed by the proof under assessment.

## Premise standing and derivation order

The dependency census was derived again from the complete frozen conclusion
and proof on 2026-10-20 UTC. **No project claim or external mathematical
theorem is consumed as a premise.** This classification is supported by the
following interfaces, not merely by the reviewer's list:

| Potential dependency | Actual use and ruling |
| --- | --- |
| THEOREM T's tower page | Identification of the recurrence only. The frozen subject states that recurrence in full and proves all support properties used here. H1, DIV*, and realizer assertions are not used. |
| L601 and L696–L699 | Context only. No step imports their conclusions. |
| A general Mahler classification or irrationality theorem | Not used. The scalar obstruction uses coefficient valuations; the system consequence uses elementary finite row dependence. |
| A parity-conjugacy theorem | Not used. The carry identity, compatible residues, and parity check are directly derived. No transfer to positive ordinary integers is made. |
| A separate quality or infinite pd theorem | Not used. The review defines and checks a finite score inventory and 160 exact finite rational comparisons. It expressly does not prove an asymptotic quality or realization theorem. |

The foundations are integer/rational arithmetic, the formal Laurent field,
finite-dimensional linear algebra over \(\mathbb Q(x)\), and 2-adic valuation
and completeness. The specific coefficient, convergence, and object
interfaces are worked out in the retained proof and review. The standard does
not turn these elementary foundations into missing project ledger citations.

The general support theorem assumes its stated support conditions; the literal
tower discharges them. The finite-state exclusion assumes the exact displayed
system and output, and the grouping consequence supplies that output identity.
These are explicit hypotheses of implications, not omitted realization
premises. Their logical order is support lemma, tower specialization, system
elimination, then grouped-output exclusion; the carry/telescope derivation
independently supplies the seed identity. The rational-value control uses
the already assessed general lemma. There is no circular premise promotion.

No live dependency read was granted or taken. Because the consumed claim set
is empty, no present tier reading, pending grade, or prospective acceptance
order is owed. If a later use imports H1, DIV*, a realizer assertion, a value
theorem, or any expanded representation claim, this grade supplies no standing
for that extra premise.

## Adjudication of the three weakest steps

### Support cancellation and quantifier order

After clearing rational coefficient denominators, select the largest active
dilation \(J\), a nonzero monomial coefficient \(c x^\ell\) of \(P_J\),
a degree bound \(D\), and the minimum valuation \(v\) of all nonzero integer
coefficients. Fix \(M=v_2(c)-v\geq0\) **before** selecting a large \(k=k_i\).
At degree \(n=b^J S_k+\ell\), diverging gaps isolate the selected term
\(c2^k\) among contributions from \(P_J\). Finitely many early support
indices also become too small to reach \(n\); the review expressly checks
this possible exception.

Every smaller-dilation contributor has
\[
S_h=b^{J-a}S_k+(\ell-t)/b^a\geq2S_k-D>S_{k+M}
\]
eventually. Thus \(h>k+M\), and its coefficient valuation is strictly larger
than \(v_2(c)+k\). At any fixed degree there are only finitely many
contributors, because each polynomial monomial admits at most one support
index. Removing the smallest power of two leaves one odd term and finitely
many even terms, so the coefficient is nonzero. The chosen degree eventually
exceeds the arbitrary finite degree of \(Q\).

This validates the strongest attempted cancellation attack: a coefficient
\(2^M\) at the highest dilation against a lower coefficient \(-1\) would
need a bounded index jump at a support ratio at least two. Arbitrarily large
fixed \(M\) changes the threshold, not the conclusion. Negative signs,
odd bases, \(J=0\), \(M=0\), constant polynomials, and distant exponent
coincidences do not evade the argument. No bound uniform over relations
is needed or claimed.

The exact controls are correctly classified: \(S_j=j+1\) violates the gap
hypothesis and gives \((1-2x)H=x\); \(S_j=2^j\) violates clustering and
gives \(H(x)-2H(x^2)=x\); \(b=1\) permits the trivial two-term relation.
They refute weakened statements, not the frozen theorem.

### Tower stopping, reversal, and clustering

Writing \(u-3=5q+r\), \(0\leq r<5\), gives \(D=q\) and
\(u'=3q+r+1>0\). While \(u>\kappa_i\), the headroom decreases strictly,
so the loop terminates without assuming termination in an induction.
Each window is at least \(5i+4\), as is the anchor. Finitely many runs
per block and this lower bound imply diverging support gaps.

The inequalities already present in the proof give
\[
u_h+2\geq(3/5)^h(3L_i+2),\qquad
u_{r_i-h}+2\leq(5/3)^h(\kappa_i+2).
\]
For any fixed number of steps the first bound eventually exceeds the linear
stopping threshold, proving \(r_i\to\infty\). The second bounds the first
\(R+1\) **reversed, word-order** windows by
\[
\frac{\kappa_i+2}{5}\sum_{h=1}^{R+1}(5/3)^h=O_R(i)
\]
once those windows exist. Previous anchors give
\(S_{a_i}\geq L_i-32\). Hence the same \(k_i=a_i\to\infty\) works for
every fixed \(R\), with a threshold allowed to depend on \(R\).
The zero lower bound \(L_1-32\) is irrelevant to this eventual assertion.

The reproduced witness
\(S_{k_{10}+12}-2S_{k_{10}}=566>0\), with only eleven windows in block
10, defeats an all-block interpretation. That interpretation is not in the
frozen subject: the proof itself displays the exception. The review correctly
uses it as a threshold attack and does not infer the limit from sixty samples.

### Finite states, singular matrices, and Laurent outputs

For \(\sigma f=f(x^b)\) and \(G_j=\sigma^jG\), forward substitution yields
\(G_j=B_j+M_jG_d\) for \(0\leq j\leq d\), using sums and products only.
The \(d+1\) substituted output rows lie in a \(d\)-dimensional rational row
space. A nonzero dependence gives
\(\sum_j\lambda_j H_*(x^{b^j})=\sum_j\lambda_j\rho_j\).
One common denominator clears both the coefficients and the right side;
at least one polynomial coefficient remains nonzero. This contradicts the
support theorem.

The review does not invert a singular matrix. Nonzero rational functions,
including powers of \(x\), are invertible in the formal Laurent field, so
poles at zero introduce no analytic assumption. The \(d=0\) case gives a
forbidden order-zero relation. The displayed companion construction for
\(G=P+\sum_{k=1}^{K}A_kG(x^{b^k})\) is correct, including zero coefficients
and \(K=1\). No unconstrained \(G(x)\) term or unrelated base is smuggled
into it.

## Consequences and exact complement

**Prefix-sign wording.** The proof's final elimination paragraph says a
grouped output recovers \(H_*\) by “subtracting its finite prefix and its
constant.” For the positive prefix \(B=\sum_{i<a}F_i\), literal subtraction
of \(B\) would have the wrong sign. The frozen conventions and telescope
already state the correct equation \(T_a=1+H_*-B\). The reviewer explicitly
uses \(H_*=T_a-1+B\), with the positive prefix added back.

This is a non-load-bearing wording defect already identified and resolved
by equations in the frozen subject. It is not a missing construction, changed
hypothesis, or repaired statement. The conclusion needs only the displayed
finite polynomial correction, with its sign as stated there, to produce a
rational-affine output. The grade neither endorses the incorrect literal
subtraction nor conditions its pass on editing the old bytes.

**Carry and limits.** The normalized carry changes by zero or
\(2^N/3^{O_N+1}\) at step \(N\), so the entire sequence is Cauchy, not just
the completed-run subsequence. At the end of run \(n\),
\[
\frac{C_N}{2\,3^{S_n}}
 =1+\sum_{j<n}2^j(2/3)^{S_j}-2^n(2/3)^{S_n},
\qquad N=S_n+n+1.
\]
The last term is nonzero at every finite cutoff and has valuation
\(n+S_n=N-1\). The summands of \(H_*(2/3)\) have valuation \(j+S_j\to\infty\).
Thus the endpoint formula and the whole-sequence limit justify exactly
\(-\nu/2-1=H_*(2/3)\).

The polynomial telescope has boundary coefficients \(+2^a\) at \(S_{a-1}\)
and \(-2^b\) at \(S_b\), and internal coefficient
\(-2^j+2^{j+1}=2^j\). Its terminal degree tends to infinity, proving
coefficientwise convergence independently of evaluation. Tail run terms
also have valuations tending to infinity, so the consecutive finite
regroupings are legitimate in \(\mathbb Q_2\). No unsigned exponent-set
match or uncontrolled rearrangement substitutes for this identity.

The carry composition
\(2^N z_N=3^{O_N}z_0+C_N\) gives compatible residues and the specified
parities in \(\mathbb Z_2\). It does not provide a positive integer start.
Replacing the odd increment by \(c\) multiplies the carry by \(c\);
\(c=0\) kills the carry-derived expression \(cH_*\), not the support-defined
series \(H_*\). The reviewer explicitly makes this distinction and does not
claim integral realization of the same word for even \(c\).

**No arithmetic value conclusion.** The review's control
\[
K(x)=\sum_{j\geq0}2^j x^{(j+1)^2},\qquad Z(x)=(3x-2)K(x)
\]
is valid. Square support satisfies both support hypotheses. Any forbidden
relation for \(Z\) would give one for \(K\) by multiplying \(P_a\) by
\(3x^{b^a}-2\), without turning every nonzero coefficient into zero.
Yet the evaluated 2-adic series converges and \(Z(2/3)=0\).
This is a counterexample to a general formal-to-arithmetic inference, not
an assertion about the actual \(H_*(2/3)\).

Value-only identities, nonlinear or non-rational recovery, unrelated multiple
bases, infinite-state descriptions, and level-dependent coefficients remain
outside the exclusion. The review does not assert that any such approach
works, or that every member of a larger class escapes the finite affine
obstruction. Its statement that the complement remains untested concerns the
success of those methods; its exact rational-value counterexample still
establishes the logical boundary it claims. No later tower irrationality
theorem enters this grade.

## Reproduction, independent routes, and exact finite coverage

The grader executed the unchanged producer in default mode and in optimized
`--quick` mode, and the unchanged review keeper without producer output and
under optimization with a fresh producer comparison. Each execution used
the current commission's sole permitted isolating runner and the frozen
runtime.
All processes completed; no historical success summary was used as an input
to replace generation.

The producer reported 2,963 checks in each mode and produced identical
mathematical JSON. The review keeper performed 5,388 predicate evaluations
without comparison and 5,409 with comparison, including expected rejection
evaluations. Both rejected all 18 controls. These counters count predicates,
not independent theorems or statistically independent samples.

The grade also generated the review's seed-bit-17 corruption from the exact
input using [make_bad_seed.py](../assets/verification_2026_10_20/make_bad_seed.py). The optimized keeper,
given that corrupted witness, exited 1 with `FAIL: retained full seed`.
This process-level failure shows that the guard survives disabled assertions.
The original witness was not modified.

The approved runner supplies extra frozen runtime infrastructure even for the
stdlib-only keeper. Therefore these are commissioned isolated replays, not
a claim that this grader executed every historical standalone command
literally. Source inspection confirms that the keeper imports no repository
package and requires only the retained witness. Its unchanged relative layout
and ordinary-clone directions are retained in [README.md](../assets/verification_2026_10_20/README.md).
The historical unisolated producer example is not needed by that independent
warrant, and no guarantee about arbitrary future installations is made.

### Why the reconstruction is structurally different

| Family | Producer route | Review route and bug class addressed |
| --- | --- | --- |
| Tower, seed, parity | Floor recurrence and forward per-letter carry | Quotient/remainder recurrence, reverse whole-run affine inverses, then blockwise parity divisibility. This tests per-letter update and leading-zero/index errors without copying the forward carry loop. |
| Telescope and finite quality | Bitwise carry and a run-Horner expression | Whole-run carry composition versus direct homogeneous monomial evaluation, exact gcd reduction, and a longer inverse seed. This addresses Horner boundary terms, terminal deletion, and insufficient error precision. |
| Factors and first positions | Shift-register enumeration | Literal windows visited in reverse order. This addresses bit-shift and first-insertion errors. All retained positions, not a sample, are checked. |
| Binary kernels | Row bitsets with highest pivots | Transposed column bitsets with least pivots. This changes orientation and elimination bookkeeping. |
| Finite pd | Per-letter backward suffix maxima | Future run-start score maxima and the within-run linear formula. This attacks omitted padding and cutoff mistakes. |
| Signed groups | Sparse accumulation of contributions | Direct coefficient queries at each endpoint/support degree. This tests coefficient aggregation and both boundary signs. |
| Polynomial relation box | Sparse row generation and row reduction | Entrywise exponent queries and dense column elimination; interval union counts occupied rows. This addresses sparse overwrites and row-pivot errors. |
| Carry mutation and deletion | Forward modified carry recurrences | Reverse seed with exact modular increment and whole-run carries at constants \(1,0,-1\). This tests an incorrectly localized mutation and retention of a deleted carry term. |

Both routes necessarily share the literal definition and some floor/arithmetic
primitives. Their alleged independence is algorithmic, not statistical or
an independent audit of the interpreter. The review gives mathematical
derivations for the interfaces where a shared specification error could
survive both programs; the derivations were checked above.

### Regenerated finite assertions

| Assertion | Scope and reproduced value |
| --- | --- |
| Literal seed | All 11 blocks, 80 runs and 162,988 letters; the entire retained hexadecimal residue agrees, and the parity check covers every letter. |
| Residue coordinates \((N,\lfloor\log_2(\nu\bmod2^N)\rfloor)\) | \((64,63),(190,189),(470,464),(1061,1058),(2282,2281),(4772,4771),(9807,9806),(19945,19943),(40302,40300),(81174,81173),(162988,162987)\). These are least-nonnegative residue coordinates, not heights of \(\nu\). |
| Seed factors | Counts \(2^\ell\) for every \(\ell=1,\ldots,12\); all 4,096 retained length-12 positions equal the independently found first positions. |
| Parity-word factors | Lengths 1–16 give \(2,3,4,5,6,7,8,9,10,11,12,13,15,16,17,18\). |
| Binary kernels | Depths 0–7 at width 512 give ranks \(1,3,7,15,31,63,127,255\); the Thue–Morse control gives \(1,2,2,2,2,2,2,2\). |
| Bit-17 carry mutation | At precision 162,988: first changed bit 17, next 18, and 81,856 changed bits. Bits below 17 are preserved; higher-bit preservation is false. |
| Finite pd | First ten padded block floors \(14,16,20,24,28,34,41,50,36,43\); block-nine cutoff minimum 1; constant-slack-eight witness at position 233 with depth 2. |
| Finite quality rows | All 160 raw/one-tail rows are reconstructed. For reduced \(p/q\), \(h=\max(\lvert p\rvert,q)>1\) is compared exactly to \(2^e\). Only one-tail rows 0, 1 and 2 fail \(h>2^e\). No floating-point approximation decides the boundary. |
| Error orders | Raw endpoints have \(e=N+1\); one-tail rows have \(e=t+d\). Extending the literal word by its next zero and one gives precision 162,990 and covers the final rows beyond the producer's stored-prefix comparison range. |
| Tower support diagnostics | Sixty symbolic blocks reconstructed. At blocks \(10,14,18,30,60\), \(R=12\) differences are \(566,-513003,-10308208,-42949464758,-46116860184273373442\), with window counts \(11,15,20,36,75\). |
| Finite grouping sample | Ten starts for \(q=1,2,3,4\), all 90 complete groups through block 24, preserving signed coefficients. The all-\(q,a\) result rests on the telescope, not on this sample. |
| Dyadic polynomial box | Columns \((a,t)\), \(0\leq a\leq4,\ 0\leq t\leq64\): 325 columns. The 325 retained distinct rows lie in 65–400. Determinant in the retained row and lexicographic column order is 60,338 modulo the prime 65,521; rank is 325. There are 6,820 occupied rows through degree 20,000. |
| Geometric support control | 583 occupied rows, rank 73, and the exact coefficient relation \(K(x)-2K(x^2)=x\) for support \(2^j\), checked through degree 20,000. |

For the finite pd calculation, at offset \(\ell\) in a run of length \(d\)
starting at \(t\), the score is \(3d-2t-5\ell\). Later run starts suffice
for the later maximum; an intervening zero is dominated by the next run's
start. This is a finite word predicate and imports no infinite realization
assertion. For quality rows, \(h>2^e\) is exactly the stated boundary
\(e/\log_2 h<1\) because \(h>1\); this checks the claim's coordinates.

The matrix's selected rows annihilate a right side with \(\deg Q\leq64\).
Thus its nonzero integer determinant certifies the box
\(\deg P_a,\deg Q\leq64,\ 0\leq a\leq4,\ b=2\).
The rows alone say nothing about unrestricted \(\deg Q\), other orders,
or other bases. The review explicitly distinguishes that box from the
all-parameter support proof. Support beyond the constructed cutoff cannot
contribute to these rows through nonnegative polynomial shifts.

### Failure sensitivity

The reviewer retained 18 executable controls, all reproduced here:

| Family | Rejected inputs or false boundaries |
| --- | --- |
| Seed and residue | `seed-bit`: flip bit 17 and fail parity; `beta`: replace block-three coordinate 464 by 465. |
| Carry/telescope and quality | `terminal`: delete the terminal subtraction; `error-order`: increase the first one-tail order; `quality`: call its exceptional quality below one; `carry-deletion`: substitute nonzero carry for zero carry. |
| Word and kernel | `factor-position`: shift factor 0's first position; `parity-complexity`: claim 14 length-13 factors instead of 15; `kernel-rank`: require rank 255 for a zero stream. |
| Mutation and finite pd | `mutation-boundary`: change only bit 17 while claiming the actual higher-bit behavior; `pd-unpadded`: substitute cutoff minimum 1 for padded floor 36; `slack`: claim all sampled depths at least 3 despite \((233,2)\). |
| Tower and groups | `head-floor`: replace the first next headroom by zero; `all-block-threshold`: require the positive block-10 difference to be negative; `group-boundary`: reverse the last boundary coefficient. |
| Polynomial relation checks | `prime`: substitute 65,520; `matrix-column`: zero the first selected column and require full rank; `geometric-relation`: replace the coefficient \(-2\) by \(-1\). |

These are not 18 arbitrary corrupted files. Some recompute an altered object;
others test the relevant predicate against a known false scalar or boundary
on freshly generated objects. That is the actual sensitivity shown. The
separate corrupted-witness invocation checks end-to-end rejection of an
external input. The standard requires a failing case for each computational
leg, not a mutation of every predicate invocation. No tautological pass leg
was found in the keeper's warrant.

## Complete canonical failure-mode grading table

“Pass” below grades the frozen review's treatment of the named mode; it
does not enlarge the theorem.

| No. | Required mode or named pattern | Grade and reason |
| ---: | --- | --- |
| 1 | Almost-all quietly upgraded to all | **pass; density mode inapplicable**. There is no density premise. The proof treats each proposed relation and retains its eventual threshold. |
| 2 | Induction presupposing termination | **pass**. Positive integer headroom decreases to a bounded stopping range; termination is established before the separate growth argument for \(r_i\). Carry induction is finite. |
| 3 | Probabilistic or averaging heuristic presented as proof | **pass; inapplicable**. Only exact algebra, valuation, finite fields and finite counts are used. No statistical inference appears. |
| 4 | Circular use of an equivalent statement | **pass**. Support properties come from the literal recurrence, and nonintegrality or a Mahler classification is never assumed. The rational-value control uses the already established support implication. |
| 5 | Exceptional sets dropped from density arguments | **pass; density mode inapplicable**. The relevant finite exception at block 10 and the three one-tail quality exceptions are retained, not hidden. |
| 6 | Finite verification overreach | **pass**. Every finite domain is specified. The matrix needs a right-side degree bound; the universal result uses the proof, and the factor/kernel/pd/quality samples support no asymptotic assertion. |
| 7 | Relaxed or averaged system substituted for actual objects | **pass**. Support, signed groups and carry use the same literal runs and zero convention. A 2-adic seed is not substituted for a positive integer orbit. |
| 8 | Model-class transport instead of entailment | **pass**. No axiom-system novelty is claimed. For the applicable grammar class, the actual system/output equations entail a forbidden scalar relation; syntax or exponent-set similarity alone does not. |
| 9 | Infinite-family uniformity inferred from finite cases | **pass**. Constants depend on fixed \(R\); cancellation thresholds may depend on the relation's \(M,D,b,J\). No common finite threshold is inferred from the sixty-block sample. |
| 10 | Extrema checked in the wrong units | **pass**. There is no global sharpness claim. Actual finite boundaries are checked as exact residue coordinates, reduced rational heights versus \(2^e\), support differences, score minima and field ranks. |
| 11 | Consequence sentences omitted from examination | **pass**. Every commissioned consequence has a separate disposition and attack: singular systems, Laurent coefficients, finite powers, all fixed groupings, carry identity, and the complement. |
| 12 | Hypotheses used by quantified arguments left unstated | **pass**. Positive increasing support, diverging gaps, the one-subsequence/fixed-\(R\) condition, finite state and coefficient data, one common base, and signed rational-affine recovery remain explicit. |
| 13 | Composition inherits an unproved premise | **pass**. The actual interfaces are derived within the frozen subject/review. There is no omitted consumed project row or external theorem, and no pending premise is treated as proved. |
| 14 | Reproducibility notes treated as unauditable prose | **pass with the explicit execution boundary**. Fresh default/optimized replays substantiate the stated counts and diagnostics through the mandated launcher. Neither review nor grade claims a literal run of the superseded unisolated example. The stated producer and keeper runtime descriptions are consistent with the observed executions, not universal speed guarantees. |
| 15 | Verifier quotation misstates or lacks a ruling | **pass; no earlier quotation in the blind subject**. Standing and earlier-review text were excluded. Here the frozen report actually carries refutation-failed and the precise scope being graded; no broader ruling is attributed to it. Unprovided corpus acceptance prose is not graded. |
| 16 | Ambiguous verdict abbreviations | **pass**. The report and this grade use refutation-failed, refuted-as-stated, and proof defective; statement unresolved in full and with distinct meanings. |
| 17 | Certified brackets silently return exhausted caps | **pass; inapplicable**. No capped enclosure routine supplies a mathematical warrant. Exact finite domains, the word cutoff, and the two-letter error extension are explicitly checked. |
| 18 | Harness legs have no failing input | **pass**. Every computational family has a concrete rejected case, with their precise meanings above, plus the optimized process-level corrupted-seed failure. No claim is made to have fault-injected the shared interpreter or runtime modules. |
| 19 | Gates parse cached success instead of re-executing | **pass**. The producer regenerated its objects; the keeper reconstructed independently, once with no producer output and once comparing a freshly generated output. Retained witnesses are checked inputs, not success certificates. No repository gate supplies mathematical evidence. |
| 20 | 2-adic conjugacy misuse | **pass**. Compatible carry residues and prescribed parity in \(\mathbb Z_2\) are directly derived. The report makes no inference about existence, divergence or realization of a positive ordinary integer orbit. |

The two adjacent disciplines are satisfied at their proper scope:
overlapping word factors and nested kernel families are not used as independent
samples, and each proof/computation is matched to the statement it can
actually warrant. This grade does not manufacture a second review cycle from
repetition of the first keeper.

## Final disposition, retained evidence, and limits

**The entire frozen L781 review passes the complete neutral grading
contract.** Every conclusion in the disposition table passes at its exact
scope, with mathematical verdict **refutation-failed**. No condition requiring
a change to the frozen statement or proof is attached to this grade.
The prefix wording is a disclosed local ambiguity resolved by the frozen
equations and by the review itself, not a newly repaired proof.

The strongest failed attacks, missing-hypothesis controls, early threshold
counterexample, finite-terminal and coefficient-sign checks, singular/pole
analysis, and formal-to-value counterexample remain part of the accepted
reasoning. The preserved
[original review](../assets/verification_2026_10_20/assets/review/report.md),
[complete keeper](../assets/verification_2026_10_20/assets/review/independent.py),
[subject map and exact inputs](../assets/verification_2026_10_20/assets/review/assets/subject/provenance.json),
and [rerun directions](../assets/verification_2026_10_20/README.md) let an ordinary clone reconstruct the
assessed mathematical evidence without private success output. The grader's
only added executable mathematical input preparation is the disclosed
seed-bit mutation; the original review and subject bytes are unchanged.

This is a completed private grading product. It performs no corpus edit,
claim promotion, public filing, or kernel audit. Filing the accepted record
and applying any standing remain outside this commission. Runtime arithmetic
and interpreter implementations were not independently certified.
Original page portions outside the extraction, later edits, other reviews,
and later theorems remain unexamined.

In particular, this grade supplies no irrationality or nonintegrality of the
actual seed, no asymptotic quality result, no H1/DIV*/realizer conclusion,
no infinite automaticity or normality conclusion, and no integer-orbit
result. It establishes no claim that a method in the stated complement will
succeed. No additional mathematical input, dependency decision, or unfinished
attack is needed for the frozen contract disposition delivered here.
