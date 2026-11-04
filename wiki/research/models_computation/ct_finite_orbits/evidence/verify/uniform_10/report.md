---
name: research/models_computation/ct_finite_orbits/evidence/verify/uniform_10/report
desc: |
  Independent adversarial examination of the fixed ten-generator reduction
  from uniform positive-input FRACTRAN halting to finite integer orbits.
tags: []
sources: []
created: 2026-11-04T21:04:48Z
updated: 2026-11-04T21:13:07Z
---

# research/models_computation/ct_finite_orbits/evidence/verify/uniform_10/report

***

## Subject

**Reviewer role.** Independent mathematical reviewer, commissioned to refute
the whole completeness conclusion. The review began in a fresh context,
separate from authorship, with only the commissioned extraction, the allowed
primary source, and the operating conventions described below. It supplies no
claim tier or grading decision.

**Frozen subject.** The mathematical sections of
`wiki/research/models_computation/ct_finite_orbits/uniform_generators.md` and
the sections "Registers, states, and interpretation", "The nine branches",
and "One complete interpreter step" of
`wiki/research/models_computation/ct_finite_orbits/fixed_generators.md`, frozen
on **2026-11-04 at 20:50:54 UTC**. The supplied extraction, rather than a
changing authored page, was read. The exact supplied texts are retained in
[uniform_generators.txt](assets/uniform_generators.txt) and
[nine_core.txt](assets/nine_core.txt). Examination and executable checks were
performed on 2026-11-04.

**Claim and convention.** For every fixed integer \(k\geq10\), the decision
problem whose valid inputs are \(k\) distinct individual canonical class
transpositions, and whose positive instances have every group orbit in
\(\mathbb Z\) finite, is \(\Pi^0_2\)-complete under computable many-one
reductions. A transposition exchanges \(a+mt\) and \(b+nt\) for every
integer \(t\), with positive moduli, canonical residues, and disjoint support
classes. The finiteness quantifier is per orbit; no common bound on orbit
sizes is required.

**Independent work.** The reasoning below is the principal verification.
[check.py](check.py) preserves independent exact-arithmetic attacks. It imports
no author evidence and needs only Python 3.11 or newer. From the repository
root, run:

```sh
python3 wiki/research/models_computation/ct_finite_orbits/evidence/verify/uniform_10/check.py
python3 -O wiki/research/models_computation/ct_finite_orbits/evidence/verify/uniform_10/check.py
```

Both runs complete in well under a minute. The finite checks do not decide an
unbounded halting problem or replace the proofs below.

## Independence and reading scope

The mathematical reading was restricted to the two supplied extractions and
*Complexity of Fractran and Productivity*, arXiv:0903.4366v3. Definition 2.1
and Theorem 2.2 were checked against printed page 5 of the PDF. The extracted
text was read through the opening part of page 9, including the explanation
on page 6 that the reduction concerns all positive FRACTRAN inputs, rather
than only initialized encodings. The theorem's proof was not independently
reconstructed. Its complexity assertion remains an explicit external premise.

The permitted operating documents read were the supplied `AGENTS.md`
instructions and the full `docs/verification.md`, `docs/anatomy.md`,
`docs/evidence.md`, `docs/math_authoring.md`, and `docs/weaving.md`. References
inside those instructions were not followed to other mathematics or reviews.

No live authored mathematical pages, author evidence programs, private
derivations, sibling research, earlier assessments, acceptance statements, or
substantive reconciliation messages were read. There was no excluded
communication or search exposure. The supplied frozen texts were not edited;
their retained copies are the subjects of this report. The reviewer did not
contribute to their construction.

## Restatement and verdict

Fix any \(k\geq10\). There is a total effective transformation taking an
ordered finite list of positive FRACTRAN fractions to exactly \(k\) distinct
canonical class transpositions, such that every positive FRACTRAN input
terminates if and only if every integer has a finite orbit under the
generated group. Moreover, finite orbit containment has a decidable finite
certificate, giving the required universal-existential upper bound.

**Verdict: refutation-failed for this completeness theorem, with Theorem 2.2
of arXiv:0903.4366v3 retained as the stated external premise.** The attacks
found no missing implication in its reduction or membership proof.

One additional consequence in the frozen extraction needs a separate scope
qualification. Its final paragraph invokes the excluded two-generator
procedure to place the *least* undecidable length between three and ten.
The present examination establishes the upper endpoint ten. It does not
certify the two-generator result or the lower endpoint three. That citation
is not consumed by the \(k\geq10\) completeness proof. A verdict on every
consequence sentence of the whole page would require that additional subject;
this report must not be presented as supplying it.

## Weak step 1: uniform preprocessing

The strongest possible failure here would be preservation of intended inputs
without preservation of arbitrary inputs. Both added prime factors must be
accounted for in that direction.

Write each input fraction in reduced form. A sufficiently large prime \(P\)
avoiding the finite prime support satisfies the displayed ordering: each
successive ratio gains a factor \(P\). For a nonempty list, the first
comparison is

\[
P^2 f_1>1.
\]

Trial division and exact rational comparisons therefore give a terminating
search. In the list starting with \(1/P\), every number carrying a \(P\)
factor must take the clearing fraction. At a \(P\)-free number, scaling the
numerator of \(f_i\) by \(P^i\) does not change its reduced denominator, so
the selected index is the original first applicable index. Its output has
exactly \(i\) new factors \(P\). Exactly \(i\) clearing steps return the
original next value. The initial \(P\)-power of an arbitrary input is removed
by the same finite process. Original computations on \(P^a n\) and \(n\)
select identical indices and remain scaled by \(P^a\). This proves both
directions, including the empty source list: the inserted clearing program
then terminates on every positive input.

For the fresh prime \(R\), every applicability test depends only on
denominators coprime to \(R\). Starting the unscaled and scaled lists on the
same arbitrary positive number, induction gives scaled value \(R^j\) times
unscaled value after \(j\) steps, with identical indices. This argument also
allows initial factors \(R\). Since the smallest fraction is \(R/P>1\), all
fractions strictly increase their current value. Their strict numerical
ordering matches priority, so the set-bit encoding loses neither duplicates
nor order. An always-applicable numerator above the others gives a unique
highest sentinel bit. All exponents are positive, hence \(M\geq2\).

Finally, every reduced denominator divides the common denominator \(d\).
If \(\gcd(C,d)=1\), then for each such denominator \(e\),

\[
e\mid Cn\quad\Longleftrightarrow\quad e\mid n.
\]

The same selected fraction preserves the factor \(C\) in the next value,
giving the identity throughout the computation, including halting. Taking

\[
C=d(M+1)+1>M
\]

moves any nonhalting positive input above \(M\). Thus restricting inputs to

\[
N\geq M
\]

preserves uniform halting. The constants can be extremely large; every
construction is still total and computable. No polynomial bound or fixed
source-list length is used.

## Weak step 2: arbitrary counters and the boundary input

Pairwise disjointness of the guards holds on the full nonnegative lattice.
Branches 1, 2, and the group 7--9 separate by \(W,Y,V\); within that group,
\(Q\) and \(Z\) distinguish branches 7, 8, and 9. Branches 3 and 4 have

\[
Y=0,\quad Z\geq1,\quad D\geq1
\]

and incompatible \(U\) tests. Branch 5 has \(W\geq1,D=0,Z\geq1\), and
branch 6 has \(W\geq1,Z=0\). These conditions separate their domains from
the other branches as well. Each negative update is covered by its guard.
This establishes determinism and nonnegativity without any invariant on

\[
U+V.
\]

A separate descent argument makes arbitrary starts manageable. For branches
1--6, define the lexicographically ordered triple

\[
\rho(D,Y,Z,W,Q,U,V)
 =\bigl(Y+2Z,\;Y,\;D\text{ if }Z>0\text{ else }W\bigr).
\]

Branches 2 and 5 decrease the first coordinate by one. Branch 1 preserves
the first and decreases the second by two. Branches 3 and 4 preserve the
first two and decrease the third, since \(Z>0\). Branch 6 does the same
with \(Z=0\) and \(W\) as the third coordinate. Thus every such step strictly
decreases a triple of natural numbers. No infinite sequence can use only
these six branches.

On entry to branch 7 or 8, the fixed conditions \(W=0,Y=1,V=0\) disable
branches 1--6 and remain fixed. Branch 7 decreases \(Q\); afterward branch 8
decreases \(Z\) until it is one. At that point branch 9 fires or its extra
tests fail and execution stops. Equivalently, the pair \((Q,Z)\) decreases
lexicographically during branches 7--8. Consequently every infinite run has
infinitely many restarts, and every initial state reaches a restart or a
halt after finitely many steps. This is a well-founded descent argument,
rather than an induction that assumes termination.

Immediately before branch 9, write \(N=D+1\). Its guard and update give
exactly

\[
(D,Y,Z,W,Q,U,V)=(N-M,M,0,0,0,d-1,0),\qquad N\geq M
\]

after the step. Therefore even a state with invalid remainder counters either
stops or enters the intended simulation.

For that simulation, let \(X=D+Y\). At a bit test, \(X=N\), the suffix is

\[
Y=\lfloor M/2^r\rfloor,
\]

and the quotient/remainder representation is

\[
q=\lfloor(d+r)N/d\rfloor,
\quad V=(d+r)N\bmod d,
\quad U=d-1-V,
\quad Q=q-X.
\]

Halving \(Y\) and clearing a rejected odd bit preserve \(X\). On a skipped
candidate the copy loop takes precisely \(N\) units out of \(X=D\). Each
unit adds one to \(qd+V\). At a carry, \(q\) increases while \(X\) decreases,
so \(Q=q-X\) must increase by two; otherwise it increases by one. This
re-derives the less immediate update in branch 4.

After copying, \(W=N\), \(Q=q\geq N\), and the required restoration count is

\[
Z=\lfloor Y_{\mathrm{old}}/2\rfloor
 \leq\lfloor M/2\rfloor<M\leq N.
\]

The paired restoration therefore has enough \(W\), including at \(N=M\).
During either restoration loop, unfinished work gives \(X<N\leq q\), so
the \(Q\geq1\) test cannot stop restoration prematurely. The new quotient
and remainder are exactly those for the next numerator. No skipped state
has \(Z=0\), because the highest set bit is the applicable sentinel.

At a genuine acceptance, \(q>N\geq M\). Branch 7 transfers \(q-N\) units
into \(D\), branch 8 leaves the marker \(Z=1\), and branch 9 sets

\[
(D,Y,Z,W,Q,U,V)=(q-M,M,0,0,0,d-1,0).
\]

At the sentinel, \(Y=1,Z=W=V=0\), so none of the nine guards applies.
All internal loop lengths have been determined independently of eventual
source termination. This proves macrostep correctness and excludes hidden
infinite internal activity. Together with arbitrary-state synchronization,
it establishes exactly the uniform counter-termination property required
by the graph construction.

## Weak step 3: components, arithmetic sectors, and generator count

Termination alone does not make weak components finite. For example, the
function taking each positive natural number to its predecessor terminates
at zero, while its undirected graph is infinite. The added clock is therefore
essential to the claimed implication.

In the clocked system, determinism gives each vertex a unique terminal
successor when all work states terminate. An edge connects vertices with the
same terminal successor, so an entire undirected component has one terminal.
Every member is an ancestor of it. A branch is injective on its domain;
with nine branches, a vertex has at most nine immediate predecessors. If
the terminal clock is \(t\), a predecessor path has length at most \(t\).
Thus the component has at most

\[
\sum_{j=0}^{t}9^j
\]

vertices. This bound depends on the terminal; the argument never assumes a
uniform bound on run lengths or orbit sizes. Conversely, an infinite run
visits infinitely many clock values and gives an infinite component.

For the arithmetic construction, choose the explicit allowed option

\[
b_i=p_i^E,\qquad (p_j-1)\mid E\text{ for every }j.
\]

Distinct prime supports give pairwise coprime bases; Fermat's theorem gives

\[
b_j\equiv1\pmod{p_i}\quad(j\ne i).
\]

For a nonzero signed integer, removing maximal *whole* powers gives a unique
signed residual \(u\) and nonnegative counter vector. The residual need not
be coprime to a base: for example, a factor \(p_i\) can remain when \(E>1\).
This was treated as an actual exceptional case, not discarded.

The exact-test congruence implies both \(b_i^t\mid x\) and

\[
x/b_i^t\equiv1\pmod{p_i}.
\]

Hence another whole factor \(b_i\) cannot divide the quotient, and the
decoded exponent is exactly \(t\). The lower-test congruence is precisely
whole-base divisibility. These implications hold for either sign and every
partial-factor residual. Some such residuals fail exact tests that their
counter values alone satisfy; this only deletes edges. For \(u=1\), all
other bases are one modulo \(p_i\), so every genuine exact guard passes.

The test moduli for different counters are coprime. CRT gives one nonempty
source progression. Every denominator factor in the translation multiplier
is forced to divide both its residue and modulus. If that progression is

\[
r+d_0\mathbb Z,
\]

the target parameters \(r'=\lambda r\), \(d'=\lambda d_0\) are integral
and still canonical. For each integer parameter \(s\), the resulting
transposition sends

\[
2(r+d_0s)\longmapsto2\lambda(r+d_0s)+1.
\]

The even and odd classes are automatically disjoint. Crucially, no separate
canonical-residue normalization changes the shared parameter \(s\).

Contracting the bridge pairs \(\{2x,2x+1\}\) gives precisely the selected
translation edges on payloads \(x\). A translation preserves the signed
residual and updates the decoded counters by its specified vector. Each
residual sector is therefore a subgraph of the full clocked counter graph.
Subgraphs cannot turn finite components into infinite ones. The residual-one
sector retains all edges and consequently retains a nonhalting computation
as an infinite orbit. Expanding a contracted vertex adds only its two bridge
points.

Every branch has an exact condition, so its source progression excludes
zero. Its target also excludes zero because the multiplier is nonzero.
Thus no branch moves either 0 or 1, and the bridge gives the finite orbit

\[
\{0,1\}.
\]

There are nine nonempty, pairwise disjoint source progressions: soundness
would otherwise give a counter state satisfying two disjoint guards.
Their even supports distinguish the nine branch transpositions. Each
multiplier has \(p_T\)-valuation exactly \(E\), whereas no other base
contains \(p_T\); hence its slope differs from one and it cannot equal the
bridge.

For \(q=k-9\geq1\), each payload has exactly one residue \(j\bmod q\).
The \(q\) bridge restrictions therefore partition all bridge edges, for
negative payloads as well as nonnegative ones. They are distinct slope-one
transpositions and cannot equal any branch transposition. This gives
exactly \(9+q=k\) distinct individual generators with unchanged orbit
components.

## Membership and other consequences

A finite list of integers is a certificate for a point precisely when it
contains that point and every generator sends each listed element into the
list. Evaluation of a canonical class transposition uses integer congruence
and division, so this predicate is decidable. Since the generators are
involutions, closure also covers their inverses. Every finite orbit is such
a certificate, and every certificate contains the entire orbit. Encoding
integers and finite lists by natural numbers yields a universal-existential
arithmetical definition, uniformly in the input. The input validity
conditions are also decidable; class disjointness is the usual gcd test.
Equality of two candidate permutations is decidable by comparing their
affine formulas on each residue class modulo a common multiple of all
four support moduli. Thus the distinctness condition is decidable too,
even if it is interpreted as semantic equality rather than unequal codes.

This upper bound combines with the explicit many-one reduction to give
completeness for every fixed \(k\geq10\). It concerns finite orbits, not
finiteness of the generated group. The proof supplies no answer for lengths
three through nine, no optimality result, and no publication-novelty result.

## Strongest attack and executable evidence

The strongest attack sought an infinite orbit created outside the intended
positive-input simulation. It combined arbitrary initial remainder and copy
counters, potentially unbounded predecessor families, negative payloads,
and proper factors of the composite bases. A correct simulation on \(u=1\)
alone would not answer this attack. It failed because the lexicographic
descent synchronizes all infinite counter runs, the clock bounds every
predecessor component separately, and the arithmetic tests can only delete
edges in other residual sectors. Zero is handled separately. These are
three different obligations; none is inferred merely from the intended
simulation.

The independent checker recomputes the following finite coverage:

| Check | Coverage and comparison |
| --- | --- |
| Preprocessing | 43 ordered lists of lengths zero through two; initial clearing, six source macrosteps, twelve-step fresh-prime and coprime-scaling prefixes, actual bit-mask construction. |
| Arbitrary counters | 13,122 initial states: every vector in \(\{0,1,2\}^7\), for \(d=1,2,3\) and \(M=2,6\); descent, reset trapping, synchronization, and separate equality witnesses at the restart guard. Guard intersections also use exact interval feasibility, not box sampling. |
| Macrosteps | 96 cases across twelve masks and denominators 1 through 6, comparing the branch machine with direct divisibility and quotient arithmetic; every family includes \(N=M\). |
| Arithmetic | 1,869 probes with eight bases at exponent 720: positive and negative progression parameters, residual one, signed coprime residuals, partial factors, and products of partial factors; canonical forward and inverse pairing, sector invariance, disjoint sources, and zero. |
| Clock components | 348 ancestor-vertex visits over 245 chosen terminal/clock pairs with terminal clocks zero through six; predecessors are generated by inverse translations and checked forward, including vertices with multiple predecessors. |
| Padding and certificates | 324 bridge edges for \(q=1,2,3,8\) and payloads from -40 through 40; closure certificates that succeed, fail closure, or omit their required point. |

The macro oracle uses divisibility arithmetic rather than reconstructing the
bit interpreter's loops. The clock leg enumerates inverse translations and
then checks forward images. The arithmetic leg compares literal canonical
transposition evaluation with decoded counter updates. These provide checks
against different possible mistakes, without claiming that finite agreement
proves the unbounded theorem.

Both documented commands exited successfully with the same coverage. Each of
the six deliberate faults below was also run normally and with optimization;
all twelve executions exited with failure at a mathematical check. Append

```text
--fault NAME
```

to either documented command to reproduce a negative control. A fault that
escapes detection returns success and prints `FAULT ESCAPED`, so an expected
nonzero exit is not manufactured after the mutated checks finish.

| NAME | Changed mathematics | Detecting obligation |
| --- | --- | --- |
| `preprocess` | Omit the initial clearing fraction. | The empty source list on an input with one \(P\) factor fails the clearing identity. |
| `carry` | Increase \(Q\) by one at a carry. | At \(d=1,M=N=2\), the sentinel requires \(Q=2\), whereas the mutant leaves \(Q=0\). |
| `exact` | Replace every exact test by a lower divisibility test. | Source progressions overlap, including at zero. |
| `bases` | Use prime bases with exponent one. | The residual-one guard \(W=0,Y=2\) has payload 9, which is not 1 modulo the work-base prime 7. |
| `clock` | Leave the clock unchanged. | An actual inverse branch no longer decreases the terminal's available clock depth. |
| `padding` | Remove one bridge restriction. | A bridge edge has no moving generator. |

All mathematical failures use explicit exceptions, not removable Python
assertions. Step-limit exhaustion is a failure. The checker reads no cached
outcomes or private input files, and its finite inputs are specified in its
source. Its successful execution is a consistency check on the retained
proof, not a further premise asserting uniformity from finite observations.

## Canonical checklist verdicts

| Failure mode or named pattern | Verdict |
| --- | --- |
| Almost all upgraded to all | Not found: arbitrary counters, signed residuals, partial factors, and zero are explicitly covered. |
| Induction presupposing termination | Not found: natural-number lexicographic descent proves finite internal behavior before source termination is used. |
| Probabilistic or averaging heuristics used as proofs | Inapplicable: all arguments and checks are deterministic and exact. |
| Circular use of an equivalent statement | Not found: the external FRACTRAN theorem is explicit; the target's hardness is obtained by a constructed equivalence, not assumed. |
| Exceptional sets dropped from density arguments | Inapplicable as a density argument; arithmetic exceptional sectors are nevertheless handled individually by graph inclusion. |
| Finite verification promoted beyond its coverage | Not found: the finite checks are separated from the general proofs above. |
| Relaxed or averaged dynamics substituted for actual objects | Not found: literal integer transposition edges are matched to decoded translations in both directions. |
| Model-class transport instead of entailment | Inapplicable: no axiomatic extension or model-class classification is used. |
| Uniformity over an infinite family inferred from samples | Not found: the source length and constants are unrestricted; effectivity, all-state termination, and all \(k\geq10\) padding have general proofs. |
| Extremal claims checked in their own units | No optimality claim is proved here. The exact generator count is checked in individual generators, not products or words. The separate least-length lower bound remains outside this verdict. |
| Consequence sentences treated as claim surfaces | Checked: exact ten, all fixed larger lengths, every integer, and no common size bound follow. The final two-generator-based consequence has the explicit scope qualification above. |
| Hypotheses used by quantified arguments carried forward | Not found missing: determinism, finite predecessor degree, nonnegative clock, legal decrements, \(N\geq M\geq2\), and distinct prime supports are supplied. |
| Composition inherits unproved premises | The only external theorem consumed by the completeness result is identified and kept explicit; the interpreter sections are reviewed as part of this subject. The lower-case corollary is not silently certified. |
| Reproducibility notes are claims | Checked by both full commands and all six negative controls under ordinary and optimized execution. |
| Verifier quotations are claims | Inapplicable: acceptance statements and earlier reviewer characterizations were excluded; none is relied on. |
| Verdict words spelled in full | Satisfied: the verdict is written `refutation-failed`. |
| Certified-bracket functions fail loudly | No numerical enclosures occur. All arithmetic is exact, and exhausted execution caps fail explicitly. |
| A checking leg needs failing inputs | Satisfied by the six retained faults and the rejecting finite-set certificates; clock coverage includes actual merging predecessors. |
| A gate must rerun rather than read caches | Satisfied: the checker regenerates all finite cases and reads no success artifacts. No repository gate is used as mathematical evidence. |
| 2-adic conjugacy misuse | Inapplicable: the proof uses an explicit integer encoding and CRT, with no transport from a 2-adic shift. |

No statistical inference is made, so correlated-sample corrections are
inapplicable. The evidence coverage is limited to the finite domains stated
above; the infinite conclusions rest on the mathematical derivations.

## Dependencies and remaining limits

The only external premise consumed by the completeness theorem is
[Theorem 2.2, arXiv:0903.4366v3](https://arxiv.org/pdf/0903.4366v3), with the
first-applicable positive-fraction convention in Definition 2.1 and the
quantifier over every positive input. Its statement and interface were
checked, not its full proof. It remains a visible external dependency.

No repository claim or ledger row is consumed: the needed nine-branch
construction is included in the reviewed extraction and re-derived here.
Accordingly no live ledger standing is used at verdict filing, and no pending
dependency promotion is assumed. The excluded two-generator procedure is
needed only for the separate lower-endpoint consequence, which this report
does not warrant.

The review gives no formal proof, complexity bound on reduction size, answer
for three through nine generators, or novelty assessment. It found no
defect in the commissioned \(k\geq10\) conclusion under its stated external
premise. It makes no claim tier or acceptance assertion.
