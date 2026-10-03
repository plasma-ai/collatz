---
name: theory/g2_divergence/z/L583_canonical_word_values_form_all_scale/evidence/verify/report
desc: |
  The retained subject-2 record of the batch fresh-context verification as
  of 2026-07-30T08:55:26Z, whose subject was the L584 card that L583
  remints: restatement, checklist, weakest steps, strongest attack,
  dependency check and verdict (refuted-as-stated on three named defects,
  the core surviving) reproduced verbatim from the report filed on
  2026-07-30T15:04:16Z, with source, shared-section pointers,
  historical-path note and attribution exactly as the report records it.
tags: []
sources: []
created: 2026-09-09T05:26:58Z
updated: 2026-09-09T05:26:58Z
---

# theory/g2_divergence/z/L583_canonical_word_values_form_all_scale/evidence/verify/report

***

Retained subject 2 of the four-claim batch fresh-context verification report
of the independent verifier, filed on 2026-07-30T15:04:16Z. Its
subject was the L584 card frozen at the pin below — the minted statement
whose surviving core this row (L583) remints, as the card's
remint-provenance section records; the card's roadmap cites this subject for
the three named defects and the in-place repairs. The subject's own sections
— restatement, checklist, weakest steps, strongest attack, dependency
check, verdict — are reproduced below with two substitutions: the
dependency check's ledger read command names the parent revision in place
of the branch that held it, and the original's batch position word is
written `subject`. The later independent cycle on the repaired
statement (pinned on 2026-07-31) is a different report, recorded in the
README beside this page.

**Source.** The report of record `REPORT.md` in the verification vehicle's
runtime directory as it stood on 2026-07-30T15:04:16Z. That directory was
removed from the tree and ignored on 2026-09-05, and the report never had a
home in the corpus proper (theory, research, library), which is why it is
filed here. The original is 1291 lines. Its readable copy,
`evidence/verify/assets/original_report.md`, sits under
[[theory/wall/wallb/d4_d5/L571_affine_collapse_repair/evidence/verify/_index|L571's
verification home, the first subject's claim, whose index records the source
path and revision and lists the copy's substitutions]]. The subject sections
below are lines 502–779 of the original, with two substitutions: the
dependency check's ledger read command, which the original wrote against
the parent branch, is written here against that branch's tip at filing
time, the ledger as it stood on 2026-07-30T12:13:25Z (the readable copy names
the same tip); and the original's batch vocabulary is written in the corpus's
terms — a lot is a subject, in the section headings and the running text.

**Shared sections.** The report's subject block (pinned commit, verification
order, per-subject frozen read sets), its `## Independence` section (lines
54–119: committed base with no merge, invariant merge-base at the pin,
`git archive` extraction with every target blob matched, no subscriptions,
empty inbox) and its `## Harness index` (lines 120–310: every preserved leg
with its rerun command and printed result) are shared by all four subjects and
apply to this subject. They are retained in the preserved original and are not
repeated here. Harness items 4–7 are this subject's baseline and three
independent legs; they were not adopted into this tree and are not retained
(they sat beside the report in the tree of 2026-07-30T15:04:16Z).

**Frozen subject.** The paths the report names as they stood on
2026-07-30T08:55:26Z; verification order L571, L584, L581, then the
`rung_transfer_break` lead. The Independence section records the L584 card's
object id at the pin and that its nine target files' digests were preserved
at extraction. Frozen pages and code read for this subject, quoted verbatim
from the subject block:

- `math/g2_divergence/z/L584_canonical_word_values_form_all_scale/_index.md`
- `collatz/theory/g2_divergence/z/L583_canonical_word_values_form_all_scale/evidence/`
  (the index, all four Python legs, driver, and committed output)
- `math/wall/wallb/d1/L261_cf_ladder/_index.md` and `_proof.md`
- `math/g2_divergence/z/L363_rotation_constant_budget/_index.md` and
  `_proof.md`
- `math/g2_divergence/z/L346_balanced_word_kill/_index.md`, `_proof.md`,
  and `lemma_package.md`
- `math/wall/strips/L320_pinch_width_classification/_index.md` and
  `_proof.md`
- `math/g2_divergence/z/L362_zk_fence_sentence/_index.md` and `_proof.md`
- `math/g2_divergence/z/L441_cf_lock_partial_closing_theorem/_index.md`
  and `_proof.md`

**Historical paths.** Paths inside the report are kept verbatim and refer to
the tree at the pinned commit, not to the present layout: `math/<area>/…` is
now `collatz/theory/<area>/…` for claim rows and `collatz/research/…` for
leads; `harness/…` and `tmp/execute/…` name files beside the report in the
tree of 2026-07-30T15:04:16Z; `math/lemmas.md` as it stood on
2026-07-30T12:13:25Z is the parent branch's ledger as read at filing time,
the one line written against a dated tree rather than kept verbatim. The
audited subject is unchanged.

**Attribution, as the report records it.** The report identifies the
reviewer only by the verification vehicle's branch name (written
`<verifier>` in the readable copy); its prose is first person and names
no person or model beyond that name. It names no grader and contains no grading section. Nothing is added
here.

**Verdict of this subject.** **refuted-as-stated** on three independent
defects, with the fixed-phase plateau, D+ sandwich, Theorem-C inequality,
recurrence-based core of Theorem U, carry bound and U-prime pigeonhole
surviving, as the verdict section below states. No tier moves on this
record.

## Subject 2 (L584) sections (lines 502–779 of the original)

## Subject 2 (L584) — restatement

For the positive shortcut Collatz map
\[
T(x)=\begin{cases}(3x+1)/2&x\ \text{odd},\\x/2&x\ \text{even},\end{cases}
\]
put \(\alpha=\log_2 3\), \(\beta=1/\alpha\), and let \(W\) be the
intercept-zero lower mechanical word of slope \(\beta\). At a supercritical
continued-fraction convergent \(h/q<\alpha\), let \(h'/q'\) and \(h''/q''\)
be the next two convergents, let \(C\) be the aligned length-\(h\) rational
mid-cell word, and set
\[
 D=3^q-2^h,\qquad N=h+h'-2,\qquad
 \Lambda=N+h''+h'-1.
\]

Lemma P claims, for every such rung, exact agreement
\(W(n)=C(n\bmod h)\) on \(1\le n\le N\), with defects at the two adjacent
endpoints, and further claims the exact minimum Hamming defects over all
\(h\) phases. Lemma D+ places \(D\) strictly between
\((\ln 2/2)2^h/q'\) and \(2^h/q'\).

For \(h'\ge8\), Theorem C defines
\[
 M=q'(2^{h'-2}-2q),\qquad
 B_{\rm safe}=\lfloor\log_2(M-1)\rfloor
\]
and claims that \(D2^B+c_{\max}<2^N\) for every
\(0\le B\le B_{\rm safe}\). L261 Theorem A at zero defects then excludes a
positive integral orbit realization of the shifted plateau at that value
scale. Theorem U combines this with the Sturmian recurrence function:
every length-\(\Lambda\) factor at every intercept contains the length-\(N\)
plateau, so no such positive orbit window can have all its values at most
\(2^B\). Its entering-value variant uses
\(x_t\le3x_0+t+1\). Corollary U-prime says \(d\) Hamming defects require
length at least \((d+1)\Lambda\), because one of at most \(d+1\) clean runs
then has length at least \(\Lambda\).

The all-scale conclusion uses the values form, not an intercept timing
hypothesis; the old residuals (R-a) and (R-b) are said to be dissolved, not
proved. The claimed new content is finite-window, per-rung, effective
exclusion, not L362's already known tail sentence. The row expressly does
not handle band-wide excursions, bound deviation cost, compose an excursion
count, or prove L528. The word arithmetic is sign-blind, but the kill is not:
the \(+1\) sign enters at L261's positive affine floor, and no \(3x-1\)
analogue is claimed.

## Subject 2 (L584) — checklist

| Audit mode | Verdict |
|---|---|
| “Almost all” upgraded to “all” | Not triggered. The factor-set and recurrence statements are deterministic and quantify every intercept; no measure-one premise is used. |
| Induction presupposes termination | Not triggered. Continued-fraction recurrences and the U-prime run decomposition are finite at each rung and assume no orbit termination. |
| Probabilistic/averaging heuristic as proof | Not triggered in the core chain. The random-orbit statistics in the scope paragraph are explicitly only measured context and do not carry the exclusion. |
| Circular use of a Collatz-equivalent statement | Not triggered in Theorems C/U. L261 is a finite parity-window floor, not convergence. The separate tier failure below is a dependency-warrant failure, not a hidden use of Collatz. |
| Exceptional sets dropped | Not applicable. No exceptional-set or density conclusion occurs. |
| 2-adic conjugacy misuse | Not triggered. The proof invokes L261 only for actual positive integral windows. The 2-adic constructions in evidence are probes, not promoted orbit existence; the minus-sign and ghost cases are fenced out. |
| Finite verification overreach | **Failed.** The exact all-phase endpoint assertion in Lemma P is universal over every supercritical rung, but the card supplies no phase/Hamming translation proof. The cited initial-power theorem does not state that translation, and the primary evidence checks only seven rungs. |
| Relaxed/averaged convergence substituted for the orbit | Not triggered. The contradiction is applied to the actual affine evolution on a finite integral window. |
| Model-class transport instead of entailment | Not triggered in the sign discussion: the row explicitly refuses to transport the \(+1\) floor to the twin. The L320 band-narrow identification is instead adjudicated as a dependency below. |
| Infinite-family uniformity from finite instances | **Failed for two ancillary clauses.** Seven phase sweeps do not prove the exact all-rung phase minima. Also, “the least serving rung has \(h'\sim b\)” is not derived from unbounded successors and would require control of overshoot across partial-quotient jumps; no such CF-growth input is carried. |
| Consequence sentences as separate surfaces | **Failed.** The claimed \(\Lambda/N\) window price lists \(\Lambda+N\), not \(\Lambda\), at all three examples. The band-narrow closure also consumes tier-0 L320(c). Both are claim surfaces even though the central U implication survives its bounded attacks. |
| Sequence quantifier missing an inventory bound | Not triggered in the theorem clauses. Rungs, factors, \(B\), \(d\), and window lengths are quantified explicitly. The informal least-serving asymptotic fails for lack of proof, not for a missing orbit inventory. |
| Reproducibility notes as claims | The frozen driver was rerun from re-extracted bytes and printed all four named legs passing. But its intercept leg checks occurrence start \(s\le\Lambda\), hence asks for \(\Lambda+N\) letters; it does not test the theorem's length-\(\Lambda\) containment. The machine-cap description therefore overstates that leg's coverage. |
| Verdict words abbreviated | Not triggered in this report. |
| Certified-bracket cap artifact | Not triggered. The author Decimal leg checks two exact convergent brackets and a \(10^{-60}\) guard; the independent complete-language leg uses no Decimal arithmetic. No capped routine returns an uncertified endpoint. |
| Harness leg with no failing input | **Triggered for the author occurrence leg as a test of Theorem U's exact length.** Moving a target start into \((\Lambda-N,\Lambda]\) still passes its assertion although the occurrence is not contained in a length-\(\Lambda\) window. The independent leg instead fails on an explicit length-\(N\) avoiding factor. |

Adjacent-discipline checks:

- **Merged-orbit deduplication:** not applicable; no ensemble significance
  claim carries mathematical load.
- **Evidence tests its own clauses:** failed on the universal all-phase
  translation, the exact length-\(\Lambda\) occurrence boundary, the
  least-serving asymptotic, and the L320-dependent band-narrow consequence.
  The independent complete-factor leg repairs only the bounded occurrence
  coverage; it cannot turn those missing universal arguments into proof.

## Subject 2 (L584) — weakest steps

**1. Lemma P's fixed phase is elementary; its all-phase endpoint is not
proved on the card.** Write
\(\varepsilon=q/h-\beta\). Consecutive-convergent bracketing gives
\[
 0<\varepsilon<\frac1{hh'}.
\]
With \(f_n=\lfloor n\beta\rfloor\) and
\(g_n=\lfloor nq/h-1/(2h)\rfloor\), compare the fractional residue
\((nq\bmod h)/h\) with \(n\varepsilon\). For
\(1\le n<h+h'\), residues at least \(2/h\) are safe because
\(n\varepsilon<1/h+1/h'<2/h\). Residue \(1/h\) occurs only at integers
congruent to \(h'\pmod h\), whose largest representative below \(h+h'\)
is \(h'\); there \(h'\varepsilon<1/h\). Multiples of \(h\) are also safe.
Thus \(f_n=g_n\) through \(n=h+h'-1\), which proves the displayed fixed-phase
agreement and the initial defect; the \(h=1\) toy rung is checked directly.

The next mediant remains on the \(q/h\) side of \(\beta\), so at
\(n=h+h'\) the residue \(1/h\) is crossed and the next defect occurs.
This proves the fixed-phase portion needed by C. It does **not** prove that
the minimum over every other rotation is exactly \(2\) at the next prefix
endpoint. Berthé--Holton--Zamboni, Proposition 3.3 and section 4.2, gives
the characteristic word's initial-power length
\(q_k+q_{k+1}-2\), but the frozen card contains no argument translating
that result to the four exact all-phase Hamming minima. The seven exhaustive
sweeps and the independent five-rung sweep are evidence, not a universal
proof.

**2. Lemma D+ and Theorem C survive exact re-derivation.** Put
\(\delta=\alpha-h/q\) and \(t=q\delta\). Then
\[
 D=2^h(2^t-1),\qquad
 \frac1{q+q'}<t<\frac1{q'}.
\]
Since \(q<q'\) and
\((\ln 2)t<2^t-1<t\), the strict D+ sandwich follows. For
\(2^B\le M-1\),
\[
\begin{aligned}
D2^B
&<\frac{2^h}{q'}(M-1)\\
&=2^N-2q\,2^h-\frac{2^h}{q'}.
\end{aligned}
\]
L363 supplies
\(c_{\max}<q3^q<q2^{h+1}=2q\,2^h\), leaving strict positive slack.
For \(h'\ge8\), \(h'/q'<2\) gives \(q'\ge5\), while \(q<h'\);
substitution in
\[
M-1-2^{h'-2}=(q'-1)2^{h'-2}-2qq'-1
\]
and \(q\le h'-1\) give the lower bound
\(4\cdot2^{h'-2}-10h'+9>0\) for \(h'\ge8\). Thus \(M>1\) and
\(M-1\ge2^{h'-2}\), hence
\(B_{\rm safe}\ge h'-2\). L261 Theorem A with \(d=0,L=N,X=2^B\)
would require \(2^N\le D2^B+c_{\max}\), exactly the contradiction used.

**3. Theorem U's recurrence and carry bounds survive, but two quantitative
glosses do not.** The denominators of the convergents of \(\beta\) are the
numerators \(h,h',h''\). Since \(h'\le N<h''\), the classical Sturmian
recurrence formula is
\[
 R_\beta(N)=N-1+h''+h'=\Lambda.
\]
Thus every length-\(\Lambda\) factor contains the shifted plateau; no extra
\(N\) letters are needed. For a carry born at a one in position \(j<t\),
1-balance applied to the length-\((t-j)\) block beginning with that one gives
\[
 \#\{\text{ones after }j\}
 \le \lceil(t-j)\beta\rceil-1
 =\lfloor(t-j)\beta\rfloor.
\]
Consequently its normalized contribution is at most
\(3^{\lfloor(t-j)\beta\rfloor}2^{j-t}\le1\). Together with
\(3^{k(t)}\le3\,2^t\), this proves \(x_t\le3x_0+t+1\); the initially
suspect carry sentence is sound.

Deleting \(d\) defects leaves at most \(d+1\) runs and \(L-d\) clean
letters. If \(L\ge(d+1)\Lambda\), then
\((L-d)/(d+1)>\Lambda-1\), so one run has integral length at least
\(\Lambda\). Finally, \(h''=a_{k+2}h'+h\) gives exactly
\[
\Lambda=(2+a_{k+2})h'+2h-3.
\]
These formulas do not imply that the *least* rung serving an arbitrary
intermediate \(b\) has \(h'\sim b\) without an overshoot bound.

## Subject 2 (L584) — strongest attack

The first attack targeted the carry estimate, the plan's likeliest local
failure. Complete factor languages through length 24 supplied 3274 individual
carry terms; none exceeded one after normalization, and the block argument
above explains why. The attack failed.

The next attack replaced the author's six sampled intercepts with complete
factor languages. Exact power-race generation found all \(36\), \(231\), and
\(2106\) factors of lengths \(35\), \(230\), and \(2105\). Every factor
contained the plateau within its \(\Lambda\) letters. Backward parity solving
then found least positive realizers of bit lengths \(9,81,564,25777\) at four
rungs, always above the corresponding \(B_{\rm safe}=8,68,491,24738\).
Stern--Brocot discovery, certified rational bounds for \(\ln 2\), and exact
integer ceiling tests likewise found no counterexample to D+ or C through the
declared caps.

That complete-language attack exposed a real statement error. Direct
substitution into the card's own definitions gives

| rung | \(N\) | \(\Lambda=N+h''+h'-1\) | stated “window” |
|---|---:|---:|---:|
| \((19,12)\) | 82 | 230 | \(312=230+82\) |
| \((84,53)\) | 567 | 2105 | \(2672=2105+567\) |
| \((1054,665)\) | 25779 | 101013 | \(126792=101013+25779\) |

The sentence says the length price is the factor \(\Lambda/N\), and U and
U-prime both quantify windows of length \(\Lambda\), but every displayed
numerator is \(\Lambda+N\). This is not rounding or convention. The frozen
`intercept_uniform.py` explains the error: it checks only that an occurrence
*starts* by position \(\Lambda\), then reports `occ_bound + N`; the recurrence
function instead says the occurrence is already *contained* in
\(\Lambda\) letters. Leg C prints all three identities.

A literature attack found an independent proof gap. The cited
[initial-powers paper](https://www.impan.pl/shop/en/publication/transaction/download/product/82056)
does supply the characteristic initial-power numerator in section 4.2, but
does not state L584's exact minimum-Hamming-\(2\) result over all rational
mid-cell phases. The card says that translation is “proved here,” yet gives
no translation argument and has no proof page. Finite sweeps cannot close
that universal clause.

Concrete falsifiers and coverage tests:

| Leg | Input or mutation |
|---|---|
| Author plateau / verifier A | Change the mid-cell numerator offset from \(-1\) to \(+1\); already \(C(0)\) changes and the endpoint tuple fails. |
| Author ceiling / verifier B | At \((3,2)\), raise the guaranteed ceiling from \(8\) to \(9\); \(D2^9+c_{\max}<2^9\) is false. |
| Author intercept | Place the first target start in \((\Lambda-N,\Lambda]\): its assertion still passes although a length-\(\Lambda\) container does not contain the target. |
| Verifier complete-language leg | Replace \(\Lambda\) by \(N=9\); the printed factor `000100010100010100` avoids the plateau. |
| U-prime pigeonhole | Lower \(L=(d+1)\Lambda\) by one and distribute defects evenly; every clean run can have length at most \(\Lambda-1\). |

Thus the central per-rung exclusion survived the strongest finite and
algebraic attacks, but the statement whole did not.

## Subject 2 (L584) — dependency check

At filing time the parent branch was the tree as it stood on
2026-07-30T12:13:25Z. A fresh sanctioned read

```sh
git show <the tree as it stood on 2026-07-30T12:13:25Z>:math/lemmas.md
```

parsed on unescaped table separators as follows:

```text
id=L261 area=wall          status=proved tier=2 lean=Collatz.L261.claim
id=L320 area=wall          status=proved tier=0
id=L346 area=g2_divergence status=proved tier=0
id=L362 area=g2_divergence status=proved tier=1
id=L363 area=g2_divergence status=proved tier=1
id=L441 area=g2_divergence status=proved tier=1
id=L584 area=g2_divergence status=proved tier=0
```

No row carries `standing: stale`.

- L261 Theorem A is the kill carrier and passes (e) at tier 2.
- L363's rotation-constant bound passes at tier 1.
- L441 and L362 are comparison/scope rows, both tier 1.
- The card says its recurrence input is already imported in L346's lemma
  package and invokes L346 Theorem J3. Under the literal reading that L346
  carries this premise, (e) fails because L346 is tier 0 and is omitted from
  `depends_on`. Under the alternative reading, the card restates the complete
  classical Morse--Hedlund recurrence theorem and L346 merely identifies an
  earlier use; the primary recurrence formula
  \(R_\beta(n)=n-1+q_k+q_{k-1}\) then carries the occurrence step directly and
  L346 is not load-bearing. Both readings are filed as required.
- There is no ambiguity for the scope consequence “band-narrow =
  mechanical by L320(c).” That identification is the sole entailment turning
  U's mechanical-factor kill into the asserted band-narrow door closure.
  L320 is tier 0, is omitted from `depends_on`, and therefore fails (e) for
  the statement whole. Calling it a “plain-text pin” does not make its
  unverified mathematical content definitional.

The external recurrence formula was checked against
[Berthé--Cesaratto--Rotondo--Vallée--Viola, Proposition 2](https://www.irif.fr/~berthe/Articles/mfcs.pdf):
for \(h'\le N<h''\) it gives \(R_\beta(N)=\Lambda\). That check repairs no
corpus-tier failure in the separate L320 consequence.

## Subject 2 (L584) — verdict

**refuted-as-stated**

Three independent defects suffice: the displayed window-price consequence is
arithmetically false, the universal exact all-phase endpoint translation is
asserted without a proof that its cited theorem supplies, and the band-narrow
closure consumes tier-0 L320(c). The fixed-phase plateau, D+ sandwich,
Theorem-C inequality, recurrence-based core of Theorem U, carry bound, and
U-prime pigeonhole nevertheless survived the independent attacks above. This
verdict does not claim a counterexample to that narrower core.
