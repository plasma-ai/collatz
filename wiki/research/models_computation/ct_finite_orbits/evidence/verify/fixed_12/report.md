---
name: research/models_computation/ct_finite_orbits/evidence/verify/fixed_12/report
desc: |
  Independent whole-conclusion examination of the twelve-transposition
  reduction, including its FRACTRAN interface, arbitrary integer orbits,
  exact generator count, and retained adversarial finite checks.
tags: []
sources: []
created: 2026-11-04T00:00:00Z
updated: 2026-11-04T01:47:15Z
---

# research/models_computation/ct_finite_orbits/evidence/verify/fixed_12/report

## Subject

**Verdict: refutation-failed.** The complete reduction in the supplied frozen
text survives the attacks below, with the stated external FRACTRAN
undecidability premise. This report makes no tier assertion.

The reviewer acted as an isolated independent mathematical examiner, charged
to refute the whole conclusion, without participation in its construction.
The subject was the supplied mathematical extraction of
`wiki/research/models_computation/ct_finite_orbits/fixed_generators.md`, from
**Target and conventions** through **Twelve individual generators**, frozen
on 2026-11-04 and examined on that UTC date. All those sections were read in
full. The canonical working page itself was not read: this verdict concerns
the supplied frozen text, not an unexamined revision of that page.

The subject includes the preprocessing, nine guarded translations, budget and
layer graph, sparse integer encoding, and padding to every fixed generator
count at least twelve. No author implementation was supplied or consumed.
Independent reasoning is retained here; the independently written executable
checks are in [check.py](check.py). The exact rerun commands and finite scope
appear below.

## Independence and reading coverage

The examination began from the commission and its prescribed read set. The
mathematical reading was confined to the frozen extraction and the specified
primary paper. Operating guidance was the complete `docs/verification.md`,
complete `docs/evidence.md`, and the PDF skill. No other research page, source
card, claim ledger, author implementation, prior review, sibling discussion,
or history was read. Procedural instructions about file-writing timing and
status supplied no mathematical findings. No excluded communication or search
exposure occurred.

The commission designated the extraction frozen. All mathematical assessment
used that extraction; no replacement text was accepted. Independence does not
establish that a later canonical page is identical to it.

The entire [specified Conway scan](https://www.cs.unc.edu/~stotts/COMP210-s23/madMath/Conway87.pdf)
was read: PDF pages 1–23, printed pages 4–26, retrieved 2026-11-04. Every page
was also inspected as a rendering, including the sideways table. Sections
6–8, printed pages 11–17, were checked for the imported model and effective
halting interface. Section 10, printed pages 20–25, was compared with the
preprocessing and scan design. The other sections were read, without claiming
independent verification of their separate prime, digit, or catalogue results.
There was no access or visual gap.

## (a) Restatement

Fix any integer \(k\geq12\). An input consists of exactly \(k\) distinct
permutations, each individually exchanging two disjoint canonical arithmetic
progressions

\[
r+dt\longleftrightarrow s+et\qquad(t\in\mathbb Z),
\quad d,e>0,\quad 0\leq r<d,\quad0\leq s<e,
\]

and fixing all other integers. There is no algorithm deciding whether every
orbit of the group they generate on \(\mathbb Z\) is finite. The sizes of
different finite orbits need not be uniformly bounded.

The claimed reduction sends a finite ordered positive FRACTRAN program and
one prescribed positive input to twelve such permutations. All target orbits
are finite exactly when that one source computation halts. Replacing the
copy-joining permutation by disjoint restrictions gives exactly \(k\)
distinct generators with the same orbit partition. No claim of optimality
below twelve, or of an efficient reduction, is made.

## (e) Dependencies and source interface

The only admitted external theorem is effective undecidability of prescribed
positive-input finite FRACTRAN halting. The scan's one-line model uses the
first fraction producing an integer, and halts when none does. Its register
interpretation uses nonnegative prime exponents. Sections 6–8 describe the
effective finite-control encoding by fresh state primes after removing
self-loops; the initial state contributes a positive integer factor. This
matches finite positive fractions, positive prescribed input, and actual
halting, rather than merely visiting a designated output. The commission
permits this undecidability theorem as a premise; the present report does not
reprove it from a foundational machine model.

The consumed repository-claim and ledger-row list is empty, as derived from
the complete frozen extraction. All further steps are arguments within the
subject and are examined below. There is therefore no live repository
dependency standing to substitute at verdict filing. No result about an
unpublished smaller FRACTRAN program is used.

### Independent preprocessing check

For the finite positive list \(f_1,\ldots,f_s\), a prime \(P\) avoiding the
input and all numerator and denominator factors can be found by search, with
\(1/P<Pf_1<\cdots<P^sf_s\). At a \(P\)-free integer, the first applicable
nonclearing instruction has precisely the original index. It introduces
exactly its assigned power of \(P\), since the original instruction and
current integer have no \(P\) factor. The first instruction then removes
that power before any other instruction can run. Thus the visits with no
\(P\) factor reproduce the original trajectory, including its halting case.

If \(R>P\) is prime and avoids the transformed denominators, multiplying
every instruction by \(R\) preserves applicability at corresponding values.
After \(j\) elementary steps the two values differ by \(R^j\). This
factor cannot create denominator divisibility. The least new fraction is
\(R/P>1\); hence every selected step strictly increases the value. It is
not necessary to assume that \(R\) avoids the input.

With common denominator \(d\), multiplying a trajectory by a constant
\(C\) coprime to \(d\) preserves every test \(d\mid m_iN\) and every
selected index. The proposed \(C=d(M+1)+1\) is coprime to \(d\), and
\(Cn>M\) for every positive \(n\). Strict growth preserves that bound.
Distinct increasing numerators give distinct bits of \(M\). A larger
sentinel numerator divisible by \(d\) supplies the final, always applicable
bit. All searches, common denominators, exponentiations, and CRT operations
are effective; none requires deciding whether the source halts.

## (c) Three fragile steps re-derived

### 1. Compressed copy and quotient coordinates

Write \(X=D+Y\) and \(q=Q+X\). At a bit-test boundary these satisfy
\(X=N\), \(q=\lfloor mN/d\rfloor\), and
\(V=mN-dq\), with \(U=d-1-V\). Halving \(Y\) by branch 1 preserves
\(X\), while moving \(\lfloor Y_{\rm old}/2\rfloor\) into \(Z\).

After a rejected odd bit, branch 2 removes the one remaining unit of \(Y\)
and adds it to \(D\). A skipped candidate therefore starts its copy scan at
\(X=N\), \(Y=W=0\), and \(Z>0\). After \(i\) scan steps the stronger
invariants are

\[
X=N-i,\qquad W=i,\qquad qd+V=mN+i,\qquad
Q=q-X,\qquad U+V=d-1.
\]

An ordinary increment leaves \(q\) fixed and decreases \(X\), so \(Q\)
must increase by one. A carry increases \(q\) while decreasing \(X\), so
\(Q\) must increase by two. These are exactly branches 3 and 4. This also
checks \(d=1\): every increment is a carry, and the zero changes to \(U,V\)
are correct. After exactly \(N\) increments, the mixed-radix value is
\((m+1)N\), \(W=N\), and \(Q=q\).

Let \(z=\lfloor Y_{\rm old}/2\rfloor\). Branch 5 runs \(z\) times,
restoring those units directly into \(Y\). Branch 6 restores the remaining
\(N-z\) units into \(D\). The inequalities \(z\leq M<N\) and
\(q\geq N\) give all necessary positive \(W,Q\) guards until restoration
finishes. The final counters are the next boundary, with numerator \(m+1\)
and suffix \(\lfloor Y_{\rm old}/2\rfloor\). In particular, a temporary
\(Y=1\) during restoration does not enable a reset: \(W>0\) then.

At acceptance, \(Y=1,V=0,W=0,D=N-1\). If \(Z>0\), branch 7 transfers
the excess \(q-N\) into \(D\), branch 8 reduces \(Z\) to one, and branch
9 replaces \((D,Y,Z)=(q-1,1,1)\) by \((q-M,M,0)\). Its lower guard is
legal because \(q\geq N>M\). The new \(Q,V\) are zero and \(U=d-1\),
so this is the initial boundary for value \(q\). The case \(q=N\) simply
omits branch 7; it does not collide with the sentinel.

For \(Z=0\), the accepted bit is the highest bit and no reset branch is
enabled. The sentinel is divisible by \(d\), so it cannot instead enter a
skip scan. Each halving, copy, restoration, and reset has the explicit finite
length just derived. Induction over source steps therefore assumes no
termination. Priority is the increasing order of scanned numerators.

The global guard partition also holds away from these invariants. Branches
1, 2, and 7–9 have \(W=0\) and mutually separated \(Y,V,Q,Z\) cases.
Branches 3–4 have \(Y=0,Z\geq1,D\geq1\) and incompatible \(U\) cases.
Branch 5 has \(W\geq1,D=0,Z\geq1\); branch 6 has
\(W\geq1,Z=0\). These conditions separate every pair. All decrements are
guarded even on arbitrary configurations.

### 2. Finite components despite arbitrary source configurations

Fix \(b=T+F\) and one layer. A core edge increases \(T\), whose possible
values are \(0,\ldots,b\). Determinism supplies a unique terminal successor
for every vertex. That successor is unchanged along either orientation of
an undirected edge, so an entire component lies in one terminal vertex's
predecessor set.

Each branch is a translation and thus has at most one preimage of a vertex.
There are nine branches, giving at most nine immediate predecessors and
backward depth at most \(b\). The component consequently has at most
\(1+9+\cdots+9^b\) vertices. This is a per-component bound; the number of
components and the unrestricted work counters are immaterial. Bounded time
alone would not have justified the argument without this terminal-successor
and predecessor analysis.

A vertex at \(F=0\) is terminal. A core component either has none, or has
exactly its unique terminal vertex at \(T=b\). Thus turnaround joins a
component in layer zero to its identical layer-one copy by one edge, or
joins neither. Layers at least two retain finite core components.

Let \(h\) be the actual halting time from the one prescribed input, allowing
\(h=\infty\). Its two budget-\(b\) starts are connected before adding
input edges exactly when \(b\leq h\). The only interbudget edge is
\(a_b^1-a_{b+1}^0\), and those two specified starts are the only possible
interbudget endpoints at budget \(b\). If \(h<\infty\), the chain from
budget zero ends at budget \(h+1\); every other component involving an
input edge joins at most two finite pieces. In particular, the allowed
turnaround at \(b=h\) is harmless, including \(h=0\).

If \(h=\infty\), these edges and the within-budget paths join infinitely
many distinct budgets. This proves an infinite component even if the source
work configuration repeats. The argument nowhere assumes that the source
halts on other configurations.

### 3. Sparse signed coding and the count of individual permutations

The explicit prime-power bases are pairwise coprime, and their cross
congruences follow because the common exponent is divisible by every
\(p_j-1\). For nonzero \(x\), stripping the maximum whole powers of the
bases gives one signed residual \(u\). Pairwise coprimality ensures that a
legal multiplication or division by a whole base changes only that base's
counter and preserves \(u\). A proper factor left in \(u\) causes no
exception.

An exact-test congruence forces the intended exponent: after division by
\(b_i^t\), the quotient is one modulo \(p_i\), and therefore cannot have
another factor \(b_i\). A lower-test congruence is exactly the stated
divisibility. Thus every retained edge in a fixed-residual integer graph is
an edge of the counter graph. Deleting edges preserves finite components,
so all nonzero signed integers are covered in the halting case.

For the converse, at residual \(u=1\) every true exact test passes: all the
other base factors are one modulo \(p_i\). This one copy retains every
edge of the infinite budget chain. There is no unjustified passage from
positive encodings to arbitrary integers, nor any need for the other
residual copies to be complete.

For each branch, its denominator divides the source residue and period,
because every negative translation coordinate is bounded by its exact or
lower guard. Multiplication by its positive rational \(\lambda\) gives
integers \(r',d'\) with \(0\leq r'<d'\). Hence the same progression
parameter \(t\) maps \(r+dt\) to \(r'+d't\); no residue normalization
introduces a hidden offset. Parity makes the two lifted classes disjoint.
The copy join identifies only two vertices at a time, and contracting those
pairs gives precisely the arithmetic graph. Finiteness of components is
therefore preserved in both directions. Connected components of the
generator-edge graph are group orbits, since a path is a finite word in
the involutions and conversely each word follows such a path.

Every one of the eleven branch guards includes an exact test and therefore
excludes payload zero. The two integers encoding zero form one finite pair
under the copy join. This closes the remaining integer case.

All nine core guards have nonnegative witnesses, even when a witness is
unreachable from the intended input. Their pure-power encodings show that
their source classes are nonempty. The classes are mutually disjoint, so
their even moved supports distinguish the nine permutations. The
\((T,F,L)\) multiplier exponents are respectively
\((1,-1,0)\), \((0,0,1)\), and \((0,1,-1)\) for core, turnaround, and
input. Pairwise coprimality distinguishes these types and makes every one
nonunit. The copy join has multiplier one. This proves the exact count
\(9+1+1+1=12\) in the stated units: individual class transpositions.

For \(t=k-11\), the \(t\) proposed joining restrictions are indexed by
the payload's unique residue modulo \(t\). Their edges partition the
copy join, and their even supports distinguish them. Their unit
multipliers distinguish them from the other eleven permutations. Thus the
same proof works for every fixed \(k\geq12\), rather than merely for
the counts sampled in the checker.

## (d) Strongest attack and its outcome

The main attempted refutation was to produce an infinite component from
unintended work counters or signed residuals when the prescribed input
halts. Possible failure routes were unbounded undirected wandering inside
a bounded time interval, extra turnaround connections, and an unintended
input configuration connecting arbitrarily many budgets. The unique
terminal-successor argument and bounded predecessor count defeat the first
route. The exact turnaround and input guards defeat the other two. Sparse
coding adds no edges and preserves each signed residual, so it cannot
restore a route already excluded in the counter graph.

The altered-guard checks demonstrate concrete ways those arguments could
have failed. Allowing turnaround before fuel exhaustion connects the two
copies even above the halting budget. Allowing input edges at every source
state creates an infinite chain for a junk state with a self-loop, although
the prescribed state already halts. The retained graph check uses a
three-state witness with successor table \((-1,1,-1)\), where \(-1\)
means halt and the prescribed state is zero. The budget-window violation
extends to an infinite chain by exactly the same repeating edges.

The other main attack was a premature reset or exhausted quotient counter
at \(d=1\), at \(N=M+1\), or while the restored bit suffix equals one.
The explicit scan invariant and disjoint guards exclude these failures.
Changing the carry increment of \(Q\) from two to one is detected already
at \(M=2,d=1,N=3\). No attack produced a defect in the frozen construction.

## (b) Checklist verdicts

### Canonical failure modes

| Failure mode | Verdict and reason |
| --- | --- |
| Almost all upgraded to all | Absent. Signed residuals cover every nonzero integer; zero has its own invariant pair. |
| Induction presupposes termination | Absent. Each interpreter episode has an explicit finite length; the induction allows infinitely many episodes. |
| Probabilistic or averaging heuristics used as proof | Inapplicable. The argument is exact. Sampled integer checks support no statistical inference. |
| Circular use of an equivalent claim | Absent. The sole external premise is FRACTRAN undecidability; the orbit equivalence is constructed and proved here. |
| Exceptional sets dropped from density arguments | Inapplicable to density. The actual exceptional integer cases are handled explicitly. |
| Finite verification overstated | Absent. All parameter and infinite-family conclusions follow from the displayed arguments, not the finite checks. |
| Relaxed or averaged dynamics substituted for actual objects | Absent. Every selected arithmetic edge is a literal counter translation; parity contraction has fibers of exactly two vertices. |
| 2-adic conjugacy misuse | Inapplicable. All encoded objects are ordinary signed integers; no statement about a completion or a shift is imported. |

### Named patterns

| Pattern | Verdict and reason |
| --- | --- |
| Model-class transport instead of entailment | Inapplicable to axiom-system classification. The computational model changes are checked by explicit transition and component equivalences. |
| Uniformity over an infinite family inferred from finitely many instances | Absent. Component bounds depend on budget; padding is proved algebraically for every positive \(t=k-11\). No common orbit-size bound is asserted. |
| Extremal claims checked in their own units | No optimality claim is made. The asserted exact count is checked as twelve distinct individual permutations, not words, fractions, or reachable branches. |
| Consequence sentences are claim surfaces | Checked. The source equivalence, all-integer finiteness, canonical pairing, exact count, and each fixed-\(k\) undecidability conclusion follow separately. |
| Carry the hypotheses used by quantified arguments | Checked. Positivity, common denominator, \(N>M\), determinism, injective branches, finite branch count, coprime bases, and exact interface guards are all used where needed. |
| Composition inherits unproved premises | Checked. The permitted external premise has the required model and halting interface. No unpublished construction or unexamined repository claim is inserted. |
| Reproducibility notes are claims | Checked. The commands below run from retained standalone code and were executed in ordinary and optimized modes. |
| Verifier quotations are claims | Inapplicable. No prior-verdict or standing prose was included in the subject. This report makes no assertion about such excluded prose. |
| Verdict words spelled in full | Satisfied. The verdict is written as refutation-failed. |
| Certified-bracket functions fail loudly | No numerical enclosures are used. The finite interpreter cap raises an explicit exception on exhaustion; arithmetic is exact. |
| Harness legs need failing inputs | Satisfied. Every substantive checking leg has an intentional fault detected by the retained negative probes. |
| Gates must recompute rather than read cached success | Satisfied. The checker regenerates every finite instance and reads no prior output, external input file, or author implementation. Repository gates are not used as mathematical evidence. |

The neighboring statistical discipline is inapplicable. Coverage is restricted
to the precise finite domains below, with the unbounded mathematical argument
kept separate.

## Executable checks and deliberate faults

The checker uses only Python 3.11 or later and its standard library, with
integer and rational arithmetic. It needs no downloaded paper, private file,
or author code at runtime. A full ordinary run took about two seconds in the
examination environment. These are finite adversarial checks, not a decision
procedure or a substitute for the proof.

Run from the repository root:

```sh
python3 wiki/research/models_computation/ct_finite_orbits/evidence/verify/fixed_12/check.py
python3 -O wiki/research/models_computation/ct_finite_orbits/evidence/verify/fixed_12/check.py
python3 wiki/research/models_computation/ct_finite_orbits/evidence/verify/fixed_12/check.py --negative-probes
python3 -O wiki/research/models_computation/ct_finite_orbits/evidence/verify/fixed_12/check.py --negative-probes
```

Both full-check commands return zero. Both probe commands return zero only
after each deliberately altered child run returns one with an explicit
rejection. The child command can be rerun directly with `--fault NAME`.
No mathematical obligation depends on a Python `assert`.

| Checking leg | Exact finite coverage and comparison |
| --- | --- |
| Source preprocessing | 1,088 program/input cases: all ordered lists of length at most two from reduced fractions with numerator and denominator in 1–4, three additional priority examples, and inputs 1–8. Compares up to eight original steps and their clearing episodes, twelve dilated steps, and eight scaled-input steps. |
| Global guards | Symbolic interval intersection and decrement checks for all branch pairs at \(M=2,\ldots,14\), \(d=1,\ldots,6\): 78 parameter pairs. These test arbitrary counters at each selected parameter pair. |
| Interpreter | 437 full macrosteps and 2,740 individual bit tests, executing 399,864 literal branch steps. Enumerates \(d=1,\ldots,4\), sentinel offsets 1–6 divisible by \(d\), every subset of intervening positive bits, and \(N=M+1,\ldots,M+d+1\), plus the \(q=N\) reset example \((M,d,N)=(3,1,4)\). All nine branches are exercised. |
| Budget graph | All 64 partial functions on three states, including mergers and cycles, with budgets 0–6 and layers 0–3. Builds undirected components directly and compares them with the terminal-time and chain predictions. |
| Sparse integer coding | 6,420 signed-residual cases, 493 admitted edges, eleven pure-power guard witnesses, and 77 signed progression points. Uses independently constructed small CRT bases satisfying the full coprimality and cross-congruence conditions; also checks the explicit prime-power exponent conditions. |
| Generators | Direct canonical pairing and inverse checks at progression parameters \(-5,\ldots,5\) for every nonjoining letter; zero-pair isolation; distinctness; and padding at \(k=12,13,14,15,16,17,18,19,27\), testing each joining edge at integers \(-100,\ldots,100\). |

The comparisons use different objects on their two sides: literal branch
execution versus division and bit arithmetic; explicitly joined finite graphs
versus terminal-time predictions; CRT progression membership versus whole-base
decoding; and the canonical permutation formula versus multiplication of the
payload. No claim is made about differences from an unseen author program.

| Fault name | Deliberate alteration and detected failure |
| --- | --- |
| `source_clear` | Replace \(1/P\) by 1. The empty original program on input 1 no longer halts in the transformed simulation. |
| `source_fresh` | Reuse \(P\) as the growth factor. The clearing fraction becomes 1 and the required strict growth fails. |
| `overlap` | Remove the \(W=0\) condition from branch 1. Its guard intersects branch 5. |
| `carry` | Increase \(Q\) by one instead of two on a carry. The bit-test result fails at \(M=2,d=1,N=3,r=0\). |
| `turnaround` | Permit turnaround with positive fuel. An already halted input crosses budget 1 despite halting time zero. |
| `input_guard` | Permit every source state at the input interface. A nonhalting junk state connects arbitrarily many budgets while the prescribed state halts. |
| `exact_guard` | Omit the distinguished prime from exact-test moduli. The resulting progression admits zero. |
| `cross_basis` | Substitute the first ten primes for the cross-congruent bases. A valid pure-power guard witness is lost. |
| `canonical` | Shift one odd target residue by two. The canonical pairing no longer realizes multiplication by the branch multiplier. |
| `padding` | Change the odd target of the last joining restriction. The joining edges no longer partition the original matching. |

All ten faults are rejected in ordinary and optimized modes. These negative
variants explain what each check can detect; their rejection is not itself
the unbounded proof.

## Verdict and limits

**Refutation-failed** for the complete supplied frozen reduction. Under the
permitted FRACTRAN halting premise, its construction proves undecidability
for exactly twelve distinct individual canonical class transpositions and,
by padding, for every fixed larger count. The arbitrary-counter, signed
integer, zero-payload, and exact-count cases are covered by the proof above.

The assessment is of the supplied frozen mathematical text. It does not
automatically cover later changes to the canonical page, does not verify an
unread author implementation, and does not assert a repository tier.
