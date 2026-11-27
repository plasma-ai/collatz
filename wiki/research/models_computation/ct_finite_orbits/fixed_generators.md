---
name: research/models_computation/ct_finite_orbits/fixed_generators
title: A 12-generator reduction for finite group orbits
desc: |
  A reduction from FRACTRAN halting to finite orbits for twelve individual
  class transpositions. Nine interpreter branches and three graph letters
  give finite orbits exactly when the prescribed computation halts.
tags: []
sources: []
created: 2026-11-03T00:00:00Z
updated: 2026-11-10T23:09:19Z
---

# A 12-generator reduction for finite group orbits

***

## Target and conventions

For every fixed integer k>=12, there is no algorithm deciding whether k given
distinct individual canonical class transpositions generate a group all of
whose orbits on Z are finite. Different finite orbits need not have a common
size bound.

For disjoint residue classes r(d),s(e), with positive d,e and canonical
residues 0<=r<d and 0<=s<e, the class transposition exchanges r+dt and s+et
for every t in Z and fixes every other integer. Each generator below is one
such transposition, rather than a word in transpositions.

The reduction takes a finite positive FRACTRAN program and its prescribed
positive integer input, and produces twelve transpositions with only finite
orbits exactly when that source computation halts. Its external premise is
FRACTRAN halting undecidability, from the effective simulation of ordinary
computation in Conway's 1987 paper, Sections 6--8. The interpreter, its
preprocessing, the all-integer graph reduction and the exact generator count
are proved below. The construction is effective but has no efficiency claim.

## Exact source and preprocessing

The source problem is halting of a finite positive FRACTRAN program
`f_1,...,f_k` from a prescribed positive integer `n`. Its undecidability is the
external premise, supplied by Conway's *FRACTRAN: A Simple Universal Programming
Language for Arithmetic* (1987), Sections 6--8. The interpreter design below
starts from the increasing-numerator scan in Section 10, but its nine-branch
implementation is proved here. No unpublished Rickard construction is used.

Primary scan:
https://www.cs.unc.edu/~stotts/COMP210-s23/madMath/Conway87.pdf

First apply and prove the monotonicity transformation of Section 10. Choose a
prime P absent from n and all numerators and denominators, large enough that

    1/P < P*f_1 < P^2*f_2 < ... < P^k*f_k.

The program

    1/P, P*f_1, P^2*f_2, ..., P^k*f_k

simulates the old program. Whenever the integer is P-free, the clearing
fraction is unavailable and each other fraction has exactly its old
applicability. The first applicable original fraction is selected; its new
factor P^i is then removed by i clearing steps. Thus P-free visits are exactly
the original trajectory. Each simulated step takes positive finite time, and
halting agrees.

Next choose a fresh prime R>P absent from the transformed denominators and
multiply every fraction by R. Applicability and the selected fraction sequence
are unchanged after ignoring the accumulating R factor. Every new fraction is
strictly greater than one, and the strict increasing order is preserved.
Consequently this new program still has exactly the same halting behavior,
and its positive integer value strictly increases on every step.

Write this increasing program as

    m_1/d < m_2/d < ... < m_s/d,

with one common positive denominator d. Every m_i>d. Choose a multiple m_H of
d strictly larger than all m_i. Define

    M = sum_i 2^(m_i-d) + 2^(m_H-d).

The last bit is a halting sentinel, whose associated fraction m_H/d is always
integral. In particular M>=2, and all genuine instruction bits occur below
the sentinel. Multiplication of an input by a fixed positive C coprime to d
preserves the selected fraction sequence. Take, for example,

    C = d*(M+1)+1,       N_0 = C*n.

Then N_0>M, and every subsequently accepted genuine fraction produces
N'>N>M. This lower bound is essential to the coordinate choice below.

All preprocessing is effective. Constants may be enormous; the target counts
branches, not their bit lengths.

## Registers, states, and interpretation

There is one control state MAIN and seven nonnegative counters

    D, Y, Z, W, Q, U, V.

At the beginning of a bit test, for a current FRACTRAN value N and candidate
numerator m=d+r, the intended configuration is

    state MAIN,
    Y = floor(M/2^r),
    Z = W = 0,
    D = N-Y,
    q = floor(m*N/d),
    V = m*N mod d,       U = d-1-V,
    Q = q-N.

Both D and Q are nonnegative: N>M>=Y, and m>=d implies q>=N.

During a scan/restore episode, define the conceptual current copy counter
X=D+Y. The physical counter Q represents q-X. This second quantity stays
nonnegative because q>=N while 0<=X<=N. The current fraction value N is copied
between X and W; it is not a separate physical register.

Write a for the initial interpreter configuration

    MAIN; D=N_0-M, Y=M, Z=W=Q=V=0, U=d-1.

## The nine branches

Unlisted counters are unchanged. Every guard is a conjunction of exact
nonnegative values and lower bounds. Parameters M and d are fixed constants.
There is only one state, so it is omitted from the table.

| # | Guard | Changes |
|---|-------|---------|
| 1 | W=0, Y>=2 | D+2, Y-2, Z+1 |
| 2 | W=0, Y=1, V>=1 | D+1, Y-1 |
| 3 | Y=0, Z>=1, D>=1, U>=1 | D-1, W+1, Q+1, U-1, V+1 |
| 4 | Y=0, Z>=1, D>=1, U=0, V=d-1 | D-1, W+1, Q+2, U+(d-1), V-(d-1) |
| 5 | D=0, W>=1, Z>=1, Q>=1 | Y+1, Z-1, W-1, Q-1 |
| 6 | Z=0, W>=1, Q>=1 | D+1, W-1, Q-1 |
| 7 | W=0, Y=1, V=0, Z>=1, Q>=1 | D+1, Q-1 |
| 8 | W=0, Y=1, V=0, Q=0, Z>=2 | Z-1 |
| 9 | W=0, Y=1, V=0, Q=0, Z=1, U=d-1, D>=M-1 | D-(M-1), Y+(M-1), Z-1 |

A configuration halts when no branch applies. In particular the valid final
sentinel configuration has W=0,Y=1,V=0,Z=0 and no successor.

All guards are globally disjoint, even on arbitrary counter values. Branch 1
has W=0,Y>=2; branch 2 has W=0,Y=1,V>=1; branches 7--9 have W=0,Y=1,V=0 and
are separated by Q and Z. Branches 3--4 have Y=0,Z>=1,D>=1 and different U
cases. Branch 5 has W>=1,D=0,Z>=1, and branch 6 has W>=1,Z=0. These separate
every pair, including the scan/restore cases. Every decrement is legal on
its stated guard. Thus this is a deterministic partial guarded-translation
program on all counter configurations.

## One complete interpreter step

Start at the displayed bit-test configuration for N and m=d+r.

Branch 1 runs floor(Y/2) times, leaving the bit `epsilon=Y mod 2` in Y and
placing the next suffix `Z=floor(Y_old/2)` in Z. Its D+2 change preserves
X=D+Y=N. Q, q, and the remainder counters are unchanged.

If epsilon=1 and V=0, the candidate fraction is applicable. If Z=0, this was
the final sentinel and the interpreter halts. Otherwise Z>=1, and the
configuration already enables the reset work without a separate transition
or state. It has Y=1,D=N-1,Q=q-N,W=0.

Branch 7 runs q-N times and leaves D=q-1,Q=0, preserving Y=1. Branch 8
reduces Z to one. This positive marker separates a completed reset from the
sentinel Z=0. Branch 9 is then legal because q>=N>M, and it sets

    D=q-M, Y=M, Z=0.

Since acceptance required V=0, U=d-1 remains true. This is precisely the
initial bit-test configuration for the new value N'=q=m*N/d and m'=d.
All reset loops have finite length. They also work when q=N: branch 7 is
simply skipped, although every genuine accepted fraction in the preprocessed
program is strictly greater than one.

If epsilon=0, or if epsilon=1 and V>0, the candidate is skipped. In the latter
case branch 2 clears the residual bit while preserving X=N. In either case
Y=0 and Z>=1. The latter inequality holds because the highest set bit is the
sentinel and that sentinel is always applicable; it cannot be skipped.

Branches 3--4 then run exactly N times. Each decreases X=D by one and
increases W by one. They add one to the mixed-radix count q*d+V. On a step
without a carry, q is unchanged and Q=q-X increases by one. On a carry, q
increases by one while X decreases by one, so Q increases by two. The U,V
changes maintain U+V=d-1. At the end,

    X=Y=D=0, W=N,
    q=floor((m+1)*N/d), V=(m+1)*N mod d, Q=q,
    Z=floor(Y_old/2).

Branch 5 now runs Z times. This is possible because Z<=M<N=W initially. It
simultaneously restores one unit of X via Y, restores one program bit-count
unit from Z into Y, and decrements Q to maintain Q=q-X. It leaves D=0,Z=0,
Y=floor(Y_old/2),W=N-Y. Branch 6 runs N-Y times, completing restoration of X
and maintaining the same Q interpretation. The resulting configuration is
exactly the next bit-test configuration, with m increased by one and Y shifted
right by one bit. Both loops have finite length; q>=N guarantees all Q>=1
guards required during restoration.

This proves the exact macrostep equivalence. Repeatedly skipping candidates
finds the first applicable genuine fraction or the sentinel. There are only
finitely many bit positions before the sentinel. Every selected genuine
fraction restarts the bit scan at d, so the original FRACTRAN priority order
is respected. Every accepted fraction is greater than one and therefore
preserves N>M. Thus induction applies forever or until the interpreter halts.

Consequently the nine-branch program halts on its prescribed input iff the
original FRACTRAN program halts on n. Infinite computations cannot disappear
inside a macro: every halving, scan, restore, and reset loop just described
has finite length.

## Finite components at each time budget

The following construction works for any deterministic partial counter program
with finitely many branches that are translations on conjunctions of exact
counter values and lower bounds. It does not require that the program halt
from arbitrary configurations.

Add counters T,F,L for elapsed time, remaining fuel and a layer number.
Every source branch also requires F>=1 and changes T+1,F-1, leaving L
unchanged. These are the nine core branches. They act at every nonnegative
layer number. No additional control counter is needed.

Temporarily consider only core edges, as undirected edges between counter
configurations. Fix a budget b=T+F and a layer. Orient each edge in the
computation direction. The resulting graph has out-degree at most one and
in-degree at most nine, and T increases at each step within 0,...,b.
Every vertex therefore has a terminal successor, and the endpoints of an
edge have the same terminal successor. A connected component is the
predecessor set of one terminal vertex. Its backward depth is at most b,
so it has at most 1+9+...+9^b vertices and is finite.

Add a turnaround branch:

    F=0, L=0:  L+1.

This branch does not test or change the source state, work registers or T.
For fixed b, the core graphs in layers 0 and 1 are identical copies. A core
component contains a vertex with F=0 if and only if its terminal vertex has
T=b; that vertex is unique. The turnaround therefore either joins a component
to its identical copy by one edge or leaves the copies separate. All resulting
components at fixed b are still finite. Layers L>=2 remain separate finite
core components.

## Joining successive budgets

Add one input branch:

    L=1, T=0, source configuration exactly a:  L-1, F+1.

This is an injective translation, with all source counters preserved. Let
h be the number of steps before the interpreter halts from a, or infinity if it does not
halt. Write a_b^l for the configuration with source input a, T=0, F=b and
layer l. Starting there, the core trajectory takes min(b,h) steps. Its terminal
vertex has F=0 exactly when b<=h. Before input edges are added, therefore,

    a_b^0 and a_b^1 are connected if and only if b<=h.

There is precisely one input edge for each b:

    a_b^1 -- a_(b+1)^0.

At each budget the only possible endpoints of input edges are a_b^0 and
a_b^1. All other finite components have no edges to other budgets.
If h is finite, a path can pass through both input endpoints at a budget only
for b<=h. Thus the chain starting at budget zero meets only finitely many
budgets. Every component above that chain contains at most one input edge,
joining two finite pieces; all remaining components stay at one budget.
Every full component is finite. Allowing turnaround at b=h only moves the
finite chain's endpoint by one budget.

If h is infinite, the two input configurations are joined inside every
budget, and the input edges join all these pairs for b=0,1,2,... . They form
an infinite component. We have proved that this counter graph has only finite
components exactly when the prescribed FRACTRAN computation halts. The argument
also covers invalid source states, arbitrary work registers, and arbitrary
layers: their core components were finite before the two interface branches
were added, and only the specified input configurations connect budgets.

## Sparse residue guards

Order the ten counters as D,Y,Z,W,Q,U,V,T,F,L. Take the first ten
primes p_i and choose pairwise coprime positive integer bases b_i such that
p_i divides b_i and b_j is one modulo p_i whenever j differs from i.
An explicit effective choice is b_i=p_i^E, where E is the least common
multiple of all the numbers p_j-1. Fermat's theorem proves the required
cross congruences. Smaller bases obtained by CRT may also be used if their
pairwise coprimality and all these congruences are checked directly; pairwise
coprimality does not follow merely from the congruences.

For every nonzero integer x define c_i to be the largest exponent for which
b_i^c_i divides x. Pairwise coprimality gives the unique decomposition

    x = u product_i b_i^c_i,

where u is a signed integer not divisible by any whole b_i. Proper factors of
a composite base may remain in u. Multiplication or legal division by a whole
base changes only its corresponding exponent, so every counter translation
preserves u.

Use the following congruence for each guard:

    c_i=t       :  x = b_i^t (mod p_i*b_i^t),
    c_i>=t, t>0 :  x = 0 (mod b_i^t).

Omit lower bounds by zero and omit a lower bound already implied by an exact
condition. Intersections for distinct counters are a single canonical CRT
progression r(d), because their moduli are pairwise coprime. Thus a compound
guard, including the prescribed-input guard, produces one progression.

A lower guard holds exactly when the decoded counter meets its bound. An
exact guard forces b_i^t to divide x and x/b_i^t to be one modulo p_i. The
latter prevents another factor b_i, so c_i=t. It may omit a configuration
with that counter value, but can never admit a wrong value. Each fixed-u
arithmetic graph is consequently a subgraph of the full counter graph proved
finite in the halting case. Sparse guards can break the equality between the
two layer copies; this causes no problem because deleting edges from the full
graph cannot create an infinite component.

For u=1, every true exact guard is accepted: after dividing out b_i^t all
remaining base factors are one modulo p_i. This copy retains the entire
infinite chain when the prescribed computation does not halt. Negative
payloads and all other residuals are covered by the subgraph argument.

For a branch with translation vector delta put

    lambda = product_i b_i^delta_i.

Legality of every decrement ensures that the denominator of lambda divides
both r and d. Therefore r'=lambda*r and d'=lambda*d are integers with
0<=r'<d'. The map r+dt to r'+d't is a canonical progression bijection.
The parameters M,d and the input configuration occur only as fixed
translations or fixed values in the guards. Every residue and period is
effectively computable from the source FRACTRAN program and its input.

## Twelve individual generators

Use two copies of every integer payload, E(x)=2x and O(x)=2x+1. For each of
the nine core branches and two interface branches, include the single
canonical class transposition

    tau_{ (2r)(2d), (1+2r')(2d') }.

Its source and target classes are disjoint by parity and both residues are
canonical. It joins E(x) to O(lambda*x) for precisely the selected source
payloads. Add J=tau_{0(2),1(2)}. Contracting J's pairs gives exactly the selected
undirected arithmetic graph. Each contracted vertex represents two integers,
so contraction preserves finiteness of components. The graph of all exchanged
pairs has the generated group's orbits as its connected components.

The two zero-payload encodings are a finite invariant pair. Every core guard has at least one exact counter test: respectively W=0,
W=0, Y=0, Y=0, D=0, Z=0, W=0, W=0 and W=0. Turnaround includes F=0,
and the input guard includes T=0. Each therefore excludes x=0. Thus only J acts on that pair. Together with
the signed residual decomposition this accounts for every integer.

The count is

     9 core branches
     1 turnaround branch
     1 input branch
     1 copy-joining transposition
    ----------------------------
    12 individual class transpositions.

All core source classes are nonempty and mutually disjoint, since their
counter guards are disjoint, and the sparse guards are sound. Their
transpositions are therefore distinct. Every core multiplier contains b_T
to exponent one and b_F to exponent minus one. Turnaround has multiplier b_L;
the input branch has b_F/b_L. Pairwise coprimality of the bases makes these
three types distinct and prevents every multiplier from being one. Hence the
two interface letters are distinct from the core letters and J, and the
construction gives exactly twelve distinct individual generators for every valid source program and prescribed positive input.

For any fixed k>=12, replace J by t=k-11 disjoint restrictions

\[
\tau_{(2j)(2t),(2j+1)(2t)},\qquad 0\leq j<t.
\]

Their edge sets partition J's edges. They are distinct slope-one
transpositions, and so cannot equal any of the other eleven letters. The
result has exactly k distinct generators and the same connected components.
All its orbits are finite if and only if the original FRACTRAN program
halts on its prescribed input. An algorithm deciding the orbit property
would therefore decide FRACTRAN halting, proving undecidability for every
fixed k>=12.


## Checks and limitations

The
[[research/models_computation/ct_finite_orbits/evidence/_index|executable checks]]
compare the nine translation branches with sequential interpreter semantics,
verify finite arithmetic interfaces, explore complete predecessor components,
and test the literal residue-class compiler on signed integers, partial base
factors and zero. The numerical checks supplement the mathematical proof;
they do not establish universal simulation or component finiteness by sampling.

The external premise is
[[../library/conway_1987_fractran/_index|Conway's effective universality of
FRACTRAN]]. The nine-branch implementation is proved directly here. No
unpublished small-fraction interpreter is assumed. This is an author-recorded
research proof; no claim tier or problem standing is asserted.

An isolated
[[research/models_computation/ct_finite_orbits/evidence/verify/fixed_12/report|whole-conclusion
examination]] of the complete mathematical sections on 2026-11-04 returned
refutation-failed under that external premise. It independently checked the
source interface, nine branches, arbitrary-configuration graph, signed coding,
zero pair and exact count. Its frozen subject agrees with the mathematical
sections here. The report records no excluded exposure and consumes no
repository claim or ledger row. Its separate checker uses explicit exceptions
and rejects ten deliberate faults in both ordinary and optimized Python.

Four earlier records name this page as their subject, and each applies to the
preserved subject under its own assets/ folder: the
[[research/models_computation/ct_finite_orbits/evidence/verify/fixed_15/report|fifteen-generator
examination]] ([preserved
subject](evidence/verify/fixed_15/assets/fixed_generators.md)), the
[[research/models_computation/ct_finite_orbits/evidence/verify/fixed_16/report|sixteen-generator
examination]] ([preserved
subject](evidence/verify/fixed_16/assets/fixed_generators.md)), the
[[research/models_computation/ct_finite_orbits/evidence/verify/fixed_26/report|twenty-six-generator
examination]] ([preserved
subject](evidence/verify/fixed_26/assets/fixed_generators.md)) and the
[[research/models_computation/ct_finite_orbits/evidence/verify/fixed_generators/report|960-generator
review]] ([preserved
subject](evidence/verify/fixed_generators/assets/fixed_generators.md)). Their
constructions differ from the present twelve-generator reduction in interpreter,
source and halting equivalence, so none of them covers it.

This prescribed-input reduction uses twelve generators. The separate
[[research/models_computation/ct_finite_orbits/uniform_generators|uniform-halting
argument]] proves that the same core interpreter terminates from every
configuration in its yes case, allowing a clock-only construction with ten
generators. Its source premise and synchronization proof are additional
arguments, outside the examination of the prescribed-input construction.
