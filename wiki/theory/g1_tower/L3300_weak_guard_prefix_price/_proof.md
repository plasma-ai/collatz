---
name: theory/g1_tower/L3300_weak_guard_prefix_price/_proof
desc: |
  Exact odd gcd and a first-support price bound for weak ternary guards under a complete original prefix.
tags: []
sources: []
created: 2026-10-27T12:00:00Z
updated: 2026-10-27T12:00:00Z
---

# theory/g1_tower/L3300_weak_guard_prefix_price/_proof

***

Use the literal source and prefix conventions of
[[research/spine_potential/g1_tower_kill_l527/normalized_tail/integral_sources/interfaces|the complete coefficient interface]]. At a tail of depth d,
Phi_2(2/3)=-3^d M and Gamma(D,L) consists of integral pairs of degree at
most D with B Phi-A=O(z^L). Put a=3^D A(2/3), b=3^D B(2/3), and
N_D(P)=sum_j |P_j|2^j 3^(D-j). A complete prefix has o odd and e even
steps, k=o+d, f=F_pre+2^e z^k Phi, deg F_pre<=o, and
F=3^k F_pre(2/3) in 3^d Z. Its image at the original Y=x_0+1 is
(u,v)=(3^k b,Fb+2^(e+k)a), with full polynomial C=B F_pre+2^e z^k A
and cost Cfull=N_(D+k)(B)+N_(D+k)(C). The margin uses the guaranteed
dyadic order, the full cost, and the full evaluated gcd; no polynomial
source is divided without a separate membership argument.

Put vloc=e(B), the first-support guaranteed order in the interface.
For a positive reset source the supported coefficient valuations increase.
The paid margin is vloc+e+k-log2(Cfull)+log2(oddpart(gcd(u,v))).
Only nonzero a,b are used in the weak-guard statement below.

### The weaker valuation guard and exact prefix content

**Author-recorded proof.** Keep the literal prefix above. For
nonzero a,b put r=v3(a), s=v3(b). Suppose

    r < d+s,       delta=max(0,r-s),       rho=d-delta>0.        (WG)

This certifies a+3^d bM != 0 for every ordinary integer M. It is strictly
weaker than requiring a to be a 3-unit. On this same source row,

    oddpart(gcd(u,v))
      = oddpart(gcd(a,b)) * 3^delta.                            (WPFX)

For every prime other than 2,3 the prefix matrix is invertible locally,
so common valuation is unchanged. At 3, F is divisible by 3^d and
v3(Fb)>r; hence v3(v)=r while v3(u)=k+s>r. The new common ternary
order is r, against min(r,s) locally. This proves the formula. It also
proves delta<=d-1. The unit-character identity is its r=0 case.
The claim is about the full evaluated gcd, not division of polynomials
inside the source.

The paid original margin therefore equals

    vloc+e+k-log2(Cfull)+log2(oddpart(gcd(a,b)))+delta log2(3).

Since oddpart(gcd(a,b)) divides oddpart(b) and
Cfull>=3^k N_D(B)>=3^k |b|, it is at most

    [vloc-v2(b)] + e - (log2(3)-1)k + delta log2(3).            (WPRICE)

The v2(b) term makes this bound invariant under scalar powers of two.
It must not be omitted when interpreting a large raw precision.

## Effective precision and a paid short-window obstruction

**Author-recorded proof.** For an actual reset source, let q be its first
supported exponent at least L and set

    H(L)=q+v2(phi_q).

For every B with b=3^D B(2/3) nonzero, the first-support precision from
`integral_sources/interfaces.md` satisfies

    e(B)-v2(b) <= H(L).                                       (HOR)

Indeed set alpha_j=v2(B_j)+j. Then v2(b)>=min_j alpha_j.
The first support i_j at or after L-j is no later than q. Both its
exponent and its coefficient valuation are nondecreasing along reset
supports, so i_j+v2(phi_(i_j))<=H(L). Selecting an index minimizing
alpha_j proves HOR. This is a bound on the retained guaranteed order;
it does not rule out additional cancellation proved by another method.
The shared evidence checks it on 216 actual weak-character rows.

If contact lies within the selected complete row,
L<=o_i+d_next, then H(L)<=K_i. Thus even the extra first-support
precision, rather than just the formal order L, is paid by that local
clock. Scaling coefficients by large powers of two does not escape it.

There is a useful same-integer interpretation of WPRICE. Write Y=x_0+1
and let R_t be the product of 1+1/(x_s+1) over even steps of the actual
prefix. The exact positive affine recurrence gives

    2^d M = Y (3/2)^o 2^(-e) R_t.

On a divergent positive integer orbit no state repeats. Sorting the
distinct positive even-step values bounds R_t<=e+1, by the elementary bound on products over distinct positive integers. Consequently a WG row with the retained precision obeys

    margin-log2(Y)
      <= H(L)+log2(R_t)-log2(M)-rho log2(3).                   (SHORT)

If the local whole row is o(N) and log2(M)>=eta N along its selected
cuts, for some eta>0, its margin cannot close at the original Y.
This covers the full first-support precision and all weak valuation
guards, not only the old unit character. For completeness, when b=0 and a is nonzero the form is constant: its guaranteed order is at most its actual
binary order, and its paid margin is <=0. It supplies no exception.

This is a method obstruction for short local WG rows in the stated
growth regime. It neither proves that every H1 orbit has that regime
nor excludes such orbits. It also does not apply to a construction
that earns substantially more ternary content through the original
prefix; the [prefix-filter calculation](../../../research/spine_potential/g1_tower_kill_l527/normalized_tail/integral_sources/escape_costs/phase_windows.md) tests exactly that repair.


**Verification.** Author-recorded mathematical argument. The shared finite evidence checks the stated examples and controls, without promoting the infinite conclusion.
