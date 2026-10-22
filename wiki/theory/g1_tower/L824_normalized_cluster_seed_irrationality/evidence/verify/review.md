---
name: theory/g1_tower/L824_normalized_cluster_seed_irrationality/evidence/verify/review
desc: "Independent whole-conclusion review of the fixed normalized-cluster criterion and both schedule families, with the original dependency limitation."
tags: []
sources: []
created: 2026-10-20T00:00:00Z
updated: 2026-10-20T17:44:40Z
---

# theory/g1_tower/L824_normalized_cluster_seed_irrationality/evidence/verify/review

## Subject and disposition

**Mathematical verdict: refutation-failed**, for the normalized rational-tail
criterion and separately for every supplied family consequence. The formal
dependency disposition is recorded in part (e) below; mathematical survival
under attack does not itself assert an accepted verification tier.
**The current whole-audit dependency requirement is unmet:** the authorized
reading found L823 at tier zero. This report supplies no unconditional
tier-one warrant under that reading.

Reviewer attribution: independent surveyor agent, configured model
`gpt-6-astra`. The reviewer did not author, collaborate on, or previously
build on this subject. Project mathematics is credited to Plasma AI.
This is a whole-conclusion examination, not a grade of another review, a
second review cycle, or a Lean fidelity audit.

The subject was frozen on **2026-10-20, 10:24:14 UTC** and examined on
**2026-10-20**. Its source paths are:

- `wiki/theory/g1_tower/L824_normalized_cluster_seed_irrationality/_index.md`:
  the complete supplied statement and scope qualifications, source lines
  11–37 and 81–87.
- `wiki/theory/g1_tower/L824_normalized_cluster_seed_irrationality/_proof.md`:
  the complete supplied mathematical argument, sections 1–6, including
  consequence sentences and the logarithmic-depth residual; only the
  extraction's marked attribution and assessment cuts are omitted.
- `wiki/theory/g1_tower/L824_normalized_cluster_seed_irrationality/evidence/_index.md`
  and `evidence/main.py`: the supplied finite coverage description and exact
  executable program.

Only the commissioned frozen extraction of these paths was assessed.
`../assets/verification_2026_10_20/subject/statement.md`, `../assets/verification_2026_10_20/subject/proof.md` and `../assets/verification_2026_10_20/subject/evidence/` retain its
exact bytes. The source-to-copy and section mappings are in
`../assets/verification_2026_10_20/subject/manifest.json`. No later correction or working-tree substitute is
covered.

The convention is the literal zero-based binary word with positive integer
one-depths and zero-gaps, carry starting at zero, real prescribed seed one,
negative 2-adic inverse seed, ordinary absolute rational heights, and the
exact floors and terminal depth in the displayed criterion.
Independent reasoning is in [derivations.md](derivations.md), primary-source
fidelity in [source_fidelity.md](source_fidelity.md), and exact finite
coverage, inputs, failure controls and clone-relative reruns in
[evidence.md](evidence.md). The principal independent keeper is
[independent_checks.py](independent_checks.py).

## Independence, reading and identity

The reviewer received a pinned, blind, sealed extraction and the permitted
operating documents. Its instructions and input identities were checked
against the supplied inventories before use. The same subject remained fixed;
the retained copies change locations only. No author memory, sibling review,
prior verdict, live L824 standing, parent mathematical assessment, external
search, or unlisted source was read. No author or sibling communication took
place. No excluded exposure is known.

Empty subscription tables were observed at preparation and at the attack
boundary. They support the recorded isolation state; they do not establish
historical non-exposure by themselves. The reading and tool-use account,
rather than those observations alone, is the basis for the independence
statement. Raw operational receipts are separate from this report.

The actual mathematical reading was:

| Material | Actual depth |
| --- | --- |
| Frozen L824 statement, proof, evidence description and program | Read in full, including every supplied consequence and limitation. |
| L823 `_index.md` statement extraction | Complete supplied statement read to distinguish the theorem from the narrower interface used. |
| L823 `_proof.md`, “The literal telescope and all subsums” | Entire supplied interface read and independently rederived below. No other L823 proof or independent examination was read. |
| Corvaja–Zannier exact-unit specialization and bibliography | Read in full as supplied; checked against the permitted original print. |
| Corvaja–Zannier (2002), printed p. 320 | Notation and Statements, stopping before “By Laurent series”; text and original image. |
| Same source, printed pp. 324–330 | Section 1 through the complete Theorem 4 proof, stopping before Section 2; text and all original page regions. |
| Same source, printed p. 340 | Bibliography entry [Sc] only; text and original crop. |
| Frozen runtime and environment records | Custody checked as bytes; 25 runtime modules executed/imported in isolation. Not read as mathematical source. |
| L823 live dependency interface | Only the separately authorized metadata, complete statement and single standing row, at verdict filing; details in part (e). |

The frozen standing row was not used in place of the live dependency check.
The source PDF's other sections and the referenced Schmidt book were not
read. The permitted operating copies of the neutral verification standard,
its operational adapter, relevant anatomy and evidence rules, and scoped
obstruction/source-fidelity guidance were read. Their links did not expand
the mathematical read set.

## (a) Restatement with exact quantifiers

Let all \(d_j,g_j\) be positive integers, indexed by \(j\geq0\), let
\(r_0=0,\ r_{j+1}=r_j+d_j+g_j\), and concatenate
\(w=1^{d_0}0^{g_0}1^{d_1}0^{g_1}\cdots\).
For integer \(n\geq0\), put
\[
O_n=\sum_{t<n}w_t,\quad C_0=0,\quad
C_{n+1}=3^{w_n}C_n+w_n2^n,\quad
\widehat X_n=(3^{O_n}+C_n)/2^n.
\]
Write \(B_k=\log_2(1+\widehat X_{r_k})\) and
\(\nu=-\sum_{t\geq0}w_t2^t/3^{O_{t+1}}\in\mathbb Z_2\).
If \(\widehat X_{r_k}\to\infty\) and \(\nu\in\mathbb Q\), then for each
fixed positive integer \(J\),
\[
\limsup_{k\to\infty}
\frac{r_{k+J}-r_k+d_{k+J}}{B_k}\leq1.
\]
Here “fixed” is essential; this assertion does not allow \(J=J(k)\).

For every infinite sequence of freely chosen
\(\epsilon_j\in\{1,2\}\), the schedule
\[
d_j=j+6,\qquad
g_j=\lfloor(\log_2 3-1)d_j\rfloor-\epsilon_j
\]
has positive gaps and an irrational 2-adic seed. Every such word satisfies
\(\widehat X_n\to\infty\) at all integer positions (DIV*).
With \(\operatorname{runDepth}(t)\) the remaining one-run length, zero at a
zero, it also satisfies literal TENDING: for every real threshold \(V\),
there is an integer \(N\) such that any integer \(t\geq N\) for which
\[
3\operatorname{runDepth}(t+s)-2s
\leq3\operatorname{runDepth}(t)\quad\hbox{for all integers }s\geq0
\]
has \(\operatorname{runDepth}(t)>V\).

For every allowed all-one window \(t=r_j+l\),
\(0\leq l<d_j,\ 1\leq L\leq d_j-l\), its deficit
\[
\delta(t,L)=\lfloor\log_2(3^{O_t}+C_t)\rfloor-t-L
\]
tends to positive infinity as \(t\to\infty\), uniformly over those offsets
and lengths. The proof also asserts this for the density-only deficit
\(\widehat\delta=\lfloor(\log_2 3)O_t\rfloor-t-L\), with
\(0\leq\delta-\widehat\delta\leq2\). This is the supplied meaning of
strict subcriticality; no theorem from the linked deficit-partition page is
imported.

Distinct choice sequences give continuum many distinct words, and every
fixed-\(J\) start ratio \(r_{j+J}/r_j\) tends to one. The asymptotic ratio
does not evaluate the zero denominator at \(j=0\).

Replacing the depths by
\[
d_j=\lfloor\log_2(j+1)\rfloor+6
\]
and keeping the same arbitrary choices and gap rule still gives positive
gaps, DIV*, literal TENDING and both window limits. For this family the
criterion's exact cluster ratio tends to zero for each fixed \(J\).
The subject consequently denies that DIV*/TENDING universally supplies a
sufficient fixed-cluster margin. It makes no rationality, irrationality or
transcendence assertion about the residual seeds, and no resolution of L527.

## (c) Three consequential derivations

**1. Normalization, denominator and every distinguished subsum.**
Writing \(A_j=O_{r_j}\), the finite geometric sum of one run and its boundary
term gives
\[
S_{r_m}=1+\sum_{j<m}(X_j-Y_j)-2^{r_m}/3^{A_m},
\quad S_n=C_n/3^{O_n}.
\]
The last term tends to zero 2-adically. The valuations of
\(-Y_j,X_j,-Y_{j+1}\) are strictly increasing, using both \(d_j>0\) and
\(g_j>0\). Every tail after finitely many individual signed deletions has
a unique first valuation and is nonzero. This checks the complete consumed
L823 interface directly.

If \(\nu=a/b\) in lowest terms, \(b>0\) is odd and
\[
Z_k=\frac{a3^{A_k}+bC_{r_k}+b2^{r_k}}{b2^{r_k}},
\qquad v_2(Z_k)=d_k.
\]
The integer numerator is divisible by \(2^{r_k}\); hence the reduced
denominator divides the fixed \(b\). Including both numerator and denominator
in the ordinary height gives
\[
H(Z_k)\leq\max(|a|,b)\widehat X_{r_k}+b
\leq(\max(|a|,b)+b)(1+\widehat X_{r_k}).
\]
The bound includes negative seeds and does not assume an integer realizer.
After normalizing \(J\) signed pairs, the remaining error has exactly
valuation \(r_{k+J}-r_k+d_{k+J}\); every subsum containing \(Z_k\) is covered
by the finite-deletion argument. Details are (D1)–(D6).

**2. The strict source inequality and infinitely many distinct tuples.**
The normalized units have positive ordinary heights, each at most
\((\log_2 3)(r_{k+J}-r_k)\). A limsup above one gives fixed \(\eta>0\)
and infinitely many indices with \(e_k\geq(1+2\eta)B_k\).
Since \(B_k\to\infty\), the additive height constant is eventually absorbed.
With \(a=\eta/(1+2\eta)\), \(M=1+2J\log_2 3\) and
\(\delta=a/(2M)>0\),
\[
h_2(Z_k)+\delta\widehat h_2\leq(1-a/2)e_k<e_k.
\]
This uses the sum of individual heights, not projective cancellation.
Take the fixed set of places consisting of infinity, two, three, and the
prime divisors of \(b\). Then \(Z_k\) is an \(S\)-integer, the other
coordinates are exact \(S\)-units, and the source's outside-height factors
and strict hypotheses have the required values. Its coefficients remain
the fixed alternating signs.

The nonzero errors tend to zero because \(e_k\to\infty\); finitely many
repeated tuples cannot do that. Corvaja–Zannier's finite-tuple conclusion
therefore contradicts the violated margin. Details are (D7)–(D9), with
the printed statement and consumed proof checked in `source_fidelity.md`.

**3. Arbitrary choices, full suffixes, and the residual.**
For either schedule the exact drift is
\[
E_j=(\log_2 3)A_j-r_j,\quad
E_{j+1}-E_j=\{(\log_2 3-1)d_j\}+\epsilon_j\in[1,3).
\]
This proves \(j\leq E_j<3j\) for \(j\geq1\), without averaging choices.
The real run contributions bound \(S_n\) by two. Endpoint minima of
\(3^{O_n}/2^n\) then prove growth through every zero-gap, and
\(E_j\leq B_j\leq E_j+2<3j+2\) for \(j\geq1\).
For linear depths, the exact \(J=2\) error distance is greater than
\(4j+21\); thus its ratio has liminf at least \(4/3>1\).

For both schedules put \(Q_j=3d_{j+1}-2g_j\). The run-start absolute
scores strictly decrease, \(Q_j\to\infty\), and the next run-start score
dominates the intervening zero-gap. The entire future comparison is
therefore exactly \(5h\geq Q_j\) inside run \(j\), with no zero position
qualifying. This proves the literal TENDING quantifier, including equality.
It is nonvacuous because every run start qualifies.

All permitted windows satisfy
\(\widehat\delta\geq E_j-d_j-1\).
Paired fractional parts in the linear family yield the stated lower bound
\(\widehat\delta>j/5-38/5\); bounded carry changes the floor by at most two.
For logarithmic depths, the lower bound is \(j-d_j-1\to\infty\), while the
exact cluster numerator is less than \((2J+1)d_{j+J}=O_J(\log j)\) and
\(B_j\geq j\). The ratio thus tends to zero. All details, including
continuum size and start ratios, are (D10)–(D15).

## (d) Strongest attacks and their outcomes

The strongest attempted escape from the source theorem was **repetition of
the same tuple at infinitely many indices**. For the periodic word
\((10)^\infty\), the seed is one, \(B_k=1\), and the ratio is \(2J+1\).
At \(J=1\), the tuple is constantly \((2,4/3,2/3)\) and its error is
constantly \(8/3\). Thus the criterion would be false without growth.
The frozen argument survives this attack because a violated margin together
with \(B_k\to\infty\) makes the nonzero errors tend to zero.

Growth alone does not establish tuple distinctness either. The admissible
word \((110)^\infty\) has rational seed \(-5\), prescribed real block-start
trajectory \(6(9/8)^k-5\to\infty\), constant distinguished coordinate
\(-4\), and error valuation \(3J+2\). Its ratio tends to zero. This
checks that the proof uses the margin as well as growth, and that it has
not silently assumed positivity of the rational seed or growth of \(H(Z_k)\).

A second attack allowed zero gaps: \(d_j=2^j,g_j=0\) makes the word all ones,
with rational seed \(-1\) and real prescribed growth, but \(X_j=Y_j\).
The claimed nonvanishing fails, and the \(J=1\) ratio tends to
\(3/(\log_2 3-1)>1\). Positive gaps exclude this exact counterexample.
The family's offset six passes the smallest-gap test; offset five would
permit a zero gap when the choice is two.

Further attacks tested individual signed deletions, changing denominators
and rational seeds with the cutoff, the extra endpoint one, the terminal
depth index, exact floors, equality in the suffix comparison, and
oscillating choice sequences. The finite equality witness
\(j=4,t=47,h=5,Q=25\) rejects a strict `>` version of the correct `>=`
suffix test. None refutes the frozen conventions. The logarithmic family
is the supplied genuine counterexample to a broader universal
TENDING-to-margin implication; it is not a counterexample to the criterion.

## (e) Premise consumption and dependency standing

The only consumed internal citation is L823, specifically
`wiki/theory/g1_tower/L823_lacunary_run_seed_transcendence/_proof.md`,
“The literal telescope and all subsums”. Its complete supplied statement
was read to delimit that use. Neither its transcendence conclusion nor
its algebraic-degree bound is used. Equations (D1)–(D4) independently prove
the small consumed interface here; no parallel L823 examination is borrowed.

The one authorized live reading was made on **2026-10-20 at
11:48:41 UTC**. It returned L823 with `status: proved`, `tier: 0`,
`depends_on: []`, no `standing: stale` field, and a matching tier-zero
standing row. Its complete returned statement agrees with the supplied
L823 statement. No live proof, independent report, L824 standing, or other
claim row was read. The resolved revision and complete helper output remain
in the separate private receipt.

The neutral contract has two explicitly different readings:

| Reading | Disposition of report-contract part (e) |
| --- | --- |
| Actual standing at the reading above | **Not satisfied.** L823 is a declared load-bearing internal citation in the frozen proof and stands at tier zero. Reproving the consumed interface here makes the mathematical use transparent, but this examination does not promote L823 or silently waive the contract's dependency-standing rule. The whole audit cannot warrant unconditional tier-one acceptance on this reading. |
| Prospective dependency-ordered acceptance | **Would be satisfied for this citation only if** an eligible separate review and grade first establish L823 at tier at least one, without a stale mark, and cover the same consumed telescope/nonvanishing interface before L824 is accepted. The grader/integrator must verify that condition and record the ordering. No such result is presumed or borrowed here. |

This is a standing limitation, not a refutation of the mathematical statement
and not a missing proof of the small interface used in this report. The
mathematical verdict remains **refutation-failed**, with the current formal
limitation and prospective condition stated explicitly. Direct family
membership, window limits, cardinality and asymptotic ratio calculations do
not consume the L823 citation; the general criterion and its irrationality
application are the affected citation chain. This report does not wait for,
predict, or certify a parallel examination.

The external arithmetic premise is the published Corvaja–Zannier (2002),
Theorem 4, with the exact rational, place-two, fixed-\(S\) specialization.
The primary notation, theorem, Lemma 1 and consumed proof were checked
within the permitted sections. The published Subspace Theorem used there
remains an external assumption; Schmidt's cited book was not supplied or
reproved. The report does not claim an independent certification of the
whole paper. The specialization, all local hypotheses, and the finite-union
and induction steps actually consumed are documented in `source_fidelity.md`.

No result of L781, L699, THEOREM T membership, a beta table, the linked
deficit partition, or L527 is consumed. DIV*, TENDING and the deficit
property are defined and proved directly. Rationality of \(\nu\) is the
explicit antecedent of the general criterion, used by contradiction in the
linear family; it is not an independently certified premise.

The acyclic mathematical order is: literal telescope and valuations;
normalized rational denominator and height; source-theorem application;
linear-family irrationality. The two families' direct membership and
window proofs use only their explicit arithmetic definitions. This report
does not review the rest of L823 or award it a tier.

## (b) Complete failure-mode checklist

“No defect found” below is an examination finding, not a grading decision.
The formal dependency condition in part (e) governs the whole audit.

| Canonical mode or named pattern | Finding and basis |
| --- | --- |
| Almost all silently upgraded to all | No defect found. Drift, paired fractional parts, score comparisons and constants hold for every choice sequence. No measure-one or genericity premise occurs. |
| Induction presupposes termination | No defect found. The source induction decreases a finite coordinate count. No orbit termination, Collatz conjecture, or convergence-to-cycle premise is used. |
| Probabilistic or averaging heuristic used as proof | No defect found. Rounding identities and deterministic bounds give the infinite claims. The four author schedules and exhaustive short prefixes supply no probabilistic conclusion. |
| Circular use of an equivalent statement | No defect found. The contradiction uses rationality as its declared antecedent and a separately stated published finiteness theorem. Membership does not assume irrationality; the proof order above is acyclic. |
| Exceptional sets dropped from density arguments | No defect found. There is no density-to-universality step. The source's finite collection of hyperplanes, reduction of tuples and forbidden distinguished subsums were explicitly checked. |
| Finite verification claimed beyond its coverage | No defect found. All infinite conclusions have retained derivations. Cylinder seeds, finite suffixes and all finite count limits are stated in `evidence.md`. |
| Relaxed or averaged convergence substituted for the actual objects | No defect found. \(\widehat X\) is the prescribed real quantity in the statement itself. Its all-position growth is proved, without identifying it with an integer orbit or with the real value of the 2-adic seed. |
| Model-class transport instead of entailment | Inapplicable. No axiom-system extension, certificate-class classification or novelty-by-syntax assertion is made. The relevant mathematical implications are derived explicitly. |
| Infinite-family uniformity inferred from finitely many cases | No defect found. Family bounds are uniform in every \(\epsilon_j\). The height constant depends on the one fixed rational seed; source dimension and constants may depend on the fixed \(J\). Neither dependence is suppressed. |
| Extremal claims checked in their own units | No defect found. The exact ratio \(e_k/B_k\), limsup bound one, linear liminf bound \(4/3\), and residual ratio limit zero were derived in those coordinates. The finite ratio comparison is exact; no optimality or attainment of the constant one is asserted. |
| Consequence sentences omitted from review | No defect found. Irrationality, DIV*, literal TENDING, both deficits, carry correction, continuum words, fixed start ratios, and the residual limitation each have a separate derivation and disposition below. |
| Carry hypotheses omitted | No defect found. Binary digits give \(C,S\geq0\); the two explicit families additionally give \(S\leq2\). Positivity of gaps and nondecreasing depths with increments at most one are consumed where required. The general criterion does not inherit the family-specific bound \(S\leq2\). |
| Composition inherits unproved premises | The mathematical interface was checked directly and the published theorem's exact premises were matched. The separate standing requirement for the declared L823 citation is addressed under both applicable readings in part (e); no silent promotion is made. |
| Reproducibility notes treated as claims | Checked at the exact permitted scope. Current isolated default, quick and optimized author runs passed 50 obligations each. The forbidden historical direct command was not run. Its endpoint mutation and the independent sign mutation are distinguished. Exact inputs and route differences are retained. |
| Verifier quotations treated as claims | Inapplicable to this blind subject: its standing/assessment prose and independent verdicts were excluded. No quoted verifier ruling is used. Their eventual reconciliation belongs to the independent grader/integrator. |
| Verdict words written in full | Satisfied. The mathematical finding is **refutation-failed**. Hypothesis-deleted counterexamples are not labeled **refuted-as-stated** for the actual subject. An absent acceptance warrant is not presented as a mathematical disproof. |
| Certified-bracket routines fail loudly | No capped enclosure routine is used. Gap floors and deficit floors are certified by exact integer brackets; the wrong-floor controls fail. The all-one window and period-free suffix arguments do not use an unsafe finite period window. |
| Harness leg has a failing input | Checked. Each of the 26 predicate groups has a retained bad candidate, rejected in normal and optimized runs. The shared frozen Checker separately rejects a false obligation in both modes. These controls test rejection, not the infinite theorem. |
| Gate reads cached results instead of regenerating | Inapplicable to a repository gate: none supports this verdict. Both evidence programs regenerate all finite quantities. No cached success receipt or image alone is used as a proof. |
| 2-adic conjugacy used to identify the wrong domain | No defect found. The negative seed series converges in \(\mathbb Z_2\); the rational antecedent implies odd denominator. No rational seed is assumed to be a positive integer, no real limit is substituted for a 2-adic limit, and no density statement about \(\mathbb Z_2\) is transferred to integers. |

The adjacent source-fidelity discipline was checked against the permitted
original print and exact theorem hypotheses. Correlated samples are explicitly
not treated as statistical evidence. Every numerical check is tied to its
actual finite domain; no runtime module or external source was implicitly
read beyond the commission.

## Conclusion-by-conclusion disposition and coverage

| Supplied conclusion | Mathematical disposition | Warrant and limitation |
| --- | --- | --- |
| Fixed denominator and normalized rational-tail criterion | **refutation-failed** | (D1)–(D9), all distinguished subsums, exact source hypotheses and distinct-tuple argument. Published theorem and part (e) remain explicit. |
| Irrationality for every linear-depth choice sequence | **refutation-failed** | Uniform \(J=2\) ratio margin, hence the criterion applies to each word. Irrationality only; no transcendence conclusion. |
| DIV* at every position, both families | **refutation-failed** | Positive drift and endpoint minima include the whole zero-gap; no integer orbit is asserted. |
| Literal TENDING, both families | **refutation-failed** | Complete infinite suffix maxima, equality included, no zero position qualifies, run starts qualify and their required depths tend to infinity. |
| All-one-window strict subcriticality, both families | **refutation-failed** | Bounds uniform in offset and length, exact floors, and carry correction between zero and two. |
| Continuum distinct linear-family words | **refutation-failed** | Recover each choice from its gap; this is not a sampling or seed-counting argument. |
| Every fixed-\(J\) linear-family start ratio tends to one | **refutation-failed** | \(r_j=(\log_2 3)j^2/2+O(j)\), uniformly in the choices. |
| Logarithmic residual ratio tends to zero and blocks a universal sufficient-margin implication | **refutation-failed** | Exact \(O_J(\log j)\) numerator over \(B_j\geq j\); residual seeds and growing \(J\) remain undetermined. |
| Finite evidence and stated limits | Reproduced within the commissioned launcher boundary | Independent routes and failing controls retained; original historical direct invocation and excluded runtime source are not represented as separately audited. |

The report-contract coverage is: subject and independence facts above;
restatement in (a); every canonical and named mode in (b); three weakest
derivations in (c) and `derivations.md`; genuine attempted refutations and
their boundaries in (d); exact premise consumption and dated standing
reading in (e); source depth, keeper code, exact inputs, failure cases and
reruns in the accompanying files. No required mathematical conclusion was
left unexamined. Any formal dependency limitation remains explicit rather
than being converted into an unconditional tier assertion.

The examination does not cover a changed subject, other parts of L823,
other source-paper sections, a Lean theorem, or clusters whose size grows
with the cutoff. It gives no seed-value conclusion for the residual family.
The asserted failure of a universal TENDING-to-sufficient-fixed-margin
implication was examined as stated. This is one independent review cycle
and awards no tier. This report's original delivery preceded grading and durable filing; the separate grade governs acceptance.
