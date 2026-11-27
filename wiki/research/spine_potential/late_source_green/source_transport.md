---
name: research/spine_potential/late_source_green/source_transport
desc: "Exact all-odd source transport, a complete half-moment consumer, three paid renewals, and the open coalescing moment budget."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T10:20:00Z
---

# research/spine_potential/late_source_green/source_transport

***

The target remains [[theory/spine_potential/L529_no_divergent_orbit/_index|L529]].
The construction here retains every fixed-v
source, but changes both the representation of its price and the norm
used to pay its future. Its full norm is open. All arguments are at
author standing, with
[[theory/models_computation/pair_trace/L6001_coefficient_stopping_divergence_bridge/_index|the coefficient-stopping bridge's provisional L6000 premise]]
unchanged.

## Exact transport of the original price

Use alpha=5/4, s=1/4, c=sqrt(32/27), and

```text
u(n)=1_(3 does not divide n+1)*(n+1)^(-alpha)
                                      *sum_(r=0)^v_2(n+1)c^r.
```

[[theory/spine_potential/L8943_all_odd_source_transport/_index|L8943]]
proves the following identity for complete ordinary Green sums:

```text
sum_n u(n) sum_(t>=0)lambda_t(n)^s
  = sum_m v(m) sum_(t>=0)lambda_t(m)^s + Delta,
0<Delta<15.                                            (S1)
```

This is an extended nonnegative equality, proved before passage to the
limit by a finite source-and-time box. It is consequently an equivalence
of finiteness, not merely a comparison of finite samples.

The reason is the actual source pair
m+1=3^r b, n=2^r b-1: the first r steps from n are odd and end at m.
Its price is exactly (n+1)^(-alpha)c^r, including the transfer coefficient.
Several original sources can use the same n; their complete geometric
price sum is retained in u(n). Their future begins at time r, so the
finite prefix overcount Delta is retained too. This mechanism is outside
the failed same-time lift's hypotheses.

The bound u(n)<13(n+1)^(-9/8) provides a simple summable majorant.
It does not bound the Green factor. In particular, a uniform per-source
estimate sum_t lambda_t(n)^s<=C*n^theta with theta<1/8 cannot supply a
summable bound against this majorant: for n=2^j-1 the first j steps are
odd, and their last term is (3/2)^(j/4). Its power of n is
log_2(3/2)/4>1/8, since 3^2>2^3. This is a sparse family; it does not
refute summability after exact source-band accounting.

## A complete moment consumer

Define the ordinary-time maximum envelope and its renewal truncations:

```text
K(y)=sup_(n>=1,t>=0:T^t(n)=y) u(n)lambda_t(n)^s,
Phi_J(y)=sup_(n>=1,0<=t<=T_J(n):T^t(n)=y)
                                      u(n)lambda_t(n)^s.
```

Then Phi_0=u, Phi_J increases to K, and K is pointwise finite. Indeed,
positive carry bounds each contribution by
13*y^s*(n+1)^(-9/8)*n^(-s)<=13*y^s. The source transport shows that,
for every original m and every ordinary time t,

```text
v(m)lambda_t(m)^s <= K(T^t(m)).                          (S2)
```

This uses the same actual predecessor n for every future time of m.
For any fixed p>0, summability of K^p would pay the complete p*s moment
of a nonrepeating original orbit:

```text
v(m)^p sum_(t>=0)lambda_t(m)^(p*s) <= sum_y K(y)^p.       (S3)
```

Repeated endpoints instead have an actual positive cycle with coefficient
rho<1, so the full tail is geometric. No cycle term is discarded and
no uniform version of (S3) is asserted for repeated endpoints. In either
case the coefficient tends to zero; the qualified L6001 bridge gives
L529 at its recorded premise. There is also an independent implication:
summability of K^p makes K bounded, and the
[[theory/spine_potential/L8946_subcritical_maximum_consumer/_index|distinct-integer carry consumer]]
then proves L529 without L6000. Thus one sufficient estimate is

```text
sup_J sum_y Phi_J(y)^2 < infinity.                       (SQPACK, OPEN)
```

It would pay every original source's entire half-moment, which is enough
for the win. It also implies the conditional coefficient and distinct-prefix
bounds in L8945 and L8946. SQPACK itself is not proved, nor is the original
aggregate quarter-moment. No strict-weakness or keystone classification
is asserted. The estimate does not require a uniform comparison with the
first two generations.

## An analytic initial block

[[theory/spine_potential/L8944_three_renewal_dyadic_half_moment/_index|L8944]]
proves, for every original binary source band B_k with k>=1,

```text
sum_(n in B_k) u(n)^2 sum_(0<=t<=T_3(n))lambda_t(n)^(1/2)
  <= 2000000(k+1)(11/16)^k.                             (S4)
```

It includes every ordinary time and the last endpoint. Since a maximum
at an endpoint is at most the sum of its nonnegative squared inputs,
(S4) proves sum_y Phi_3(y)^2<infinity. This is an infinite-source
bound, not a finite census.

The input replacing the former Holder loss is an exact joint identity.
If a_n=v_2(n+1), eta=32/27 and o_k is the first block's odd count,

```text
sum_(n in B_k) [sum_(r=0)^a_n eta^r] q^o_k(n)
 = sum_(r=0)^k eta^r q^r(1+q)^(k-r) + eta^(k+1)q^k.      (S5)
```

Only the initial binary period is averaged. Its first r odd bits are
exactly the condition a_n>=r; the upper-endpoint correction in (S5)
is essential. Deterministic size bounds control the two later renewals.
This is the concrete use of the transformed price in the norm estimate.

## Attempts to continue the block

The same size majorant at a fourth renewal has geometric base
(1+3^((log_2 3)^3/2))/8>1. The exact certificates are
3^12>2^19 and 19^4>6*12^4. Its failure is not a refutation of SQPACK
or of the actual fourth-prefix sum. Replacing an evolved endpoint
population by a new complete binary period is an additional, unproved
input; (S5) does not permit that replacement.

Decreasing the moment exponent as depth grows can keep these finite
majorants small, but does not create a single summable Green quantity.
For example, even the positive cycle has lambda_(2j)(1)=(3/4)^j.
With exponent 2^(-j) its terms are greater than 1/2 for every j, so
their sum diverges. A bound for each finite depth with a different
exponent cannot be substituted into (S3). An explicit future cycle
resolvent would pay that cycle but leaves the passage with a changing
exponent unproved for a nonperiodic orbit.

Coalescence alone does not give stepwise contraction of source-band
increments. Define Phi_(k,J) as Phi_J restricted to the complete original
band B_k, and

```text
D_(k,J)=sum_y [Phi_(k,J)(y)^2-Phi_(k,J-1)(y)^2], J>=1.
```

For B_4=[16,32), exact square-root enclosures give

```text
D_(4,3) <176/1000,
D_(4,4) >289/1000.
```

Thus D_(k,J+1)<=theta*D_(k,J), theta<1, fails even after the three
paid renewals. The maximum at every endpoint is included in this test;
all ordinary prefixes and repeated cycle steps are retained. This does
not refute a longer-block bound, an integrated gain budget, or a bound
that uses the full linked source and endpoint state.

## Short predecessor replacement is insufficient

For the original renewal envelope let
h_2(y)=max_(0<=j<=2) sup_(m:R^j m=y)v(m)L_j(m). Its complete value at
y=433 is

```text
h_2(433)^4=177147/6871947673600000,
```

attained by m=159 in two renewals. This value includes every source,
not just a panel. For any path from m to y, positive carry and
a(m)<=(m+1)^(2/3) imply

```text
[v(m)L_j(m)]^12 <= y^3/m^10.                            (S6)
```

At y=433, the bound for m>=10000 is strictly below h_2(433)^12.
Enumerating every source below 10000 for j=0,1,2 therefore gives the
complete value. The actual source 111 in three renewals exceeds it;
source 27 in seven renewals contributes more than 13*h_2(433).
So h_2 is not a supersolution, and K or H cannot simply be replaced by
an already-paid short envelope with constant at most 13. No theorem
rules out every larger domination constant from this one example.

## Standing and next mathematical input

The price transport (S1) and the finite prefix bound (S4) are proved at
author scope. The full consumer (S2)--(S3) is conditional. SQPACK and
the original PACK_N remain open. For SQPACK the exact missing input is
a uniform budget for the later squared maximum gains, retaining their
source labels and actual linked endpoint guards; it cannot be obtained
from (S5) by a fresh-period substitution or from the refuted scalar
contraction of D_(k,J).

The transformed price supplies an explicit binary-prefix state on which
to attempt that budget. This construction and its finite boundary
identities survive their first tests. The failure of the crude fourth
majorant identifies where a sharper linked transport estimate is needed;
it does not discard the construction or decide the win.

The [[theory/spine_potential/L8945_dominant_stream_partition/_index|exact owned-segment partition]]
rewrites SQPACK as complete initial ownership costs. A different sufficient
continuation uses the
[[research/spine_potential/late_source_green/packet_envelope/_index|first-defect packet decomposition]]:
it needs only K=O((y+1)^(1/5)), pays an entire eligible backward region,
and leaves a frozen-packet amplification norm after two complete post-birth
renewals. That norm remains open too; it does not imply SQPACK here.

Native minus retains its expanding renewal cycle at 10, with coefficient
9/8, so a finite maximum envelope there is impossible. Native five loses
the homogeneous half-moment contraction:
(sqrt(5)+1)/(2sqrt(2))>1, whereas the native ternary factor is below one.
The literal positive ternary source transport is not reused for either
control. All finite tests and exact witnesses are in the
[[research/spine_potential/late_source_green/evidence/_index|owner's evidence]].
