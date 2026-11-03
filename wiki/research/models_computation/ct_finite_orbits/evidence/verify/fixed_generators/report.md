---
name: research/models_computation/ct_finite_orbits/evidence/verify/fixed_generators/report
title: Adversarial review of the fixed 960-generator reduction
desc: |
  A fresh-context examination of the complete fixed-generator reduction under
  Korec's published universality premise, covering the restart wrapper, clock,
  graph encoding, exceptional codes, bound and exact padding. No refutation
  was found; no tier or acceptance grade is asserted.
tags: []
sources: []
created: 2026-11-03T00:00:00Z
updated: 2026-11-03T00:00:00Z
---

# Adversarial review of the fixed 960-generator reduction

***

## Subject and question

- **Reviewer role:** independent mathematical reviewer, commissioned to refute
  the complete reduction, with no participation in its construction.
- **Subject:** `wiki/research/models_computation/ct_finite_orbits/fixed_generators.md`,
  sections “Target and conventions” through “Counting generators,” frozen on
  2026-11-03. I read the supplied frozen extraction, not the mutable canonical
  page. The introductory standing paragraph and final verification/roadmap
  material were excluded.
- **Examination date:** 2026-11-03 UTC.
- **Exact question:** Does the supplied construction prove, under its explicit
  external universality premise, that deciding whether every orbit is finite
  is impossible for inputs consisting of exactly 960 individual canonical
  class transpositions of the integers?
- **Convention:** A transposition of disjoint classes `a(m)` and `b(d)`, with
  canonical residues, exchanges `a + mt` with `b + dt` for every integer `t`
  and fixes the complement. The property is finiteness of each orbit; no
  common bound on orbit sizes is asserted.

**Verdict: refutation failed under the stated external premise.** I found no
gap in the complete implication from the fixed machine's halting problem to
the exactly-960 decision problem. This is a focused independent examination
of that implication, not a tier assertion or an acceptance grade. Korec's
universality proof remains an assumed published result.

## Independence, read set, and assumptions

The review started in a fresh context containing the commission and repository
instructions. I did not inspect the author's research, other drafts, other
reviews, session history, or the source card linked inside the extraction.
The mathematical inputs were the frozen extraction and Korec's printed pages
267–269, including Main Theorem (a1) and Figure 1. I also read the focused-review,
independence, and exact-subject rules in `docs/verification.md`.

There were two incidental retrieval effects. Searching for the applicable
verification rules returned isolated search hits elsewhere in that guidance
file. Opening the source PDF through its text extractor also returned some
introductory text from printed pages 270–271. I did not use either spillover in
the mathematical review. The source statements used below are all present on
pages 267–269. The PDF spillover was disclosed to the commissioner; no private
advocacy, sibling verdict, or mathematical reconciliation was received.

The external assumption is that the specific U32 in Figure 1 has the strong
universality asserted by Main Theorem (a1). In addition, the reduction uses
the standard undecidability of `{e : phi_e(0) is defined}` for an admissible
enumeration of unary partial recursive functions. I did not reconstruct
Korec's number-theoretic universality proof. The arithmetic, graph arguments,
restart construction, numerical bound, and padding are examined below rather
than taken as additional premises.

## Source fit: the function convention and the only exit

The source initializes argument registers R1 and R2 and zeroes the others;
its strong-universality definition supplies a total recursive coding function
g. Thus fixing the second argument to zero has the required form. Figure 1
has q1 through q32, uses exactly R0 through R7, and has one Stop exit. Every
non-Stop instruction has the prescribed outgoing arrow or two test branches.
“Start” supplies the entry arrow to q1, not another instruction. The operation
types are increment, saturating decrement, and a zero/positive test. These
facts match the construction. See [Korec, pages 267–269](https://www.cs.cmu.edu/~cdm/resources/Korec1996-small-universal-RM.pdf).

This exit check matters: equality of computed partial functions would not
alone identify undefinedness with nonhalting if the diagram had another
halting exit. With the single Stop exit, a decider for the halting set on
inputs `(R1=n, others=0)` would decide `phi_e(0)` by using `n=g(e)`.

## Attack 1: arbitrary configurations might evade a clean simulation

I tried entry into each kind of control state with dirty registers, especially
COPY1 and COPY2, and budgets below the machine's halting time. None yields a
counterexample.

Each reset loop decreases one fixed nonnegative register until it advances.
During COPY1, N strictly decreases; increasing F and C cannot prevent that
loop from ending. During COPY2, C strictly decreases; increasing N cannot
prevent that loop from ending. Each simulation episode decreases F on every
executed U32 instruction. At a non-Stop state with zero F it exits to ADV.
U32 touches none of the three added registers. LOAD and ADV have one step
each. Consequently an arbitrary trajectory either halts or reaches the first
reset state after finitely many steps. Entering halfway through a reset or
copy can contaminate the first episode, but a nonhalting first episode must
finish and then enter a complete reset.

After that complete reset, LOAD really gives R1=n because R1 was zero, while
remaining injective on arbitrary entries because it is addition rather than
assignment. F and C are zero before copying. COPY1 and COPY2 then leave
`(N,F,C)=(b,b,0)` for the budget b present at the beginning of the round.
Every failed episode is followed by `N := N+1`. Thus subsequent clean budgets
are `b,b+1,b+2,...`, regardless of how large or small the arbitrary initial
budget was.

If the prescribed U32 run halts after T instructions, any clean round with
budget at least T reaches Stop. The final instruction is allowed to consume
the last fuel unit: Stop is terminal without testing fuel. Budget zero also
has defined behavior, and an initially terminal state halts immediately.
If the prescribed run does not halt, the first reset state with all registers
zero witnesses an infinite run through the clean budgets `0,1,2,...`.

This establishes both directions of the mortality equivalence, including
the quantifier over every control state and every finite register vector.

## Attack 2: termination might coexist with an infinite backward component

The clock eliminates this obstruction for the actual transition map. Every
branch is a translation on a subset of a finite-dimensional integer lattice,
so has at most one predecessor for any specified target. There are finitely
many branches. In particular, reset is implemented by decrement loops rather
than an operation with infinitely many preimages, and LOAD adds a fixed n.
Every vertex therefore has finite in-degree.

Assume all forward trajectories terminate. If two vertices are adjacent in
the undirected transition graph, one transitions to the other, so their
terminal configurations agree. The terminal configuration is constant along
every finite undirected path. A component therefore has a single terminal z.
For every vertex v in that component, its forward distance to z is exactly
`H(z)-H(v)`, which is at most `H(z)` because H is nonnegative. Inductively,
finite in-degree gives finitely many predecessors at each of these finitely
many depths. The component is finite.

Conversely, an infinite forward trajectory has pairwise distinct clock
values, hence infinitely many vertices in one component. This proves the
claimed equivalence, without requiring reversibility or a uniform bound
across terminal configurations.

The clock argument uses the valuation at 37, not absolute payload size.
Some multipliers, for example `37/(2*23)`, are below one; this does not weaken
the argument because no branch decreases H.

## Attack 3: the class transpositions might introduce additional edges

For any nonzero payload x, taking its valuations at the twelve designated
primes gives a unique vector of nonnegative registers and a unique signed
cofactor u coprime to those primes. Conversely, each such vector and u gives
exactly one nonzero integer. The all-zero register vector has payload u, not
payload zero. Positive rational products of designated primes preserve u,
including its sign.

For a source class `r+dZ` and multiplier lambda, denominator divisibility
makes both `lambda*r` and `lambda*d` integral. Since lambda is positive,
`0 <= lambda*r < lambda*d`. The encoded residues are canonical too:
the state offsets are at most 93, smaller than M=128. The source progression
is even and the target progression odd, so their supports are disjoint.
For every integer parameter t, including negative t, their defining
transposition pairs exactly

`2i + 128(r+dt)` with `2j+1 + 128*lambda(r+dt)`.

There is no reindexing shift: the same t occurs on both sides. This is the
part of the construction where the canonical-residue requirement could
have failed, and the displayed inequalities rule it out.

The zero-pattern partitions are exhaustive and disjoint at each source
state. Therefore every non-Stop left vertex has exactly its one directed
transition edge to a right vertex; a Stop left vertex has none. A right
vertex can have several such neighbors, precisely its several predecessors.
Target overlaps do not add any other edge. All these transitions preserve
the signed label u.

The bridge pairs `2i+128x` with `2i+1+128x`. Its pairs are disjoint, so their
contraction has fibers of size two and recovers the transition graph exactly
on each nonzero label. A component is finite before contraction if and only
if its contracted component is finite. Finally, a finite word in generators
gives a finite path in the generator graph, and every such path is a word in
the involutions. Its connected components are exactly the group orbits.

## Attack 4: zero, negative inputs, or unused residues might escape

The 94 payload-zero points are the integers 0 through 93. If such a point
belongs to a transition's source class, its image has payload zero because
multiplication maps zero to zero. The reverse direction has the same
property. Thus incoming classes cannot move payload zero to a nonzero
payload either. The bridge stays inside these 94 points. Their entire union
is a closed finite set even though it does not encode register states.

Using Euclidean residues modulo 128, every other integer either has a
nonzero payload in a used state residue or has one of residues 94 through
127. Each transition class has a used residue modulo 128, so the unused
residues are untouched by transition generators. The bridge pairs adjacent
even/odd unused residues and never crosses from this set into a used one.
Their orbits are two-point sets. Negative payloads were already accounted
for by signed u; no additional register values or states are needed.

## Attack 5: the fixed count or exact padding might fail

The count uses actual individual transpositions, not words in a larger
generating set. At a U32 state, odd payloads are exactly the zero-fuel
domain for nonzero payloads, and give one timeout letter. For an increment,
the positive-fuel domain is the single even class. For a test or decrement
at a work prime p, the p even classes modulo 2p partition the domain: the
zero residue is the positive-work branch, and the other p-1 residues are
the zero-work branch. Required denominators divide the source residue and
modulus. Therefore the bound of 24 letters per U32 state is valid.

The remaining counts are:

| Part | Letters |
| --- | ---: |
| 32 U32 states | at most 768 |
| Ten reset states | 98 + 2 + 29 = 129 |
| COPY1 | 31 |
| COPY2 | 29 |
| LOAD, ADV, bridge | 3 |
| Total | at most 960 |

The ten resets, LOAD, COPY1, COPY2 and ADV add fourteen states to the 32
instructions and Stop, giving 47. No additional start or test state is
needed: these are finite guarded translations of the intermediate program,
not purported single instructions of the original register-machine model.

As a separate numerical check, the diagram has 13 tests, 11 decrements and
8 increments. Using the indicated register primes gives 370 U32 letters,
561 transition letters in total, and 562 letters with the unsplit bridge.
The loose bound is therefore ample.

For any desired t, splitting the bridge into its t classes modulo 2t
preserves every bridge edge, with exactly one restriction acting on each
integer. Canonical residues are `2j` and `2j+1`, both below 2t. Replacing
one bridge by t restrictions changes the count by t-1, so any initial count
at most 960 can be raised to 960. For the preceding exact count, t=399.
The restrictions are distinct. Transition letters are distinct because
their even source classes are disjoint; none equals a bridge restriction
because its ratio of moduli has 37-adic valuation one instead of zero.
Thus even the stronger requirement of 960 distinct transpositions is met.

The template, branch partitions and arithmetic are finite and computable.
The dependence on n is the integer `5**n` in LOAD. Its possible size is
irrelevant to computability. Composing this construction with g gives the
required undecidability reduction.

## Independent computation and its limits

The accompanying `check_encoding.py` transcribes the source diagram and
implements the intermediate program in register vectors separately from
the canonical transposition formulas. It has no third-party dependencies;
all exact inputs and assertions are self-contained in the script. From the
repository root, rerun it with:

```sh
python wiki/research/models_computation/ct_finite_orbits/evidence/verify/fixed_generators/check_encoding.py
```

By default it writes generated `output/check_output.json` beside the script.
This JSON is output only, never a required input or a substitute for rerunning
the checks. The optional `--output-dir DIRECTORY` argument selects another
output directory.

For n equal to 0, 1 and 7, it checks canonical residues, disjoint parity,
integrality and distinctness of all 960 constructed letters. It compares
semantic transitions against transposition images for payloads from -512
through 512 excluding zero, supplemented by signed prime-power configurations
with fuel 0, 1 and 2. It also tests both directions of every transition letter
at parameters -19, -2, -1, 0, 1, 2 and 19; closure of the zero-payload set;
unused residues at seven positive/zero/negative payloads; and padding at
every integer from -4000 through 4000.

The run completed with 182,172 semantic source checks, 11,781 class-pair
checks, 996 exceptional-vertex checks and 24,003 bridge checks, all passing.
These finite checks support the arithmetic and expose implementation
mistakes; the universal conclusions rest on the arguments above. Both
implementations share the transcribed instruction table, so their agreement
does not independently establish the table's fidelity or universality. I
checked the diagram's statement fit and counts visually, and did not attempt
to infer universality from sampled executions.

No refuting example, missing transition, unhandled integer class, incorrect
quantifier, or count deficit was found. The published universality premise
and standard halting undecidability remain explicit limits of this review;
no formal proof, tier, or independent acceptance decision is claimed.
