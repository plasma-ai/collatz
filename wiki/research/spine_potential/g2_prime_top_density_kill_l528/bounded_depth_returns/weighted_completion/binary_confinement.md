---
name: research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/weighted_completion/binary_confinement
title: Binary confinement, sourceful filters and charged original repetition
desc: "Exact nearest-integer reconstruction preserves the original source; real and conductor-aware filters fail uniformly, while repetition needs an unproved original-word complexity bound."
tags: []
sources: []
created: 2026-10-27T16:47:25Z
updated: 2026-10-31T22:10:48Z
---

# Binary confinement, sourceful filters and charged original repetition

***

[[theory/g2_divergence/L4399_binary_confinement_filters/_index|L4399 proves the exact rational-power bridge and both uniform filter limitations]].
With P=243,Q=128 and lambda=P/Q, a hypothetical nontrivial
integer orbit gives one alpha>0 such that

```text
||alpha lambda^n||<=1/P for all n>=0.
```

Its nearest integers and error signs recover the source and every
letter. The original class y_0=107 modulo 115 is still required.
The resulting torus arc has width 2/P. Exclusion at this width and
in this class is open and equivalent to the binary subproblem; it
is not a strictly weaker keystone or an all-H2 theorem.

Six exact first tests use the original source minima for 2,4,...,12
letters. Appending an alternating real digit tail gives a rational
alpha. Nearest-integer reconstruction recovers each finite original
prefix, but the approximation first escapes at the next respective
index 2,4,...,12. Finite real-tail completion is not an infinite
positive integer realization.

The published comparison is Dubickas, *Powers of a rational number
modulo 1 cannot lie in a small interval*, Acta Arith. 137 (2009),
233--239, Theorem 1: its excluded eventual closed-arc width is 1/P
for 1<Q<P<Q^2. The [published statement and proof](https://www.impan.pl/shop/en/publication/transaction/download/product/82938)
do not cover the required width 2/P. No theorem from that paper is
used as a premise of the claims here.

## Two tested filter repairs

Any nonzero fixed integer filter of the unquotiented approximation
errors has worst-case radius at least 1/P over formal binary tails.
All 728 nonzero six-coefficient filters with entries -1,0,1 attain
minimum 1/243 only at single shifts in that finite domain. The
source-annihilating filter (P,-Q) has radius one; its second difference
has radius two. Arbitrary rational division would change integrality
and cannot be ignored.

The original conductor permits a more careful repair:

```text
v_n=(a_n-79+62s_n)/115 in Z,
beta=alpha/115,
P v_n-Q v_(n+1)=-79+131s_n-69s_(n+1).
```

Its individual error intervals are much narrower, but their positions
on the circle matter. L4399 proves that every integer filter retaining
a nonzero geometric source has formal torus span strictly greater
than 1/243. The 5645-filter test includes 357 exact leading-coefficient
reductions and six explicit four-point witnesses. The observed minimum
2/243 in that finite domain is not asserted universally. Source-zero
filters have width zero and lose the entire source.

Both failures concern a bound uniform over all formal tails. An
additional proved restriction on one actual integer tail, or an
adaptive construction paying its full costs, is outside those
statements. Neither repair provides that further restriction here.
The changed quinary conductor and a literal positive mixed macro
word 011010 satisfy the corresponding exact algebraic controls.

## A narrower radius and its missing premise

For any formal tape the real shadow e_n lies in [0,1] and gives
x_n=xi lambda^n+e_n. Writing a_n=(x_n-s_n)/Q and alpha=xi/Q
gives the formal error eta_n=(e_(n+1)-s_n)/P, of magnitude at most
1/P. These real identities do not make a_n an integer. For example,
the zero tape and xi=1 give eta_0=0 but a_0=alpha=1/128, whose
distance to the integers exceeds1/243. A formal error bound cannot
replace the nearest-integer premise of L4399. The filter limitations
above do not prohibit all archimedean arguments about an actual
integer-derived sequence.

There is an elementary stronger-radius consumer. If integers a_n
satisfy |a_n-alpha lambda^n|<=epsilon<1/(P+Q) for every sufficiently
large n, then the integer Pa_n-Qa_(n+1) has magnitude less than one.
It vanishes. Repeated divisibility by Q forces all a_n in that tail
to vanish, and then alpha=0. This would exclude a nontrivial orbit,
but the required radius is not supplied by binary legality.

The positive original source z_0=48829532, y_0=155983232 starts
with 011. Every real continuation of this prefix has
eta_0>=42665/14348907>1/371. The lower bound comes from keeping
only the two initial ones of e_1. Complementation gives the same
absolute lower bound for 100. The literal native prefix is checked.
Moreover, a tape eventually avoiding both 011 and 100 is eventually
constant or alternating: once it switches, either forbidden triple
prevents repetition of the new bit, forcing all subsequent switches.
An eventually periodic tape has rational seed equal to its real
value in [0,1], so cannot be an ordinary source greater than one.
A hypothetical infinite integer source would therefore exceed the
stronger radius infinitely often. This rejects the particular narrow
radius repair; it is consistent with the open1/P confinement problem.

## An original-word repetition consumer

Suppose an infinite F orbit starts at a fixed integer y_0>1. If
the length-m words at i<j agree, their identical affine deposits
cancel, giving

```text
y_(j+m)-y_(i+m)=lambda^m(y_j-y_i),
Q^m divides y_j-y_i,
Q^m<=y_j-y_i<y_0 lambda^j.
```

The nonzero difference uses strict increase of F on y>1; the upper
bound uses F(y)<=lambda y and y_i>0. The divisibility uses
coprimality of P,Q and the integer endpoints at those same indices.
If p(m) is the number of distinct length-m factors, a repeated pair
occurs among starts 0,...,p(m), and hence

```text
p(m)>(m log Q-log y_0)/log lambda,
liminf p(m)/m>=log Q/log lambda=7.569101815... .
```

This is a charged consumer, not an upper bound on actual complexity.
The 136 repeated pairs in the exact finite prefix tests satisfy all
three displayed integer inequalities. Long zero prefixes have growing
sources and illustrate why y_0 must remain fixed.

The24 retained original source minima through depth24 give4777
repeated pairs. The extended evidence checks every nonzero difference,
complete affine cancellation and source-paid inequality, all strictly
below the contradiction threshold. A finite exponent or uncharged
positive margin on changing seeds does not supply a fixed-seed result.
The exact binary de Bruijn word

```text
000000100001100010100011100100101100110100111101010111011011111100000
```

has 64 distinct length-six windows and an ordinary positive class 107
lift. All483 native shortcut steps are replayed. Thus finite positive
legality does not force the early repetition that this consumer needs;
the unresolved supplier must use one infinite integer history.

For the specific critical mechanical word
epsilon_t=floor((t+1)rho_0)-floor(t rho_0), rho_0=log_3 2,
the length-m block is constant on the rotation phase intervals cut
by at most m thresholds. Its factor complexity is at most m+1.
If it were one divergent positive integer shortcut history, repeated
length-m words at i<j<=m+1 would give

```text
2^m divides z_j-z_i,
0<|z_j-z_i|<=C(3/2)^(m+1)
```

for a constant C depending only on the initial integer. Divergence
excludes repeated states; each shortcut step multiplies z by at most
3/2. The two inequalities contradict one another for large m. Thus
this formal critical control cannot be one divergent positive integer
orbit. It still refutes a drift inference based only on formal affine
and depth data. No upper complexity bound for all hypothetical
critical H2 histories has been established.

The remaining repetition input is a bound on *original* words at the
same source and relevant indices. Equal normalized pd windows do not
supply it: completed seed 27 has identical normalized codes at pd
starts 27 and 46 but original words 110 and 001. The conditional
product consumer of
[[theory/g2_divergence/L4386_repetition_product_excess/_index|L4386]]
retains its own full-source, occurrence and product premises.

## Reduced truncations retain the source price

For r_k=(D/P)sum_(i<k)s_i(Q/P)^i, the identity
y-r_k=(Q/P)^k F^k(y) is exact. If h is the last nonzero digit before
k, its reduced denominator is exactly P^(h+1), since the final
numerator term DQ^h is a unit modulo 3. If the prefix is zero then
r_k=0. An unreduced denominator P^k therefore supplies no universal
upper bound on approximation quality.

The prefix10^(k-1) has r_k=D/P and a constant primitive pair
(P,-D), with Q^k dividing Py-D>0. Its complete original-z pullback is

```text
36(Py-D)=27945z+37656,
gcd(27945,37656)=9,
4(Py-D)=3105z+4184,     gcd(3105,4184)=1.
```

The certified precision is7k+2 with height7289. Exact original-class
lifts at k=2,4,8,16,32,64 replay literally and satisfy the nonzero
integer bound 2^(7k+2)<=7289z. The increasing apparent surplus is
paid by changing z. Long truncations at one fixed source with
unbounded surplus would be a valid contradiction, but no such
fixed-source supplier is proved. Neither this identity nor the
solved scalar progression of L4397 is a barrier to every adaptive
source family. L4397 is stale through
[[theory/g2_divergence/L4358_adaptive_residue_normalization/_index|L4358, which is refuted as stated]].
