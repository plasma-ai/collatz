---
name: theory/models_computation/L9496_reset_and_binary_affine_duals/_proof
title: "Generator definitions and exact separating edge weights"
desc: "A positive sum of required odd margins conflicts with every generator column."
tags: []
sources: []
created: "2026-10-28T00:00:00Z"
updated: 2026-10-28T14:43:32Z
---

# Generator definitions and exact separating edge weights

For each unit source n>1 put t=T(n), eta=n mod2. If positive weights
y_n satisfy sum y_n eta>0 and sum y_n(f(n)-f(t))<=0 for every generator
f, no nonnegative combination can pay all edges. Constants contribute
zero. This is the mathematical bridge from finite replay to the infinite
families below. Every edge is one actual ordinary integer transition.

## A. Single-letter resets, with no integer growth cutoff

Read a canonical LSB-first base-six word. Choose a digit subset S and
integer g>=1. Start x=1,a=0, and update

    x'=g*x if d in S, otherwise x'=1; a'=a+x'.

Either x or a is an output. Positive sums, length and a constant are
allowed. The seven (source,weight) pairs are

    (4,34),(8,32),(13,34),(19,19),(23,5),(29,17),(31,15).

Their weighted odd margin is 90 and length drop zero. For each of 64
subsets and two outputs, the weighted drop is a polynomial of degree
at most three in g. After substituting g=2+t, the checker verifies every
coefficient is nonpositive. Hence the drop is nonpositive for every
real g>=2. At g=1 the outputs are constant or length, covering all
integers g>=1. Real factors between one and two and other resets are
outside this clause.

## B. Adjacent-digit guards

Choose nonempty digit masks A,B, g in {2,3}, initial p in {0,1}, and
terminal or accumulated output. Start x=1,a=0 and update

    x'=g*x if p and d in B, otherwise x'=1;
    a'=a+x'; p'=[d in A].

There are 63*63*2*2*2=31752 generators. Finite flag copies of (x,a,1)
give integer matrices; direct sums realize positive sums. The weights
in evidence/assets/pair_dual.json concern 46 unit sources between 35
and 398, have odd margin one, and give nonpositive drop in every column.
After clearing denominators,

    odd margin = 1264461494263251851169,
    length drop = -217140215914230608430,
    maximum generator drop = 0 at both g=2 and g=3.

The weights do not exclude all growth values: at g=4, A={0}, B={1},
initial p=1 and accumulated output, the cleared column is

    -293529892193080538418+76389676278849929988*g > 0.

This scope witness is not a payer. Two complete positive combinations
in the assets pay respectively 53 and 74 retained source constraints,
but fail fresh edges beginning at 82->41 and 83->125. The checker
replays their complete coefficients, source sets and exact failures.

## C. Binary readers with universal halving equality

Discard initial low zeros, then read the entire odd-part word low to
high. Start (x,y)=(1,0). Each binary digit independently specifies

    x'=a*x+b*y+e, y'=c*x+d*y+f,

with all six coefficients in {0,1}. The 64^2 map pairs give 8192
coordinate outputs. Odd-part binary length and a constant are permitted.
A finite initial flag implements the discarded zeros, so these are
finite nonnegative integer matrix readers. Every generator satisfies
H(2n)=H(n) on all positive integers. Even payment is an identity.

The 65 weights in evidence/assets/binary_dual.json are on odd units
between 11 and 389 and sum to one. Exact scalar reconstruction gives

    cleared odd margin = 1163013443167674885738063322956,
    length drop = -32342017713876373861740231940,
    maximum coordinate drop = 0.

Thus this complete family still fails on odd edges. Arbitrary initial
vectors, coefficients and dimensions are not asserted to be covered.
The same dual has a positive x-column for

    digit 0: x'=0, y'=2*x+1;
    digit 1: x'=2*y, y'=2*x+y.

Its cleared drop is 1000557881235695650250129761760. This matrix
itself fails 7->11, with x-values 4 and 18. It only marks the
coefficient boundary of the dual.

## Controls and verification scope

The native 3n-1 cycles through 5 and 17 and 5n+1 cycles through 13
and 17 have odd margins 2,7,3,3. Every full-cycle difference telescopes
to zero; binary normalization makes every even drop zero. Complete
all-edge strict payment is impossible on these controls. The 5n+1
cycles leave the unit domain; the mod3 flag is not transported to that
map. No unit-only inequality is telescoped over a cycle leaving its domain.

The entry point uses exact integers and Fractions. It checks complete
finite coverage and the separating inequalities, independently of solver
statuses, numerical residuals or private data. This proves only the
three specified generating-cone exclusions, not a general matrix theorem.
