---
name: theory/g1_tower/L3606_ranked_spatial_packing/_proof
desc: Disjoint spatial support bounds total length, fixed-dimensional arithmetic bounds each long interval, and trimming preserves a paid ordered reset.
tags: []
sources: []
created: 2026-10-26T23:45:38Z
updated: 2026-10-26T23:45:38Z
---

# theory/g1_tower/L3606_ranked_spatial_packing/_proof

***

All intervals may be subintervals of maximal one-runs. Empty or
zero-contribution intervals can be omitted. Put alpha=log2(3).

## Finiteness with one endpoint price

Fix M. Every interval at a phase a<=A ends below
bit_length(3^A M). Spatial disjointness therefore gives

```text
sum_j ell_j <= alpha*A+log2 M+1.
```

The uniform two-coordinate estimate in
[[theory/g1_tower/L3580_priced_resonance_resource/_proof|L3580's proof,
display (B10)]] bounds every maximal run, and hence every subinterval,
at every a<=A by

```text
(1+epsilon)log2 M+epsilon*alpha*A+C_epsilon.
```

Its constant is independent of M and a. It follows by applying (B10)
to 3^a M and the positive canonical complement of the run, and charging
that complement's size. This is a two-coordinate estimate, not a theorem
with growing dimension.

Write S_R=sum_(r<=R)w_r. Any packing has value at most

```text
S_R*((1+epsilon)log2 M+epsilon*alpha*A+C_epsilon)
  +w_(R+1)*(alpha*A+log2 M+1).
```

For any eta>0, first choose fixed R so that alpha*w_(R+1)<eta/2,
then epsilon so that alpha*epsilon*S_R<eta/2. Thus, uniformly over
all packings,

```text
value <= eta*A+C_eta*log2 M+D_eta.                 (1)
```

Take eta=p/2. All sufficiently large A have negative priced value,
whereas A=0 and the empty packing give zero. At each remaining A
there are finitely many binary intervals and finitely many admissible
packings. The supremum is consequently finite and attained. No effective
cutoff is asserted. Equation (1) also confines optimizing endpoints to
O(log M+1), with ineffective constants.

At any single phase a, all maximal one-runs can be selected in increasing
spatial order. Equality of their phases is allowed. This embeds the usual
rank-weighted energy envelope in P.

## A simultaneous interval transport

Suppose 2^k m=3^o B+A0, with 0<A0<2^k, and write v=bit_length(A0).
At phase o of B,

```text
3^o B-1=(m-1)2^k+(2^k-1-A0).
```

The bits v,...,k-1 are ones. They supply a bottom interval of length
k-v, with reward b=(k-v-s)_+. Its upper endpoint is k.

Take an upper interval [l,K) in 3^a m-1. Since m is odd, l>=1.
Before subtraction it occupies [k+l,k+K) in 2^k 3^a m-1. The source
at phase a+o is obtained by subtracting 3^a A0.

For a=0 that subtraction is confined to the bottom k bits, so the
entire upper interval survives. For a>=1,

```text
3^a A0 < 2^(k+2a).
```

Below bit_length(3^a A0) the bits may change arbitrarily. Above it,
subtraction either leaves the bits unchanged or subtracts one from the
higher quotient. The latter changes a string of zeros to ones and only
its first following one to zero. If that one belongs to the given
interval, it is the interval's first bit above the affected lower range.
Consequently deleting the first min(2a,K-l) bits of [k+l,k+K) leaves
an all-one interval of the source. Its reward loses at most 2a.

Apply this construction to every interval of a packing of m with endpoint
A. The new intervals are subintervals of the old intervals shifted by k;
they remain spatially disjoint in the same order. Their phases are a+o,
so phase order also survives. The added bottom interval has phase o and
ends before all upper intervals. Thus the whole list is a valid packing
of B with endpoint A+o. Nothing is transported through an uncharged prefix.

Assign weight one to the bottom interval and weights w_2,w_3,... to
the upper intervals in their original length order. The actual ranked
value is at least this assignment, by the rearrangement inequality.
If the bottom reward is zero it may be omitted; the same lower bound
still holds because shifting the upper weights only decreases them.
The total upper loss is at most

```text
2*sum_r w_(r+1)*a_r <= 2*S*A.
```

After paying p(A+o), the source value is at least

```text
b-p*o + value_(w^+)(upper packing) -(p+2S)*A.
```

Taking the supremum proves the reset. This proof uses a single endpoint
price, not a sum of cumulative phase prices.

There is a sharper version. The same argument loses at most alpha*a+1
per upper interval, so for every beta>=alpha,

```text
P_(w,s,p)(B) >= b-p*o-S+P_(w^+,s,p+beta*S)(m).       (2)
```

One may take beta=8/5. This changes only the charged price and the
displayed additive constant; it supplies no accumulated-loss estimate.

## Consuming an odd block

A packing at 3^d m is exactly a packing at m whose phases are all at
least d, after adding d to each phase and its endpoint. Its unpriced
value and spatial intervals are unchanged. Therefore its priced value
at 3^d m is p*d plus the corresponding restricted value at m, proving
P(3^d m)<=P(m)+p*d. The restricted expression, rather than this upper
bound, may be retained in a signed cofinal remainder.
The restricted endpoint is also at least d: the empty packing is then
available at endpoint d with value -p*d, not at endpoint zero.

## Integrality and controls

The finiteness limit keeps one positive integer M fixed. Positive tolls
and A0<2^k provide the bottom interval. The negative-toll map does not
satisfy that argument. On sufficiently late pd intervals for multiplier
three, L1453 gives G<3d/2 and the positive toll bound gives
log2 A0<=G+(alpha-1)o< G+d=k, so the reset applies to complete stretches.
For multiplier five neither this inference nor the positive closing mass
coefficient is available. These statements exclude no cyclic seed,
including seven, and no fixed positive-integer H1 orbit is produced or
excluded by this proof.
