---
name: research/models_computation/ct_finite_orbits/evidence/verify/fixed_16/report
title: Independent review of the sixteen-generator reduction
desc: |
  Adversarial examination of the complete reduction from prescribed-input
  register-machine halting to finite orbits of sixteen individual canonical
  class transpositions, with exact symbolic and arithmetic checks.
tags: []
sources: []
created: 2026-11-03T23:39:36Z
updated: 2026-11-03T23:51:50Z
---

# Independent review of the sixteen-generator reduction

***

## Subject

**Verdict: refutation-failed**, relative to the explicitly imported universality
theorem described below. This report asserts no tier. Acceptance of the
independence record remains subject to the final content test in
[the materiality ruling](materiality.md).

The subject is
`wiki/research/models_computation/ct_finite_orbits/fixed_generators.md`, its
mathematical sections **Target and conventions** through **Sixteen individual
generators**, represented by the supplied frozen extraction dated 2026-11-03.
The mathematical examination ran from 23:39:36 to 23:51:50 UTC on 2026-11-03.
The examined sections are preserved in
`wiki/research/models_computation/ct_finite_orbits/evidence/verify/fixed_16/assets/fixed_generators.md`.
The complete extraction
was read; its bytes were not edited. The canonical page, its standing, and
earlier reviews were not consulted.

The reviewing role was independent of authorship: a fresh context, no
participation in constructing the reduction, and a charge to find a
counterexample, invalid inference, unsupported essential step, source-interface
mismatch, or checklist failure. The mathematical reasoning is retained here.
The independent executable checks and all their mathematical inputs are in
[check.py](check.py). They import only Python's standard library and the shared
evidence-reporting helpers; they read no author implementation, mathematical
input file, private input, or cached result.

The scope is the complete implication from Korec's stated external theorem to
undecidability for exactly sixteen distinct individual canonical class
transpositions of the integers, and for every fixed larger number. It includes
both directions of the halting/orbit equivalence and all integer payloads.

## Independence and reading coverage

The allowed mathematical reading consisted only of the frozen extraction and
the entire primary paper, *Small universal register machines*, Theoretical
Computer Science 168 (1996), 267--301, retrieved on 2026-11-03 from
[the primary PDF](https://www.cs.cmu.edu/~cdm/resources/Korec1996-small-universal-RM.pdf).
All 35 pages were read in extracted text. Figures 1--9 were also inspected
visually, as were the complete pages 267--268, 275--276, and 293--294 containing
the crucial definitions, theorem, interface, and U19 diagram. Every instruction
and arrow of Figure 6 was checked against the supplied source table. There was
no access gap. Reading the whole paper does not constitute an independent proof
of its universality theorem; that theorem is the commissioned external premise.

The complete `docs/verification.md`, including its report contract and every
checklist item, and the complete `docs/evidence.md` were read. The PDF skill
instructions and the evidence-helper contract in `docs/tools.md` were also
used. No canonical proof page, source card, ledger, author program, other
research file, or earlier review was read. The source-card link in the subject
was not followed. There was no broad internet search or mathematical exchange
with another reviewer or an author.

There was one disclosed read-set exposure. Reading the evidence-helper
contract by line ranges also exposed adjacent material in `docs/tools.md`:
package/setup and ledger-tool prose, a certified-logarithm/continued-fraction
recipe, and an example ledger lookup with unrelated claim identifiers. No
referenced file was opened. The exposure was reported before any verdict.
A separate independent materiality grader permitted continuation under the
unchanged read set and refutation charge, conditional on comparing the final
report with the exposure. The [materiality ruling](materiality.md) records that
decision and its final content test. The ruling itself was not read during the
mathematical examination. No result or method from the exposed recipe is used
here or in the checker.

## Restatement and conventions

For each fixed integer `k >= 16`, there is no total algorithm that, given `k`
distinct permutations each specified as one canonical class transposition,
decides whether every orbit of the subgroup they generate on the whole of
`Z` is finite. The sizes of different orbits need not be uniformly bounded.

A class `r(d)` means all `r + d t` for integer `t`, with `d > 0` and
`0 <= r < d`. A canonical class transposition on disjoint classes `r(d)` and
`s(e)` exchanges `r + d t` and `s + e t` with the same integer parameter and
fixes everything else. The construction must therefore supply individual
transpositions with canonical representatives, rather than products of several
such transpositions.

More precisely, for every pair of nonnegative integers `n,m`, the construction
computably produces sixteen distinct such permutations. Every generated orbit
is finite if and only if U19 halts when started with `R1=n`, `R2=m`, and all
other registers zero. Replacing the copy-joining letter by `k-15` restrictions
gives the same equivalence for exactly `k` distinct letters.

## Dependencies and the source interface

The consumed repository-claim and ledger-row set is empty. This was determined
from the whole extraction, including its consequence sentences. Its source-card
link is bibliographic and supplies no mathematical assertion needed in the
proof. No live ledger reading is consequently required for a repository premise.

The sole imported mathematical theorem is Main Theorem (b3) of Korec's paper,
read with Definition 2.3(v). The universality theorem itself is assumed. The
interface was checked: inputs occupy `R1,R2`, all other registers start at
zero, and execution begins at `q1`; the diagram has one Stop destination and
no missing instruction destination. Definition 2.3(v) gives total recursive
codings `f,g,h`, with equality of partial functions
`phi_e(y) = f(Phi_U19(g(e),h(y)))`. Totality of `f` makes definedness on the two
sides equivalent. Hence fixing `y=0` supplies the required halting reduction;
no arbitrary-input universality or displayed implementation of `g` is needed.

For completeness, the remaining undecidability step is the elementary halting
argument, rather than an additional corpus premise. A decision procedure for
definedness of `phi_e(0)` would decide halting on any fixed finite input by
effectively constructing a program that ignores its argument and performs that
computation. This would decide diagonal halting, contradicted by the program
that halts exactly when that decider says it does not halt.

The supplied 19-row instruction table agrees with Figure 6, including the plain
test at `q13`, the register names at `q23` and `q27`, and the two successors of
`q32`. The paper's optional discussion of replacing Stop by perpetual activity
is not used.

## Three weakest steps, re-derived

### 1. Compression preserves the prescribed computation

I symbolically followed every branch of the source diagram between
`q1,q4,q7,q18` or Stop, splitting an initial register interval whenever a zero
test requires it. This reproduces all seventeen rows as exact guards and
translations, with no finite bound on register values. One independent sink
elimination of the discarded control vertices is

```text
{3,6,12,32}, {23,27,31}, {16,30}, {14,22}, {13,20}, {10}, {9}.
```

Each set has outgoing edges only to retained states, Stop, or an earlier set.
Thus there is no concealed infinite segment. Two paths most vulnerable to a
miscount were traced separately. From `C` with `R6>=2,R7=0,R4=0`, the increment
at `q9` guarantees the positive branch at `q16`; that decrement cancels the
increment. From `D` with `R5=2,R0>=1`, the increment at `q22` guarantees the
positive branch at `q32` even if `R4` initially vanishes; its decrement cancels
that increment. There is no third halt branch there.

On the prescribed trajectory, the seventeen-row program preserves `R1+R7=n`.
Every entry to `A` from outside `A` has `R7=0`: the `C` entries test this, and
entry into `D` already requires it while all `D` steps preserve it. Such an
entry therefore has `R1=n`. The entire `A` episode consists of exactly `n`
transfer steps and one exit step in the macro program. It is finite and
nonempty also when `n=0`. Replacing it by `R7 += n, R6 += 1`, dropping `R1`,
and composing entries to `A` therefore preserves every subsequent decision on
the prescribed trajectory. The checker compares the resulting thirteen rows
as affine expressions in the symbolic parameter `n`, rather than extrapolating
from sample values.

Deleting the two Stop-target branches replaces their source configurations by
terminal vertices. Their guards are disjoint from the remaining rows, so a
different transition cannot take their place. Halting is preserved even though
the final work-register values need not be preserved. The new initial state is
exactly the result of the initial `A` episode. The proof correctly limits this
simulation assertion to prescribed inputs; arbitrary reduced configurations
are handled by the next argument.

### 2. Halting at one input controls every component

Fix a budget `b=T+F` and a layer. Determinism gives each vertex at most one
forward successor. Every branch is an injective translation, so a vertex has
at most thirteen predecessors. Forward paths have length at most `b` because
`T` increases and remains between zero and `b`. Consequently every vertex
reaches a terminal vertex, and the terminal vertex is constant along each
undirected edge. A connected component is therefore one terminal's ancestor
tree, possibly with merged branches, of depth at most `b`. The finite bound
`1+13+...+13^b` does not require a bound on work-register values.

A vertex with `F=0` is terminal. There can be at most one such vertex in a
core component because that component has a unique terminal. The turnaround
therefore joins that component to its identical copy in the other layer by
one edge, or adds no edge to it. In particular, arbitrary predecessor
configurations cannot supply a second turnaround at an earlier time.

Let `h` count the reduced program's steps from its prescribed input. At budget
`b`, the two input copies are connected before adding input edges exactly when
`b<=h`, with the inequality always true if `h` is infinite. The equality case
is intentional: a computation halting at step `h` has just exhausted its fuel
when `b=h`. The only edge from budget `b` to budget `b+1` joins those specified
input configurations. If `h` is finite, the initial chain ends at the
layer-zero input at budget `h+1`; above it, no component contains more than
one cross-budget edge. All attached pieces are already finite. If `h` is
infinite, the layer connections and input edges form a connected set meeting
every budget, hence an infinite component.

Invalid states, layers above one, and arbitrary nonhalting work configurations
cannot evade this argument. Their core components are finite, and only the
specified input can connect budgets. This establishes the required universal
quantifier over counter configurations without assuming that the source halts
from every configuration.

### 3. Sparse guards cover the entire integer action correctly

The displayed ten bases satisfy all 100 stated prime congruences, lie strictly
between one and `6469693230`, and have all 45 pairwise gcds equal to one. These
are separate checks: CRT congruences alone would not prove coprimality.

For a nonzero signed integer, repeatedly remove each whole base. Coprimality
makes the result independent of the order and gives unique nonnegative
exponents and a signed residual `u`. A proper factor left in `u` causes no
cross-counter carry: multiplication by a whole base increases only its own
whole-base exponent, and legal division reverses this operation.

The exact test at value `t` says both that `b_i^t` divides the payload and that
the quotient is one modulo `p_i`. The latter condition excludes divisibility by
another whole `b_i`. Thus it cannot accept a wrong exponent. It need not accept
every residual with the correct exponent. For `u=1` it does accept every true
test, since all other bases are one modulo `p_i`. Therefore every fixed-residual
graph is obtained by deleting edges from a copy of the full counter graph,
while the `u=1` copy loses none. Edge deletion proves the halting direction;
the complete copy proves the nonhalting direction. This avoids assuming
identical sparse layer graphs for arbitrary residuals.

For a branch multiplier `lambda=N/D` in lowest terms, the guard forces `D` to
divide every source payload. Hence it divides both the source representative
`r` and period `d`. The resulting `lambda*r` and `lambda*d` are integral and
already canonical; no representative normalization shifts the pairing
parameter. Parity then separates the two classes of the individual
transposition. Collapsing `2x -- 2x+1` has fibers of size two and gives exactly
the arithmetic-edge graph. Finite components are preserved in both directions,
and these components equal the generated group's orbits because a path is a
word in the involutory generators. The zero payload has no branch edge in
either direction, leaving the pair `{0,1}` invariant.

## Strongest attack and other attacks

The strongest attempted refutation was a spurious infinite component when the
prescribed computation halts but arbitrary configurations do not. I tried to
use backward branching, alternative fuel-exhausted vertices, and repeated
cross-budget visits to bypass the halting point. The unique-terminal argument
above rules out each bypass. As a concrete adversarial family, the checker
enumerates every deterministic partial map on three source objects, including
mergers, self-loops and cycles disconnected from a halting input, with every
budget from zero through six and layers zero, one and two. All 64 maps have
the claimed interface connectivity. Changing turnaround to occur at every
terminal, rather than only at zero fuel, does produce the suspected failure
and is rejected by the check. The infinite conclusion rests on the general
argument above, not on these finite models.

Other attacks targeted the partial-function/halting interface; mistaking
`q13` for a decrement; the two cancellations in the seventeen-row table;
the `n=0` acceleration; the `b=h` boundary; composite-base residual factors;
negative payloads; the special zero payload; shifted canonical
representatives; duplicate generators; and the padding to every fixed `k`.
No counterexample or essential gap was found.

The exact count also survives an argument independent of sampled generator
tuples. The thirteen nonempty core source guards are disjoint, so their moved
even subsets differ. Every core slope has nonzero exponents of `b_T` and
`b_F`; neither interface slope has that exponent pattern. The turnaround and
input slopes are respectively `b_L` and `b_F/b_L`, and neither equals one.
Pairwise coprimality proves all these distinctions for every parameter value.
The `t=k-15` restrictions of the joining letter partition its edges according
to payload residue modulo `t`, have slope one, and are mutually distinct.
They preserve connected components even though equality of the generated
subgroups is neither asserted nor needed. This proves exactly `k` distinct
individual letters uniformly in `k`, with no minimum-generator claim.

## Executable coverage and failure controls

From the repository root, the full commands are:

```sh
uv run --no-sync python wiki/research/models_computation/ct_finite_orbits/evidence/verify/fixed_16/check.py
uv run --no-sync python -O wiki/research/models_computation/ct_finite_orbits/evidence/verify/fixed_16/check.py
```

Both execute all four legs and returned zero with `ALL CHECKS PASS (4 checks)`.
The symbolic leg covers all initial register values and all nonnegative `n`.
The base leg checks the ten fixed numerical bases exactly. The arithmetic leg
uses all 16 parameter pairs in `{0,1,2,7}^2`, all fifteen branches, signed
progression parameters `-4,-1,0,1,4`, and residuals
`1,-1,2,-2,3,5,7,31,404355827`; its 7,680 evaluations include proper factors
of a composite base. It also checks joining-letter subdivisions for
`t=1,2,3,9` on payloads from `-25` to `25`. This is finite arithmetic coverage,
not a certificate for all parameters or all integers. The fourth leg is the
64-map budget check described above. Runtime is less than a second in the
review environment; no network access is required. `--quick` retains full
coverage.

Appending each of the following options to the optimized command returned
exit status one:

| Option | Actual failing obligation |
| --- | --- |
| `--inject-defect source` | Replacing the plain test at `q13` by a decrement changes the symbolic source table. |
| `--inject-defect base` | Adding one to the first base violates its prime congruences and completeness. |
| `--inject-defect residue` | Replacing exact-test residues by zero admits the zero payload. |
| `--inject-defect turnaround` | Turning at every terminal connects the two input layers beyond the halting budget. |

Thus each leg has a substantive failing input. Checks use explicit exceptions
and propagate the reporting helper's return code; optimized Python cannot
remove the obligations. Every run recomputes its objects from the embedded
inputs. The code neither parses this report nor reads a previous result.

## Checklist verdicts

| Canonical failure mode | Verdict and reason |
| --- | --- |
| Almost all upgraded to all | No failure. Arbitrary source states and layers, every signed residual, and zero are separately covered. |
| Induction presupposing termination | No failure. Budget termination follows from bounded increasing `T`; the source may diverge. |
| Probabilistic or averaging heuristic used as proof | Inapplicable. No probability or averaging is used. |
| Circular use of an equivalent statement | No failure. The chain begins with the explicit external universality theorem; no finite-orbit premise is assumed. |
| Exceptional sets dropped from density arguments | Inapplicable as a density issue. There is no density argument; exceptional integer encodings are explicitly handled. |
| Finite verification overreach | No failure. Finite arithmetic/model checks supplement the general proofs, with their domains stated above. |
| Relaxed or averaged dynamics substituted for actual objects | No failure. Sparse arithmetic edges are contained in actual counter edges, and the full `u=1` copy supplies divergence. |
| 2-adic conjugacy misuse | Inapplicable. The encoding uses actual nonzero integers and whole-base divisibility, not a 2-adic shift model. |

| Named pattern | Verdict and reason |
| --- | --- |
| Model-class transport instead of entailment | Inapplicable. No extension of an axiom system or certificate class is classified. |
| Uniformity over an infinite family from finitely many instances | No failure. `n` remains symbolic in acceleration; the proofs of sparse guards and padding are parameter-independent. Component bounds may depend on the budget and halting time. |
| Extremal claims in their own units | No failure. The count is of distinct individual transpositions. No optimality or lower bound on the undecidability threshold is claimed. |
| Consequence sentences are claim surfaces | No failure. Fixed `m=h(0)`, all integers, exactly sixteen, and every fixed larger count were each checked separately. |
| Carry hypotheses used by quantified arguments | No failure. Nonnegative counters, finitely many injective translation branches, deterministic forward evolution, positive bases, and coprimality are all available. No global source termination is assumed. |
| A composition inherits its unproved premises | No failure under the stated external premise. The source interface matches the theorem, and the simulation, graph, encoding and orbit interfaces were separately derived. |
| Reproducibility notes are claims | No failure. The two full commands and all four optimized failure controls were executed against the retained checker. |
| Verifier quotations are claims | Inapplicable to the frozen mathematics: it includes no previous review or standing quotation. The disclosed procedural ruling is reserved to its independent grader. |
| Verdict words spelled in full | Satisfied. The verdict is written as refutation-failed. |
| Certified brackets fail loudly | Inapplicable. There are no numerical enclosures or convergence caps. The symbolic traversal rejects an uncut cycle; bounded graph tests claim only their finite domain. |
| A leg with no failing input checks nothing | No failure. Each of the four legs has a retained, executed negative control. |
| A gate that reads caches is defective | No failure. The checker rebuilds every symbolic path, CRT progression, decoded sample and finite graph on each run. |

The neighboring statistical discipline is inapplicable. The neighboring
coverage discipline is addressed by distinguishing the general proof from
finite executable attacks; no finite run is offered as proof of the infinite
statement.

## Scoped conclusion and limits

The complete frozen reduction survives the commissioned attacks:
**refutation-failed**. Conditional on the published U19 universality theorem,
the construction proves undecidability of all-orbits-finite for exactly sixteen
distinct individual canonical class transpositions on `Z`, and for every fixed
`k>=16`.

The examination does not re-prove Korec's universality theorem, establish a
minimal threshold, verify another generator construction, inspect the canonical
page's standing, or confer a verification tier. Its finite checker does not
decide whether arbitrary U19 inputs halt. The accidental neighboring-text
exposure and the required independent materiality decision remain explicit.
