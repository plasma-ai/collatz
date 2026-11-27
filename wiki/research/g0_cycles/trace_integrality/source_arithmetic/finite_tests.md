---
name: research/g0_cycles/trace_integrality/source_arithmetic/finite_tests
desc: "Complete domains, exact integer reductions and sign-sensitive controls for the source-gap and residual arguments."
tags: []
sources: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T00:00:00Z
---

# research/g0_cycles/trace_integrality/source_arithmetic/finite_tests

***

The [[research/g0_cycles/trace_integrality/source_arithmetic/evidence/_index|shared
entry point]] recomputes every finite assertion used below. All checks
are author evidence and remain active under optimized Python. The
uniform statements are proved in L2640-L2643; finite sampling alone
does not supply their unbounded implications.

## Integer gaps and the four-low-phase reduction

For each of 3506 primitive exponent necklaces with 2<=K<=9 and
3^K<2^A<4^K, form its literal source at minimal positive forcing.
Check every canonical lifted row, integer gap, homogeneous edge, the
partial injection, at most 3q+2 missing edges, complete path coverage
and both full two-adic and three-adic path divisibilities. There are
1696 sources of canonical height at least three and 1153 with a
positive-length homogeneous path. None is a nontrivial ordinary source.

For ordinary sources with q<=4, the proof of L2640 gives the exact
cutoff K<2800 using tenth powers and monotonicity. Enumerating every
admissible (K,A) through 2800 with integer bit lengths leaves 657
cells, largest K=147, with gcd(K,A) values one through twenty-three.
The code separately follows all 4999 odd starts 3<=x<=10000 to one,
using exact valuations and only already verified tails. Its largest
unaccelerated visited value is 27114424 and longest new tail has 51
odd steps. Every count cell fails the resulting product bound with
minimum above 10000. No outside numerical verification limit is used.

## Bounded lift and complete mixed-forcing reconstruction

For q=1,2,3, source growth gives M<4m,6m,8m respectively. The last
uses the directly checked trajectories 3->5->1 and 5->1. L2643 gives
a mechanical word, coprime counts and the sharper gap support 2q+1.
The EIM cutoff and exact product bound give:

| q | cutoff | cells | largest K | height patterns | full-D hits | positive-exponent hits |
|---:|---:|---:|---:|---:|---:|---:|
| 1 | 300 | 10 | 17 | 150 | 2 | 0 |
| 2 | 500 | 37 | 41 | 18084 | 6 | 0 |
| 3 | 700 | 83 | 46 | 1242904 | 8 | 0 |

For each cell every choice of q positions and heights one or two is
tested, even when its geometry is inadmissible. Full-D divisibility
is imposed before literal reconstruction; each admitted modular
pattern has a nonpositive original exponent. A separate direct
composition checks all 63345 positive-exponent original models among
1261138 patterns, verifies the mixed-carry identity and rejects every
full-D closure. These two exact implementations belong to the same
author evidence and do not constitute independent review.

## Residual orders and fixed forcing

The two-letter test enumerates every divisor of 2^H-1 for 2<=H<=30,
not just primes or first-order residues. For each divisor it checks the
exact orders used in L2641. All 67 applicable small-source words and
the controls (31,31,1^75) and (1^17,13) are tested at every intermediate
height, with literal rows, source state gcds and original rank.

For ordinary H=30,Q=331, put J=(2^30-1)/331 and take the odd z states
just before high rows. A run of a low rows obeys

```text
w_next=3^a*(3*w+331)/2^(31+a),
a=v_2(3*w+331)-31>=0, v_3(w_next)=a.
```

The fixed additive 331 is coprime to three, giving the last exact
valuation. With n high rows and s low rows, A<2K gives s>29n.
The exact inequality 2^83<3^53 gives the exhaustive loose upper
bound s<52n for D>0. Apply gcd(K,A)=1 and the necessary 11|K.
For n=1 there are no cells. For n=2 the cell (77,137) has 38 cyclic
run words. For n=3 the cells (121,211),(143,233) have 5717. None has
an integer normalized anchor. Each candidate is also evaluated by the
original ordinary carry, verifying x=2J*w-1. Arbitrary n is not covered.

## Height images and complete windows

The small-source height census is exhaustive over the feasible
coupled profiles. It explicitly distinguishes the attained carry
image from its enclosing interval:

| source class | sources | nonzero profiles | integral modulo E | integral modulo full D |
|---|---:|---:|---:|---:|
| E=1 | 3244 | 450028 | 450028 | 0 |
| E>1 | 262 | 32419 | 1918 | 0 |

Here E=D/gcd(D,b). Thirty-six E>1 sources have an odd E-multiple in
the enclosing interval and no attained integral target. The three
large raw height boxes for 191,251,277 exceed the explicit two-million
cap and are not enumerated by this test. Their earlier complete
finite-graph certificates retain their own scope in the
[[research/g0_cycles/trace_integrality/source_descent/finite_tests|source-descent
evidence]]. Their window tests below have no such omission.

Every phase and proper-window length of all thirteen named controls
is tested through every closing exponent in the finite sign-correct
range. The recurrence interval equals the direct all-phase interval,
the rational extremal cap bounds every closing candidate, and each
admitted target is checked for positivity, exact forcing, primitive
period and maximum. Selected caps are:

| forcing b | K | global rational cap B_* | nonfixed proper-window occurrences |
|---:|---:|---:|---:|
| 233 | 8 | 152149/13 | 0 |
| 499 | 10 | 331835/13 | 0 |
| 191 | 24 | 65314462567/1015513 | 0 |
| 277 | 63 | 1423574236562839/2978678759 | 0 |
| 137264267 | 18 | 277950312141689999/5077565 | 17 |

The last source has one nonfixed return above its source maximum;
the cap and negative integer parameters retain it. At the last proper
window the 191,251,277 intervals are {0} at every source phase.
For b=233 the phase-zero interval cardinalities are
5852,1931,483,210,52,23,5. Nonempty intervals do not force closing.

## Controls and their scope

The complete control set contains 3x-1 through five and seventeen,
their literal negative 3x+1 mirrors, 5x+1 through thirteen and
seventeen, 181x+1 through twenty-seven and thirty-five, the five
changed-forcing sources with b=191,233,251,277,499, and the two
sources with b=2617 and b=137264267. The thirteen positive-source
words are regenerated from the retained exact inputs; the negative
mirrors use the same exponents and are checked row by row.

The 233/499 sources have one low phase and longest homogeneous gap
paths two and four respectively. They survive the graph constraint,
but the ordinary source product and convergence floor do not apply
at those forcings. The 191/251/277 controls have q=17,47,58 and no
positive-length homogeneous paths. Their globally least-rank
qualifications remain as retained in the earlier
[[research/g0_cycles/trace_integrality/controls|rank-control account]]:
251 is least only under its stated minimum restriction, not globally.

The negative sign in 3x-1 changes the product bound, and the
homogeneous multiplier for 5x+1 is five. Negative ordinary cycles do
not satisfy the positive-band hypotheses. No argument here silently
discards these controls or reclassifies their forcing.
