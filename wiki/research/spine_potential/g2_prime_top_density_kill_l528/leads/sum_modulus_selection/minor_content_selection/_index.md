---
name: research/spine_potential/g2_prime_top_density_kill_l528/leads/sum_modulus_selection/minor_content_selection
title: Common minor content and integral congruence lifts
desc: |
  Tests the common-content circuit bound on actual signed low-collision
  jump windows. A cyclic pivot quotient gives a different full rational
  spanning construction from congruence lattices. Complete residue
  covers and original-coordinate anchor completion isolate arithmetic
  inputs. An all-witness obstruction and a first-failure selector make
  level selection part of the remaining universal height argument.
  Division at one completes a short sum-zero space or forces a long
  exact prefix with a same-prime unit constant coefficient.
tags: []
sources: []
created: 2026-10-20T20:15:55Z
updated: 2026-10-21T03:58:33Z
---

# Common minor content and integral congruence lifts

[[research/spine_potential/g2_prime_top_density_kill_l528/leads/sum_modulus_selection/_index|..]]

[[research/spine_potential/g2_prime_top_density_kill_l528/leads/sum_modulus_selection/minor_content_selection/evaluation_division/_index|evaluation_division/]]: Dividing short sum-zero relations by 1-X gives a full rational
kernel span at rate c=9/2 unless their space is one interval of
shifts. At an actual low-score jump its primitive generator has
a unit constant coefficient at the same prime. Short-space supply
and the later first-discrepancy budget remain open.

[[research/spine_potential/g2_prime_top_density_kill_l528/leads/sum_modulus_selection/minor_content_selection/evidence/_index|evidence/]]: Exact tests of a modular prefix with no rational lift and a short
two-boundary closed space at actual signed low-collision jumps.
Checks boundary completion, the whole integral projection operator,
literal qualifications and corruption controls.

[[research/spine_potential/g2_prime_top_density_kill_l528/leads/sum_modulus_selection/minor_content_selection/first_failure_selection|first_failure_selection]]: An actual low-collision window forces every escape and full span above
rate five. A first recurrence failure selects a later actual level
with an integral escape. Long exact prefixes suffice without minimality;
their occurrence and the weighted first-failure budget remain the
source-arithmetic alternative to prove, at the fixed rate c=9/2.

[[research/spine_potential/g2_prime_top_density_kill_l528/leads/sum_modulus_selection/minor_content_selection/prefix_lifting_and_shift_completion|prefix_lifting_and_shift_completion]]: A qualifying jump separates modular and exact prefix recurrences.
Two boundary equations give a quantitative full-span completion, and
one boundary gives a long exact prefix. Two-boundary closure survives
on a qualifying short space. An evaluation-image content ratio states
the remaining integral cost explicitly.

[[research/spine_potential/g2_prime_top_density_kill_l528/leads/sum_modulus_selection/minor_content_selection/residue_cover|residue_cover]]: A complete residue-cover test improves one full span but fails on a
concentrated quotient. Integer column-image generation and rounding
in the original kernel give a surviving completion construction.

[[research/spine_potential/g2_prime_top_density_kill_l528/leads/sum_modulus_selection/minor_content_selection/transient_selection|transient_selection]]: A qualifying bad window separates finite recurrence order from
connection degree. A long exact prefix removes the minimality
requirement altogether and retains an integral selector at c=9/2.

***

**Standing.** Elementary author arguments and exact finite evidence
by Plasma AI, tier 0. L784 proves the integral lifting construction.
L799 refutes the all-level common-minor estimate on one actual
qualifying window and supplies a short full integral span on that
same window. L800 refines the lift using the actual column image and
a complete residue cover. L801 tests that cover on two qualifying
inputs, and L802 proves original-coordinate anchor completion. L803
certifies an actual qualifying level where every full span and every
escape exceeds2^(5r), then a later qualifying selector of height385.
L804 proves the conditional first-failure construction with fixed
rate c=9/2, including a weighted budget allowing growing recurrence
weight. L805 removes its minimality requirement after a long exact
prefix, retaining the same fixed rate and same-level certificate.
The uniform unbounded-level height assertion remains open.

## Target and editable proof sketch

Use the
[[research/spine_potential/g2_prime_top_density_kill_l528/leads/sum_modulus_selection/_index|sum-modulus
criterion's]] conventions

```text
M_r[i,k]=a_(2r+1+i-k),  0<=i<r, 0<=k<=2r,
a_j in {-1,1},  Lambda_r=ker_Z M_r,
beta=log_2(243/128).
```

A qualifying level is an actual difference-complexity jump over one
prime p in {5,23}, with

```text
g_n=a_n-a_(n-1), n>=2,
L_g(N_1+1)>L_g(N_1), r=ceil((N_1+1)/2),
rank_Fp M_r=r, rank_Fp [M_r;ones]=r+1,
E_r=max(7R-beta(i+k))<r/10.
```

The maximum includes both signs and all agreeing interval pairs
inside [1,3r], with i,k,R>=1. The prime and level are the same
in every condition. The target is one fixed c<5, independent
of source and level, such that every source in the remaining
class has an unbounded set of its actual qualifying levels
carrying either an integral modular escape of height at most
2^(cr), or integer vectors at that height spanning the entire
rational kernel. The proposed rate here is c=9/2.

The first proposed construction divides circuit relations by the
gcd of all maximal minors. Its exact height is controlled by
content-normalized minors. The second construction replaces an
individual free coordinate by a pair of free coordinates and
solves their integral congruence before taking the pivot inverse.
The latter is a genuine integral lift, proved in
[[theory/g2_divergence/L784_cyclic_congruence_kernel_span/_index|L784]],
rather than a small real solution awaiting denominator clearing.

The finite discriminator compares the common-content estimate
with the second construction at the same qualifying input, with
the fixed height rate c=9/2. It is settled by
[[theory/g2_divergence/L799_minor_content_height_separation/_index|L799]]:
the first bound fails above even c=5, while the second construction
meets c=9/2. Neither fact proves an eventual or unbounded selection
theorem. The [[research/spine_potential/g2_prime_top_density_kill_l528/leads/sum_modulus_selection/minor_content_selection/residue_cover|residue-cover
and anchor-completion investigation]] supplies the next concrete
arithmetic construction. A certified sixteen-column cover improves the
large finite span, but a concentrated actual r=613 quotient refutes the
same small-cover premise for every anchor subset in its natural chart.
Rounding against actual integral anchor relations, with certified
column-image generation, succeeds on both inputs. The
[[research/spine_potential/g2_prime_top_density_kill_l528/leads/sum_modulus_selection/minor_content_selection/first_failure_selection|first-failure
investigation]] supplies the decisive next comparison: an all-witness
obstruction at r=8191 rules out every all-level anchor choice below
rate five, while a later actual level r=12287 has an integral escape
of height385. The construction selects a first recurrence failure
and proves the new level's actual jump and same-prime ranks.

The [[research/spine_potential/g2_prime_top_density_kill_l528/leads/sum_modulus_selection/minor_content_selection/transient_selection|transient
test]] separates the finite recurrence order from its connection
degree on another actual bad window. L805 proves that a sufficiently
long exact prefix is enough, even for a nonminimal recurrence. The
remaining universal obligation is source-arithmetic: obtain unbounded
AC/A4 levels, or unbounded long exact recurrence prefixes whose first
failures satisfy L805's modular unit and weight or ordered discrepancy
budget. The latter yields SM(a) directly. Neither alternative is a
consequence of the finite tests alone.

The [[research/spine_potential/g2_prime_top_density_kill_l528/leads/sum_modulus_selection/minor_content_selection/prefix_lifting_and_shift_completion|prefix-lifting
and shift-completion investigation]] tests the inverse steps. A preceding
field recurrence need not have any rational lift at its order, even at
an actual qualifying jump. From r supplied integral directions of height
H, two boundary circuits instead construct a missing direction at height
at most12rH^3 whenever an admissible shift leaves their rational span.
For H<=2^r this gives the same c=9/2. Closure with one independent
boundary yields a long exact prefix; closure alone with two does not. A
qualifying short-space control retains both boundaries. For the exact
sum-zero space, the remaining last-direction cost is bounded by the
explicit ratio (D_M/g_M)/(D_[M;ones]/g_[M;ones]) plus the rounding cost.

The [[research/spine_potential/g2_prime_top_density_kill_l528/leads/sum_modulus_selection/minor_content_selection/evaluation_division/_index|division
construction]] resolves the genuinely bad two-boundary case when the
supplied short space is the entire sum-zero kernel S0. Dividing its
relations by1-X and combining two constant convolution windows either
completes the whole rational kernel at height4r^3H^2, or forces
S0=G Q[X]_(degree<=r-1). At an actual low-score jump, this primitive
G has G(0) a unit at the same prime and gives the exact L805 prefix
with L=r and m=3r-1. H<=2^r retains c=9/2. The surviving suppliers
are the r short directions spanning S0 and the first later discrepancy's
unit and complete quantitative budget. Neither follows from the
construction or its finite controls alone.

## The circuit identity and the exact quantitative question

For any full-row-rank integer matrix M of size r by n, put

```text
g=gcd{|det M_J|: |J|=r}, D=max{|det M_J|: |J|=r}.
```

Fix a nonsingular column minor B=M_I. For each j outside I,
put det B in free coordinate j, -adj(B)m_j in the pivot
coordinates, and zero in the other free coordinates. Multiplying
by M gives zero. Every coefficient is a maximal minor, up to
sign, so division by g gives an integer kernel vector. Their
free coordinates form a nonzero diagonal matrix. Consequently
the n-r vectors are independent and span ker_Q M, with height
at most D/g.

This uses neither a product-of-heights bound nor a covolume
estimate for the last independent direction. A gcd of sampled
minors is only a multiple of g: it gives a lower bound on D/g
and cannot justify division of every circuit. A proved common
divisor gives the opposite, upper-bound direction.

The strong finite hypothesis refuted by L799 is

```text
D/g <= 2^((9/2)r) at every qualifying level.              (MC)
```

The minimal consumer instead needs a fixed rate at an unbounded
set of actual levels for each source. The counterexample to (MC)
refutes only the displayed all-level estimate. Even a
coefficient above 2^(5r) in one pivot family would not be an
all-witness lower bound, nor would it rule out a better pivot.

## A cyclic pivot quotient changes the construction

For sign matrices every column belongs to the parity lattice

```text
P={y in Z^r: y_i=y_0 modulo 2 for all i}.
```

Its index in Z^r is 2^(r-1). Choose a sign pivot B and write
delta=det B/2^(r-1). Suppose an integer row w satisfies

```text
sum_i w_i is even,
w B=2delta e_l^t,
gcd(delta, w m_j0/2)=1
```

for one free column j0. Then y -> w y/2 modulo |delta|
identifies P/B Z^r with Z/|delta|. In particular, all columns
of M generate P and g=2^(r-1).

For another free column j, set

```text
t_j=(w m_j/2)(w m_j0/2)^(-1) modulo |delta|,
K_j={(x,y) in Z^2: x+t_j y=0 modulo |delta|}.
```

Two independent vectors in K_j give two integral kernel
vectors by placing x,y in free coordinates j0,j and
-B^(-1)(x m_j0+y m_j) in the pivot coordinates. The quotient
identity proves integrality of every pivot coefficient. The
union over all j spans the full rational kernel because its
free projections span every coordinate plane containing j0.

If all displayed pairs have height at most T and coefficient
1-norm at most S, Cramer's rule gives the common bound

```text
max(T, S r^(r/2)/(2^(r-1)|delta|)).                     (CL)
```

The proof and the more general integer-matrix formulation are
on L784. Exact two-dimensional lattice reduction may propose
the pairs; congruences, their nonzero determinants, and (CL)
are the certificates. The proof assumes no height theorem
about a reduced basis.

L784 also allows a finite kernel of size h in the quotient
map. The free coefficients are then multiplied by h, and
the bound is max(hT,S D_A/d), where
d=|det B|/(2^(r-1)h) and D_A=D/2^(r-1).
The congruence is still solved before the pivot inverse.
This retains the exact integer clearing factor instead
of assuming that the pivot cokernel is cyclic.

## The finite comparison

L799 retains a literal word at r=12288 with an actual F_5
complexity jump at N_1=24574, direct window ranks r,r+1,
and a complete signed scan giving

```text
E_r < 11494/250 < r/10.
```

For the pivot I={r+1,...,2r}, the exact character has h=1
and a unit free-column value. Hence the common content is
exactly 2^(r-1), and

```text
2^64270 <= |det M_I|/2^(r-1) < 2^64271.
```

In particular D/g>2^(5r), since 5r=61440. Every
common-content-normalized circuit from this pivot has
that large free coefficient. The check does not
enumerate all maximal minors: the unit character
certifies their gcd.

For each of the other 12288 free columns, two independent
congruence pairs were checked. Their largest coordinate
is below 2^32142 and largest 1-norm below 2^32143.
The resulting 24576 integral vectors span all ker_Q M.
Their common height is below 2^41602, and therefore
below the stipulated 2^((9/2)r)=2^55296.

The decisive replacement is joint cancellation in two
free coordinates before lifting. It retains the full
last independent direction. It does not use a
product-of-heights bound, a list of short nonescaping
directions, or a small real inverse as an integral
certificate. The exact literal input, algorithmic
reductions, full replay command and limitations are
on L799 and its evidence page.

## Same-level SM interface

The lifts use the original coordinates 0,...,2r. Thus
each is a polynomial Q of degree at most 2r in Lambda_r,
at the same qualifying level and prime as the rank tests.

If (CL), L800's complete-cover bound, or L802's anchor-completion
bound is at most 2^((9/2)r) at unbounded qualifying levels,
the full span meets SM(b). For a proposed fixed realizer z,
SM0 gives A=-27(115z+154) and F_2=A/230, with A/2 an
integer prime to 115 in that interface. Eventually

```text
2^(21r+8) > (|A|+230)(2r+1)(2r+2)2^((9/2)r)243^(2r).
```

Indeed 243<2^8 reduces this to eventual domination of the
fixed quadratic factor by 2^(r/2+8). SM1 therefore
annihilates its rational linear evaluation functional
ell(Q)=(A/2)N_Q-115N_P on the displayed family, hence on the whole rational
kernel. Saturation of the integer kernel and fullness modulo
the same p identify its reduction with ker_Fp M_r.
Nontrapping supplies an arbitrary-height integral vector whose
sum is nonzero modulo p. SM2 forces its sum to be divisible
by 115, a contradiction.

This composition consumes SM0--SM2, THEOREM U and I.5/(0.1)
through the sum-modulus lead at their candidate author standing.
No displayed short vector is required to escape individually in this
SM(b) branch. L804's first-failure branch instead constructs an actual
integral Q with Q(1)=2d^r prime to23, with the same fixed rate c=9/2.
The selected actual level, ranks, polynomial window and escape all
refer to its new unshifted r. SM1 and SM2 then contradict that sum
directly, giving SM(a) without a further integral-lifting step.
For a source which is not eventually periodic, unbounded
E_r>=r/10 is the separate high-score branch supplied by
[[theory/g2_divergence/L797_sign_run_rational_bound/_index|L797's
accepted tier-1 rational-value exclusion]]. No L683 premise
is used. The uniform low-score height implication, the passage
beyond pair balance, P5 and L528 remain open.

## Failed attempts and the next discrimination

The common-content attempt fails because the forced
parity divisor is the whole common divisor in L799.
It does not absorb the large pivot determinant.
Increasing an all-level rate while keeping it below
5 cannot repair this input. This does not exclude
a better pivot or primitive normalization of each
individual circuit, and it says nothing by itself
about a per-source unbounded subsequence.

The replacement cyclic-quotient construction succeeds
on the same input. It should not be promoted to a
uniform theorem on the strength of that success.
For a two-dimensional congruence basis of determinant
d and maximum coordinate T, one necessarily has
d<=2T^2. Thus the square-root determinant cost is
real; two-dimensional reduction alone gives no fixed
exponential rate as r grows.

A cyclic quadratic-character construction was considered
because its Gram matrix and determinantal content are explicit.
Using period 2r+1 makes the intervals starting at 1 and 2r+2
agree for r-1 letters inside [1,3r]. Their score exceeds
5r-9. Thus this construction is outside the required low-score
class for r>=2. Its large determinant would not test (MC).
The replacement test uses a literal sign word and
certifies all qualification conditions before its height test.

The prior failures remain relevant at their recorded standing:

- The [[research/spine_potential/g2_prime_top_density_kill_l528/leads/sum_modulus_selection/primitive_order_basis/_index|primitive
  factor-16 law]] fails at actual qualifying levels 569/570:
  138H_569<H_570<139H_569. Both displayed generators remain
  below 2^(5r). The recurrence and rational spanning argument
  survive; fitting another local multiplier does not repair
  the failed cancellation premise.
- The [[research/spine_potential/g2_prime_top_density_kill_l528/leads/sum_modulus_selection/restricted_minima/_index|r=613
  quotient]] has r independent height-one nonescaping
  directions, while every escaping vector has height above
  2^704 and an escaping lift exists below 2^708. This last
  direction is still inside 2^(5r). Counting the short
  directions or using a geometric mean does not bound it.
- The [[research/spine_potential/g2_prime_top_density_kill_l528/leads/sum_modulus_selection/carry_factor_lifting/_index|real
  conditioning test]] at that same level bounds the two least
  row singular values below by 1/200 and 2^(-15). The integer
  obstruction persists. A new method must establish integral
  congruences and a height bound, as the lift here does.
- The [[research/spine_potential/g2_prime_top_density_kill_l528/leads/sum_modulus_selection/cyclotomic_alternative/_index|evaluation
  submodule]] can have coprime denominator components at a
  qualifying level. Its displayed large pair is outside the
  SM budget. This defeats the purely algebraic common-factor
  inference, leaving a quantitative shortness
  version open.

None is an asymptotic counterexample to SM.

The congruence construction retains a full-family obligation.
For a certified chart of L784, write
phi_j=vA_j modulo d over the free columns and

```text
K={x in Z^(r+1): sum_j phi_j x_j=0 modulo d}.
```

The same proof lifts any rationally full family in K to
the original integer kernel. If its maximum coordinate
and 1-norm are T and S, the exact transferred height is
at most max(hT,S D_A/d). A proposed universal estimate
must control the last independent direction in this
congruence lattice and this entire transferred bound,
at actual levels of each source. Its covolume d or the
product of successive minima alone does not do so.

The complete-cover test and its post-mortem are on the linked
[[research/spine_potential/g2_prime_top_density_kill_l528/leads/sum_modulus_selection/minor_content_selection/residue_cover|investigation]].
It replaces a determinant-root heuristic by an exact fundamental
domain certificate. Its strong small-cover premise fails at r=613,
where the entire unwrapped free character has absolute weight seven.
That is a finite chart obstruction, despite a short enough original
span. The replacement L802 rounds in the original kernel after
integer column-image generation supplies an integral representative.
It proves a complete bound without assuming an integral lattice basis.

The all-witness example in L803 gives the further post-mortem:
every valid AC construction costs more than2^(5r) on its r=8191
window, because every full span does. This refutes the all-level
strengthening of A4, not its stated per-source unbounded form.
It directs the sketch toward level selection. The same word's first
recurrence failure supplies a height385 selector at a later actual
qualifying level. L804 proves the replacement and its fixed-rate
height bound, with no claim that a failed bound can be repaired at
the original level.

The remaining link is the explicit alternative on the first-failure
page: unbounded image-generating anchors with a full AC budget, or
unbounded long exact recurrence prefixes with a bounded first-failure
triangular budget. The proposed identification of finite complexity
with connection degree fails on the transient test's qualifying
r=8192 window. Its post-mortem replaces that extra equality and
minimality by L805's length threshold, keeping numerator degree in
the order allowance. The weighted predicate T16 charges every ordered
discrepancy and permits recurrence weight up to2^(r/2). Its occurrence
is open. A finite failure of that predicate would reject that
construction at that failure, not the universal selector. Enlarging a
circuit census or counting short directions would not decide this link.
