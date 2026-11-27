---
name: research/spine_potential/pointwise_slack/tails
desc: |
  Real-tail identities, a uniform analytic stopping price, and the unpaid ordinary-source arithmetic.
tags: []
sources: []
created: 2026-10-28T08:41:36Z
updated: 2026-10-28T08:47:00Z
---

# research/spine_potential/pointwise_slack/tails

***

## Exact carry and the equal-clock slice

Use a=log2(3), theta=a-1, rho=.049, delta=.01 and the path notation of
the [[research/spine_potential/pointwise_slack/_index|main sketch]]. Put
xi_j=2^B_j m_j/3^E_j and qcarry_j=C_j/(2^K_j m_(j+1)). Then

```text
0<qcarry_j<=2^(-rho K_j)/m_(j+1)<=2^(-rho K_j)<1,
xi_(j+1)/xi_j=1/(1-qcarry_j),
log(xi_n/M)<=sum_(j<n)-log(1-2^(-rho K_j)),
E_j<=B_j+c/a.                                       (EW)
```

The last inequality follows from xi_j>=M and the real envelope.
Ordinary integrality supplies m_(j+1)>=1. The sum is o(n) when K_j
tends to infinity; that does not make it summable or prove xi_j bounded.

The positive affine partial sums xi_n-M converge 2-adically to -M.
Their real limit eta-M exists only if xi_n is bounded. If it exists,
define r_j=eta*3^E_j/2^B_j-m_j>0. Then
3^D_j r_j=2^K_j r_(j+1)+C_j. The finite version always holds with
eta=xi_n, r_n=0 and r_j>0 for j<n. Real positivity and a negative
2-adic limit are compatible; the two limits are not a contradiction.
General real convergence remains unproved under the target hypotheses.

If eventually D_i>=K_i, EW bounds their nonnegative integer sum of
differences, so eventually D_i=K_i. Restarting at that time uses one
fixed ordinary bank and rescales eta and the local clock. On D=K,

```text
r_j=sum_(i>=j) C_i*2^(B_i-B_j)/3^(B_(i+1)-B_j)
   <=sum_(i>=j)2^(-rho K_i)(2/3)^(B_(i+1)-B_j)<4/5.
```

The last bound follows by replacing the factors 2^(-rho K_i) by one
and each K_i by at least two, then summing (4/9)^l for l>=1.
It holds for finite and infinite tails and proves real convergence on
this slice without assuming summability of 2^(-rho K_i).
Thus m_j=floor(eta(3/2)^B_j), eta<M+4/5, and the real envelope holds
with c=1. Conversely integer parts from one eta give a slice path only
when every exact primitive positive toll and floor test holds.
The slice is a subcase; strict weakening relative to the full exclusion
has not been proved. The D=41,K=65 cycle is outside this slice.

## What the tail identity leaves unpaid

Let q_j=2^K_j r_(j+1)/(3^D_j r_j), and
Q_j=log(1/(1-q_j))=log(1+2^K_j r_(j+1)/C_j). For a finite horizon,
q_(n-1)=0. Multiplying C_j=3^D_j r_j(1-q_j), and using
m_n+r_n=eta*3^E_n/2^N, gives exactly

```text
Lambda=log(eta/M)-log(m_n+r_n)+sum log(1/r_j)+sum Q_j.  (TI)
```

The shared evidence checks the multiplicative rational identity even
on polynomial controls that fail floors. Nonnegative Q_j cannot be
discarded from an upper bound on Lambda. The proposed local +1 estimate
is refuted by
[[theory/g1_tower/pointwise_slack/L8848_local_tail_amplification/_index|L8848]],
and its finite increasing-clock controls have linear total amplification.
Their varying CRT sources are not infinite counterpaths from one M.

The q-free supplier
[[theory/g1_tower/pointwise_slack/L8853_ordinary_source_tail_supplier/_index|L8853]]
asks for an ordinary-source upper bound on sum log(1/r_j), with its
lower profile and finite constants explicit. The full profile supplier
implies it by TI. The converse is not claimed: it would need to account
for all amplification terms at the required error scale.

## Scale-aware stopping and first tests

[[theory/g1_tower/pointwise_slack/L8847_tail_stopping_price/_index|L8847]]
defines s_(j,i)=theta*sum_(j<=l<=i)K_l+rho*K_i,
S_j=min_i s_(j,i), and F_j=sum_i 2^(-s_(j,i)). It proves

```text
S_j=theta*K_j+min(rho*K_j,S_(j+1)),
r_j<=F_j<=[8+log(K_j+1)]2^(-S_j),
P_tail=sum log(8+log(K_j+1))=o(N).
```

This is the complete analytic normalization price, uniform in term
count. It is not a complete Diophantine price: source arithmetic and
general amplification remain unpaid. For eventually comparable clocks
K_(j+1)>=K_j/12, S_j=(theta+rho)K_j. Consequently
sum log(1/r_j)>=(theta+rho)N-P_tail-O(1). L8853 then excludes that
restricted infinite path with positive margin rho-delta*a, using the
automatic envelope c=1. This consumer does not assume sum Q_j=o(N).

The following diagnostics use exact finite CRT sources, replay all
banks and floors, and have c=1. Real logarithms and minima display sizes;
the all-length stopping theorem is proved separately.

| Clock word | N | Sum(S_j-theta*K_j) | Analytic price | Amplification bits |
| --- | ---: | ---: | ---: | ---: |
| 30 through 93 | 3936 | 192.8640 | 242.9392 | below .000016 |
| sixty-four copies of 60 | 3840 | 188.1600 | 243.2128 | below .000001 |
| 1000,30 | 1030 | 20.4889 | 7.8626 | 29.4511 |
| j^3,j for 2<=j<=21 | 53590 | 155.6266 | 152.9931 | 2471.2280 |
| 60 through 123, alternating unit and near-ceiling tolls | 5856 | 286.9440 | 246.9010 | 1029.8704 |

The cubic-spike word has effective stopping saving o(N) asymptotically,
as proved on L8847. Thus a positive-tail estimate alone cannot supply
the missing uniform linear saving through sharp downward changes of
clock. The ordinary-source arithmetic must supply something additional.

## Sparse fractional parts and integer relations

[[theory/g1_tower/pointwise_slack/L8852_sparse_endpoint_confinement/_index|L8852]]
refutes the extension from sparse endpoints to small fractional parts
at every omitted time. Coarsening a gap gives denominator 2^K, but the
floor permits an endpoint window of order 2^(-(theta+rho)K), much
wider than 2^(-K). A full-time fractional-part theorem does not apply
without a new hypothesis or an arithmetic control on this growing
alphabet. No such theorem is assumed here.

The direct integer-vanishing repair also has an exact cost. For two
gaps K,L the adjacent rows (3^K,-2^K,0), (0,3^L,-2^L) have primitive
cross product (2^(K+L),3^K*2^L,3^(K+L)). Their kernel lattice has
covolume the Euclidean norm of this vector, asymptotic to 3^(K+L).
For any number of equal gaps, a nonzero integer relation on
(1,(3/2)^K,...,(3/2)^(rK)) has sup norm at least 3^K: after clearing
denominators and factoring the first nonzero power of three, reduction
modulo 3^K forces the first nonzero coefficient to be divisible by 3^K.
An adjacent row attains the bound. Its evaluation on the banks is -C_j,
not zero. Multiplying a natural tail of size C_j/3^K by that coefficient
cost leaves C_j, which can be exponentially large.

Weighted signed cancellation is outside this simple bound. It must
retain actual coefficients and tolls, as the
[[research/spine_potential/pointwise_slack/duals|signed-dual analysis]] does.

## Integrality, controls and next link

The single eta is useful only with the same ordinary source, every
primitive integer bank and one height constant. Clock-only sequences
and finite CRT realizations test deductions but are not that infinite
object. Native minus reverses monotone carry in 8*5=9*5-5. Native five
has multiplier five and its own floor margin, not the positive-three
margin used here. Neither is ruled out by these real estimates.

The analytic stopping price is settled at author standing. The next
arithmetic link is L8853 for the comparable-clock slice, or a mechanism
that uses actual source integrality across the sharp drops and pays
amplification. Neither the small real remainder nor endpoint uniqueness
by itself supplies that link.
