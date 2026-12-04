---
name: research/models_computation/constructive_cycle_residuals/periodic_comparisons/minimum_pinning/height_fibres
desc: "A primitive maximal-cofactor counterexample and exact fixed-mean height catalogues with the ordinary component still open."
tags: []
sources: []
created: 2026-10-29T17:48:34Z
updated: 2026-10-29T17:48:34Z
---

# research/models_computation/constructive_cycle_residuals/periodic_comparisons/minimum_pinning/height_fibres

The [minimum-pinned comparison construction](catalogue.md) leaves a
strict nonzero supplier open. A possible repair is to exploit complete
source divisibility and positive height before counting comparisons.
Primewise zero avoidance and period rigidity fail in the concrete forms
below. Retaining the actual height fibre gives a valid fixed-mean
reduction, but no uniform ordinary-source exclusion.

## Prime fibres retain positive primitive sources

At (K,A)=(8,13), the original conductor is D=1631=7*233.
Among all 792 positive exponent compositions, 120 primitive words have
rho_0=0 modulo 7. One complete minimum-rooted example is
(1,1,1,1,1,1,2,5), with rho_min=6433 and minimum 919/233>1.
It has both minimum-edge pins. A conductor prime with a short order
of two therefore need not have an empty zero fibre.

At (12,20), D=517135, the prime 5 has 16020 zero words, 15984
primitive. At (5,8), prime 13 has none among the 35 compositions.
These counts use the coupled numerators of complete words, not
independent residue choices. They imply no uniform statement about
simultaneous divisibility by the whole conductor.

## Maximal period-cofactor rigidity fails

Take coprime positive k,a with q=2^a-3^k>0 and an integer d>1.
Put K=dk,A=da,D=2^A-3^K and F=D/q. A repeated base word has
F dividing every source numerator. The converse, that this divisibility
and minimum above one force repetition, is false even for d=gcd(K,A).

The complete counterexample is

    w=(1,1,1,3,1,1,1,1,1,2,1,2,1,2,5).

Here K=15,A=24,D=2428309, (k,a)=(5,8), q=13 and
F=186793=2^16+2^8*3^5+3^10. The original numerator list is

    (24469883,37918979,58092623,88353089,33435947,
     51368075,78266267,118613555,179134487,269915885,
     203043991,305780141,229942183,346127429,260202649).

Division by F gives

    (131,203,311,473,179,275,419,635,959,1445,
     1087,1637,1231,1853,1393).

Every coordinate has denominator 13. The minimum is 131/13>1;
the fifteen coordinates are distinct and the exponent word is primitive.
The incoming exponent is 5 and outgoing exponent 1. The exact
positive-height inequality holds strictly. This refutes the stated
cofactor-rigidity premise, not ordinary-cycle exclusion: the source
is rational and nonintegral. The evidence reconstructs the original D
and every numerator from the word, then verifies these properties.

## The height-fibre repair

If F divides rho_0, it divides every rho_i: F is odd and the complete
recurrence is 2^e_i rho_(i+1)=3rho_i+D. Thus y_i=rho_i/F are
odd integers on one native 3y+q cycle, with x_i=y_i/q and

    2^e_i y_(i+1)=3y_i+q.

For a source of exponent mean a/k, the exact product inequality gives

    (3y_min+q)^k >= 2^a y_min^k.                  (H)

This bound is independent of the period multiple d. Conversely a
3y+q cycle of this mean reconstructs a rational 3x+1 source x=y/q;
its full conductor is retained by reconstructing the entire word.

Let B(k,a,q) be the largest nonnegative integer satisfying (H).
The ratio 3+q/y decreases strictly for y>0 and tends to 3, while
2^(a/k)>3. Hence B is finite. An explicit search endpoint follows from
log(1+q/3^k)>=q/2^a and
log(1+q/(3y))<=q/(3y): (H) implies B<=k*2^a/3.
Both elementary logarithmic inequalities follow by integrating 1/(1+t).
Exact integer powers and binary search certify the final endpoint;
no floating-point estimate determines inclusion.

A source with minimum above one therefore starts at an odd y in (q,B].
Follow each candidate under the actual accelerated 3y+q map. Dropping
below the candidate excludes its being a cycle minimum. A repeated
state identifies its primitive cycle; a repeat away from the start
excludes that start. For a return to the start, check the exponent mean
of the whole cycle. An undecided trajectory remains unresolved. This
is a finite reduction in candidate starting points; it does not prove
termination of all candidate trajectories uniformly in k,a.

The four exact finite catalogues have no unresolved candidates:

| (k,a) | q | Exact B | Largest trajectory length | Primitive cycles of the required mean, minimum above one |
| --- | ---: | ---: | ---: | --- |
| (3,5) | 5 | 28 | 8 | two of length 3 |
| (5,8) | 13 | 413 | 37 | seven of length 5, one of length 15 |
| (7,12) | 1909 | 6785 | 43 | 66 of length 7, four of length 14 |
| (8,13) | 1631 | 19319 | 58 | 99 of length 8, twelve of length 16, four of length 24 |

For q=13 the complete possible y-minima at mean 8/5 are
131,211,227,251,259,283,287,319. The height reduction and terminating
return checks classify these fixed means at all period multiples,
not merely words through a length cap. The exact cycle words and all
candidate outcomes are retained and recomputed in the evidence.

## Exact remaining gap

The ordinary component is q dividing y. For odd n, since q is odd,

    T_q(qn)=q T_1(n),

including the exact halving exponent. That subgraph is a scaled copy
of the original Collatz problem. The fixed-mean bound supplies finitely
many possible minima, but no uniform exclusion or return invariant as
the mean approaches log_2(3). A uniform exclusion of the relevant
ordinary recurrent components would still solve the cycle target.
The retained rational catalogues neither establish that exclusion nor
refute the possibility of a new source-dependent invariant.
