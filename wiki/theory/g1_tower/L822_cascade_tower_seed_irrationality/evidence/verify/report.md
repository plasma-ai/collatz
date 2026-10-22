---
name: theory/g1_tower/L822_cascade_tower_seed_irrationality/evidence/verify/report
desc: |
  Whole-conclusion independent review of L822, preserving exact scope and qualifications.
tags: []
sources: []
created: 2026-10-20T17:07:55Z
updated: 2026-10-20T17:44:40Z
---

Package-relative code paths in this historical record resolve under `../assets/verification_2026_10_20/review/`; its Markdown links below have been relocated mechanically.

---
desc: "Adversarial review of the literal cascade seed irrationality and its orbit consequence"
---

# theory/g1_tower/L822_cascade_tower_seed_irrationality/evidence/verify/report

## Subject and disposition

**Mathematical verdict: refutation-failed.** The frozen proof survives the
attacks below, with Corvaja–Zannier (2002), Theorem 4 as its explicit
published arithmetic input. The conclusion examined is irrationality of
the specified seed and the stated exclusion of nonnegative integer
shortcut orbits. This report awards no tier.

**Independence qualification.** A source-boundary diagnostic displayed a
few isolated tokens outside the permitted print regions, including an
unintended occurrence of “Laurent” below the authorized stopping point on
printed page 320. The exact exposure is disclosed below. A separate grader
must rule on its materiality before accepting this examination as an
independent warrant; this report does not make that ruling.

The reviewer is the independent adversarial reviewer, GPT-6 Astra, in a
fresh context separate from authorship and collaboration on the subject.
The examination date is 2026-10-20 UTC. The supplied subject was frozen on
2026-10-20 at 10:24:14 UTC. The following source paths identify that frozen
subject, not permission to inspect their current versions:

- `wiki/theory/g1_tower/L822_cascade_tower_seed_irrationality/_index.md`,
  statement lines 11–23 and scope lines 65–68;
- `wiki/theory/g1_tower/L822_cascade_tower_seed_irrationality/_proof.md`,
  the supplied mathematical spans, including all five proof sections;
- the same claim's `evidence/_index.md`, supplied lines 21–43, and
  complete `evidence/main.py`.

The exact examined extracts and the author program are retained under
`assets/subject/`. Independent reasoning is in this report and
`source_check.md`. The finite harness control is
`checks/harness_control.py`; its exact frozen import closure is retained
under `assets/runtime/`. `RERUN.md` gives commands, expected outcomes,
environment inputs, and the mechanical path mapping.

Project mathematical results and checks are credited to Plasma AI.

## Independence and reading depth

The mathematical read set was the commissioned extraction, its specifically
permitted source sections, and the two supplied L823 contextual extracts.
The complete L822 statement, proof, evidence description, and program were
read. The exact-unit source formulation and bibliography were read. The
primary text and print were checked for:

- printed page 320, the notation section before “By Laurent series”;
- printed pages 324–330, Section 1, including Theorem 4, Lemma 1 and both
  proofs, ending before Section 2;
- printed page 340, bibliography entry [Sc] only.

The source is Corvaja and Zannier, *Some New Applications of the Subspace
Theorem*, Compositio Mathematica 131 (2002), 319–340,
DOI 10.1023/A:1015594913393. The source copy is identified by
`library/corvaja_zannier_2002_subspace_applications/corvaja_zannier_2002_subspace_applications.pdf`.
The paper's other sections and the separately cited Schmidt book were not
read. Full inspection of the supplied source proof is not a claim to have
reproved the Subspace Theorem or independently audited the paper's other
results.

The current operating rules were read at their supplied identities.
The frozen runtime modules were imported for execution and copied as
exact runtime inputs; they were not read as mathematical source.
No original uncut claim card, author working material, sibling review,
parent mathematical assessment, live corpus theorem, or outside source was
consulted. No source or claim standing label supplied a mathematical premise.
The contextual frozen L823 standing row was not used.

Subscription observations at the initial boundary and the attack boundary
were empty. The reviewer did not unseal, subscribe, open an inbox or feed,
or receive mathematical guidance. Empty observations support isolation at
those instants; they do not reconstruct earlier subscription history.
The supplied subject and operating identities were checked before use;
the subject was not edited. Only the authorized private continuation,
delivery, and scratch surfaces were written.

The bounded exposure occurred while locating crop boundaries, before
displaying the permitted page images. The diagnostic displayed the isolated
boundary words `By` and `Laurent` on page 320 and `2.` at the Section 2
boundary on page 330. It also displayed a second `Laurent` on the first
excluded line and an unintended further `Laurent` lower on page 320.
In particular, the latter token's vertical range was
664.948216–674.123770 PDF points; the authorized stopping line began near
626.12 points. No excluded sentence, formula, theorem statement, or
surrounding paragraph was displayed. All subsequently viewed images were
cropped to the authorized regions. The exposed tokens, their coordinates,
and the disclosure message are preserved separately as private isolation
evidence. The issue was disclosed when recognized during preparation of
the isolation account. The attacks had already been planned before this
diagnostic; none uses the excluded token as mathematical input. The
separate grader nevertheless owns the materiality decision.

## (a) Restatement and exact scope

For each integer \(i\ge1\), start with
\(L_i=2^{i+4}\), \(\kappa_i=25(i+1)\), and \(u_{i,0}=3L_i\).
While the current headroom exceeds \(\kappa_i\), record
\[
D_{i,k}=\left\lfloor\frac{u_{i,k-1}-3}{5}\right\rfloor,
\qquad
u_{i,k}=u_{i,k-1}-2D_{i,k}-2.
\]
Stop at the first index \(R_i\) with headroom at most the cutoff.
Read the generated lengths in reverse order, then append a one-run of
length \(L_i\), placing one zero immediately before each run. Concatenate
these finite blocks in increasing order of \(i\).

For this one infinite binary word \(w\), with zero-based positions and
\(O_t=\sum_{s<t}w_s\), the conclusion is
\[
\nu(w)=-\sum_{t\ge0}\frac{w_t2^t}{3^{O_{t+1}}}
       \in\mathbb Z_2\setminus\mathbb Q.
\]
Consequently \(\nu(w)\) is not a nonnegative integer, and no nonnegative
integer orbit of the shortcut map
\[
T(x)=
\begin{cases}
x/2,&x\text{ even},\\
(3x+1)/2,&x\text{ odd}
\end{cases}
\]
has this parity word.

There is **no asserted DIV*, H1, or TENDING membership conclusion** in
the supplied L822 statement or proof. Such assertions on other pages are
neither assumed nor certified here. Transcendence, a quantitative
digit-growth rate, and exclusion of all DIV*/TENDING words are expressly
outside the conclusion. The mention of L527 records that scope boundary;
it does not introduce a premise or a claim that the larger problem has
been settled.

## (c) Re-derivation of the three weakest interfaces

### 1. Literal recurrence, positions, and seed

Write \(u-3=5D+r\), with \(0\le r\le4\). One recurrence step is exactly
\[
u'=\frac{3u+2r-4}{5}.
\]
This proves the stated error interval
\(-4/5\le u'-3u/5\le4/5\) for every residue class, without sampling.
While a step is taken, \(u>\kappa_i\ge50\), so \(D>0\), the integer
headroom decreases, and \(u'>0\). Termination follows from integer
descent, independently of any orbit claim.

There is also a uniform explicit stopping bound. While steps continue,
\[
u_k-2\le(3/5)^k(3L_i-2).
\]
If \(2i\) steps were needed, their right-hand side would be less than
\[
48\,2^i(3/5)^{2i}=48(18/25)^i<48.
\]
Thus \(u_{2i}<50\le\kappa_i\), and \(R_i\le2i\).
The terminal value satisfies \(0<U_i\le25(i+1)\).
These bounds prove \(R_i=O(i)\), \(U_i=O(i)\), and at most
\(i^2+2i\) zeros through block \(i\).

The first block is an exposed boundary check: its generated headrooms
are \(96,58,34\), its generated lengths are \(18,11\), and its word is
\(0\,1^{11}\,0\,1^{18}\,0\,1^{32}\). Its run starts are \(1,13,32\),
its exclusive endpoints are \(12,31,64\), and its length is 64.
The recurrence therefore has the advertised initial zero and reverse order.
The positive final anchor and the initial zero of the next block leave
exactly one zero between their one-runs.

Put \(q_i=\sum_kD_{i,k}\). Summing the exact headroom decrements gives
\[
2q_i=3L_i-U_i-2R_i.
\]
Counting positions, including the zero before the anchor, gives
\[
t_i-n_i=q_i+R_i+1,\qquad
n_{i+1}-n_i=q_i+R_i+1+L_i.
\]
Using \(\sum_{h<i}L_h=L_i-32\), one obtains the useful exact formulas
\[
C_i=80-i+\frac12\sum_{h\le i}U_h,\qquad
t_i=4L_i-C_i,\qquad n_{i+1}=5L_i-C_i,
\]
where \(C_i=O(i^2)\). This supplies the asymptotics in the frozen proof
without relying on the 128-block check.

For large \(i\) there are at least two generated cascade lengths: the
first updated headroom is at least \(9L_i/5-4/5\), which eventually
exceeds the linear cutoff. The floor equations then give
\[
D_{i,1}=\frac35L_i+O(1),\qquad
D_{i,2}=\frac9{25}L_i+O(1).
\]
Their reverse placement is essential. The first of the last three runs
starts at
\[
a_i=t_i-D_{i,1}-D_{i,2}-2
    =\frac{76}{25}L_i+O(i^2).
\]
There are two separating zero positions, not one. The selected endpoints
are at most \(n_{i+1}\); the next endpoint is strictly later, so its
valuation \(e_i\) obeys the proof's lower bound
\(e_i\ge5L_i-O(i^2)\).

For any one-run with start \(A_j\), length \(d_j\), preceding-one count
\(B_j\), exclusive endpoint \(E_j\), and total-one count \(M_j\),
the finite geometric sum is
\[
\sum_{\ell=0}^{d_j-1}
\frac{2^{A_j+\ell}}{3^{B_j+\ell+1}}
=\frac{2^{A_j}}{3^{B_j}}-\frac{2^{E_j}}{3^{M_j}}.
\]
Set \(Y_j=2^{E_j}/3^{M_j}\). The next run's positive boundary term
\(2^{A_{j+1}}/3^{B_{j+1}}\) is \(2Y_j\), because there is exactly
one intervening zero.
The first run starts at 1. Consequently the finite telescoping identity
is \(2+\sum_{j<J}Y_j-Y_J\), with the constant **2**.

Every \(Y_j\) has exact 2-adic valuation \(E_j\), and those valuations
strictly increase to infinity. Hence all the series used here converge
in \(\mathbb Q_2\), and passage to the limit yields
\[
-\nu(w)=2+F,\qquad F=\sum_{j\ge0}Y_j.
\]
Any infinite remainder after finitely many deletions has one term of
least valuation. Factoring out that power of 2 leaves an odd unit plus
a multiple of 2. This proves nonvanishing, including for every subsum
needed later. No formal-series identity or project conjugacy theorem is
being assumed.

### 2. Moving rational tail and the positive margin

At an endpoint in block \(i\), \(E_j-M_j\) counts the zeros so far and
is at most \(i^2+2i\). Endpoint sizes grow exponentially in \(i\).
Thus \(E_j-M_j=O((\log E_j)^2)\), and
\[
Y_j=(2/3)^{E_j}3^{E_j-M_j}
\]
is bounded by \(\rho^{E_j}\), for some fixed \(\rho<1\) and all sufficiently
large endpoints. Distinct integral endpoints make the corresponding real
geometric majorant summable. Let \(C\) bound all real partial sums.

Now assume, solely for contradiction, that the **2-adic value**
\(F=p/q\), with integers \(p,q\) and \(q>0\). Let \(k_i\) be the index of
the run starting at \(a_i\), and let \(b_i\) count the ones before that
position. In
\[
P_i=\sum_{j<k_i}Y_j=\frac{A_i}{3^{b_i}},
\]
the numerator \(A_i\) is an integer because every preceding denominator
divides \(3^{b_i}\). Moreover \(0\le A_i\le C3^{b_i}\).
There is no need for \(p/q\) to equal the real infinite sum.

For \(R_i^*=F-P_i\),
\[
R_i^*=\frac{p3^{b_i}-qA_i}{q3^{b_i}},\qquad
H(R_i^*)\le C_F3^{b_i},
\]
where one may take \(C_F=\max(q,|p|+qC)\).
The numerator bound holds for either sign of \(p\), and cancellation of
common factors only lowers the rational height. The constant is fixed
after the hypothetical rational \(F\) is fixed; it is not asserted uniform
over rational numbers.

Since \(b_i\le a_i\) and \(3^5<2^8\),
\[
\log_2H(R_i^*)\le\frac{608}{125}L_i+O(i^2).
\]
For a selected unit, coprimality of 2 and 3 gives the exact rational
height \(H(Y_j)=\max(2^{E_j},3^{M_j})\), bounded by \(3^{E_j}\).
The three selected endpoint bounds therefore give a total log-height
at most \(24L_i+O(i^2)\). The four-coordinate scalar height has log-height
at most
\[
\left(\frac{608}{125}+24\right)L_i+O(i^2)
=\frac{3608}{125}L_i+O(i^2)<30L_i
\]
eventually.

The limits justify a common sufficiently large index, depending on \(F\),
at which the proof's three conservative inequalities all hold:
\[
\log_2H(R_i^*)\le4.9L_i,\qquad
\log_2\widehat H(w_i)<30L_i,\qquad
e_i\ge4.99L_i.
\]
Here \(\widehat H\) is the product of the four individual heights.
For \(\delta=1/1000\), the height cost is less than \(4.93L_i\),
leaving a strict positive gap of at least \(0.06L_i\).
The unrounded pre-penalty coefficient is exactly
\[
5-\frac85\frac{76}{25}=\frac{17}{125}>0.
\]
Neither numerical logarithms nor an inferred infinite uniformity from
finite samples enter this derivation.

### 3. Published finiteness theorem, subsums, and distinct tuples

The primary print confirms that Theorem 4 treats actual tuples, uses the
product of individual heights, and permits the distinguished coordinate
to be an S-integer without making it an S-unit. Its general statement
has an additional factor \(H_S(w_0)^{-(N+1)}\) and almost-unit conditions
with \(\delta>(N+2)\epsilon\).

Take \(K=\mathbb Q\), the ordinary normalized 2-adic absolute value,
\(N=3\), \(c_0=c_1=c_2=c_3=1\), \(\delta=1/1000\), and, for example,
\(\epsilon=1/10000\). Fix S to contain infinity, 2, 3 and every prime
dividing \(q\). These data stay fixed as \(i\) varies. Use the tuples
\[
(-R_i^*,Y_{k_i},Y_{k_i+1},Y_{k_i+2}).
\]

All hypotheses are accounted for:

- \(R_i^*\ne0\), by the infinite-remainder valuation argument. Its
  denominator has primes only in S, so \(H_S(-R_i^*)=1\).
- Each selected \(Y_j\) is an exact nonzero S-unit. Its individual height
  exceeds 1, so the source's strict almost-unit inequalities read
  \(0<\epsilon h(Y_j)\), rather than the false inequality \(0<0\).
- The tuple sum is the negative omitted tail, with exact valuation
  \(e_i\). The preceding strict height gap is precisely the required
  strict local smallness inequality.
- For each of the eight subsets containing coordinate 0, subtracting
  its chosen units from \(R_i^*\) leaves an infinite remainder with a
  unique term of least valuation. Thus **every** prohibited subsum is
  nonzero, not just the full sum.
- The last coordinate is the anchor unit with valuation \(n_{i+1}\).
  These valuations strictly increase. Therefore there are infinitely
  many distinct actual tuples, irrespective of any possible projective
  coincidences.

Theorem 4 consequently contradicts the assumed rationality. Its internal
exceptional hyperplanes do not remain as an unchecked exceptional family:
the source's induction and Lemma 1 eliminate an infinite family satisfying
the nonvanishing hypotheses. `source_check.md` records that inspection.
This establishes irrationality of \(F\), and the affine identity
\(\nu(w)=-2-F\) establishes the claimed irrationality of the seed.

## Integer-orbit consequence

For an actual shortcut orbit \(x_t=T^t(m)\), with parity \(w_t\), the
single-step inverse identity is
\[
x_t=\frac{2x_{t+1}-w_t}{3^{w_t}}.
\]
Induction on a **finite** number of iterates yields
\[
m=\frac{2^nx_n}{3^{O_n}}
  -\sum_{t<n}\frac{w_t2^t}{3^{O_{t+1}}}.
\]
If the orbit consists of nonnegative integers, each \(x_n\) is a 2-adic
integer. The first term has valuation at least \(n\), and so tends to zero.
No archimedean growth bound or assumed orbit termination is needed.
Its parity word must therefore have seed \(m\). Since the specified seed
is irrational, such an orbit cannot have this word.

This is a necessary identity for actual integer orbits. It does not
promote arbitrary symbolic words or 2-adic starting points into integer
orbits, and it excludes only the stated word.

## (d) Strongest attacks and exact controls

The strongest attack targeted the rational tail-height estimate: the
2-adic value is not determined by the real limit, and a hidden use of that
identification would invalidate the theorem application. Rebuilding the
common denominator showed that only the real boundedness of **finite**
partial sums is needed. The numerator bound above remains valid for
every fixed rational \(p/q\), including negative \(p\). It survives this
attack with a fixed, explicitly described \(C_F\).

A related attempted escape was to invalidate the source theorem's use
with a non-unit distinguished coordinate, a scalar/projective height
mix-up, or a vanishing partial sum. The printed theorem permits precisely
the distinguished S-integer used here. Its scalar height is fully priced,
and the distinct-valuation argument covers all eight subsums.
The strict eventual gap also survives the full four-coordinate
\(\delta\)-penalty.

Two exact periodic controls prevent those arguments from being silently
overgeneralized:

1. For \(w=(011)^\infty\),
   \(Y_j=(8/9)^{j+1}\), \(F=8\), and \(\nu(w)=-10\).
   It has isolated zeros, positive one-runs, strictly increasing
   valuations, nonzero finite-deletion remainders, and a convergent real
   sum, yet its seed is rational. At a run cutoff \(k\),
   \(R_k=8^{k+1}/9^k\). For large \(k\), its log-height is
   \(k\log_2 9\), whereas the first endpoint omitted after three selected
   runs is \(3k+12\). Since \(\log_2 9>3\), the needed smallness
   inequality eventually fails even before the extra height penalty.
   This is a counterexample to the weakened argument, not to the
   specified cascade. It isolates the exact height separation that
   the cascade recurrence must supply.
2. For \(w=(01)^\infty\), the 2-adic endpoint sum is \(-4\) and the
   seed is 2, realized by the nonnegative cycle \(2,1,2,\ldots\).
   The real endpoint series has ratio \(4/3\) and diverges.
   Thus neither isolated zeros nor symbolic realizability alone gives
   the stated exclusion.

The initial-block check also exposes convention errors immediately:
replacing the telescope constant 2 by 1 changes parity, and replacing
the two separating zeros in the last-three-run offset by one gives
start position 2 instead of 1. Finally, selecting only the last two
runs gives a start coefficient \(17/5\), whose conservative rational
height coefficient \(136/25\) exceeds the omitted-endpoint coefficient
5. The three-unit argument cannot be replaced by that shorter estimate.

These controls are exact mathematical witnesses, not probabilistic tests.
They found no counterexample to the frozen construction.

## Finite evidence and execution limits

The author program was executed through the commissioned current launcher.
The default run and an optimized `--quick` run each exited zero and
reported 15 successful checks, in about three seconds. A further execution
through the same authorized launcher checked compatibility with the
retained isolation helper and again passed all 15 checks.
No cached success was used.

Its actual finite scope is:

- compressed geometry through 128 blocks;
- sampled height-margin predicates on blocks 16–128;
- the first nine literal blocks, 40,302 letters and 55 one-runs;
- the direct odd-position sum versus every run-end telescope modulo
  \(2^{16384}\);
- the stated constant and offset mutations and the short rational
  arithmetic certificates.

The two run-ordering assertions are redundant construction sanity checks,
not additional evidence of an infinite noncancellation theorem. Run ends
beyond the fixed bit precision do not provide new high-bit checks.
The endpoint comparisons are correlated observations of one word, not
55 independent experiments. No statistical inference is claimed.

An independent, exposed arithmetic route checks the literal sample counts.
Since the headrooms are even, write \(u=2v\); then one step becomes
\(v'=\lfloor(3v+2)/5\rfloor\), with \(D=v-v'-1\).
Applying this integer rounding recurrence gives:

| Block \(i\) | \(L_i\) | \(R_i\) | \(U_i\) |
| --- | ---: | ---: | ---: |
| 1 | 32 | 2 | 34 |
| 2 | 64 | 2 | 70 |
| 3 | 128 | 3 | 82 |
| 4 | 256 | 4 | 100 |
| 5 | 512 | 5 | 120 |
| 6 | 1024 | 6 | 142 |
| 7 | 2048 | 7 | 172 |
| 8 | 4096 | 8 | 206 |
| 9 | 8192 | 9 | 248 |

Thus \(\sum R_i=46\), \(\sum U_i=1174\), and \(\sum L_i=16352\).
There are \(46+9=55\) runs and
\((5\cdot16352-1174)/2+9=40302\) letters.
`finite_controls.md` retains the full rounded headroom traces.
This is a small arithmetic cross-check, not a second proof of irrationality.

The supplied program uses the frozen Checker. The retained independent
control imports that runtime cold, after removing editable paths.
An explicitly true check exits zero. An explicitly false check exits 1
both normally and under `python -O`. These outcomes test failure
propagation, not the mathematics of a modified cascade.

`finite_controls.md` also states concrete failed obligations for the
finite predicates and distinguishes executed controls from hypothetical
mutations. The infinite proof does not depend on those predicates or
their success count. This is a single mathematical claim, not a
computational batch or a commissioned second review cycle; no additional
computational reproduction of the infinite theorem is represented.

## (e) Dependencies and source depth

The premise account was derived from the entire frozen statement and
proof, including its last section, and checked again on 2026-10-20.
**No project theorem is consumed as a premise.** Therefore no live
project-ledger tier reading is required; none was performed, and no
frozen row was substituted for a live warrant.

| Item | Consumed role and qualification |
| --- | --- |
| Literal recurrence and position definitions | Defined and checked directly in this report. |
| 2-adic seed and finite inverse identity | Derived directly; no project conjugacy premise. |
| Rational height and real majorant | Elementary estimates derived above under the explicit contradiction assumption. |
| Corvaja–Zannier (2002), Theorem 4 | Published external arithmetic input, exact rational-unit specialization checked against print. |
| Lemma 1 in that paper | Same-paper ingredient; full supplied proof inspected, with its role described in `source_check.md`. |
| Subspace Theorem and basic height facts | External foundation of the published result. The separate Schmidt source was identified bibliographically, not read or reconstructed. |
| L823 | Contextual comparison, not a premise. Only its supplied statement and interface excerpts were inspected. |
| L527 | Scope reference to the larger target, not a consumed result or a new status investigation. |
| DIV*, H1, TENDING, L699, L781, beta tables | No assertion from these sources is used to prove the target. |

For completeness, the final L823 reference matches its supplied interface:
in the bounded-gap paired dyadic family,
\(r_{2m}=2D(2^m-1)+O(m)\) and
\(r_{2m+1}=D(3\cdot2^m-2)+O(m)\), with constants depending on the
gap bound. Thus both parity subsequences give
\(r_{j+2}/r_j\to2\), which meets the hypothesis stated in that
contextual criterion. This checks the reference's intended application;
it does not independently certify L823's transcendence theorem.
Removing that reference changes no step of the L822 proof.

## (b) Canonical checklist

| Failure mode | Verdict and reason |
| --- | --- |
| Almost-all quietly upgraded to all | Not found. The source's exceptional hyperplanes are handled by its induction and Lemma 1; the target is one specified word. |
| Induction presupposes termination | Not found. Positive integer descent and \(R_i\le2i\) establish cascade termination first; orbit induction is finite and assumes no eventual stopping. |
| Probabilistic or averaging heuristics as proof | Inapplicable. All limiting estimates and arithmetic are deterministic. |
| Circular use of an equivalent statement | Not found. Rationality is assumed only for contradiction; no orbit exclusion or membership theorem is fed into that argument. |
| Exceptional density sets dropped | Inapplicable to the target. No density theorem is used; the source's exceptional linear spaces are separately accounted for. |
| Finite verification overreach | Not found. The finite program is explicitly limited; every required infinite estimate is derived mathematically. |
| Relaxed or averaged convergence substituted for actual objects | Not found. Real convergence bounds finite numerators only. The 2-adic value and actual integer-orbit identity are handled separately. |
| Model-class transport instead of entailment | Inapplicable. No axiom-system or certificate-class extension is classified. |
| Infinite-family uniformity inferred from finite instances | Not found. Bounds follow from the exact recurrence; constants may depend on the one word and the fixed hypothetical \(F\). |
| Extremal claims in their own units | No sharpness or optimization claim is made. The stated margin \(17/125\) and the conservative strict gap were checked in log-height-per-\(L_i\) units. |
| Consequence sentences are separate claim surfaces | Checked. Seed nonintegrality and nonnegative-orbit exclusion follow from irrationality and the finite inverse identity. Context and excluded stronger conclusions are identified explicitly. |
| Carry every hypothesis used by a quantified argument | Checked. Fixed \(K,S,N,\delta,\epsilon\), positive unit heights, nonzero distinguished coordinate, all eight subsums, and infinite actual-tuple distinctness are supplied. Eventual thresholds may depend on \(F\). |
| Composition inherits unproved premises | Not found within the claimed composition. The sole non-elementary imported theorem is explicitly published and inspected at the exact interface; no unproved project assertion fills a link. |
| Reproducibility notes are claims | Checked under the commission's replacement launcher. The documented finite domain and 15 checks reproduced, including optimized quick mode. The historical direct launch line was not used because the commission supersedes it. |
| Verifier quotations are claims | Inapplicable here. Claim standing and prior verifier quotations are excluded from the subject; their reconciliation belongs to the grader or integrator. |
| Verdict words spelled in full | Satisfied: the mathematical verdict is written as refutation-failed, with the independence qualification separately stated. |
| Certified-bracket functions fail loudly | Inapplicable. No capped bracket routine or numerical logarithm is used. The logarithm comparison is the exact inequality \(3^5<2^8\). |
| A harness leg needs a failing obligation | Checked with the qualifications above. Meaningful finite predicates have the counterconditions recorded in `finite_controls.md`; redundant ordering invariants carry no independent proof weight. The actual false-input harness control exits nonzero, including under optimization. |
| A gate must rerun rather than read caches | Checked. The mathematical entry point rebuilds its finite data and reads no result file; it was rerun. No repository gate result supports the mathematical verdict. |
| 2-adic conjugacy misuse | Not found. The integer consequence uses the direct finite inverse identity and integral iterates, not a transfer of arbitrary shift behavior to integers. |

The two neighboring disciplines are also accounted for: no statistical
conclusion is drawn from correlated samples, and the proof, finite
computation, published input, and runtime control retain distinct scopes.

## Limits and final finding

The mathematical examination covers the whole supplied L822 conclusion.
It found no false clause or missing load-bearing step. The result remains
an argument using a published arithmetic theorem, not a formal proof or
a new independent warrant for that theorem's external foundations.

No membership statement, transcendence claim, digit-growth rate, or
universal Collatz/horn exclusion is certified. In particular, the
rational contradiction uses \(K=\mathbb Q\) and its local normalization;
one cannot silently reuse the same local-height inequality over an
arbitrary number field to claim transcendence.

The mathematical verdict is **refutation-failed**. Acceptance of this
report's independence remains subject to a separate grader's ruling on
the disclosed isolated-token exposure, and any tier assertion or public
filing belongs to the authorized subsequent process.
