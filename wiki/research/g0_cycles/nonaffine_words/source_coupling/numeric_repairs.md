---
name: research/g0_cycles/nonaffine_words/source_coupling/numeric_repairs
desc: "Exact pair classifications, residue barycentre failures and the limits of height-based word balance."
tags: []
sources: []
created: 2026-10-29T03:56:06Z
updated: 2026-10-29T03:56:06Z
---

# research/g0_cycles/nonaffine_words/source_coupling/numeric_repairs

***

**Standing.** Author-recorded finite tests and elementary deductions. No ordinary coverage or independent tier is claimed.

The evidence entry point in this folder replays every finite test described below.

## Half-source pair classification

### The antipodal identity requires an equal-clock cut

At a cut with both clocks R,

    x_i+x_(i+t) = d(C_u+C_v)/(2^R-3^t).

Only these *equal-clock antipodal* seeds have the minus-only expression.
An unweighted antipodal sum at unequal clocks does not. The appropriate
cyclic trace there has unequal dyadic weights. Non-antipodal sums have
neither simplification in general.

Moreover full admission is not necessary for every non-antipodal seed to
be an integer. A compact minus-only example is

    w=(2,1,1,3,3,1,1,2), t=4,R=7, d=q=11,
    C_u=103,C_v=179, D_h=47,E=209.

Here 47 divides 282, while 209 does not divide -76. Native phases are
(35,29,49,79,31,13,25,43). The non-antipodal pair (3,4) gives the unit
seed oddpart((79+31)/11)=5. The source is not ordinary. Its minimum is
below 3d, so it is a counterexample to the unqualified integrality
assertion, not to a supplier with the higher minimum hypothesis. The
corresponding high-minimum assertion is not proved by this example.

### Exact finite classification

Every original pair is placed in exactly one of three classes. For each
class the search tests seeds in increasing order until a successful literal
lower-rank witness is found, or exhausts the class. A failed time/height cap
would be recorded as unresolved, not as no witness. There were no unresolved
trajectories in any exhausted class. “Neither antipodal class” therefore
means all antipodal seeds actually close without a qualifying rank decrease.

| Pair classes supplying a lower (K,M) | Retained 164 | Generated 5313 |
| --- | ---: | ---: |
| Equal-clock antipodal, unequal-clock antipodal, and non-antipodal | 12 | 2426 |
| Unequal-clock antipodal and non-antipodal only | 52 | 2345 |
| Equal-clock antipodal and non-antipodal only | 2 | 57 |
| Non-antipodal only | 98 | 485 |

Thus all 5477 records have a non-antipodal witness; no source loses the
existing pair supply. Equal-clock antipodal sums suffice for 14/164 and
2483/5313, and allowing all antipodal sums raises these to 66/164 and
4828/5313. These are two specified finite families, not independent samples
or a complete conductor census.

A retained source where **every antipodal seed fails** is

    d=499,
    w=(1,2,1,1,1,1,2,2,1,1,1,2,1,1,3,2,3,1,3,2),
    min=5281, M=112055.

The non-antipodal pair (2,6) supplies seed 39. One step enters the
period-19 cycle beginning at 77, of maximum 3875. Its full target word is reconstructed from this seed by the evidence entry point. This does not prove that plus linkage caused the
success. That inference would require an identity or a properly matched
control, not the absence of antipodal witnesses.

**Failure point and repair decision.** Any proof restricted to the
antipodal bank is false even on the retained plus-linked native domain.
The all-pair bank repairs that failure and remains a tested, unrefuted
supplier there. On ordinary sources, the unresolved implications are
literal closure, escape from 1 and lower original rank. Source plus linkage
has not supplied them. Native avoidance of x=d can follow from retained
conductor primes, an argument unavailable when d=1; native fixed points
other than d also have no ordinary counterpart. Keep these distinctions in
any continuation. The all-pair half-source attempt remains open; the
finite classification is not a theorem of ordinary coverage.

## Unequal-clock three-block traces

The first test used all discovered small native sources with 3 dividing
both original counts, minimum at least 3d, and nonconstant odd mass, plus
the two retained conductor-2428309 sources. The small scan contributes
one such source, the already retained forcing-13 control. There are exactly
three tested records; this is not a complete universal census.

The weighted cofactor identity cancels 186793 on the original long word and
the pair terminal, as it should. At the terminal, seed 146632505 closes
at native fixed point 186793 after 11 steps. On the original long word,
seed 481739147 lowers the maximum after 13 steps; other canonical seeds
can also lower period when the initial seed-height guard is relaxed. These
are native literal repairs with conductor 13, not ordinary countercycles.

The source

    d=13, w=(1,1,1,3,1,1,1,1,1,2,1,2,1,2,5)

has min=131,M=1853. Its five canonical seeds 2135,3235,3745,4937,5663
all return to the same rank. Thus both “cofactor cancellation forces rank
reduction” and “free iteration repairs every nonconstant-mass trace” are
false on this native domain. The retained pair seed 167 and noncanonical
ternary seed 161 repair this instance, by reaching native fixed point 1.
The ordinary counterpart would be the prohibited trivial endpoint.

**Failure point and repair decision.** The cofactor identity is proved.
Target selection, nontriviality and rank are not its consequences. Retain
its success on the rational pair terminal; do not make a longer trace bank
into an assumed universal supplier. GAP5a stays open outside the literal
mass class. The ordinary unit-admission hypothesis has not supplied the
missing selection step.

## Residue-synchronised barycentres

A precise first implementation searches proper divisors t of the original
K, asks whether x_i mod 2^h has period t (h=1,...,8), and averages the
actual source phases i modulo t. Its rows are then tested under the actual
map, with integer oddness and every closing edge checked. It also tries
weights

    b(x)=1+1_{x = r mod 2^h}

for h=2,3,4 and every odd residue, and the repair

    b(x)=1+1_{x = r mod 2^h 3^j}

for h=2,3, j=1,2 and every represented residue plus the uniform case.
Weights are evaluated on actual integer phases, not on just the counts.
None of this assumes the source satisfies the formal certificate identity.

The deterministic small-source generator uses odd 1<=d<=101 with 3 not
dividing d, odd starts below 4000, at most 3000 steps and a 200-bit guard.
It retains only literally reconstructed native cycles; it claims no
completeness beyond the generated 94-cycle set. Add the required 3x-1 and
5x+1 cycles and their negative unit counterparts. The first test uses 53
coprime-count sources, 77 residue-period candidates at h=1, four at h=2,
and 1078 weighted candidates. Its nine accepted rows are all the
rejected distinguished fixed points x=d (at d=19 or 95). The 3-adic
repair, also including the engineered source below and the conductor-p
41/65 control, tests 2091 candidates on 55 sources. Its ten accepted rows
are again x=d. No nontrivial target is produced. These finite failures do
not quantify over every residue rule or over every source.

### Genuine synchronisation with an exact failed edge

To avoid mistaking absence of synchronisation for a failure of its proposed
consumer, construct

    w=(1,1,2)(1,1,3)^5, (K,A)=(18,29), d=q=149450423.

This is a positive primitive native source with minimum 1440325153>9d.
Its residue word modulo 4 has period 3, and also periods 6 and 9. The
period-3 means are

    (5876568539/3, 3013009481, 4594239433).

Their required division factors are

    (2, 2, 2199816114/309293081).

The last factor is not a power of two, and the first mean is not integral.
Even choosing period 9 repairs integrality without repairing closure: all
nine means are odd integers, but one required division factor is
249170/44259. Thus residue synchronisation, integer means and two initial
correct rows still do not give a literal cyclic target.

### A proof that arbitrary positive weights do not repair this source

If a positive 3x+d cycle has period t and minimum z, then

    2^B = product_i(3+d/y_i) <= (3+d/z)^t,
    B >= bit_length(3^t).

If the exact integer bound b satisfies (3b+1)^t<2^B b^t, then z<db.
The retained exact beta computation gives bounds b=2,2,6,6,6 for
t=1,2,3,6,9, all proper divisors of 18. Every positive barycentre of
this source is at least 1440325153>9d. Consequently **no positive
barycentric target with period a proper divisor of 18 exists at all**,
regardless of the residue modulus or the chosen positive weights.

This is a native control, not an ordinary impossibility result. It shows
exactly why merely adding residue states to this convex averaging
construction cannot fix its literal-edge failure. A repair must leave the
source convex hull, change the time correspondence, or use a different
construction. A one-step cyclic quotient necessarily has target period
dividing K: applying it after K source steps returns its target point.
For prime original K that already precludes a shorter nonconstant quotient.
It does not preclude an asynchronous transformation or equal-period maximum
descent. N4 tests one explicit change of time correspondence.

**Failure point and repair decision.** N3's first construction and its
positive-weight residue repair fail. Numeric coefficient dependence alone
is not a closing theorem and does not remove the exact height obstruction.
The ordinary coprime source remains uncovered; its full divisibility has
not supplied a suitable nonconvex or asynchronous transformation.

## Archimedean discrepancy and Farey reanchoring

For a positive cycle at forcing d, let m=min x_i, M=max x_i and

    E_i=sum_(j<i) log2(1+d/(3x_j)).

The exact row identity is

    S_i-i log2(3) = log2(x_0/x_i)+E_i,
    A-K log2(3)=E_K.

Writing H_i=S_i-Ai/K and using the same identity on any cyclic segment
shows

    max H_i-min H_i <= log2(M/m)+E_K
                         <= log2(M/m)+K log2(1+d/(3m)).

This bound is correct. It does not bound M/m or make a word
near-Christoffel. The latter inference is false from a large minimum alone.

### Exact large-floor counterfamily

Take the primitive word (1^(K-1), A-K+1), with 2^A>3^K. Its minimum and
successive phases at unit forcing are

    m=(3^K-2^K)/(2^A-3^K),
    x_i=(3/2)^i(m+1)-1,      0<=i<K.

Its centred discrepancy is (K-1)(A-K)/K. Upper convergents A/K to log2(3)
make m unbounded while this discrepancy grows linearly in K. Every word
is an actual rational cycle, made an entire integer orbit at its native
conductor. This observation does not assert ordinary admission.

A compact, exactly checked control already passes the current floor:

    K=190537, A=301994,
    15502072 < m < 15502073,
    discrepancy=21236570952/190537.

The determinant does not divide the carry, so this is not an ordinary
countercycle. The integer inequalities verifying the minimum require only
the two powers and the compact run-length word, not a large orbit search.
Thus the stated floor alone cannot provide the near-balanced hypothesis.
An argument using D|C in addition remains open and is a separate input.

### Explicit Farey-parent reconstruction test

On the 18 discovered coprime native sources with minimum at least 3d,
compute both parents |At-KR|=1 and retain the positive ones. For each
source rotation group phases by floor(i*t/K), and take their barycentres
as the proposed t target phases. Check every literal row and total R.
No rotation supplies such a target. For example, at d=5 the period-17
source of minimum 187 and maximum 2773 has positive parent (5,8).
The first two proposed phases at its minimum rotation are 385 and 3511/3,
with required division factor 3480/3511. The row already fails.

This control has a stronger positive-weight obstruction: beta(5)=32,
while 187>32*5. No period-5 cycle at forcing 5 can stay entirely in this
source's convex hull. Thus a better choice of positive weights alone
cannot repair this Farey target. The 3x-1 17-to-5 control similarly shows
why a successful integer descent may need to leave the source interval;
its signed difference does so, and its primitive periods are 7 and 2.

**Failure point and repair decision.** The discrepancy identity is proved;
large minimum to near-balanced word is false on the domain actually used
by that inference. The tested Farey barycentric reanchoring also fails
literal rows and can meet an exact convex-hull obstruction. Neither
failure rules out an ordinary-specific estimate using full admission, or
an asynchronous construction leaving the hull. Neither supplies one.
