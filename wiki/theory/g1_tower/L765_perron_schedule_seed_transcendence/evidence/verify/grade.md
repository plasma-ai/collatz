---
name: theory/g1_tower/L765_perron_schedule_seed_transcendence/evidence/verify/grade
desc: |
  Independent PASS contract grade of L765's adverse review, without acceptance or tier promotion.
tags: []
sources: []
created: 2026-10-20T17:13:08Z
updated: 2026-10-20T17:44:40Z
---

# theory/g1_tower/L765_perron_schedule_seed_transcendence/evidence/verify/grade

## Subject and disposition

**Grade: PASS for the entire frozen L765 review as an adverse examination
report.** Its whole-proof verdict remains **proof defective; statement
unresolved**. This grade supplies no whole-statement
**refutation-failed** verdict, acceptance of L765, or tier assertion.

Grader: independent contract grader, configured model gpt-6-astra, in a fresh
context distinct from the subject author, reviewer and packet preparer. The
grader neither constructed nor collaborated on the mathematical subject or
the report being graded. Reviewer: independent mathematical reviewer, model
gpt-6-astra. Project mathematics is credited to Plasma AI.

The subject of this grade is the complete report frozen on **2026-10-20 at
06:49:15 UTC**, retained verbatim at [reviewed/report.md](../assets/verification_2026_10_20/reviewed/report.md),
with its fourteen companion files. Its mathematical subject was frozen on
**2026-10-20 at 05:02:43 UTC**. The grade was examined and finalized privately on
**2026-10-20**, using the bounded dependency reading at **12:06:16 UTC**.
Private revision and byte-custody identities are retained separately.

| Original mathematical surface | Frozen selection retained with the review |
| --- | --- |
| `wiki/theory/g1_tower/L765_perron_schedule_seed_transcendence/_index.md` | [Statement, convention, scope and consequence sentences](../assets/verification_2026_10_20/reviewed/assets/statement.md) |
| `wiki/theory/g1_tower/L765_perron_schedule_seed_transcendence/_proof.md` | [All seven proof sections and final restriction](../assets/verification_2026_10_20/reviewed/assets/proof.md) |
| `wiki/theory/g1_tower/L765_perron_schedule_seed_transcendence/evidence/_index.md` | [Mathematical evidence description](../assets/verification_2026_10_20/reviewed/assets/evidence.md) |
| `wiki/theory/g1_tower/L765_perron_schedule_seed_transcendence/evidence/main.py` | [Entire frozen driver and embedded inputs](../assets/verification_2026_10_20/reviewed/assets/author_main.py) |
| `wiki/research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/source_audit.md` | [Source hypotheses, imported ingredients and limits](../assets/verification_2026_10_20/reviewed/assets/source_interface.md) |

The associated source is Corvaja–Zannier, *S-unit points on analytic
hypersurfaces*, Ann. Sci. ENS (4) 38 (2005), 76–92,
[journal DOI](https://doi.org/10.1016/j.ansens.2004.09.003). Only its commissioned
notation and Theorem 1, Section 2 through Proposition 2′, Section 3, and
references [3], [7], [8] were mathematical inputs. The actual adjacent passages
seen by the reviewer were additional evidence solely for the isolation ruling.
No later source correction, later L765 proof, or later L821/L823 proof is
covered.

The grade checks the full neutral contract, rather than agreement with the
reviewer's conclusion. [Findings](../assets/verification_2026_10_20/findings.md) retain the mathematical reasons;
[isolation](../assets/verification_2026_10_20/isolation.md) supplies the independent materiality ruling;
[reading depth](../assets/verification_2026_10_20/read_depth.md) states the boundaries; [rerun directions](../assets/verification_2026_10_20/README.md)
identify the exact keepers and inputs. The unchanged
[reviewer derivations](../assets/verification_2026_10_20/reviewed/derivations.md) and
[source counterexamples](../assets/verification_2026_10_20/reviewed/source_counterexamples.md) remain part of
the assessed subject.

## Exact scope and verdicts

The frozen statement quantifies over every pair of positive integral
five-entry initial columns \(W,N\), extended by \(U_{j+5}=U_{j+1}+U_j\), for
which the first five entries of all six streams
\[
d_j=W_{j+1}-W_j,\quad g_j=N_{j+1}-N_j-d_j,\quad
Q_j=3d_{j+1}-2g_j,\quad D_j=5d_j-Q_j,\quad
\Delta Q_j,\quad \Delta(3W_j-2N_j)
\]
are strictly positive. All asymptotic constants may depend on the initial pair.
The literal word begins at time zero with \(1^{d_0}0^{g_0}\), followed by the
remaining displayed blocks; there is no unspecified prefix.

Its seed is the negative 2-adic limit of
\(S_t=\sum_{s<t}w_s2^s3^{-O_{s+1}}\), with
\(O_t=\sum_{s<t}w_s\) and \(P_t=3^{O_t}/2^t\).
The positional claims are real divergence \(P_t(1+S_t)\to+\infty\),
infinitely many pd anchors, and
\(\forall V\in\mathbb Z_{\ge0}\ \exists K\ \forall t\ge K:
\operatorname{pd}(t)\Rightarrow a_t>V\).
Here \(a_t\) is remaining consecutive-one depth, including the current one,
and pd means \(3a_t-2t\ge3a_s-2s\) for every \(s\ge t\).

The sharper arithmetic statement uses the column-shift matrix \(M\), its
row-exponent action \(T=\operatorname{diag}(M,M)\), and
\[
q_j=e_1^tM^j,\quad F_1=\sum_jx^{q_j},\quad F_2=\sum_jy^{q_j},
\quad
\alpha_{i+1}=2^{N_{i+1}}3^{-W_{i+1}},\quad
\alpha_{i+6}=2^{N_i+d_i}3^{-W_{i+1}}\quad(0\le i\le4).
\]
It asserts convergence on the open unit polydisc over \(\mathbb C_2\),
functional linear independence of \(1,F_1,F_2\) over
\(\overline{\mathbb Q}(z)\), linear independence of their three
values at \(\alpha\) over \(\overline{\mathbb Q}\), and
\[
-\nu=1+\frac{3^{W_0}}{2^{N_0}}\bigl(F_1(\alpha)-F_2(\alpha)\bigr).
\]
Seed transcendence, infinite binary support and exclusion of integer
realization are separate consequence surfaces. The witness
\(W=(30,35,41,48,56)\), \(N=(40,47,55,64,75)\) and every simultaneous
positive integer dilation belong to the sufficient cone. Necessity, a theorem
for all Perron schedules, generic lifting, algebraic independence of the two
values, and a resolution of L527 are not asserted.

| Assessed conclusion | Grade of the report's treatment and exact retained verdict |
| --- | --- |
| Six-row cone, recurrence propagation and dilation family | Pass. **Refutation-failed**; the proof is for every admissible initial pair, not an extrapolation from the three computed examples. |
| Literal cylinder map, seed sign, telescoping and normalization | Pass. **Refutation-failed**; inverse branches and an infinite-series identity support the convention. |
| Signed ten-variable carrier, convergence, analytic gauge and absence of orbit singularities | Pass. **Refutation-failed**; matrix orientation, both valuation columns and gauge multiplication order are checked. |
| Functional linear independence | Pass. **Refutation-failed**; separated infinite monomial supports supply the argument. |
| Escape from every proper torus coset | Pass. **Refutation-failed**; both character cases are covered, including the case requiring the gap column and the second valuation. |
| Four displayed published-source hypotheses and formal/local restriction interface | Pass. Their checks survive. Satisfaction of those hypotheses does not establish the false general theorem's conclusion. |
| Printed general CZ05 Theorem 1, Lemma 3 and the first conclusion of Proposition 3 | Pass. **Refuted-as-stated** by the retained infinite scaling family, checked against the primary print. No statement about another edition or correction follows. |
| Direct invocation of that general theorem in frozen proof section 7 and the source interface | Pass. **Proof defective; statement unresolved** for the whole submitted proof package. A false universal source cannot supply its unqualified inference. |
| Reviewer's existing exact-unit arithmetic implication | Pass at its stated conditional scope: **refutation-failed conditional on its two explicit arithmetic assumptions**. Neither assumption's separate original proof was supplied or certified. |
| Value independence, seed transcendence, infinite binary support and exclusion of integer realization | Pass with the preceding qualification. No unconditional whole-L765 verification and no admissible L765 counterexample are supplied. |
| DIV*, TENDING and recurrent pd anchors | Pass. **Refutation-failed**; all-time divergence and eventually-every-pd depth are proved separately, with nonvacuous recurrence. |
| L577(E), L601 and broader consequences | Pass as comparisons and terminology. Their realized-orbit and equivalence theorems are not used. |

These rows are scopes within the single L765 review, not new claims or a batch
promotion order. The grade does not splice a later repair into the old proof.
The reviewer's conditional derivation was already in the frozen report and was
assessed as such.

## Complete assignment and report-contract table

“Met” below means the report meets the reporting and examination requirement,
including accurate reporting of a defect. It does not mean the mathematical
proof under review survived.

| Requirement | Grader's determination and basis |
| --- | --- |
| Eligible separate author, reviewer, preparer and grader roles | Met. Historical assignment, reported independence, separate frozen delivery and present fresh grading context distinguish all roles. Same model family does not identify the contexts. |
| Assignment item 1: refutation charge | Met. The launched commission expressly charged refutation. The report exhibits a successful attack on a load-bearing source and concrete failed attacks on the other scopes. |
| Item 2: exact claim, convention and dependency census | Met. Entire finite-cone statement and consequences were supplied. Reading the proof sites shows no project theorem premise; the two comparison interfaces were included and checked. |
| Item 3: neutral frozen extraction | Met. Statement, convention/scope, full proof, mathematical evidence, executable, source interface and comparison selections are present. Own standing, prior review text and author advocacy were excluded. Custody evidence and independent byte checks agree. The image-section mismatch is resolved explicitly in the isolation ruling. |
| Item 4: complete neutral standard | Met. The full verification standard and campaign adapter were supplied and read. No abbreviated checklist was substituted. |
| Item 5: preserved reasoning, code, inputs and delivery home | Met. The settled fifteen-file review includes three derivations, complete source witnesses, three keeper programs, inputs and seven exact subject selections. This handoff retains those bytes unchanged. |
| Item 6: dependency standing at verdict filing | Met. Reviewer reading at 06:28:23 UTC is retained. The present no-argument bounded helper reading at 12:06:16 UTC confirms the relevant interfaces and rows; consumption is analyzed below. |
| Item 7: independent computational route; second-cycle discipline | Met. Structurally different routes were required and supplied. This was one review cycle. No previous-cycle complementarity is claimed; no artificial second cycle is needed for this grade. |
| Opening subject block | Met. Role/model, independence, frozen time, original paths, exact selection, scope, convention and keeper locations are identifiable. The subject block links the complete restatement and rerun material. |
| Independence section and actual reading | Met, with the filed immaterial-exposure ruling. It discloses all four identified adjacent-page exposures, distinguishes runtime execution from source reading and records the unchanged subject. It does not purport to rule on its own eligibility. |
| (a) Restatement | Met. The universal finite cone, literal seed, place/field, linear rather than algebraic independence, normalization, full positional quantifiers and consequence limits are preserved. |
| (b) Canonical checklist | Met. All twenty required items have identifiable verdicts. The item-by-item grading table below checks their substance rather than counting headings. |
| (c) Up to three weakest-step rederivations | Met. Literal/positional, spectral/support/character, and source/arithmetic derivations cover the consequential inferences. The third retains its arithmetic assumptions. |
| (d) Strongest attack and exact witness | Met. The scaling family defeats the printed source hypotheses/conclusion combination for all indices; it is neither a numerical anomaly nor merely a missing citation. |
| (e) Consumed premises and standing | Met for this adverse report and its explicitly conditional subsidiary implication. No tier-0 project theorem is used. The defective general source is identified; the two replacement arithmetic inputs are assumed only in the subsidiary implication. This does not discharge the unconditional proof's debt. |
| Dependency order and absence of circular acceptance | Met. Elementary identities and spectral facts precede the height/character argument; the conditional arithmetic implication precedes seed consequences. No conclusion receives its premise's standing through mutual promotion. |
| Exact computational evidence | Met. Full and quick claimed counts, all three inputs, precision loss from \(2^{-N_0}\), horizons, and controls reproduce. Mathematical obligations remain active under optimization. |
| Structurally different reproduction | Met. Reverse affine composition, polynomial-ring exponent powering, interval maxima, fraction-free determinant, graph paths and polynomial gcd differ from the supplied driver in the stated bug classes. Shared conventions and finite horizons are acknowledged. |
| Required failing inputs | Met. Eleven named faults fail at their specific obligations; a paired positive quick run succeeds. A false shared-Checker obligation exits 1 under optimization. Purely mathematical source attacks need no manufactured program. |
| Source fidelity and published-input scope | Met. Decisive formulas agree with the journal print. The disclosed \(K[\![X]\!]\) extract correction is supported. Original CZ02 and Evertse/Nishioka proofs are absent and never represented as inspected. |
| Full words and correct verdict scope | Met. **Refuted-as-stated** applies to the general source statements; **proof defective; statement unresolved** to the whole L765 proof; fragment/conditional **refutation-failed** findings retain their scope. |
| All consequence sentences | Met. Binary support and non-realizability inherit the arithmetic qualification; DIV*, TENDING and recurrence have independent elementary arguments. No full-Collatz consequence is promoted. |
| Durable and portable reconstruction | Met within the declared scope. The standalone keeper and exact inputs are retained. Shared-runtime replay and its limitations are disclosed; the present handoff additionally preserves the supplied runtime and administrative custody privately. |
| Limits, attribution and no unsupported acceptance | Met. The report credits Plasma AI, identifies roles/model, separates receipts from mathematical reasoning, awards no tier and leaves the whole statement unresolved under this record. |

## Item-by-item canonical checklist grade

| Required mode | Grade and checked reason |
| --- | --- |
| Almost-all upgraded to all | Pass. Eventual arithmetic deletions stay eventual; the finite-subset choice explicitly takes an infinite subsequence. TENDING has its own eventual universal proof. |
| Induction presupposes termination | Pass. Recurrence positivity and cylinder compatibility induct on finite indices, without assuming Collatz termination. |
| Probabilistic or averaging heuristic as proof | Pass, inapplicable. No probability, average-case model or statistical inference is used. |
| Circular equivalent premise | Pass. Neither L527 nor the L601 equivalence enters the proof. The two arithmetic assumptions are stated, not established through the desired conclusion. |
| Exceptional sets dropped from density arguments | Pass, density mode inapplicable. The arithmetic argument separately accounts for finite exceptional tuples and finitely many subset choices. |
| Finite verification overreach | Pass. Prefix and finite-future computations have finite scope; positivity propagation, future maxima and asymptotics have mathematical arguments. |
| Relaxed-system convergence replaces actual objects | Pass. The objects are literal words and 2-adic seeds. The finite natural residues are not asserted to be one integer realizing the infinite word. |
| Model-class transport instead of entailment | Pass, inapplicable. No axiom-system or certificate-class extension is classified. |
| Infinite-family uniformity from finite instances | Pass. Constants depend on \(W,N\); homogeneity, not sampling, proves the dilation family. |
| Extrema in the claim's own units | Pass. The attained next-anchor score is computed in \(B_t=3a_t-2t\); \(5a\ge Q_j\) is inclusive. The control at block 0, time 2 detects replacement by \(4a\). |
| Consequence sentences | Pass. Every listed consequence is covered at its elementary or conditional arithmetic scope. |
| Hypotheses actually used by quantifiers | Pass. Positive integral initials, all six strict rows, rational characters, positive columns, fixed number field/place and pair-dependent constants are retained. The zero-gap boundary is explicitly excluded. |
| Composition inherits unproved premises | Pass as an adverse finding. The report identifies the false general source inference and does not use fragment survival or the conditional alternative as an unconditional repair. |
| Reproducibility notes are claims | Pass for the reported executions. The commissioned safe-launcher mapping reproduces the exact bodies and counts. The report expressly does not claim that the old unisolated shell spelling ran verbatim. Current-tooling ordinary-clone commands are documented with their runtime limitation. |
| Verifier quotations are claims | Pass. Prior acceptance/standing prose was outside the original neutral subject; the reviewer marked that case inapplicable. This grade checked the actual frozen report, keepers and full sent bodies. No current card characterization was supplied or endorsed. |
| Verdict words spelled in full | Pass. The three dispositions remain distinct in both review and grade. |
| Certified brackets and cap exhaustion | Pass. Floating brackets and periodic windows are inapplicable. The finite cutoff/window checks raise on failure; the early-tail control is rejected. |
| Harness leg has a failing input | Pass. The eleven specific rejected mutations and shared false obligation reproduce; an unrelated crash is not counted as a successful control. |
| Cache-reading gate | Pass. The relied-on programs recompute their data. The control runner reads freshly executed subprocess output. No cached result or repository gate is mathematical evidence. |
| Collatz-specific 2-adic conjugacy misuse | Pass. The affine branches establish prefix compatibility directly; transcendence excludes integer realization only with the same arithmetic qualification. |

The neighboring disciplines are also met: the three examples are not treated
as independent statistical samples, and every computational check is matched
to its finite coverage.

## Dependencies and depth at filing

The allowed live reading on 2026-10-20 at 12:06:16 UTC printed only the selected
L577/L601 interfaces and their exact standing rows. It used the supplied helper
without arguments through the safe launcher. The historical reviewer reading
at 06:28:23 UTC is independently retained. The relevant statement clauses agree
with the frozen comparison extracts.

| Interface | Live standing and depth | Actual use and ruling |
| --- | --- | --- |
| `wiki/theory/g1_tower/L577_anchor_clearance_reduction/_index.md` | Proved, tier 1; no stale mark in the returned metadata or exact row. Statement/interface depth only; proof not supplied. | Comparison with part (E). The frozen proof and review independently compute maxima, clearance and pd membership on the literal word. The positive-orbit maximum and recurrence theorem are not premises. |
| `wiki/theory/g1_tower/L601_tape_infinitude_form/_index.md` | Proved, tier 0; the returned Lean declaration name does not change that standing. Statement/interface depth only; proof not supplied. | TIF*/DIV* terminology and well-defined cylinder quantities only. The reviewed derivation proves compatibility and the finite-binary-support implication directly. The L527 equivalence and proposition are not premises. |

Deleting both citations leaves the displayed argument intact. No dependency on
the claims listed within those interfaces follows merely from reading their
names. No other project theorem or current standing was read or consumed.
There is no pending project premise requiring a prospective-tier alternative
for this grade.

The published arithmetic account is different. The frozen proof consumes the
printed general CZ05 Theorem 1, whose exact general formulation is refuted.
The review's separate conditional implication assumes (1) Lemma 2 on p.86,
identified there as the CZ02 Theorem 4 Subspace-Theorem consequence, and (2)
finiteness of projective solutions of a nondegenerate zero sum of a fixed
number of exact \(S\)-units over a fixed number field and fixed finite \(S\).
The second is identified through the Evertse input cited via Nishioka, p.91.
The source states the first input explicitly and describes the second use;
neither separate original proof is in this examination. The grade warrants the
report's conditional implication, not certification of those antecedents.

The supplied Section 2 restrictions and Section 3 proof were read to proof
depth and checked against the selected print. Ordinary Perron–Frobenius,
elementary height/product-formula and torus-character facts are used with
their hypotheses exposed. The additional source uniformity assertion invoking
Theorem 2 is not a consumed conclusion. No generic Mahler lifting theorem or
unrestricted \(\mathbb C_2\)-coefficient assertion is used.

## Isolation, reproducibility and completion limits

The independent ruling in [isolation.md](../assets/verification_2026_10_20/isolation.md) treats the four
disclosed adjacent-source exposures as outside the narrower section grant and
**immaterial under the neutral content test**, separately and cumulatively.
That ruling is based on the actual pixels, full five sent bodies, original
read set and comparison with permitted arguments. It does not adopt the
reviewer's non-use assertion as proof. The later empty subscription table and
empty outbox do not establish historical isolation.

The complete retained computational replay agrees with the report:
44 full author checks at 16,384 bits; 44 optimized quick author checks at
2,048 bits; 132 independent full checks; eleven optimized rejected faults and
a successful unmutated quick run; and the shared checker's deliberately false
obligation exiting 1. [Rerun directions](../assets/verification_2026_10_20/README.md) preserve the exact scope
and inputs. This grade adds mathematical scrutiny of the report rather than
claiming that replay alone proves the infinite assertions.

All commissioned conclusion scopes, contract items, source interfaces,
reproducibility claims and identified exposures have been examined. The useful
source refutations, elementary findings and conditional implication are retained.
There is no remaining mathematical leg required for this adverse contract
grade.

The limitations are substantive: the absent original arithmetic proofs remain
unexamined; no corrected general source or later version is certified; the
historical isolation evidence is not a complete operating-system file-read
trace; no current L765 card or later mathematical bytes were compared; and no
Lean fidelity, corpus standing change or public filing is performed. The
present launcher policy contains no Perron probe, historical author-replay
program or cold-import entry mentioned in generic commission wording. That
administrative mismatch was reported and did not authorize adding a source or
running an unlisted program.

**Final disposition: PASS, with the whole frozen proof-package verdict
“proof defective; statement unresolved.”** The grade neither refutes the
L765 finite-cone statement nor accepts it as proved.
