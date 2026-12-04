---
name: research/g0_cycles/trace_integrality/joint_run_shifts/supply_limits
desc: "Exact denominator transfer and bounded grammar, size and two-term lattice tests leave the ordinary signed supplier unresolved."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T15:10:20Z
---

# research/g0_cycles/trace_integrality/joint_run_shifts/supply_limits

***

These are bounded tests of possible inputs to the
[[research/g0_cycles/trace_integrality/joint_run_shifts/_index|ordinary-source selection sketch]].
Their exact domains are part of their conclusions. They establish no
asymptotic scarcity theorem, statistical independence, or universal
no-selector barrier. The
[[research/g0_cycles/trace_integrality/joint_run_shifts/evidence/_index|evidence entry point]]
regenerates each finite domain and the stated exact reductions.

## Denominator transfer

For a positive exponent word e with K letters and sum A, let
D=2^A-3^K>0, E(e)=gcd(D,R_e(3)), and d(e)=D/E(e). Its positive
unit-forcing rational cycle has exact common denominator d(e).
Indeed the rotated numerators satisfy
2^e_i R_next(3)=3R_current(3)+D, and two and three are units modulo D,
so all rotations have the same gcd with D. Clearing d(e) gives an
actual positive odd integer 3x+d(e) cycle.

If R_v=F R_e+(Y^K-2^A)H with every coefficient denominator of F,H
prime to D, evaluate at three in the localization modulo D. It follows
that E(e)|R_v(3), and hence d(v)|d(e). Clearing coefficient denominators
is legitimate because they are units modulo every prime power in D.

Call e denominator-least if no nonfixed positive word of lower original
rank at common forcing d(e) has denominator dividing d(e). The transfer
identity therefore cannot descend from a denominator-least source.
This is a required changed-forcing control, not an exclusion of a
construction selected using extra properties of an ordinary source.
Changing target counts changes the determinant and requires a new
admission argument.

## Bounded least-source grammar test

For every odd b<=2000 coprime to three, the checker iterates every odd
start <=1000000 through at most 40 odd steps. It ignores period-one
cycles, retains the first nonfixed return period, and minimizes maximum
among all cycles at that period. There are 667 forcings, 555 returned
least cycles, and 112 with no nonfixed return in the checked domain.
The last class is not asserted to have no longer cycles.

For each returned cycle its leastness is global, not merely least in
the start box. If a positive b-cycle has period t, exponent sum a and
minimum m, and a_0 is the least integer with 2^a_0>3^t, then

```text
m/b <= 1/(2^(a/t)-3)
    <= t*2^a/[3(2^a-3^t)]
    <= t*2^a_0/[3(2^a_0-3^t)].
```

The first inequality follows by multiplying 3+b/x_i<=3+b/m. For the
second, apply the difference-of-powers identity, or the mean-value
theorem, to u=2^(a/t)>3. The last expression decreases with a.
Exact integer comparisons verify b times this bound is <=1000000
for every 2<=t<=K of each returned cycle. Every lower-rank nonfixed
competitor would consequently be encountered.

None of the 555 least cycles has a cyclic grammar covered by the three
uniform-core cases in
[[theory/g0_cycles/L2667_uniform_core_descent/_index|the full-mode core theorem]],
namely runs of r ones for fixed r in {3,4,5}, separated by at least
four twos. None has paired tails in {2,3,4} or {2,3}, the cases of
[[theory/g0_cycles/L2669_balanced_zero_binomial/_index|balanced-window descent]]
and [[theory/g0_cycles/L2671_two_tail_fifth_absorption/_index|two-tail descent]].
This is a finite falsification test passed by those author-standing
suppliers. It supplies no ordinary source-shape theorem.

## Complete small-cell size test

Enumerate all primitive positive-word necklaces with K<=14,
K<A<2K, D>0. The domain has 36 count cells and 1955670 necklaces.
For every exact denominator in every cell retain the smallest maximum
and the largest minimum separately. These need not be the same word.
The necklace count is independently checked by

```text
(1/K) sum_(h|gcd(K,A)) mu(h) binomial(A/h-1,K/h-1).
```

A separate all-composition implementation reproduces every denominator
and both extrema in all these cells through K=7.

Compare ranks against all enumerated denominators dividing the source
denominator. This leaves 73 possible denominator-least words. Lower
competitors with A'>=2K' require an additional check: every such
positive cycle has a state <=b, because if all states were >b then
the product of 3+b/x_i would be strictly below 4^K'. For each candidate
at forcing b, enumerate every odd start <=b through its period, also
checking same-period smaller maxima. This covers the missing exponent
sums and removes 29 candidates. The 44 survivors are denominator-least
in the full positive-word domain, while the sources being classified
remain restricted to the stated cells.

There is a denominator-least word in 33 cells. In 12 it attains the
largest normalized minimum among all primitive words of that density;
21 inhabited cells have a strict gap, and three have no least word.

| (K,A) | All-word top minimum | Top denominator-least minimum |
| --- | --- | --- |
| (3,5) | 23/5 | 23/5 |
| (5,8) | 319/13 | 319/13 |
| (6,10) | 1229/295 | 217/59 |
| (8,13) | 14501/1631 | 1907/233 |
| (9,15) | 11219/2617 | 10339/2617 |
| (10,16) | 150989/6487 | 8837/499 |
| (13,21) | 5805215/502829 | 5805215/502829 |
| (14,23) | 21687773/3605639 | 21687773/3605639 |

The largest normalized minimum among these 44 least sources is 319/13.
This is not a universal bound; the
[[research/g0_cycles/trace_integrality/selection_geometry/finite_tests|period-17 b=14303 least source]]
is outside the test. Both top attainment and strict gaps occur. No
uniform separator or ordinary-source inequality placing a hypothetical
source above it follows from this finite result.

## Four complete signed relation lattices

For D>1 define

```text
L_D={(a,c) in Z^2 : 2^a=+3^c or -3^c modulo D},
||(a,c)||=max(|a|/A,|c|/K).
```

Consider exactly two changed prefix positions i<j, each with height
change -1 or +1, and all other heights zero. Each numerator difference
term is a signed monomial in two and three. Vanishing modulo D
therefore requires a vector in L_D with c=j-i, 0<c<K and |a|<=A+1.
This necessity holds even when the two moves are only jointly legal.
It does not apply to arbitrary height changes or sums of three or more
changed-prefix terms.

The first successive minimum is one, attained by (A,K), at each of the
following four coprime count pairs. The exact second minima are:

| (K,A) | D | Second minimum | Attaining vector (a,c) |
| --- | --- | --- | --- |
| (17,27) | 5077565 | 18548/17 | (29432,-18548) |
| (19,31) | 985222181 | 978933/31 | (978933,-599991) |
| (29,46) | 1738366812781 | 196820965/29 | (312198736,-196820965) |
| (41,65) | 420491770248316829 | 8375467207106/13 | (41877336035530,-26414935037786) |

These are complete minima for this norm, not search cutoffs. Let T be
the order of two after identifying signs. The minimal positive
c-projection of L_D divides the prime K, since (A,K) is a relation.
A c=1 relation requires K*a=A modulo T. If gcd(K,T)>1 this has no
solution because gcd(K,A)=1. Otherwise its unique candidate is tested
directly for 2^a=+3 or -3 modulo D. This decides whether the projection
is one or K and supplies a basis containing u=(A,K).

For an independent basis vector w and v=q*w+n*u,

```text
||v|| >= |q| det(L_D)/(2AK).
```

To verify the bound, divide coordinates by A,K: the difference between
the two normalized coordinates is q det(w,u)/(AK), and their maximum
absolute value is at least half that difference. An explicit q=1
candidate bounds the second minimum and leaves only |q|=1 in all four
cells. The nearest integers to the center
-(w_1/A+w_2/K)/2 minimize the norm on that line. The checker verifies
the complete basis, determinant, reduction bound and displayed modular
relations with exact arithmetic.

Any two unit-height prefix moves as above would give a vector of norm
less than two, independent of (A,K), since the counts are coprime and
0<c<K. The second minima exclude it. This proves a four-cell,
two-term obstruction. It does not exclude the factored interval sums
in the [[research/g0_cycles/trace_integrality/joint_run_shifts/full_profiles|whole-pair construction]].

For an even-even count pair, the factors
F_-=2^(A/2)-3^(K/2) and F_+=2^(A/2)+3^(K/2) are odd and coprime.
One sign cannot satisfy the fold relation at nontrivial components of
both. More generally, a prime of the homogeneous cyclotomic factor
Phi_g(2^(A/g),3^(K/g)) not dividing g sees exact order g. This is a
conditional component fact, not an assertion that every needed prime
exists or that multi-term sums are excluded.

## What remains unsupported

Finite conditional hit rates do not describe hypothetical ordinary
sources with their full denominator cancelled. Overlapping profiles
have not been proved to obey independent Poisson laws. Fewer candidates
than residues do not classify every successful source-dependent
selector as a fixed grammar identity. Four relation lattices give no
growing-in-period second-minimum theorem.

In the period-30 pair family, the two full certificate charges reduce
to one residue modulo five, producing 49 admitted profiles out of 243.
Modeling that family as uniform in a group of order 125 would use the
wrong group. This exact factor explains why preserving jointly legal
blocks matters. It does not cancel the general ordinary residual or
prove ordinary selection. The missing input remains a source-derived
full-admitted profile in a strict-rank legal region.


## Scope of the certificate obstruction

A union of full-D-safe coefficient-transfer families cannot descend from
a denominator-least word. This does not classify all ordinary-conditioned
selection. A congruence valid on a whole word class transfers admission
to divisors; a strict-rank assertion proved only under D dividing R_e(3)
does not thereby transfer to the changed-forcing members. Branch choices
based on the full ordinary congruence remain possible. No exhaustive
classification of useful additional inputs follows from denominator transfer.

Let N be the complement of the certified class. Excluding every nontrivial
ordinary word in N is equivalent to L526, given leastness: a countercycle
would have a least member in N. Giving N an ordinarity-free description may
help attack it but does not remove this reverse implication. Localizing a
certificate proves ideal containment; it does not assign a discrete valuation
to every singular local algebra. The exponent of gcd(D,R_e(3)) is capped
by D, while a source-mode valuation need not be: for the ordinary repeated
word (2,2), D=7 and R_e=Y+4 vanishes identically on Y=-4 in Y^2=16.

## Size and vanishing-subsum tests

For an ordinary source write m=min x_i, M=max x_i and t=K/(3m).
The charge q of a selected one-run satisfies

```text
q >= 2^(S_p-1) 3^(K-p-1),
2^S_p/3^p = (x_0/x_p) product_(i<p)(1+1/(3x_i)) >= m/M,
D <= 3^K (exp(t)-1),
q/D >= m/[6M(exp(t)-1)] = [m^2/(2KM)] t/(exp(t)-1).
```

The first inequality uses 3^r-2^r>=3^(r-1); the product identity is
the actual sequence of source rows. The last factor is below one, so
m^2>2KM alone is not a sufficient threshold supplied by this estimate.
The exact sufficient threshold is m>6M(exp(t)-1). A lower bound on
individual positive charges cannot supply a vanishing subset sum in a
rank region; it does not rule out estimates for signed cancellations.

A full vanishing numerator need not have a nonempty proper vanishing
subsum. The actual 3x-1 cycle through 17, word (1,1,1,2,1,1,4), has
D=-139 and term residues (34,69,46,77,10,53,128) modulo 139.
None of its 126 nonempty proper subsets vanishes. The negative 3x+1
mirror has the same residues. For 5x+1, word (1,4) has residues (5,2)
modulo seven, and the words (1,1,5), (1,3,3) each have residues (1,1,1)
modulo three; these also have no proper zero. The 3x-1 cycle through
five has determinant -1 and is degenerate for this test. The
[[research/g0_cycles/trace_integrality/joint_run_shifts/period_projection|projection evidence]]
reconstructs all seven controls and their complete subset domains.
These counterexamples leave an ordinary positive-three-specific theorem
open. A rearranged numerator additionally needs literal exponent ordering
and admission at its target determinant; a proper subsum does not supply them.
