---
name: research/models_computation/source_arithmetic_tools/mahler/interval_arithmetic
title: "Complete interval arithmetic and nonlinear carries"
desc: "Two paid endpoints improve a conditional uniform product threshold; a Cassini invariant loses exactly the original direction."
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T00:00:00Z
---

# Complete interval arithmetic and nonlinear carries

***

The [[theory/models_computation/L11204_complete_interval_nonunit_banks/_index|complete interval bank]]
provides a second route to the fixed positive-source exclusion. Its
nondegeneracy and primitive content are explicit, and both endpoints
remain charged. The missing input is a uniform inequality as the number
of terms grows. Fixed-dimensional finiteness does not supply it.

## Exact source and endpoint prices

Let epsilon_k be the Thue bit, E_k its cumulative count, and set

```text
A_k=10binom(k,2)+38k+E_k,
B_k=8binom(k,2)+30k+15+E_k,
N_k=7*2^(5k+28)-51*3^(3k+15),
f_k=2^A_k*N_k/(5*3^B_k),
X_K(M)=5*3^(B_K+7)(27M+35)
       +sum_(k<K)2^(A_k+11)3^(B_K-B_k)N_k.
```

This N_k is the undivided numerator. For one hypothetical positive
ordinary original xi=M, v2(X_K)=A_K+11. The full interval zero sum is

```text
3^(B_K-B_J)X_J
 +sum_(J<=k<K)[7*2^(A_k+5k+39)3^(B_K-B_k)
              -51*2^(A_k+11)3^(B_K-B_k+3k+15)]-X_K=0.
```

Its m=2(K-J)+2 terms are nonzero and have no proper vanishing subsum.
The complete gcd is 2^(A_J+11)3^e_K, where e_K=B_K-B_(K-1).
Set H_K=X_K/(2^11*3^e_K). After primitive normalization, with
S={2,3,7,17}, the height H and product P of all non-S parts obey

```text
H=H_K/2^A_J,
P <= (H_J/2^A_J)(H_K/2^A_K),
P/H <= H_J/2^A_K.
```

The early endpoint is not dropped or declared a unit. The prime set
is independent of the original because its non-S contribution stays
in the two endpoints. These assertions also make sense for each finite
positive M with sufficient binary contact to the same source; those
finite originals must not be substituted for the single M in the
asymptotic contradiction.

## The precise uniform input

A sufficient inequality on this interval class is: for constants C>0,
0<epsilon<5/(4log2(3)) and m0, every primitive nondegenerate bank in
the class with m>=m0 satisfies

```text
P>2^(-C*m^2)H^(1-epsilon).                         (EVI)
```

One nonvacuous finite-input formulation takes every J<K and every
positive integer M congruent to xi modulo 2^(A_K+12), then constructs
and normalizes the displayed complete bank. Uniform constants on this
class would suffice. A broader assertion over all primitive
nondegenerate zero sums with this fixed prime set would also suffice;
it is not being identified with the restricted assertion.

For J=floor(theta K), alpha=4log2(3), the complete fixed-M asymptotics
are

```text
log2 H=(alpha-5theta^2)K^2+O_M(K),
log2 P <= (alpha-5)(1+theta^2)K^2+O_M(K).
```

Consequently EVI excludes xi=M if

```text
C<[5-alpha*epsilon-(alpha-5epsilon)*theta^2]/[4(1-theta)^2].
```

The optimal threshold for this calculation tends to
5log2(3)/(4log2(3)-5)=5.9147012625... as epsilon tends to zero.
At J/K=3/4, C=5 and epsilon=1/100 suffice, with a strict rationally
certified margin. This relaxes the prefix calculation's limiting
coefficient 5/4 while retaining every original and endpoint cost.
EVI itself remains open.

The [[../library/evertse_1984_sums_of_s_units/corollary_1|fixed-dimensional integer corollary]]
keeps the dimension fixed and gives no such quadratic loss constant.
Its statement and dimension dependence are used only to diagnose
applicability, not as an unverified premise of the conditional theorem.
A bound for the number of exceptional subspaces would not by itself
bound their coefficient heights. A usable extension must pay those
heights or supply EVI directly on the complete interval class.

## Failed repairs and their exact scope

Fixing K-J does not let the existing corollary close this calculation:
the quadratic coefficient of the proposed contradiction tends to
-(alpha-5)(1+epsilon)<0. That is a failure of this product upper-bound
certificate, not a lower bound for the true endpoint non-S parts.
Sharper endpoint arithmetic remains possible. Treating an endpoint as
a free unit without such a theorem is invalid.

A finite small bank with large binary valuation does not refute an
asymptotic EVI containing unspecified m0,C,epsilon. A counterexample
would have to retain one fixed prime set and unbounded nondegenerate
primitive banks defeating the full stated loss. No such family is
constructed here.

For the broader all-tuple inequality, write 3^r as a sum of its distinct
positive binary powers and append -3^r. The tuple is primitive,
nondegenerate, has non-S mass one, height 3^r and length
m=popcount(3^r)+1. Thus broad EVI would imply, whenever m>=m0,

```text
popcount(3^r)+1>sqrt((1-epsilon)*r*log2(3)/C).
```

This is a benchmark consequence, not a proved asymptotic bound or a
counterexample. These tuples need not belong to the quadratic interval
class, so the benchmark does not invalidate that restricted route.

## A nonlinear actual-unit candidate and its radical

Put Nhat_k=N_k/5 and retain the normalized carries

```text
T_k(M)=X_k(M)/(5*2^(A_k+11)*3^e_k),
2^a_k T_(k+1)-3^e_k T_k=Nhat_k,
a_k=10k+38+epsilon_(k+1), e_k=8k+22+epsilon_k.
```

[[theory/models_computation/L11205_quadratic_carry_radical/_index|The actual-numerator identities]]
give coprime consecutive Nhat_k and

```text
Nhat_(k+2)=59Nhat_(k+1)-864Nhat_k,
Nhat_(k+1)^2-Nhat_k Nhat_(k+2)=119*2^28*3^16*864^k.
```

On four carries this becomes a rank-three quadratic invariant with an
S-unit right side. Its radical is exactly the coefficient vector of M.
Substitution cancels M and M^2 identically. Even positivity, all local
unit guards and triple coprimality leave unbounded finite positive
originals in that radical direction. The invariant alone therefore
cannot bound the original height.

Retaining one coordinate repairs the loss of M, but the other coordinates
are then given by the complete priced recurrence. This returns to the
two endpoints above without a new estimate. A useful nonlinear theorem
would have to control this retained coordinate, or use a different
relation that does not annihilate it. The first finite-window radical
test is complete; no general prohibition on nonlinear value arithmetic
is asserted.

## Separated twists and bounded nonlinear boxes

[[theory/models_computation/L11206_thue_separable_support_price/_index|Exact twist separation]]
requires support width at least n(n-1). Its specified common-denominator
certificate is negative for every n>=23 and J>=0. Allowing a common
exceptional set of rows still needs at least floor((n-1)/2) deletions
at d<2n. This excludes a bounded-row repair only. A structured correction
can have many exceptional entries, and individual content refunds have
not been ruled out.

A distinct half-shift nonlinear test uses
D(Q,w)=sum_k (-1)^epsilon_k Q^binom(k,2)w^k and Q=s^2.
The forty columns w^j D(Q,w)^a D(Q,s*w)^b, 0<=j<=3,a+b<=3,
have rank forty among the first 128 coefficients modulo 2147483647
at s=2/3,3/5,2^20/3^16. The checker reconstructs these matrices.
A nonzero specialized minor also excludes a relation over Q(s) in
this specified box. The ordinary theta full-Q-shift control instead
has rank 22 and satisfies Theta(Q,w)-1-w*Theta(Q,Qw)=0.
This bounded test excludes no higher-degree or value-only relation.

The fixed-1895 profile lacks the actual fixed-S internal numerator
formula and has a persistent rational image line. The signed and quinary
native cycles lack a proved complete Thue representation. These are the
specific hypotheses preventing false transfer of the conditional
consumers. The [[research/models_computation/source_arithmetic_tools/mahler/applications|seven source interfaces]]
still require their full unchanged-original and native-family payments.
