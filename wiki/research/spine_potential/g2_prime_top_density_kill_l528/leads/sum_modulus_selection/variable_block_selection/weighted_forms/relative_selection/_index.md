---
name: research/spine_potential/g2_prime_top_density_kill_l528/leads/sum_modulus_selection/variable_block_selection/weighted_forms/relative_selection
title: Integral quotient selection with short corrections
desc: |
  A short correction space gives a paid integral lift from the actual
  simultaneous quotient lattice. Complete scalar saturation of a chosen
  projected ray still fails at three jets. Simultaneous short escape
  remains unproved.
tags: []
sources: []
created: 2026-10-21T10:02:54Z
updated: 2026-10-21T12:18:19Z
---

# Integral quotient selection with short corrections

[[research/spine_potential/g2_prime_top_density_kill_l528/leads/sum_modulus_selection/variable_block_selection/weighted_forms/_index|..]]

[[research/spine_potential/g2_prime_top_density_kill_l528/leads/sum_modulus_selection/variable_block_selection/weighted_forms/relative_selection/degree_budget/_index|degree_budget/]]: Actual-degree clearing enlarges the weighted forcing budget. A
simultaneous polynomial repair avoids a large primitive constant
relation, but its required scalar coordinates are not supplied for
the actual bounded span. Uniform integral selection remains open.

[[research/spine_potential/g2_prime_top_density_kill_l528/leads/sum_modulus_selection/variable_block_selection/weighted_forms/relative_selection/evidence/_index|evidence/]]: Checks low-degree rows, integral relative lifts, the primitive three-jet
failure and its simultaneous repair, bounded reciprocal coefficients,
literal order failures, and positive Schur pairs with excessive degree.

[[research/spine_potential/g2_prime_top_density_kill_l528/leads/sum_modulus_selection/variable_block_selection/weighted_forms/relative_selection/reciprocal_series|reciprocal_series]]: Renewal coefficients give a uniformly bounded reciprocal series and
an explicit centered integral lift. Its truncation need not have the
required order. A Schur construction preserves real nonvanishing and
order but can exceed the allowed degree.

***

**Standing.** Author investigation by Plasma AI. The correction-space
inclusion, quotient-lifting bound, and finite three-jet obstruction below
are proved. They do not construct a uniformly short escaping class or
exclude arbitrary positive realizers. No independent examination is
claimed.

The target remains the
[[research/spine_potential/g2_prime_top_density_kill_l528/leads/sum_modulus_selection/variable_block_selection/weighted_forms/_index|fixed-source weighted exclusion]].
The
[[research/spine_potential/g2_prime_top_density_kill_l528/leads/sum_modulus_selection/variable_block_selection/weighted_forms/jet_selection/_index|first-useful-jet construction]]
provides rational escape in the actual simultaneous preimage. The present
argument locates a legal place for integral rounding; it does not infer
shortness from rational escape. Its lifting step is the elementary
quotient argument in
[[research/spine_potential/g2_prime_top_density_kill_l528/leads/sum_modulus_selection/restricted_minima/_index|the restricted-minimum investigation]],
applied to the centered weighted lattice without importing an SM
hypothesis or an avoidance theorem.

## Fixed source and exact consumer

Fix one hypothetical infinite positive literal orbit with `0->222`,
`1->322`, anchor `Z=y+1`, actual individual depths, and one even
shortcut step after each depth. Set

```text
S_j=sum_(i<j)eta_i, b_j=(2/3)^S_j, F=sum b_j X^j,
x=512/729, C=729X-512, A=217-128Z_0, F_2(x)=A/217.
```

The source and A stay fixed as the normal index varies. At a normal
index s use

```text
r=ceil((2s-1)/3), N=3r+1, d=2r, n=d+1,
a=d+ceil(r/2), m=min_(0<=k<=d)(S_(a-k)-S_(d-k)),
L_k=2^[S_a-S_(a-k)]3^[S_(a-k)-m],
Q_u=sum L_k u_k X^k, P_u=trunc_d(Q_u F), R(u)=(Q_u,P_u),
Lambda={u in Z^n:ord(Q_u F-P_u)>=N},
H_p=n^(4p)3^(pr),
U_p=span_Q{R(u):u in Lambda, ||u||_infinity<=H_p}.       (1)
```

Each U_p uses **all** bounded integral generators.
[[theory/g2_divergence/L777_uniform_weighted_order_height/_index|L777
supplies unbounded normal indices for an actual positive realizer]].
[[theory/g2_divergence/L778_centered_weighted_short_span/_index|L778
supplies integral numerator clearing and eventual forcing on U_4]].
Specifically, its nonzero integer
`I(u)=729^d[AQ_u(x)-217P_u(x)]` has valuation at least
`27r+9+S_a`; the actual centered height contradicts this on H_4
because `3^18<2^29`. These inputs retain author tier 0.

Let `M_2=Q[X]U_2`. Under this hypothetical forcing its determinant
is `X^N D` up to a nonzero scalar, and the first useful multiplicity is

```text
1<=e=v_C(D)<=deg D<r/8.                               (2)
```

For vectors of length `d-e+1`, padded with zeros in the original
coordinates, let T_e represent multiplication of Q by `(2C)^e`.
Its first factor has diagonal -1024 and subdiagonal 1458 or 2187,
so it is integral and has norm at most `3211^e`. Define

```text
V_e={v:T_e v is in the centered image of U_2},
Lambda_e=V_e intersect Z^(d-e+1).                       (3)
```

The jet argument proves that every member of Lambda_e is an original
order-N pair, with an integral numerator and both degrees at most d-e.
It also proves that I is nonzero on V_e. Thus a member of Lambda_e
with norm at most H_4 and I nonzero, at unbounded such levels, would
contradict L778 and close this local exclusion. Full P5/L528 composition
is additional work. Original SM is not used; none of its jump or
collision hypotheses is weakened.

## A short correction space inside the actual preimage

Let K_low be the rational centered order space whose two degrees are
at most d-e. Its denominator has `n'=2r-e+1` coordinates. Besides
the reduced denominator degree, impose the numerator equations at
every index `d-e+1,...,3r`. There are `r+e` rows. Put

```text
W=span_Q{v in K_low intersect Z^(d-e+1): ||v||<=H_1}.   (4)
```

For every generator in (4), multiplication by `(2C)^e` has original
order N and degree at most d. Its norm is at most `3211^e H_1<H_2`,
since `3211<3^8` and `8e<r`. Therefore

```text
W subset V_e subset K_low.                            (5)
```

After padding, the original generator also belongs to U_1. Hence I
vanishes on W under the fixed-seed forcing hypothesis. This inclusion
uses the actual all-bounded U_2, not a selected module.

The added rows have the same normalization as L778. For row j and
column k put `z=j-a`, `t=S_(j-k)-S_(a-k)`. The normalized entry is

```text
2^t 3^(z-t)             if z>=0,
2^(-z+t)3^(-t)          if z<0.                        (6)
```

All exponents are nonnegative and the entry is at most `3^|z|`.
The sum of height exponents, including the added numerator rows, is

```text
sigma_e=floor(r^2/4)+e ceil(r/2)+e(e-1)/2.             (7)
```

Write `rho` for the row rank and `c_low=codim_(K_low) W`. The
integer-box fiber proof of L778 applies verbatim with these rows and
columns: a fiber lies in a translate of W, and suitable coordinate
projections inject it into a box of dimension dim W. It gives

```text
(H_1+1)^c_low < (n')^rho 3^sigma_e,   rho<=r+e.       (8)
```

No full-row-rank assertion is needed. Set
`g=r/4+e/2+e^2/(2r)`. Directly from (7), `sigma_e<=rg` and
`4g>=r+e`. If `c_low>=g`, then
`H_1^c_low>=n^(4g)3^(rg)`, contradicting (8). Consequently

```text
dim(V_e/W)<=c_low<r/4+e/2+e^2/(2r)<41r/128.           (9)
```

This is a dimension estimate. It does not control an escaping minimum.
An emitted short family cannot inherit (9) unless it spans all of (4).

## The integral quotient lift and its exact price

Choose independent integer vectors `b_1,...,b_k`, of norm at most H_1,
spanning W. They need not form a basis of its saturated integer lattice.
Let pi be a rational quotient map of V_e with kernel W, extended to
the corresponding real spaces, and set

```text
Gamma=pi(Lambda_e),
|gamma|_quot=inf{||v||:v in (V_e)_R, pi(v)=gamma}.      (10)
```

Gamma is a discrete lattice: a rational matrix for pi places its image
of integer coordinates in a fixed rational multiple of an integer
lattice. Every class in Gamma has an integral lift by definition.
The image of an arbitrary selected unsaturated basis is not a substitute.

Suppose `gamma in Gamma` and `|gamma|_quot<=B`. A minimizing real
lift v exists, since the infimum can be taken on a compact bounded
set. Choose any integral lift w_0 in Lambda_e. Write
`w_0-v=sum t_i b_i` and subtract `sum round(t_i)b_i` from w_0.
The resulting integral vector w stays in Lambda_e and satisfies

```text
pi(w)=gamma,       ||w||<=B+k H_1/2.                  (11)
```

The functional I factors through pi. Thus an escaping class with
`B<=H_4-kH_1/2` supplies the required escaping integer vector.
The additive correction is paid; existence of that class is not.

For example, if v is an escaping integral vector and an integer q>0
satisfies `pi(v)/q in Gamma`, the same construction gives

```text
I(w)=I(v)/q !=0,     ||w||<=||v||/q+kH_1/2.           (12)
```

The new integral w receives the original centered valuation estimate
anew. Dividing a rational pair and subtracting valuations is not an
alternative justification. Nor does divisibility of I(v) prove the
class divisibility in (12): in `Z^2/Z(1,0)`, the functional
`2^M` times the second coordinate is divisible by `2^M` everywhere,
while the class of `(0,1)` is primitive.

## Relative division repairs two controls, but not the third jet

Consider the one-event normal prefix, with the only one at s-1. Use
pairs ordered as `(Q,P)`:

```text
B_1=(3(1-X),3-X^s),
B_2=(2X^s-3,-3 sum_(i=0..s-1)X^i),
det(B_1,B_2)=2X^(2s).                                (13)
```

The actual all-bounded spans on these prefixes are full: their
degree-admissible shifts form a centered norm-one basis. The following
chosen modules test operations only. They are not actual U_2 under (2).

For the one-root control `r=2h+3`, `s=3h+5`, the previously large
primitive quotient is

```text
V=E B_1-512^h B_2,
E=sum_(i=0..h-1)729^i512^(h-1-i)X^i.                 (14)
```

Modulo the available B_1 shifts its class divides by `512^h`, with
integral lift `-B_2`. At h=62 the original vector has 581 bits of
maximum coordinate, whereas the explicit lift has norm one. Its whole
pair content is one, so ordinary scalar division misses this repair.

For the two-jet control `r=2h+5`, `s=3h+8`, let
`alpha=1+X^h`, `M=729^h+512^h`, and

```text
F=729^h[729^h+(h+1)512^h]-h512^(h-1)729^(h+1)X,
E=(M^2-F alpha)/C^2,
V=E B_1-4F B_2.                                     (15)
```

The relative divisor `729^h` gives the integral lift
`-4(F/729^h)B_2`. At h=32 it reduces the original 611-bit vector
to 307 bits, below H_4's 552 bits. The scalar quotient V/729^h
itself is not integral. Equations (14)--(15) explain why relative
integral lifting is stronger than ordinary pair-content removal.

However, one Hermite pivot followed by complete scalar saturation of
its projected ray is still insufficient. Let e>=2, let h be a power
of two with `8e<2h+2e+1`, and put

```text
r=2h+2e+1, s=3h+3e+2, d=2r, N=2s,
alpha=1+X^h, R_0=alpha B_1+(2C)^e B_2, R_1=B_1,
M=729^h+512^h, D=M^e,
G_0=M^(e-1),
G_j=-sum_(i=1..min(h,j)) binom(h,i)512^(h-i)G_(j-i)/M,
F=729^h sum_(j=0..e-1)G_j C^j,
E=(D-F alpha)/C^e,
V=(D R_1-F R_0)/C^e=E B_1-2^e F B_2.                (16)
```

The G_j are integral. They are the first e coefficients of
`M^e/[729^h+(512+C)^h]`: expansion about its constant term M
uses powers `M^(e-1-l)` with `l<=j<e`. Therefore E is an integer
polynomial as well, by divisibility by the primitive polynomial C^e.
All pairs in (16) have the asserted weighted order; V has both
degrees at most d-e. Its low denominator coordinates are multiples
of three and its high coordinates multiples of two, exactly the
centered factors for this prefix.

The determinant in (13) makes B_1,B_2 a basis of the rational order-N
module: Cramer's rule has denominator `2X^N`, and the order condition
makes each numerator divisible by X^N. Their leading vectors at
degree s are independent, so the degree of a combination is s plus
the larger multiplier degree. Take the quotient of the full
degree-(d-e) centered order lattice by all admissible B_1 shifts.
In its unique decomposition
`f B_1+g B_2`, both multipliers have degree at most
`d-e-s=h`. At degrees s+i the centered Q coordinate is g_i.
B_1 corrections have Q degree below s, so they cannot alter these
coordinates. Thus g is integral; the remaining low centered Q
coordinates then make f(1-X), and hence f, integral. Conversely,
every integer coefficient vector of g has
the integral lift gB_2, whose centered norm is `max_i|g_i|`.
Thus this projected lattice is exactly `Z^(h+1)` and its quotient
gauge is exactly that maximum, even after arbitrary real B_1
corrections.

For the explicit case `e=3,h=32,r=71,s=107`, (16) becomes

```text
G_0=M^2, G_1=-32*512^31*M,
G_2=32^2*512^62-binom(32,2)*512^30*M,
gcd(coefficients(8F))=8*3^193.                        (17)
```

After division by this **entire** scalar content, the primitive class
has 608-bit gauge. The budget `H_4=143^16*3^284` has 565 bits.
The exact integers and gcd in (17), rather than logarithmic estimates,
are checked by the retained evidence. No correction by B_1 shifts can
reduce that gauge. Its evaluated determinant functional is nonzero,
since `F(x)=729^h M^(e-1)!=0` and `det(B_1,B_2)(x)!=0`.

The failure is also unbounded at e=3. Put `u=729^h`, `v=512^h`
and write F=uH. In the C coordinate,

```text
H=M^2-h512^(h-1)M C+G_2 C^2,
G_2=(h512^(h-2)/2)[(h+1)v-(h-1)u].
```

No prime other than three divides every coefficient of H. For such a
prime the affine change C=729X-512 is invertible. A common divisor
would divide M and G_2. The prime two cannot divide M; any other
prime dividing M gives `G_2=h^2*512^(2h-2)` modulo that prime,
which is nonzero because h is a power of two. If `3` does not divide
h+1, the X^2 coefficient of H has valuation exactly 12. If three
divides h+1, its X coefficient is

```text
-729h512^(h-1)[(2-h)u+(h+2)v],
```

of valuation exactly six. Therefore `gcd(coefficients H)<=3^12`.
After complete projected scalar division the X^2 coefficient has
absolute value at least |G_2|. For powers of two h>=16,
`(h-1)u>=2(h+1)v`, so the primitive gauge is at least

```text
h(h-1)512^(h-2)729^h/4.
```

Its ratio to `H_4=(4h+15)^16*3^(8h+28)` is at least

```text
h(h-1)(512/9)^h / [2^20*3^28*(4h+15)^16],
```

which tends to infinity. Thus discarding finitely many levels does
not repair this chosen one-ray cost rule. The same varying-prefix
and chosen-module qualifications still apply.

This refutes the stated one-pivot, one-ray supplier even after complete
relative scalar saturation. It does not refute simultaneous selection:
the very same module has

```text
(R_0-R_1-X^h R_1)/C^e=2^e B_2,                      (18)
```

of centered norm `2^e`, eight in (17). All three inputs are available
in its degree-d slice. The chosen module has determinant defect C^e,
but the actual all-bounded span on its source prefix is full. Each
prefix has a positive literal finite cylinder; this changing-prefix
family is not one infinite positive realizer.

## Post-mortem and the remaining construction

The quotient lift resolves the membership error in unprojected rounding:
one first proves integral class membership, then rounds only along W.
It does not estimate an escaping class. The attempted single-ray repair
breaks at (17): scalar saturation removes scalar content, leaving a
large primitive polynomial multiplier. More scalar gcd work on that
ray cannot help. The repair (18) requires simultaneous directions.

The attempted further deduction from the small dimension in (9) stops
at the same essential point: a bound on the number of missing directions
does not bound a direction outside ker I. No estimate for the required
class in the actual Gamma has been proved. A selected module, its
saturated basis, or its determinant cannot stand in for that lattice.
Accordingly no uniform escaping-height link or new target case is
settled here.

The
[[research/spine_potential/g2_prime_top_density_kill_l528/leads/sum_modulus_selection/variable_block_selection/weighted_forms/relative_selection/reciprocal_series|reciprocal-series attempt]]
tests a different supplier: renewal coefficients give uniform centered
height and real nonvanishing, but truncation fails the required order;
Schur interpolation restores order while exceeding the degree budget.
Those failures do not supply the missing simultaneous selector either.

The deciding question remains whether the 2/3 increment structure,
using all available generators, constructs a class in (10) on which I
is nonzero and whose gauge is at most `H_4-kH_1/2`, at unbounded
normal levels of the same fixed source. A useful next construction
must account for (18), pay the actual integer intersection, and control
that particular direction. The full-kernel height supplier remains an
alternative open route. No general avoidance or whole-basis theorem is
assumed.

The
[[research/spine_potential/g2_prime_top_density_kill_l528/leads/sum_modulus_selection/variable_block_selection/weighted_forms/relative_selection/degree_budget/_index|actual-degree consumer and simultaneous operation tests]]
enlarge the sufficient output budget to
`K n^c 729^(d-D) H_4`, where D is the actual pair degree and K,c
are fixed. The retained h=32 three-jet ray fits that enlarged allowance;
specified four-jet rays still do not. Thus failure of the original
H_4 supplier is not a failure of every paid consumer. The linked
account proves a polynomial cancellation on a simultaneous control
and identifies its missing general integral-coordinate theorem.
Constructing the escaping class in the actual lattice, with either
paid budget, remains open.
