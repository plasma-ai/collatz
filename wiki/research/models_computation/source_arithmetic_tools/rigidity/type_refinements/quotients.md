---
name: research/models_computation/source_arithmetic_tools/rigidity/type_refinements/quotients
title: "Fixed conductor and complete native quotient prices"
desc: "Exact image enumeration, radial duals and a native guarded lift distinguish contact precision from coefficient valuation."
tags: []
sources: []
created: "2026-10-30T03:43:47Z"
updated: 2026-10-30T03:49:24Z
---

# Fixed conductor and complete native quotient prices

***

Use one fixed prefix and the complete original images defined in
[[theory/models_computation/fixed_source_rigidity/L11322_coefficient_conductor_quotient/_index|L11322]].
For the type-constant exact contact space U, write
Q_U(u,v)=min{odd(h)W/q^k:F(lambda)=(u,v)}. Its norm is the complete
state price after the stated full affine refund. The comparison with
other polynomial price models is only the fixed-original comparison
of [[theory/models_computation/fixed_source_rigidity/L11295_paid_window_contacts/_index|L11295's paid window theorem]];
no minimization over arbitrary degrees is asserted here.

At odd coprime u,v, minimal clearing D equals the full original affine
gcd, and the primitive pair is(u,2^K0 v-n u), with exact valuation K0.
A minimizing odd image is coprime by homogeneity. Thus the minimum at
fixed native conductor is min_(u,v odd) Q_U(u,v). Extra actual valuation
belongs to a different feasible set.

## Exhaustive finite algorithm

In the six fixed-conductor tests below, the contact matrix has rank k
and the original-image map has rank two. In a rank-deficient contact
matrix, first retain independent contact columns and replace k by that
rank when counting LP constraints and supports.

Let B be an integral basis of U, M its two-column image matrix, and
W the diagonal matrix with positive weights
w_A=odd(h)sum_(j in A)y_j/q^k. The squared weighted l2 norm is bounded
by the squared l1 price. Its exact quotient Gram matrix is

    G=(M^t(B W^2 B^t)^(-1)M)^(-1).

It gives Q_U(u,v)^2 >= (u,v)G(u,v)^t. An exact unimodular Gauss
reduction puts this form into convenient integer coordinates(x,z).
A feasible price T restricts any better image to

    |x|<=floor sqrt(T^2 G22/det G),
    |z|<=floor sqrt(T^2 G11/det G).

The evidence checks every odd image in that rectangle satisfying the
quadratic bound. For each image it solves the l1 problem by enumerating
every independent support of size k+2 in the contact/slope/value system.
The system has full row rank. A rational optimum has a basic support,
and a smaller degenerate support can be extended by zero variables to
one of the enumerated supports. This proves exhaustiveness. LLL supplies
a basis, never the optimality certificate.

For the unchanged9/8 source891711488, original1783422971, take the
complete 18-digit prefix, N=13,k=6,K0=55. The exact minima are:

| Type length | Types / dimension | LP bases | Rectangle / checked images | Minimum |
| --- | --- | --- | --- | --- |
| 4 | 8 / 2 | 1 | 95 / 16 | 746700790893/1536802816 |
| 5 | 10 / 4 | 45 | 105 / 20 | 4959623415941/13132431360 |
| unrestricted | 13 / 7 | 1060 | 295 / 54 | 21227076129/76546048 |

The unrestricted optimum has primitive pair(585859399,3597100643),
v=29 and clearing37376=512*73. Its exact value is29*2^55. The nine
powers of2 in the clearing are refunded only because the exact numerator
and images verify the final valuation. Subtracting that clearing from
the ambient lower bound alone would give only46.

At the actual3/2 source1, with N=13,k=6,K0=18, the corresponding minima
are4009/3662,9557/8736,4165/3904. Their rectangles have1615,1755,4945
points and284,318,883 checked odd images. Every optimum remains above1.
The native finite-box row with actual valuation57 has v=4 at K0=55,
and is excluded from the odd-v optimization; its smaller displayed
price is therefore consistent with the table.

## Continuous radial geometry

For a type A define f_A=m_A/sum_(j in A)y_j, and let C be the convex
hull of these nonnegative vectors. A contact with positive and negative
state masses P>M gives x,y in C with y=(P/M)x. Conversely such a
radial pair gives a contact by subtracting its convex representations.
Canceling common coefficients can only reduce the price. Therefore,
with the evident limiting convention if0 belongs to C,

    r_U=min_(Phi>0) W/Phi=(T+1)/(T-1),
    T=max{t>=1: there are x,t x in C}.

If0 is absent and there is a useful contact, T is finite and greater
than1. Since all coordinates are nonnegative,0 belongs to C precisely
when some type has all k features zero. Otherwise r_U>1. If every
length-k factor has a1, summing feature coordinates gives
T<=k y_R/y0, and hence
r_U>=(k y_R/y0+1)/(k y_R/y0-1). This is a lower bound, not the missing
source-dependent upper estimate.

Each computed radial optimum has a separate exact rational LP dual:
all inequalities hold and the dual objective equals the primal value.
The two collinear convex combinations are checked as well.

| Source / space | Exact radial value or labeled decimal |
| --- | --- |
| fixed9/8, type4 or type5 | 83535363/9617408 |
| fixed9/8, unrestricted | 554623943/129449984 |
| 3/2 from1, type4 or type5 | 35/32 |
| 3/2 from1, unrestricted | 273/256 |
| finite native243/128 lift, type5 | about1.045823773878451 |
| finite native2187/2048 lift, type5 | about13.398644498531063 |

The larger-ratio sources realize the same 18-digit word once in their
native charts and remain unchanged as coefficients vary. Their exact
rational values and duals are reconstructed by the evidence. No infinite
native continuation is asserted.

By L11322, if x_* minimizes Q_U(x,1), C_U=Q_U(1,0), and u_t is an odd
integer nearest2^t x_*, then

    r_U<=Q_U(u_t,2^t)/2^t<=r_U+C_U/2^t.

The exact primitive value is2^(K0+t). In the finite GE example C_U is
about9.08*10^43; in the largest-ratio example it is about8.12*10^62.
The price limit alone must not conceal these coefficient-precision costs.
Every tested t keeps the same k, prefix, source and failed continuation.

## A complete native GE guard

Take y0=604625200353238735739562474100957904896 in the243/128 chart,
n=(36 y0-251)/115, with N=13,k=6,type5. The exact integer image lattice
has row-HNF basis

    (115,1026), (0,1035).

Its 5-local condition is u=15v modulo25. At v=2^t, odd allowed u
have mesh50, so choosing the nearest such u costs at most25 C_U/2^t
above r_U. This finite lattice already has the stated local index;
no general stabilization horizon is inferred from it.

To retain the coefficient-sum guard, first choose the 5-integral
preimage supplied by this lattice. Subtract it from the desired rational
lift. The difference is in the two-dimensional zero-image space, whose
integral basis permits coefficient approximation by rationals with
power-of-two denominators. The corrections are 5-integral and preserve
both original images. They approach the real price, with their full
clearing refunded by the exact primitive-pair identity. This is the
[[theory/models_computation/fixed_source_rigidity/L11297_localized_original_quotients/_index|localized zero-image principle]]
applied to the actual joint type space, not an unpriced denominator step.

One exact row uses t=163 and clearing D=4761. Its cleared coefficient
sum is3 modulo5. The primitive original pair is

    (21020247898555710502266673387359978801920568159945,
     46140913437312438718465216695989605752733036011233).

Its primitive value at the unchanged original is2^291. The exact price
ratio is

    14224410884045024236855583316485564398850398024494234680570762745
    /13601123606608093692187167149575600267747926139377558557990846464,

about1.045826160798517. Its excess over r_U is less than2/4096.
All coefficients, the zero-image basis, clearing, original and complete
price are reproduced by `evidence/util/native_lift.py` through the
owning evidence entry point. Only128 valuation bits are the fixed
native K0;163 come from coefficient choice. This is a valid finite
native guarded lift, but supplies neither a below-floor row nor an
estimate at growing native contact, a true-root credit or new entry
and occurrence hypotheses.
