---
name: theory/g2_divergence/div/L581_supercritical_count_escape/evidence/verify/report
desc: |
  The retained lot-3 record of the pooled fresh-context verification of
  L581 at pin bfee10d3: restatement, checklist, weakest steps, strongest
  attack, dependency check and verdict (refuted-as-stated on the row
  whole, the main escape theorem surviving) reproduced verbatim from the
  report at commit 50226448, with source, shared-section pointers,
  historical-path note and attribution exactly as the report records it.
tags: []
sources: []
created: 2026-09-09T05:26:58Z
updated: 2026-09-09T05:26:58Z
---

# theory/g2_divergence/div/L581_supercritical_count_escape/evidence/verify/report

Retained lot 3 of the four-lot pooled fresh-context verification report
of the verify vehicle `main.collatz.g2p.verify_g2p_pool3` — the report
the card's roadmap cites, charged to refute L581 frozen at the pin below.
The lot's own sections — restatement, checklist, weakest steps,
strongest attack, dependency check, verdict — are reproduced below
verbatim; nothing in them has been edited. The in-place repairs the card
records answer this lot's defects; the repaired statement's own
independent re-verification has not run.

**Source.** Commit `50226448d37e831c855005480698a6a1ca3bf7a4` (subject line
"main.collatz.g2p.verify_g2p_pool3: iteration 46.4 (lot 4 verification filed
with baseline and two independent legs; all four lots complete)", 2026-07-30),
file `REPORT.md` at the root of the `main.collatz.g2p.verify_g2p_pool3` node
estate under the runtime root `.fractal/`, where it was a tracked runtime
record. Commit `c38df5acb4c6030d2f47bd8c6b657f8bbabbbcb2` (2026-09-04) removed
those records from the tree and ignored the path, and the report never had a
home in the corpus proper (theory, research, library), which is why it is
filed here. The original is 1291 lines, SHA-256
`d92ff49d51e31ab0b8a6d55fe1ec37f6182e3f25671105fbd40be97388d69cb6`. Its exact
bytes are preserved as the archive
`evidence/verify/assets/verify_g2p_pool3_REPORT_50226448.md.gz` beside the
readable copy `evidence/verify/assets/verify_g2p_pool3_REPORT_50226448.md`,
which differs from it by one disclosed bracket substitution; both sit under
[[theory/wall/wallb/d4_d5/L571_affine_collapse_repair/evidence/verify/_index|L571's
verification home, the first lot's claim, whose index records the provenance
and that substitution]]. The substitution touches only the shared
Independence and Harness index sections. The lot sections below are
byte-identical to lines 781–1035 of the original and of the readable copy.

**Shared sections.** The report's subject block (pinned commit, verification
order, per-lot frozen read sets), its `## Independence` section (lines
54–119: committed base with no merge, invariant merge-base at the pin,
`git archive` extraction with every target blob matched, no subscriptions,
empty inbox) and its `## Harness index` (lines 120–310: every preserved leg
with its rerun command and printed result) are shared by all four lots and
apply to this lot. They are retained in the preserved original and are not
repeated here. Harness items 8–11 are this lot's baseline and three
independent legs; they were not adopted into this tree and exist only in the
node estate at commit 50226448.

**Frozen subject.** Pin `bfee10d38d829b5326df0e757213070aea9bde8d`;
verification order L571, L584, L581, then the `rung_transfer_break` lead.
The Independence section records the frozen Git blobs of the card,
proof, main evidence and capped-stream leg as
`298c0515f66a5bfc34f00e0ce3a46c9d3a9af685`,
`2ebb1777ceebb72ce424238405c348fbad453d33`,
`1609b5e28ee412dd5791703c5b6728bc627bada1` and
`e3a33a4a6271a96bdb3715ae6cf7afbfe086ffdc`. The dependency check reads
lot 2 (L584) as a batch-internal premise of the row's corollary.
Frozen pages and code read for this lot, quoted verbatim from the subject
block:

- `math/g2_divergence/div/L581_supercritical_count_escape/_index.md`
  and `_proof.md`
- `math/g2_divergence/div/L581_supercritical_count_escape/evidence/`
  (the index and both Python legs)
- `math/g2_divergence/div/L325_divclose_equivalence_package/_index.md`
  and `_proof.md`
- `math/g2_divergence/div/L326_mod3_sieved_packing_cap/_index.md`
  and `_proof.md`
- `math/g2_divergence/z/L362_zk_fence_sentence/_index.md`
- `math/g2_divergence/z/L584_canonical_word_values_form_all_scale/_index.md`

**Historical paths.** Paths inside the report are kept verbatim and refer to
the tree at the pinned commit, not to the present layout: `math/<area>/…` is
now `collatz/theory/<area>/…` for claim rows and `collatz/research/…` for
leads; `harness/…` and `tmp/execute/…` name files of the node estate at
commit 50226448; `main.collatz.g2p:math/lemmas.md` is the parent branch's
ledger as read at filing time. No path has been repointed, so the audited
subject is unchanged.

**Attribution, as the report records it.** The report identifies the
reviewer only as the verification vehicle and branch
`main.collatz.g2p.verify_g2p_pool3`; its prose is first person and names no
person, model, or seat beyond that node name. It names no grader and contains
no grading section. Nothing is added here.

**Verdict of this lot.** **refuted-as-stated** on the row whole, with
the main cofinally-tame escape theorem surviving, as the verdict section
below states. No tier moves on this record.

## Lot 3 (L581) sections, verbatim (lines 781–1035 of the original)

## Lot 3 (L581) — restatement

For the positive shortcut map

\[
 T(x)=
 \begin{cases}
 (3x+1)/2,&x\ \text{odd},\\
 x/2,&x\ \text{even},
 \end{cases}
\]

fix a tail starting at shortcut time \(r\), write \(w_j=x_{r+j}\bmod2\),
\(O(N)=\#\{j<N:w_j=1\}\), and
\(A(N)=3^{O(N)}/2^N\). For a fixed width \(W\), the tame times are
\(T_W=\{N\ge1:A(N)\le2^W\}\). At an endpoint \(N\), L581 counts the earlier
odd times below its multiplier,

\[
 \nu(N)=\#\{j<N:w_j=1,\ A(j)<A(N)\},
 \qquad
 S(N)=\frac{A(N)}3
       \sum_{\substack{j<N\\w_j=1\\A(j)<A(N)}}\frac1{A(j)}.
\]

Its running candidate \(\Psi^{\rm sc}_{r,W}(M)\) is the maximum of \(S(N)\)
over \(N\le M\) in \(T_W\), with zero adjoined.

The main assertion is universal over positive, non-eventually-periodic
integral \(T\)-orbits: if \(T_W\) is infinite, then \(\nu\), hence \(S\), is
unbounded along \(T_{W+1}\), and
\(\Psi^{\rm sc}_{r,W+1}(M)\to\infty\). The increment \(W\mapsto W+1\) is
explicitly load-bearing in the positive-limit case and is not asserted
optimal. The claim says orbit divergence is used only through L326(iii);
all other steps are word or orbit arithmetic.

The additional corollary concerns the intercept-zero mechanical word

\[
 e(n)=\max\{j:3^j\le2^n\}=\lfloor n/\log_2 3\rfloor,\qquad
 w_n=e(n+1)-e(n).
\]

It says this word fires the same escape through record highs while its
multiplier ratio stays bounded, but no infinite positive integral orbit
realizes it: the effective prefix exclusion is assigned to L584 Theorem C
and the tail-level sentence to L362. No H2 cap, width optimality, \(3x-1\)
twin assertion, or advance of L528 is claimed.

## Lot 3 (L581) — checklist

| Audit-checklist item | Finding |
|---|---|
| 1. “Almost all” promoted to “all” | Pass. No density, genericity, or measure input occurs. |
| 2. Induction presupposes termination | Pass. There is no induction on stopping time; every selected time is finite and the recursive high/low selections use two explicitly cofinal sets. |
| 3. Probabilistic or averaging heuristic used as proof | Pass for the main theorem. The mechanical schedule is deterministic. Its finite B3 experiment does, however, overclaim an infinite conclusion under item 7. |
| 4. Circular use of a Collatz-equivalent statement | Pass. L326(iii) is a finite quantitative packing theorem on distinct odd values, not the desired escape statement. |
| 5. Exceptional sets silently dropped | Not applicable. There is no exceptional-set quantifier. |
| 6. Misuse of a \(2\)-adic conjugacy | Pass. The \(2\)-adic point \(1/5\) appears only in the separate capped-stream exhibit; it is not transported to a positive integral orbit. |
| 7. Finite verification presented as an infinite proof | **Fail.** Author B3 checks only \(N\le4096\), then labels \(S\) “unbounded.” No finite prefix can certify infinitely many future records. |
| 8. Convergence in a relaxed or averaged system substituted for orbit convergence | Pass. The main result is proved on one fixed integral orbit. The mechanical word is fenced as a word countermodel and separately subjected to realizability claims. |
| 9. Model-class transport asserted without entailment | Pass for the escape theorem. For the corollary, the word-to-orbit exclusion is not inferred from the word model; it is explicitly assigned to L584/L362 and is therefore judged under (e). |
| 10. Infinite-family uniformity inferred from finitely many instances | **Fail in the evidence contract.** Fourteen shifted records do not prove infinitely many records or an unbounded record mass. An elementary proof exists for the positive-time inventory, but it is absent from the frozen proof. |
| 11. Consequence sentences | **Fail.** “The mechanical word \(w\) ... through its record highs” omits the record index set, while the computation silently replaces \(w\) by a shift; the effective nonrealizability sentence also consumes the failed batch predecessor L584. |
| 12. Sequence quantifier and inventory bounds | **Fail.** With the ordinary inventory beginning at the defined value \(A(0)=1\), the stated unshifted word has no later all-time record. Excluding \(N=0\), or shifting to the first `11`, gives different inventories and neither choice is stated. |
| 13. Reproducibility notes agree with the executable | **Fail.** The evidence advertises “Exact int/Fraction arithmetic,” but `main.py` converts every record mass to `float` and uses those floats in the B3 predicate. It also tests a phase not named on the card. |
| 14. Verdict words are written in full | Pass in the verdict section below. |
| 15. Certified brackets fail loudly | Pass in the surviving interface. Independent leg B replaces the exponential approximation by an exact rational lower certificate and verifies the ninth-powered inequalities. |
| 16. Every evidence leg has a named input that makes it fail | **Fail for author B3.** It is hard-coded to one 4096-letter schedule and has no control capable of falsifying its infinite-record inference. Each independent verifier leg does print a named failing witness or mutation. |

Adjacent evidence-contract checks also fail in two places. First, the proof's
strict inequality \(S(N)>\nu(N)/3\) has an empty-sum counterexample. Second,
the executable's shifted finite schedule is not the corollary's unshifted
infinite sequence. The route/door material was not used to repair either
target clause.

## Lot 3 (L581) — weakest steps

The main escape mechanism survives after one local inequality repair.

1. Let
   \(J=\{j:w_j=1,\ A(j)\le2^W\}=\{j_1<j_2<\cdots\}\) and
   \(a_i=A(j_i)\). A positive integer orbit has infinitely many odd steps:
   an eventually all-even positive tail would be an infinite strictly
   decreasing chain under division by two. From any tame time, all steps up
   to the next odd time halve \(A\), so that odd time is also tame. Thus
   infinite \(T_W\) implies infinite \(J\).
2. The crossing lemma is exact. If \(A(N_1)>2^{W+1}\) and
   \(A(N_2)\le2^W\), take the last \(t<N_2\) with
   \(A(t)>2^{W+1}\). An odd step would multiply by \(3/2\) and remain above
   the upper boundary. Hence \(w_t=0\) and
   \(2^W<A(t+1)\le2^{W+1}\).
3. The bounded positive sequence \(a_i\) has three exhaustive behaviors.
   If it does not converge, endpoints above a fixed \(c_2\) count
   arbitrarily many earlier values below a fixed \(c_1<c_2\). If
   \(a_i\to L>0\), use \(N_i=j_i+1\):
   \(A(N_i)=\tfrac32a_i\le2^{W+1}\), and with
   \(\varepsilon=L/10\),
   \(\tfrac32(L-\varepsilon)>L+\varepsilon\); hence every sufficiently late
   \(N_i\) counts an increasing tail of \(J\). If \(a_i\to0\) and
   \(T_{W+1}\setminus T_W\) is infinite, every sufficiently late endpoint
   in that band counts all earlier \(J\)-points.
4. In the remaining null-limit subcase, non-eventual periodicity makes all
   orbit values distinct. L326(iii), applied after the first odd point,
   gives

   \[
   R_{j_p}\ge
   \frac{3p-5}
        {x_0(10/9)e^{1/3}(3p-2)^{1/9}}\longrightarrow\infty .
   \]

   L325(c)'s two exact factorizations give
   \(A_{t_0}(dt_{j_p})=R_{j_p}\). Rebasing to the original tail multiplies
   by one fixed positive factor, so \(A_r\) has cofinally high values.
   Cofinal \(T_W\) then supplies disjoint high-to-low intervals; the crossing
   lemma puts a distinct point of \(T_{W+1}\setminus T_W\) in each,
   contradicting that this band was finite. This is the sole use of the
   divergent-orbit input.

For each counted term, strictness of \(A(j)<A(N)\) gives
\(A(N)/(3A(j))>1/3\). Therefore the correct universal inequality is

\[
 S(N)\ge\frac{\nu(N)}3,
\]

with strict inequality when \(\nu(N)>0\). This is sufficient: unbounded
\(\nu\) implies unbounded \(S\), and the monotone running maximum then makes
\(\Psi^{\rm sc}_{r,W+1}(M)\to\infty\).

The mechanical clause also has a short *repair under an explicitly
positive-time record inventory*. Put \(\beta=1/\log_2 3\). For \(N>0\),

\[
 A(N)=\frac{3^{\lfloor N\beta\rfloor}}{2^N}
     =3^{-\{N\beta\}}\in(1/3,1).
\]

Irrational rotation gives infinitely many new minima of \(\{N\beta\}\)
among \(N\ge1\), hence infinitely many positive-time record highs of \(A\).
At each such record every earlier odd \(j\) is supercritical, and their
number is \(\lfloor N\beta\rfloor\to\infty\); the ratio is \(<3\).
This proves a nearby precise sentence, but it does not choose that inventory
for the frozen statement or make the shifted finite author computation an
exact reproduction of it.

## Lot 3 (L581) — strongest attack

The strongest direct attack is the record-inventory/phase split, reproduced
by `harness/lot3_l581/leg_c_mechanical.py`.

For the card's exact word, \(A(0)=1\), whereas irrationality of \(\beta\)
gives

\[
 A(N)=3^{-\{N\beta\}}<1\qquad(N\ge1).
\]

Thus, if “record highs” has its ordinary all-time meaning for the already
defined sequence \(A(0),A(1),\ldots\), there are no positive record times at
all, so the claimed record-high carrier is false. If records are instead
taken only over \(N\ge1\), the nearby assertion is true by the derivation
above—but that bound is missing from the card and proof. The frozen
executable makes a third choice: it finds the first consecutive `11`, which
is at shift \(3\), replaces the word by that shift, and initializes
`best = 0`. The independent leg analyzed all three interpretations through
16,384 letters and printed the divergence between them.

The same author leg then converts the exact `Fraction` masses to floats and
accepts “unbounded” when a finite list has at least ten entries, its last
value is ten times the fifth, and exceeds 30. It printed 14 records only.
Those predicates neither quantify over later records nor admit a mutation
that could make the infinite assertion fail. Hence the advertised
exact-arithmetic and infinite-coverage descriptions are both false even
though the displayed finite values happen to be correct.

Independent leg A gives a second, smaller exact falsifier. On the all-zero
length-15 cylinder, whose least positive realization is \(x=2^{15}\), at
\(N=1\)

\[
 \nu(1)=S(1)=0,
\]

contradicting the proof's unqualified \(S>\nu/3\). Its corrected
\(\ge\)-form and strict positive-count form survived all 32,768 cylinders.
The same leg demonstrated that the \(W+1\) width cannot simply be deleted:
for the word beginning `1` at \(W=0\), \(A(0)=1\) but
\(A(1)=3/2>1\).

These attacks do **not** produce a counterexample to the main escape theorem.
The complete three-case proof, the factor-two crossing, L325's clock
factorization, and L326's growing-ratio interface survived the disjoint
exact-arithmetic reproductions.

## Lot 3 (L581) — dependency check

Immediately before filing, the parent tip was
`409cdd536f2e4fb1105a7bfa19ef411c499330e0`. The sanctioned read

```sh
git show main.collatz.g2p:math/lemmas.md
```

gave:

```text
id=L325 status=proved tier=1
id=L326 status=proved tier=1
id=L362 status=proved tier=1
id=L584 status=proved tier=0
```

No row carried a stale marker.

- L325(c) is used exactly for the odd-clock equality
  \(A(dt_p)=R_p\), and its positive-orbit/pairwise-distinct hypotheses are
  satisfied. It passes (e) at tier 1.
- L326(iii) is used only in the null-limit case after non-periodicity has
  supplied pairwise-distinct values. Its lower bound tends to infinity and
  passes (e) at tier 1.
- L362 supplies the tail-level nonrealizability sentence and passes (e) at
  tier 1.
- L584 was tier 0 at the freeze and is batch-internal. The verify contract
  says such a citation satisfies (e) only if the cited claim itself passes
  this report. Lot 2 did not pass as a row whole. On the mandatory
  row-as-unit reading, L581's effective corollary therefore fails (e)
  outright.

The dual clause-local reading is materially different and is also filed.
Lot 2's attacks did not refute Theorem C's fixed-phase cell inequality or
its \(B_{\rm safe}\ge h'-2\) growth; Lot-3 leg C recomputed
\(B_{\rm safe}=8,68,491,24738\) at four rungs. Under that narrower reading,
a fixed realizer of \(W\) would, after one step, realize the excluded block
\(W(1),\ldots,W(N)\), so the effective prefix argument survives. L362
independently supplies the weaker tail conclusion. This clause-local survival
cannot cure the contract's batch rule, and the main escape theorem itself
does not consume L584 at all.

## Lot 3 (L581) — verdict

**refuted-as-stated**

The row whole fails the mandatory batch dependency check because its effective
corollary consumes L584 and Lot 2 did not pass as a row. Independently, its
record-high sentence omits a load-bearing inventory while the evidence changes
the phase, and its evidence falsely describes a finite float-based growth test
as an exact unboundedness verification. The proof also contains the real but
repairable empty-sum error \(S>\nu/3\).

The narrower main theorem—cofinal \(W\)-tameness plus non-periodicity forces
\(\nu\), \(S\), and the running candidate to escape one width up—survived.
This verdict is not a counterexample to that theorem or to the clause-local
core of L584 Theorem C.
