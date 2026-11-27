---
name: research/spine_potential/g1_tower_kill_l527/normalized_tail/integral_sources/escape_costs/guards
desc: |
  Weak ternary escape, natural reset rows and the exact contact restriction behind actual finite tests.
tags: []
sources: []
created: 2026-10-27T12:00:00Z
updated: 2026-10-27T12:00:00Z
---

# research/spine_potential/g1_tower_kill_l527/normalized_tail/integral_sources/escape_costs/guards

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

The weak valuation and support-horizon bounds are proved in
[[theory/g1_tower/L3300_weak_guard_prefix_price/_index|L3300]]. They use
r=v3(a)<d+v3(b), delta=max(0,v3(a)-v3(b)), and rho=d-delta.
They supply nonvanishing, not a coefficient saving.

## Natural complete reset rows and larger contact modules

Consider a complete reset with initial depth d, next depth d_next,
o_i intervening odd steps, e_i intervening even steps, and G_i=o_i+e_i.
Its affine row is

    2^K_i M_next = 3^(d+o_i) M + A_i,
    K_i=G_i+d_next.

The literal approximation pair is B=1 and A equal to Phi through degree
o_i. Its exact source cut and cleared values are

    D=o_i,     L=o_i+d_next,     (a,b)=(A_i,3^o_i).             (NAT)

The next nonzero coefficient is at L and has binary order e_i, so its
guaranteed precision is exactly K_i. The complete prefix has odd slope,
and the full gcd is exactly 3^v3(A_i) whenever v3(A_i)<d+o_i.
This identifies the precise source map carrying the raw-row guard. The local condition d+o_i-v3(A_i)>d/32 gives

    rho = min(d,d+o_i-v3(A_i)) > d/32.

It does not give this guard for every other row of a larger contact
module, and NAT is a positive truncation, not a useful small Padé lift.

The seed-27 distinction is exact. At time 26, d=3, o_i=2, e_i=2,
d_next=6, A_i=17, and

    A=1+2z^2, B=1, (D,L)=(2,8), (a,b)=(17,9), phi_8=12.

This row does NOT belong to Gamma(8,16): it fails the contact equation
at exponent 8. Multiplication by z^8 restores contact 16 but raises
the numerator degree to 10, outside degree 8. Even degree-padding at
the lower contact makes A_8 zero, so a raw primitive-three guard is
not the same assertion as the chosen top-coefficient character.
There is no contradiction between the raw-row guard and the zero
unit-character result in the selected-cut calculation below.

The degree loss holds for every polynomial multiple, not just a monomial.
Suppose A0 is nonzero, deg A0=a, and ord(Phi-A0)=b>a. For a nonzero
polynomial Q, the pair (Q A0,Q) of degree at most D has
deg Q<=D-a and exact contact b+ord Q<=D+(b-a). For D>=a this bound
is attained by Q=z^(D-a). Thus the natural seed-27 row can attain
contact 16 only at degree at least 10. More generally, b-a=o(T) and
D comparable to a growing original clock T cannot support a fixed
contact ratio L/D>1 in this one-generator class. This argument gives
no bound for mixed rows, zero-image corrections, or the full contact
module; the paid fiber and prefix-filter constructions remain outside it.

`evidence/util/reset_guard.py` checks 76 natural good complete rows on seeds
7,27,837799, their entire original prefixes, exact gcds and nonzero values.
It also checks 216 rows satisfying WG at the 102 selected
cuts; 84 are additional to the unit-character rows. At seed27/time26,
D=8,L=16, both returned rows satisfy WG, with (r,s)=(1,2),(2,2).
Their original margins are -2.408576 and -3.093092, so this repairs
the guard without supplying the height. Every actual value remains
at the same original integer. The rerunnable output retains all rows and prices.

### Finite actual-orbit intersection test

On the fixed positive trajectories of 27 and 837799, the driver computes
pd anchors using the complete trajectory through the eventual 1,2 cycle.
It retains complete reset stretches and verifies exactly

    2^K_i m_(i+1)=3^D_i m_i+A_i.

It selects good rows with d_i>=3 and local length less than half the
original terminal clock, then tests literal Gamma(D,L) at D=4,8,12,
L=floor(1.9D)+1. These terminating trajectories are controls, not H1
examples. Their purpose is to test guard implications and coefficient
accounting, not the selector's asymptotic conclusion.

| original seed | tested cuts | rational evaluation rank two | cuts with a unit character | tested character rows |
|---|---|---|---|---|
| 27 | 15 | 10 | 9 | 16 |
| 837799 | 87 | 70 | 67 | 116 |

A concrete distinction is seed 27 at time 26. Its complete reset has
D_i=5, K_i=10, d_i=3, next depth 6 and phase drop 5; it is good and
has local-length/clock 13/31. At approximation degree 8 and contact
16, the actual integral source has rational evaluation rank two but
EVERY basis row has A_D divisible by 3. Because this is a full integral
basis, this character vanishes on the whole source at that cut, not
merely on a returned short subset. At degree 4 and contact 8 the image
has rank one and there are unit-character rows. The two guards cannot
be substituted for each other.

Only 1 of the 15 and 3 of the 87 tested contacts lie wholly within the
selected complete local row (L<=o_i+d_(i+1)); all four have rank-one
images. Other cuts use additional later coefficients, and the driver
records this rather than pretending the selector supplied them. A
cofinal useful intersection is therefore still an additional theorem.
These finite failures do not refute that theorem.

Every selected source row is lifted by the literal prefix

    f=F_pre+2^e z^k Phi,  k=o+d,
    (A,B) -> (B F_pre+2^e z^k A, B),

and evaluated at the SAME Y=seed+1. The entire coefficient norm and
full gcd are recomputed. With the actual future-tail precision the
best original paid character margins are 1.409765 and 4.905970 bits,
below log2(28) and log2(837800), respectively. Using only the formal
contact L guaranteed without an extra future-tail argument, the best
margins become -1.882438 and -0.479383. Thus the finite test exhibits
neither a guard-intersection theorem nor a positive original-bank
contraction, and does not mistake a local moving bank for a fixed one.
