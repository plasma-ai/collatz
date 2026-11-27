---
name: theory/g1_tower/L3609_common_cut_packing_reset/_proof
desc: Spatial disjointness pays a common lower cut once; one possible borrow per phase has a sublinear weighted count.
tags: []
sources: []
created: 2026-10-27T01:26:52Z
updated: 2026-10-27T01:26:52Z
---

# theory/g1_tower/L3609_common_cut_packing_reset/_proof

***

Write alpha=log2(3), q=w_2 and w^+_r=w_(r+1). Empty intervals may be
discarded. All intervals of an odd bank start at a bit l>=1. Give the
selected intervals their shifted weights according to their original
length ranks; sorting their surviving lengths can only improve that
assignment.

## The common cut

Fix an endpoint A and a packing Q at m. Put

```text
H=max(0,bit_length(3^A*A0)-k),
beta_0=k+H.
```

For every selected phase a<=A, the subtrahend 3^a*A0 is strictly below
2^beta_0. Before subtraction the integer

```text
z_a=2^k*3^a*m-1
```

contains the entire upper interval [k+l,k+K). The result of subtraction
is 3^(a+o)*B-1, which is nonnegative. Delete from every selected interval
its part below bit beta_0. In m's coordinates these deleted parts lie
in [1,H). Since the intervals were disjoint, the sum of their lengths
is at most (H-1)_+. Their assigned weights are all at most q, so their
total reward loss is at most q*(H-1)_+. This charges one common spatial
region, not a fresh cut for every interval.

Above beta_0 the quotient of z_a is either unchanged or decremented
by one. In the latter case, its lowest one becomes zero, and the zeros
below that one become ones. At most one selected all-one interval at
this phase contains the changed one. If it does, that bit is the first
bit of the retained interval, so deleting it leaves another all-one
interval. There is no internal split. Disjointness is used here even
when several selected intervals have the same phase.

At phase zero, z_0 has its bottom k bits all equal to one and A0<2^k,
so subtraction causes no borrow above k, hence none above beta_0.
There are at most A other distinct phases. The sum of the assigned
weights of all these extra lost bits is at most

```text
S_A=sum_(r=1..A)w_(r+1).
```

If H=0, every subtrahend is below 2^k and every z_a has those bottom
k bits equal to one. All upper intervals then survive unchanged;
the borrow count is zero. Combining the two cases gives total loss
at most Lambda_A from the statement. The threshold function
(ell-s)_+ is one-Lipschitz, so length loss bounds reward loss.

The surviving intervals are subintervals of the original intervals shifted
up k bits. They remain spatially disjoint, and their phases a+o remain
nondecreasing. At phase o of B the identity

```text
3^o*B-1=(m-1)*2^k+(2^k-1-A0)
```

adds the bottom interval [bit_length(A0),k), of reward b. Its phase o
is no greater than any upper phase, and it ends below every upper
interval. Assign weight one to this interval and the shifted original
weights to the upper intervals. Rearranging these assigned weights into
actual length order only increases the value. This proves the asserted
finite-endpoint transport. If b=0, its interval can be omitted with the
same lower bound.

The borrow charge is necessary. Take k=1, A0=1, o=0,
m=(2^3*(2^15-1)+1)/3=87379, and B=2m-1. At phase a=A=1 the upper
interval [3,18) of 3m-1 has length fifteen. Here H=1, so the common
cut removes no upper bits. Subtracting three from 2*(3m)-1 nevertheless
changes the lowest bit of the shifted interval to zero, leaving length
fourteen. At threshold twelve its shifted weight reward drops by q.
Omitting S_A would therefore be false.

## The price, including nonsummable weights

The strict inequality A0<2^k gives

```text
(H_A-1)_+ <= alpha*A,
Lambda_A <= alpha*q*A+S_A.
```

Since w_r tends to zero, for every epsilon>0 choose an integer R>=0
with w_(R+2)<=epsilon and put

```text
C_(w,epsilon)=sum_(r=1..R)w_(r+1).
```

Splitting S_A at R proves S_A<=C_(w,epsilon)+epsilon*A for every
integer A>=0. This bound requires no summability of w. Pay p(A+o)
for the transported packing and use beta>=alpha. The resulting value
is at least

```text
b-p*o-C_(w,epsilon)
  +V_(w^+)(Q)-(p+beta*q+epsilon)*A.
```

Take the supremum over Q and A. L3606 guarantees finite values on both
banks for every positive price, proving the stated reset. If the full
tail sum S is finite, use S_A<=S directly, with no epsilon.

For geometric weights w_r=2^(1-r), q=1/2 and S=1. At p=1/100 and
beta=8/5 this gives

```text
P_(w,s,1/100)(B)
 >= b-o/100-1+(1/2)*P_(w,s,81/50)(m).
```

Equivalently the shifted-weight high price is 81/100. The old summable
bound in L3606 has shifted-weight high price 161/100. Keeping the
same low resource, decreasing that high price increases the subtracted
high term and decreases the signed remainder. It does not estimate its
accumulation along an orbit. The sharper Lambda_A formula can be kept
instead of this constant-price corollary.

## Scope and integrality

This is an elementary reset for finite positive integer banks. It relies
on positive tolls, A0<2^k, and actual binary subtraction. L3606 uses
fixed-integer Diophantine estimates for the separate infinite-source
finiteness premise. For a hypothetical H1 orbit all complete intervening
steps still enter o,k,A0. The negative-toll map does not meet the reset
hypothesis. The multiplier-five version does not repair the negative
closing mass coefficient, and retains its state congruence. Seed seven
is unaffected. No finite test here supplies an H1 upper bound or an
infinite exponent cutoff.
