---
name: research/models_computation/ct_finite_orbits/evidence/verify/fixed_26/report
title: Independent review of the twenty-six-generator reduction
desc: |
  Adversarial examination of the complete reduction from a prescribed U19
  computation to finiteness of every integer orbit, with exact independent
  checks of the source macros and the displayed residue bases.
tags: []
sources: []
created: 2026-11-03T23:11:10Z
updated: 2026-11-03T23:11:10Z
---

# Independent review of the twenty-six-generator reduction

***

## Subject and verdict

**Verdict: refutation-failed within the commissioned scope.** No counterexample
or unsupported essential inference was found in the frozen reduction. The
published universality of the specific U19 machine remains an explicit external
premise. This is independent mathematical scrutiny of the whole reduction, not
a claim-tier assertion or a reconstruction of that universality theorem.

The subject is
`wiki/research/models_computation/ct_finite_orbits/fixed_generators.md`, from
“Target and conventions” through “Twenty-six individual generators”, as
represented by the supplied mathematical extraction frozen on 2026-11-03. Its
standing and trailing checks were excluded. The examination took place on
2026-11-03. This report concerns that frozen text, not subsequent revisions of
the canonical page. Its examined mathematical sections are preserved in
`wiki/research/models_computation/ct_finite_orbits/evidence/verify/fixed_26/assets/fixed_generators.md`.

The conclusion is that no algorithm, on input exactly 26 distinct individual
canonical class transpositions of the integers, decides whether every orbit of
their generated group is finite. For disjoint classes with canonical residues,
the transposition pairs `r+d*t` with `s+e*t` for every integer `t`. The same
undecidability holds for each fixed `k >= 26`. There is no assertion that orbit
sizes have a common bound, that 26 is optimal, or that the displayed generating
set has minimum cardinality for its group.

The reviewer had no role in constructing the subject and worked in a fresh,
isolated context under a refutation charge. Independent reasoning is retained
below. The accompanying [exact finite checker](check.py) contains all of its
mathematical inputs and imports no author implementation.

## Independence and reading coverage

The allowed mathematical sources were the frozen extraction, the complete
`docs/verification.md`, `docs/evidence.md` for computational work, and the
entire primary paper [*Small universal register machines*, Theoretical Computer
Science 168 (1996), 267–301](https://www.cs.cmu.edu/~cdm/resources/Korec1996-small-universal-RM.pdf).
PDF-reading instructions were also allowed. Permission to read the evidence
helper contract in `docs/tools.md` was given but was not used; the retained
standalone checker uses explicit exceptions.

The extraction, both convention pages, and the PDF-reading instructions were
read completely. The complete printed pages 267, 268, 271, 272, 275, 276, 293,
and 294 of the primary paper were visually inspected. Text retrieval also
exposed passages on printed pages 269–270, 273–274, 277–278, 291–292, and 295,
all within the allowed paper. Figure 6 was read from its page image. There was
no visual-access gap for the source interface or instruction diagram used here.

The canonical proof page, source card, author code, other research, earlier
reviews, and session history were not read. Links in the extraction did not
expand the read set. The extraction was not edited. No excluded communication
or search exposure occurred; the only subsequent clarification concerned the
permitted evidence helper documentation and standalone-checker format.

## External premise and source interface

Main Theorem (b3), printed page 268, applies to a 19-instruction universal
machine. Section 7, page 293, identifies Figure 6 as U19 and excludes R3 from
its registers. The diagram has exactly one terminal Stop node, and every other
outgoing arrow leads to a displayed instruction. The instruction table in the
extraction agrees with the diagram, including the plain test at q13 and all
zero arrows. Pages 267 and 272 supply the decrement-test and arrow conventions.

Definition 2.3(v), pages 275–276, uses total recursive coding and decoding
functions. The input convention on page 267 starts at q1 with the two arguments
in R1 and R2 and all other registers zero. Thus definedness of the source
partial function is equivalent to reaching its sole stop, and total output
decoding cannot turn a terminating source computation into an undefined
function value. The reduction may therefore use the total substitution
`(n,m) = (g(e),h(0))`. It does not need to compute the output decoder.

This checks the published premise's fit with the reduction. It does not verify
the proof of the source machine's universality. No repository claim or ledger
row is consumed as a mathematical premise in the frozen argument.

## Source paths, the strengthened guard, and the monitored branch

The first attack was to look for an omitted source path, a premature stop, or a
loop hidden inside a macro. The source nodes other than q1, q4, q7, q18 and Stop
form an acyclic graph. Executing one kept instruction and following its outgoing
path therefore reaches the next kept node or Stop in positive finite time.

The independent checker propagates each register as its initial value plus an
integer offset. At every zero or positive test it intersects the corresponding
initial-value interval with the exact tested condition. Empty intervals are
discarded. It explores every feasible source-control path, rejects an internal
control cycle, and compares the resulting boxes and translations with every row
of the frozen table. It obtains exactly 17 distinct feasible paths. This is a
finite symbolic derivation valid for all nonnegative initial registers, not a
sample below a numerical cutoff.

Two paths were also traced directly because they control the count:

- Starting at C with R6 at least two, R7 zero and R4 zero follows
  `7,9,10,13,14,16,18`. The increment of R5 at q9 guarantees a positive test at
  q16, whose decrement cancels that increment. The net change is only R6 minus
  one, with target D.
- Starting at D with R5 equal to two follows `18,20,22,16,23`. The first two
  decrements leave R5 zero and q22 increments R4. If R0 is positive, q23
  decrements R0 and enters q32, where the test must be positive because of q22.
  The decrement at q32 cancels the increment of R4. This path reaches A and
  cannot supply an additional stop branch.

The next attack was the zero-data cycle B–C. Its removal is valid for clean
source computations: every entry from outside B,C comes from A and first adds
one to R6; all transitions remaining inside B,C preserve R5+R6. Hence B with
R5=R6=0 is unreachable after entry from A. The strengthened zero guard removes
that arbitrary-data cycle without modifying a computation begun at A.

The proposed lexicographic rank was checked at its discontinuity as well as on
the ordinary loops. A C self-loop with R6=1 ends at C with R6=0, so the third
rank coordinate can increase; the second coordinate R7 decreases first, which
still gives a strict lexicographic decrease. B's positive loop decreases R5;
its guarded zero branch goes from last coordinate 1 to 0. C's zero branch
decreases the last coordinate by one. Entry to D decreases the first
coordinate, and D's loop decreases R5 by three. These exhaust transitions
staying in B,C,D. Together with A's R1-decreasing positive loop, they prove
termination between visits to A's zero branch for arbitrary data.

## Arbitrary initial configurations and resetting the input

The strongest attack on the wrapper was to start partway through a computation
or a reset, with incorrect input registers, arbitrary spent fuel, and arbitrary
fuel. A simulation episode still ends: the rank forces a monitored departure
or termination after finitely many steps, each monitored departure consumes
one fuel unit, and no other simulation transition replenishes fuel.

Within RESET, each loop decreases
`R0+R2+R4+R5+R6+N`. Fuel may increase while N decreases, but fuel is absent from
this nonnegative rank. The loops therefore finish even on arbitrary input.
Every successful exit has the five cleared work registers zero, N=0, R1=0 and
R7=n before the exit. Its translation gives exactly R1=n, R2=m, R7=0, all other
work registers zero, and positive fuel. Incorrect R1 or R7 prevents the exit
and yields a terminal configuration. In particular the exit never erases an
unbounded value in one step.

Every simulation branch preserves R1+R7. A timeout from a clean round occurs
with R1=0 and therefore R7=n. Its reset cannot fail the parameter-bank guard.
With starting fuel b and N=0, a timeout leaves N=b and F=0; transfer and exit
produce the next budget b+1. If the prescribed source run halts after T
monitored departures, a clean round with b at least T reaches that stop before
another timeout. This includes equality b=T: after the last paid departure,
the source run reaches Stop without requiring another monitored
departure or encountering a timeout guard. Thus even an arbitrary initial
episode or partial reset either terminates or enters clean rounds that
eventually halt.

Conversely, a nonhalting source run never meets the removed B case. Beginning
at RESET with R7=n and every other counter zero produces successive clean
budgets 1,2,3,... . Each round times out and resets successfully, giving an
infinite trajectory. These arguments establish all-configuration mortality
exactly for the halting source inputs, including n=0 or m=0.

## From mortality to finite undirected components

All trajectories terminating would not suffice by itself. For example, the
map on the nonnegative integers that sends each positive value to its
predecessor and stops at zero has one infinite undirected component, although
every trajectory terminates. A bounded forward trajectory can also repeat a
cycle unless an additional coordinate separates its visits. These are actual
failure mechanisms for a mortality-to-orbit reduction.

The clock resolves both. Each of the 25 program branches is a translation on
its guarded domain, so a vertex has at most 25 predecessors. A backward path
from a vertex of clock height h has length at most h, because each forward
transition increments the clock by one. Its predecessor cone consequently has
at most `1+25+...+25^h` vertices. When every trajectory terminates, endpoints of
every transition have the same terminal vertex; this equality propagates along
any undirected path. A component is therefore exactly the predecessor cone of
its unique terminal vertex and is finite. The bound depends on that terminal
height, as the target permits. In the nonhalting case, strictly increasing
clock values make all vertices of the infinite trajectory distinct.

## Composite bases, signed residuals, and canonical transpositions

The principal encoding attack allowed negative payloads and residual integers
containing proper factors of several composite bases. Such a residual need not
be coprime to a base. This does not invalidate the decoding: dividing out the
largest whole-base powers gives unique nonnegative exponents, and pairwise
coprimality prevents multiplication or division by one base from changing any
other base's exponent. The same holds for Q. Multiplying or legally dividing
by a whole power of the chosen base changes exactly that exponent, so the
signed residual stays fixed.

For an exact guard at t, its progression requires both divisibility by
`b_i^t` and a quotient congruent to one modulo `p_i`. The latter excludes
divisibility by another whole `b_i`. Thus no residual, including a negative
one or one with partial factors, can make this guard accept an incorrect
counter value. It may reject a correct value. Lower-bound guards are exact
whole-base divisibility tests. Consequently every residual's selected graph is
a subgraph of the intended clocked graph, rather than a graph with extra
transitions. Deleting edges from a finite component cannot make it infinite.

For residual 1, every other base and Q is one modulo the tested prime, so every
correct exact guard is accepted. This copy retains the infinite witness when
the source does not halt. The argument treats all signed residuals in the
finite-component direction and only needs this one full copy in the opposite
direction.

The exact checker confirms all 81 displayed base congruences, the 36 pairwise
base gcds, and the 18 clock coprimality and congruence conditions. Each base is
strictly between 1 and the product of the nine primes, so the CRT conditions
also establish the claimed least positive representatives. The proof's
prime-power alternative separately gives an existence argument.

Every negative translation coordinate has a guard forcing at least the power
being divided out. This includes the decrement by three at D and the
parameter-dependent decrement by n on the reset exit. Thus the multiplier's
denominator divides the canonical source residue r and modulus d. Since the
multiplier is positive, `r'=lambda*r` and `d'=lambda*d` are integral and satisfy
`0 <= r' < d'`. This point is essential for the stipulated canonical pairing:
there is no rounding or residue adjustment that could introduce an unintended
translation of the progression parameter.

Adding state codes preserves canonicality because the codes are between 0
and 11 and M=16. Even source codes and odd target codes make the exchanged
classes disjoint. The canonical transposition sends the encoded source with
payload `r+d*t` to precisely the intended target with payload
`r'+d'*t=lambda*(r+d*t)`, for every signed integer t.

## Exhaustion of the integers, count, and padding

J pairs the two encodings of each state and payload. After contracting these
pairs, the transition edges are exactly the selected machine edges. This
remains true when different branches share a target: those are separate
predecessors of one configuration. A graph whose edges are the exchanged pairs
of the generators has exactly the group orbits as connected components,
because each edge is one generator action and each word traces a finite path.
Each contracted pair has size two, so contraction preserves finiteness.

Nonzero payloads are exhausted by the residual decomposition. Zero payload is
not decoded, but multiplication sends zero only to zero; its twelve state
codes form a finite invariant set. At zero, the only source guard without an
exact-value condition at each of A,B,C,D,RESET is respectively the positive
R1 branch, positive R5 branch, C self-loop, D loop, and first reset-clear
branch. Hence zero does not cause two disjoint counter guards to acquire a
shared source point. The unused residues 12,13 and 14,15 modulo 16 are paired
only by J. These cases leave no unaccounted integer.

The 17 simulated branches, one timeout and seven reset branches give 25
transition letters. Their nonempty even source classes are disjoint within
each state and have different state residues between states. Since a
transposition's even support recovers its source class, these letters are
distinct as permutations, not merely as syntactic descriptions. Their slopes
cannot be one: Q divides the numerator and is coprime to the denominator. None
equals J. This proves the required cardinality 26, including at zero parameter
values.

For `t=k-25`, the t stated restrictions of J have canonical residues and
pairwise disjoint supports. Their edge sets partition exactly the pairs
`{2a,2a+1}` for all integers a. Each has slope one, so each is distinct from
every transition letter. Replacing J by these restrictions changes neither the
edge union nor its connected components and gives exactly k letters. No claim
about equality of the generated groups is needed.

The integer output parameters are computable from n,m using finite integer
arithmetic, exponentiation and CRT. Combining this construction with the total
source coding transfers the undecidable definedness problem to the requested
orbit property.

## Reproduction and limits

From the repository root, run:

```sh
python3 wiki/research/models_computation/ct_finite_orbits/evidence/verify/fixed_26/check.py
python3 -O wiki/research/models_computation/ct_finite_orbits/evidence/verify/fixed_26/check.py
```

The checker needs Python 3.10 or later and its standard library only. It runs
in less than one second. Both commands were run successfully on the examination
date. Its expected output records 17 exact symbolic paths, 81 base
congruences, 36 base gcds, and 18 clock conditions. All required input data are
in the script; it reads neither the changing proof page nor a cached result.

The following deliberate corruption probes were also run; both must exit
nonzero even with optimization enabled:

```sh
python3 -O wiki/research/models_computation/ct_finite_orbits/evidence/verify/fixed_26/check.py --inject-failure macro
python3 -O wiki/research/models_computation/ct_finite_orbits/evidence/verify/fixed_26/check.py --inject-failure base
```

The macro probe changes q13's zero destination and is rejected because it
creates 18 feasible macro paths. The base probe adds one to the first base and
is rejected by its designated-prime congruence. These demonstrate nontrivial
failure behavior of the two independent finite legs. Their agreement with the
frozen data does not certify the global mortality or orbit arguments; those
are the mathematical deductions examined above.

The report does not examine the author implementation, trailing checks,
repository standing, or the proof of the external universality premise. It
finds no outstanding mathematical obligation within the commissioned
reduction, subject to that published premise.
