---
name: research/models_computation/native_source_modules/boundary_compactness
title: "Bounded native boundary and the unpaid inverse problem"
desc: "Distinct-path counting gives a finite real boundary and compact Hankel differences; exact odd clearing, useful directions and native admission remain essential."
created: 2026-10-29T11:24:38Z
updated: 2026-10-29T11:24:38Z
---

# Bounded native boundary and the unpaid inverse problem

The target is the useful original-source price in
[the complete native argument](argument.md). A stronger analytic input is
available than subexponential normalization: on a hypothetical divergent
positive ternary orbit, the normalized real endpoint has a finite positive
limit. This follows from the existing distinct-path reciprocal bound,
not from a new convergence theorem. The attempts below ask whether this
input pays the full determinant or the useful contact direction. They do
not obtain that price. All deductions and finite tests here are
author-recorded; no independent tier or novelty claim is made.

The complete implication remains: one unchanged divergent ordinary source
gives cofinal unit orders; [full-conductor interpolation](full_conductor.md)
gives a nonzero primitive original form there; **[GAP B1]** a source-conditioned
upper price below its dyadic divisor would give a contradiction. The
universally divergence-conditioned price bound is L529-equivalent by its
consumer and vacuity. It is not a strictly weaker keystone. Compact Hankel
differences and the exact two-coordinate norm are the tools tested on this
equivalent form. Nontrivial cycles and the other application interfaces
remain separate obligations.

## A bounded boundary at the unchanged source

Use the literal positive shortcut orbit, with original N, parity e_j,
odd count o_j, and

```text
y_j=x_j/3^o_j,  t_j=2^j y_j,
g_j=t_(j+1)-t_j=e_j 2^j/3^o_(j+1).
```

The exact identity is t_(j+1)/t_j=1+e_j/(3x_j).
[[theory/models_computation/pair_trace/L6000_finite_prefix_reciprocal_bound/_index|L6000 bounds the reciprocal sum on every finite distinct native path]],
including its terminal correction. Its proof can be checked directly:
length-k parity words biject with residues modulo 2^k; words with more
than 3k/5 odd inputs number at most 2^(39k/40); the other inputs at most
2^k have k-step endpoints below 2*3^(3k/5). Along a distinct path the
nonterminal endpoints are distinct, and the last k vertices cost at most
k. The three exact certificates are

```text
5^40 < 2^55 3^24,  3^24 < 2^39,  3^40 < 2^79.
```

Dyadic summation therefore gives, when every state is at least H,

```text
sum 1/x_j <= K H^(-1/40),  K=8/(1-2^(-1/40)).       (B1)
```

A divergent orbit has no repeated state. Apply (B1) to increasing finite
prefixes and sum log(1+e_j/(3x_j)). Thus

```text
N <= t_j increasing to L <= N exp(K/3) < infinity.   (B2)
```

This is also the boundary used by the
[[research/spine_potential/g1_tower_kill_l527/resonance_transport/ordered_packets/real_carry|complete ordered-packet real-carry calculation]].
For the minimum H_j of the future integer states from j onward, the same
argument on finite tail segments gives

```text
0 <= log(L/t_j) <= (K/3) H_j^(-1/40),
0 <= (L-t_j)/L <= (K/3) H_j^(-1/40).                (B3)
```

Here H_j tends to infinity under divergence; no rate in elapsed time is
asserted. In particular sum g_j=L-N. The correction series is absolutely
convergent at X=2. For the state series, putting z=X/2 gives only

```text
(1-z) sum_j t_j z^j = N+z sum_j g_j z^j -> L
```

as real z increases to one. This is an Abel boundary value, not an
assertion of meromorphic continuation across the circle.

This input uses actual distinct ordinary integers. The counting threshold
requires 1/2<3/5<log_3 2; there is no such threshold for multiplier five.
Repeated signed or quinary cycles do not meet distinctness. The weaker
subexponential statement of L11175 remains valid in its larger domain.

## Compact differences with the complete determinant bill

Fix n and m=2n-1. Write s_j=t_j-N and

```text
H_n=(t_(i+j+1))_(0<=i,j<n),
det H_n=N A_n+B_n.
```

Subtract row i-1 from row i, in descending order. The lower rows become
(g_(i+j)) for i=1,...,n-1. Hence A_n is the determinant whose first
row is all ones and whose lower rows are these differences; B_n has
first row (s_1,...,s_n) and the same lower rows. This retains the entire
source-affine numerator.

For a finite positive prefix set S0=sum_(j<m) g_j,
S1=sum_(1<=j<m) g_j and epsilon_k=sum_(k<j<m) g_j. For 0<=k<n,

```text
(N|A_n|+|B_n|)^2
 <= n (N+S0)^2 S1^(2k) epsilon_k^(2(n-1-k)).        (B4)
```

Indeed, the lower rectangular matrix has operator norm at most S1 by
its row and column sums. Its part on anti-diagonals j<=k has rank at
most k, while the remaining operator norm is at most epsilon_k. Its
first k singular values are at most S1, and the others at most
epsilon_k. The exterior-product bound for a determinant, followed by
the first-row norms sqrt(n) and sqrt(n)S0, proves (B4). For signed
finite controls replace each g_j by |g_j| in S0,S1,epsilon_k.

Under (B2), the infinite difference Hankel operator is compact: truncating
at anti-diagonal k leaves operator norm at most sum_(j>k)g_j, which
tends to zero. Fixing k and then letting n grow in (B4) shows that
N|A_n|+|B_n| is smaller than every fixed exponential c^n eventually,
for every c>0. This is a real estimate before odd clearing.

Let D_n be the least common denominator of A_n,B_n, let
c_n=gcd(D_n A_n,D_n B_n), and assume det H_n is nonzero. The actual
primitive pair and its conductor are

```text
(a_n,b_n)=(D_n A_n,D_n B_n)/c_n,
K_n=v2(a_n N+b_n),
W_n=N|a_n|+|b_n|=(D_n/c_n)(N|A_n|+|B_n|).          (B5)
```

[[theory/models_computation/L11174_native_hankel_primitive_price/_index|The source-affine Hankel content calculation]]
supplies the compulsory factor 2^((n-1)^2) in c_n. The real rescaling
of the normalized state determinant contributes 2^(n^2); at a unit
order the remaining conductor is at most 2n-1. Neither this quadratic
content nor any extra content may be omitted. The condition needed from
(B4) is its square root times D_n/c_n below 2^K_n.

**Exact failure point.** Compactness bounds small singular values from
above. It supplies no lower singular value, inverse bound, least odd
clearing bound or estimate of the complete ratio D_n/c_n. At N=27,n=32,
the optimized bound (B4), divided by the raw 2^(n^2), saves more than
981 bits. The least clearing and entire affine content instead make
that bound exceed the actual primitive divisor by between 236 and
237 bits. The primitive scalar itself exceeds its divisor by between
91 and 92 bits. These comparisons are exact rational inequalities.
They do not refute a different direction in the full contact space.

## Testing two repairs of the analytic step

A proposed continuation argument would use the bounded real boundary to
replace the inverse estimate by a meromorphic or finite-rank theorem.
Absolute boundary convergence is insufficient. For example

```text
G(z)=sum_(k>=1) 2^(-k) z^(2^k)
```

has nonnegative summable coefficients. At any root of unity zeta of
order 2^r, its radial derivative, after multiplication by zeta, is a
finite initial sum plus sum_(k>=r) rho^(2^k-1), which tends to infinity
as rho increases to one. Thus it has no analytic continuation through
any such point; those points are dense on the unit circle. This control
refutes only the proposed implication from absolute boundary convergence
to analytic continuation. It does not have the native denominator law.

A second repair asks whether ordinary integrality, cofinal unit orders
and the bounded boundary together are sufficient. A single fixed-source
control separates those inputs from the native even rule. Set z_0=1 and

```text
z_(j+1)=ceil(3z_j/2),
w_j=z_j/3^j,  h_j=2^j w_j.
```

Then 2w_(j+1)=w_j+(z_j mod2)/3^(j+1), so
1<=h_j<2 and h_j increases to a finite limit. All z_j are positive
distinct ordinary integers from the same source. Their parities are
not eventually periodic: a repeated parity block of length l would
give 2^l z_(j+l)=3^l z_j+C with C>=0, and repeated integrality would
force 2^(kl) to divide the fixed positive integer
(3^l-2^l)z_j+C for every k. This is impossible. The finite-field
rationality argument used in L11172 therefore gives cofinal unit
Hankel orders. The contact algebra, nonzero image and paid floor all
remain valid in this control.

Its failed native hypothesis is exact: the odd denominator exponent is
j, even when z_j is even; a true shortcut step at an even state has
multiplier one before halving. This control rules out a useful strict
price theorem based only on the listed boundary and image properties.
It does not rule out one using the full native parity-dependent odd
denominators. Restoring that relation leaves **[GAP B2]**, a quantitative
bound on the correlated clearing, content and useful inverse direction.

## The useful direction and its actual rounding cost

Use the full original-image basis Q0,Q1 and norm F_d(u,v) from
[full-conductor interpolation](full_conductor.md), at m=2d. Define

```text
nu_d=min_(u real) F_d(u,1),  Z_d=F_d(1,0),
mu_d=min_(u,v odd integers) F_d(u,v).
```

Homogeneity and the triangle inequality give the exact sandwich

```text
2^m <= nu_d <= mu_d <= nu_d+Z_d.                    (B6)
```

For the lower bound, F_d(u,v)>=|v|nu_d and |v|>=1. For the upper
bound choose the odd integer nearest to a real minimizer u, at distance
at most one, and keep v=1. This pair is automatically coprime; least
odd clearing and the entire original content are exactly those proved
by the interpolation theorem. The minimum over real u and the v=1
integer minimum are computed exactly at coefficient breakpoints and
their odd neighbors. This is not an all-directions projection bound.

For any row (A,P) with quotient v>0, the real cost has the exact form

```text
F_d(u,v)-2^m v
 =2[N sum_j max(-A_j,0)2^j + sum_j max(-P_j,0)2^j]. (B7)
```

Thus the real interpolation price and the rounding of its slope are
distinct costs. The 22 retained tests use both representations at eligible
orders among 2,4,8,12,16,24,32 for originals 27,871,63728127. At several
large ordinary orders the rounding term is tiny relative to 2^m, while
the continuous price still exceeds 2^m. At source 63728127,d=32 the
normalized channel instead retains a substantial rounding cost. Neither
channel supplies a uniform estimate by this comparison.

**Exact failure point.** Boundedness and compactness do not estimate
nu_d or Z_d with the required original price on cofinal eligible orders.
An upper bound for all inverse directions is stronger than necessary;
the useful direction remains the correct target. The lower bound in
(B6) is a floor to contradict conditionally, not a proof that a
source-conditioned contradiction argument is impossible.

## Evidence and the next mathematical link

The [local entry point](evidence/_index.md) checks 144 finite native and
signed/quinary control determinants, 32 fixed ceiling-source determinants
and the 22 directional comparisons. It retains least odd clearings,
entire affine contents, exact primitive valuations, both full original
coordinates and the optimized rational bound (B4). There are 110 nonzero
native/control rows and 101 apparent discounts before payment; none
survives full payment. The test does not construct an infinite divergent
native orbit or establish any asymptotic rate. The four required control
cycles are included; their repeated tails do not meet (B1).

The bounded boundary removes a spurious growing real factor from the
native argument, but the hardest source-price link has not moved. The
compact determinant route needs a joint estimate for its real decay and
actual odd clearing/content. A separate live repair is to bound one
useful direction of the full norm, retaining both original coordinates,
using the exact native even rule that the fixed ceiling control violates.
Neither a generic compactness theorem nor an unpriced analytic
continuation step supplies either repair. Their finite first tests above
are retained so the next attempt starts at this precise boundary.

No GE root credit, three-ratio exclusion, arbitrary H1/reset supplier,
fixed-u0 stabilization result, paid re-entry, common-endpoint population
bound or full-C generation/occurrence follows. Those consumers remain as
stated in the complete argument.
