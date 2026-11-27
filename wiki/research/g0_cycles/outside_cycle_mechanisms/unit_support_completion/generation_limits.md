---
name: research/g0_cycles/outside_cycle_mechanisms/unit_support_completion/generation_limits
desc: |
  Exact selector tests, dense rejected products and contraction repairs locate the missing use of positive ordinary cyclic incidence.
tags: []
sources: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T16:52:03Z
---

# research/g0_cycles/outside_cycle_mechanisms/unit_support_completion/generation_limits

***

The target remains exclusion of nontrivial positive ordinary cycles.
The [[research/g0_cycles/outside_cycle_mechanisms/unit_support_completion/_index|whole
support-generation sketch]] fixes the prime support before generation and
accepts a product $P/Q>1$ only when its reduced gap is $1$.
Everything here is author-recorded. Conclusions using the complete
integer-neighbor enumerator remain conditional on L7856; no independent
standing is inferred. The [shared evidence](../../../../theory/g0_cycles/unit_support/L7862_dense_rejected_products/evidence/_index.md)
recomputes all finite domains below.

## Sources and conventions

Positive-neighbor ratios always mean the larger member of a unit pair
divided by the smaller. Oriented ratios instead mean
$(mn+c)/(mn)$, so negative-offset oriented ratios are below $1$.
The following are actual cycles in successor order:

| Name | $(m,c)$ | Odd states |
| --- | --- | --- |
| T1 | $(3,1)$ | $1$ |
| M5 | $(3,-1)$ | $5,7$ |
| M17 | $(3,-1)$ | $17,25,37,55,41,61,91$ |
| F13 | $(5,1)$ | $13,33,83$ |
| F17 | $(5,1)$ | $17,43,27$ |
| F1 | $(5,1)$ | $1,3$ |

BAL65 is the eight-row ordinary product-balanced noncycle with inputs
$(65,7,11,17,7,11,17,13)$ from L7854. P143 uses the five consecutive
inputs $(143,215,323,485,91)$; P2375 uses the seven consecutive inputs
$(2375,3563,5345,4009,3007,4511,6767)$. R47 uses integer states
$(65,121,205,331)$, offset $47$ and word $(1,1,1,4)$; division by
$47$ gives its rational unit cycle. R47 is never counted as an
ordinary integer unit source.

## Whole-period selectors and their quantitative limits

[[theory/g0_cycles/unit_support/L7865_period_selector_height/_index|L7865]]
proves the exact twist formula and height bound for
$h=h_0+q(\mathbf1-ke_j)$. On each listed comparison source, take as
bases every coordinate vector and every distinct signed-triple vector
$e_a+e_b-e_d$, with $a\le b$ and $d\notin\{a,b\}$.
For each base and position, test every nonzero integer $q$ satisfying
$1<R_{h_0}(\prod\rho_i/\rho_j^k)^q\le2$. Rational doubling and
bisection find both endpoints; no floating-point cutoff is used.

| Source | Candidate vectors | Pass modular filter | Accepted vectors | New eligible pairs |
| --- | ---: | ---: | ---: | ---: |
| M5 | 264 | 20 | 12 | 0 |
| M17 | 74207 | 234 | 0 | 0 |
| F13 | 2344 | 56 | 9 | 0 |
| F17 | 6826 | 252 | 9 | 0 |
| F1 | 42 | 12 | 12 | 0 |
| BAL65 | 33787 | 689 | 0 | 0 |

The filter requires $P\equiv1\pmod p$ for each prime dividing the
prospective reduced denominator $Q$; final acceptance still checks
$P-Q=1$ exactly. These are counts of tested vectors, not necessarily
distinct ratios. A finite null test and an exponential height lower
bound do not exclude all source-dependent selectors.

[[theory/g0_cycles/unit_support/L7866_squareclass_neighbor_budget/_index|L7866]]
sharpens the integer consumer: a nonzero square class $c\subseteq S$
has at most $2^{s-|c|-\mathbf1_{\{2\notin c\}}}$ integer-neighbor
parameters. This is an upper bound, not a source-forced supply.
The complete supports
$\{2,3,5,7\}$, $\{2,3,5,17,43\}$,
$\{2,3,5,11,13,83\}$, $\{2,3,5,7,11,13,17\}$ and
$\{2,3,5,7,11,13\}$ have respectively $23,20,36,108,68$
neighbors and maximum per-class occupancies $3,3,3,5,4$.
These small examples give no universal near-saturation theorem.

Concentration in one class is a narrower possible quantitative target,
but its first controls require an orientation-sensitive supplier.
For a literal multiplier-three cycle, write $c_i=[n_i]$ for its prime
square class. The row class and the class of any reduced product satisfy

\[
 [\rho_i]=[3]+a_i[2]+c_i+c_{i+1},\qquad
 [P_hQ_h]=\sum_i h_i([3]+a_i[2])
          +\sum_i(h_{i-1}+h_i)c_i.
\]

These follow directly from $\rho_i=2^{a_i}n_{i+1}/(3n_i)$ and
reduction modulo two of every prime exponent. Numerator-denominator
cancellation does not change the square class.
In $S=\{2,3\}$, the trivial row has pair $(3,4)$ and class $\{3\}$.
In $S=\{2,3,5,7\}$, the negative cycle gives pairs $(14,15)$ and
$(20,21)$, with classes $\{2,3,5,7\}$ and $\{3,5,7\}$.
L7866's conditional ceiling is one for each of these classes, already
occupied by the displayed pair. Thus an extra-row assertion independent
of orientation and nontriviality would contradict the controls under
that consumer. For a hypothetical cycle with pairwise-coprime
squarefree states greater than one, the ceiling for a source row's
class is $2^{\sum_{j\notin\{i,i+1\}}\omega(n_j)}\ge2^{k-2}$.
The class refinement does not itself create an inexpensive supplier:
one still has to force accepted products in a suitable class and prove
enough distinct outputs. It remains an alternative target, not a
universal obstruction to concentration.

## Conductor congruences retain only a product relation

If a prime $p\mid D=2^A-m^k$ is outside a unit source's support,
the oriented ratios satisfy

\[
 \prod_i r_i\equiv1\pmod p,\qquad
 r_i-1=\frac{c}{mn_i}\not\equiv0\pmod p.
\]

Thus the whole product relation does not put each generator, the
generated group, or the weight-one coset into the identity residue.
For M17, $D=-139$ and the residues are
$(110,64,6,17,114,61,29)$. Both their group and their weight-one
coset are all $138$ nonzero residues. Inverting the generators to
the positive-neighbor convention does not alter that conclusion.
For F13 and F17, $D=3$ and some states are divisible by $3$, so not
all ratios are units modulo $3$. M5 has $D=-1$.

R47 instead has all four oriented ratios equal to $1$ modulo $47$,
because $47$ divides its integer offset. This is the nonunit-offset
obstruction of L7859, not a congruence available for offset $1$.
A selective whole-cycle conductor argument is still unknown.

## A small real logarithm does not force a unit gap

Enumerate all weight-one vectors with $|h_i|\le B$ and test the exact
windows $1<R_h\le1+1/H$ for $H=1,10,100,1000$. At the largest
stated box, the $H=1000$ counts after the ordinary valuation filter are:

| Source | $B$ | Vectors with eligible valuations | Accepted vectors |
| --- | ---: | ---: | ---: |
| M5 | 12 | 0 | 0 |
| M17 | 2 | 83 | 3 |
| F13 | 12 | 2 | 0 |
| F17 | 12 | 2 | 0 |
| BAL65 | 2 | 237 | 0 |
| P143 | 3 | 63 | 2 |
| P2375 | 2 | 3814 | 8 |
| R47 | 3 | 1 | 0 |

The code also checks smaller boxes $B=1,2,3$ when the dimension is
below seven, $B=1,2$ otherwise, and $B=6,12$ when the dimension is
at most three. Repeated BAL65 states do not create distinct pairs.
The recorded sum of $1/Q$ is only a diagnostic, never a probability law.
On P143 the eligible-valued vector $(-2,0,-1,3,1)$ yields

\[
 R=\frac{7673224516013056}{7672998776671875},
 \qquad P-Q=225739341181.
\]

More decisively,
[[theory/g0_cycles/unit_support/L7862_dense_rejected_products/_index|L7862]]
constructs an infinite dense affine log lattice on the actual ordinary
path $31\to47\to71\to107$. Every member has weight one and correct
$2,3$-valuations, but every reduced gap is divisible by $7$.
This preserves positive ordinary integrality of the source while
showing why real approximation alone misses additive acceptance.
It does not use cyclic closure.

Conditionally on the complete Pell enumerator, that path's full
support has exactly

\[
 X_S=\{1,2,3,8,31,47,71,93,107,141,213,1457\}.
\]

Intersecting their valuation vectors with the exact integer column
lattice of the source ratios leaves $\{93,141,213\}$. Adjoining $2,3$
leaves $\{1,2,3,8,93,141,213\}$. The evidence computes a Hermite
basis, solves each membership equation exactly and checks integral
coordinates. This is an all-product classification for this path,
not an exponent box and not a classification of possible cycles.

## Multiplier-three seeds

The identities $3+1=4$ and $3^2-1=8$ suggest universal $2,3$-unit
seeds. The one-row test takes each source ratio to power $1$ or $-1$
and multiplies by $2^a3^b$, with $a,b\in[-12,12]$, on T1, M5, M17,
F13, F17, BAL65 and R47. It gives no new ordinary row.

The two-row test takes every pair of distinct source positions,
both powers nonzero in $[-4,4]$, and fixes the $3$-power by
$v_3(R)=-1$. There is at most one dyadic adjustment in
$1<R\le4/3$; test it exactly. On M5, M17, F13, F17, BAL65,
P143, P2375 and R47 it gives no new ordinary row beyond the source
and universal trivial row. These narrow recipes do not classify all
seed-assisted products; the complete path-of-31 example supplies a
separate all-product obstruction to uniform growth on ordinary paths.

## Contraction repairs and the missing periodic input

[[theory/g0_cycles/unit_support/L7863_endpoint_contraction/_index|L7863]]
provides the support-preserving row $7\to11$ from endpoints $91,143$
of P143, with gcd $13$. It also proves that transitive natural
permutation matching returns only the original source cycle. Its
five distinct normalized rows have equal products without actual
matching. A valuation character excludes the missing successor
$11\to17$ from the entire seeded source group.

[[theory/g0_cycles/unit_support/L7864_offset_homogenization/_index|L7864]]
repairs the raw loop to a strictly smaller positive rational cycle.
Its common denominator is $|D|/\gcd(|D|,B)$, where $B$ is the
weighted excess of the offsets above one. For a single chord this
becomes $|D|/\gcd(|D|,g-1)$. The P143 loop becomes
$(323,491,743,1121,211)/13$ and introduces numerator primes
$59,211,491,743$. Winding one fixed chord around complete source
periods cannot force eventual acceptance: only finitely many of the
growing conductors can divide $g-1$.

Full original-prime saturation repairs the valuation-character block,
but the new path $7\to11\to17\to13\to5\to1$ reaches the trivial cycle.
It is also not a forward-closure theorem: the forward-closed orbit of
$7$ supplies the supported row $121\to91$, whose successor is $137$,
outside its support.

Two diagnostic searches tested genuinely closed unit sources. The
first follows odd starts at most $2500$ for odd multipliers from $3$
through $31$ and both signs, with $2000$-step and $10^{14}$-height
cutoffs, merges visited portions, and tests found cycles of length
at most $50$. The second enumerates primitive exponent words with
$(r,A_{\max})=(4,36),(5,28),(6,26),(7,24),(8,22)$, using the
unit product inequalities to determine the possible odd multiplier.
Among its $1173488$ candidate words it finds only M17 at these
primitive lengths. Neither search finds a proper accepted gcd chord.
These searches do not settle the unknown positive periodic domain.

## Exact open link and scope of a repair

Every original control cycle survives. Negating a positive $3x-1$
cycle gives a negative $3x+1$ cycle with identical absolute supports
and inverse oriented ratios. Positive nontrivial $3x+1$ sources
satisfy $3^k<2^A<4^k$, whereas positive $3x-1$ sources have
$2^A<3^k$, and positive $5x+1$ sources have $2^A>5^k$.
These are available separating inputs, not an exhaustive list of
possible multiplier-specific arithmetic. No tested mechanism
consumes them to force the required supplier.

The remaining count link is to force more than $2\cdot3^{s-2}$
eligible rows from every hypothetical nontrivial positive ordinary
cycle, conditional on the counting consumer. The alternative descent
link must force a smaller nontrivial integral cycle.
[[theory/g0_cycles/unit_support/L7867_accepted_loop_descent/_index|L7867]]
shows that a proper simple accepted loop is automatically nonconstant
after normalization. Integrality would contradict a source of least
maximum, even if the descendant's prime support changed. Thus the
remaining obligations are selection and integrality, not a separate
support-preservation or nontriviality theorem. Pairwise-coprime source
states would defeat proper endpoint contraction; such hypothetical
positive cycles are not excluded by this method.

The [[research/g0_cycles/outside_cycle_mechanisms/unit_support_completion/signature_budget|accepted-loop and signature-budget analysis]]
tests joint selection of several exceptional offsets in the complete
finite raw graphs and records the positive even-defect system for
integrality. All fifteen retained proper-loop records fail its
necessary height condition. This does not settle source-forced
selection on an unknown periodic source. The same analysis gives a
uniform pair-rank budget accounting for factor splitting, and tests
cyclic arc-power selectors and higher-arity products. None yet forces
the supplier required by either closing argument.
