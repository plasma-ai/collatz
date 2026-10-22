---
name: research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/arithmetic_cover/selection_and_repair
title: Arithmetic selection, denominator divisors and repair
desc: |
  A simple determinant root gives an exact model-denominator
  divisor and a priced correction. Direct congruence selection
  has a root-factor problem, and an exact binary family defeats
  a low-valuation earliest-coefficient shortcut.
tags: []
sources: []
created: 2026-10-20T23:05:42Z
updated: 2026-10-20T23:05:42Z
---

# Arithmetic selection, denominator divisors and repair

This author-recorded argument by Plasma AI advances the
[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/arithmetic_cover/_index|arithmetic
cover]] through evaluated divisors, without a support or
factorization hypothesis. The denominator and correction
criteria below are proved. Their uniform supplier and repeated-root extension
remain open. The failures in Sections 3-4 rule out particular
selection arguments, not the whole arithmetic route.

## 1. The common evaluated divisor is part of the price

Use D=3^d, x=2^a, q=x/D in (1/8,1/4), h=log_2 D,
and R=Dz-x. Let two integer contact-M rows have actual
degrees delta<=beta and heights C1,C2. Write them as
v=(P,Q), w0=(U,V), and put

```text
Qh=D^delta Q(q),       Vh=D^beta V(q),
g=gcd(|Qh|,|Vh|),      t=beta-delta.
```

Assume their nonzero evaluated vectors are collinear
and Q(q)V(q)!=0. Multiplying w0 by a_0=Qh/g makes
the required local multiplier's value

```text
w=Vh/(g D^t)=a_0 V(q)/Q(q).
```

Every N/D^t has an integer polynomial representative
F of degree at most t with height at most |N/D^t|+D/2.
Choose its nonconstant coefficients as centered residues
modulo D, descending from degree t; the constant is bounded
by its value and a geometric sum. This represents the
denominator without a coefficient charge D^t.

Consequently

```text
w1=(a_0 w0-Fv)/R
```

is an integer contact-M row of degree at most beta-1.
Its determinant with v is a_0 times the old determinant
divided by R. A simple determinant root therefore gives
independent evaluation.

If both original rows equal the literal shifted seed
y=Z_k-1, the estimate |Q(q)|<=(4/3)C1/|y|, and its
analogue for V, gives

```text
||w1|| <= 2(t+2)C1[1+C2 D^(delta-1)/(g|y|)].      (1)
```

The factor |y| in (1) is essential. In the logarithmic
family [[theory/g1_tower/L766_height_adapted_rational_model_exit/_index|L766]]
gives H(y)/|y| bounded under hypothetical rationality,
for either sign. The correction's literal-form height
is therefore bounded by a fixed constant times

```text
(t+2)C1[2^E_k D^beta+C2 D^(delta+beta-1)/g].        (2)
```

The coefficient price includes both input heights and
the actual common divisor. A field inverse without
these data is insufficient.

## 2. Two exact certificates on the simple-root class

At M=ceil(8k/d), with beta<=5M/8+o(M) and
log(C1*C2)=o(Md), the first term in (2) has the usual
strict 2-adic precision margin. The second has a
strict margin exactly when

```text
aM-(delta+beta-1)h+log_2 g
  -log_2(C1*C2)-log_2(t+2) -> +infinity.           (3)
```

[[theory/g1_tower/L770_value_discounted_evaluation_repair/_index|L770]]
proves the resulting conditional irrationality statement.
It also gives a denominator certificate that does not need
the correction price. Put

```text
Delta=PV-UQ=z^M(Dz-x)S,
s=delta+beta-M-1,       Sh=D^s S(q)!=0,
Bstar=g/gcd(g,(D-2^d)x^(M+1)Sh).
```

If the common literal model is A/B in lowest terms, then
Bstar divides B. Indeed g/gcd(g,B(D-2^d)) divides all four
homogeneous row values. Differentiating the homogeneous
determinant identity with respect to its second variable
shows that this common divisor divides x^(M+1)Sh.
This proves the assertion about Bstar.

The actual y_k has denominator dividing one fixed integer
under hypothetical rationality. Unbounded Bstar on the
supplied windows therefore gives literal non-equality.
The original rows retain their ordinary strict precision
margin; no corrected-row height is needed for this exit.

Writing g_out=g/[2^v_2(g)3^v_3(g)], a convenient lower bound is

```text
Bstar > g_out/[4(delta+1)C1 C2 D^s].               (4)
```

Thus a large enough common divisor outside {2,3} can
force growing rational denominators. This is an exact
integer-divisor condition, not a near-unit claim based
on prime support. No qualifying-pair supplier is inferred
from formal independence alone.

The full common 3-adic valuation can pay this price. Put
G=min(v_3(Qh),v_3(Vh)); then log_2 g>=G log_2 3.
For a pair with

```text
delta+beta=M+O(M/sqrt(d)),
log_2(C1*C2)=O(M sqrt(d)),
```

a sufficiently large constant times M sqrt(d) in
G log_2 3 suffices for (3). But this does not classify
new balanced 3-integral survivors. The denominator
identity gives, for every 3-integral common model,

```text
G<=v_3(Sh),
|Sh|<4(delta+1)C1 C2 D^(s-1).
```

These bounds are incompatible with that large-G
condition. Such a pair already certifies a failure
of 3-integrality. The attempt to use it as an additional
balanced-survivor class therefore fails at its stated
scope. The surviving denominator certificate uses
the full evaluated divisor, and the outside-{2,3}
part can remain relevant when the 3-unit test passes.

All valuations are those of the evaluated sums. Tied
faces, common 3-powers, nominal degrees and coefficient
heights retain their exact meanings. The integer image
is not replaced by a modular kernel.

A repeated root is a separate case. Its Sh is zero
in the displayed first-derivative certificate, so
Bstar=1 supplies no denominator growth. Each correction
removes one multiplicity, but its new height and new
evaluated divisor must be charged before the next one.
The retained nonbinary control has a double root: its
first correction is cheap and remains collinear; the
second correction pays a large conductor. This is not
a binary counterexample. It prevents upgrading the
one-root identity into an unpriced repeated-root theorem.

The preceding-run leading carries do not give a free
repair of this certificate. With the actual row degrees
fixed, put J=D^(delta+beta-1)(Delta/R)(q). Changing
only the numerators by multiples of R replaces J by
J+Th Vh-Wh Qh, which is congruent to J modulo g.
Thus Bstar=g/gcd(g,(D-2^d)xJ) is unchanged. In particular,
a repeated root has J=0; any simple root made in this
way still has Bstar=1.

A proper formal backward step multiplies the determinant
by gamma z and replaces J by gamma xJ/D. The multiplier
is a unit outside {2,3}. Subsequent integer leading-carry
reductions therefore preserve the outside-{2,3} part of
Bstar. Following one fixed pair's same-depth carries
cannot make that part grow. L770's proof gives the exact
identities. Such reductions can also lose formal contact.
Fresh contact pairs or corrections changing both entries
need a separate argument and their own height price.
[[theory/g1_tower/L771_literal_denominator_transport/_index|L771]]
shows that integral polynomial row combinations also cannot
increase the outside-prime certificate. Its literal affine
transport statement permits different depths. A different
pair within the same transported generated module therefore
does not supply growing denominators.
Constant integer-span saturation is an exception to integral
row-combination monotonicity with a proved price: L771 keeps
the maximum degree and coefficient height, preserves contact
and root multiplicity, and can strengthen the certificate.
It need not preserve the smaller individual degree or the
separate correction margin. Growth after that normalization
is still an unsupplied hypothesis.

## 3. Why a generic literal-jet image count does not select a row

One proposed replacement uses a shorter forward window.
Choose degree ell and coefficient bound C so that
ell*h+log_2 C<E_k by a diverging margin. After common
evaluation roots are removed, the elementary rational
lower bound on the denominator then makes the model
too small to equal the signed y_k. Extra congruences
from the actual past would supply the missing literal
precision.

A linear congruence on the unnormalized integer form
does not by itself select such a model: every common
multiple of R has zero evaluated pair and passes it.
Cancelling R preserves formal contact but loses the
imposed congruence on the quotient.

Weighted Hasse-jet congruences make that loss explicit.
Let lambda=log_2 C, L=log_2(D-x), and
J=floor(lambda/L). A nonzero row of height at most C
has common R-multiplicity at most J by (2) in L770's
proof. Write the two entries at (x+T)/D and multiply
by D^ell. If both entries contain R^j, the coefficient
of T^j in their literal combination is D^j times the
quotient's literal integer form.

For each possible first nonzero jet j, a sufficient
3-adic precision, in base-two logarithms, is

```text
E_k+(ell+1)h+lambda-aM-jL+omega(1).                (5)
```

Here omega(1) absorbs the fixed height constant. The
price includes the loss from dividing out D^j; it is
not the original modulus applied unchanged.

Consider the fixed-gap regime

```text
ell/M -> rho,       E_k/(Mh) -> e,
e>rho>1/2,         lambda=o(Mh),       lambda/h -> infinity.
```

All precisions in (5) are positive eventually. Charging
their product of moduli gives logarithmic image bound

```text
S=(e+rho-1+o(1)) M lambda.
```

An ordinary image count paying for all M contact
equations has at most

```text
(2ell+2-M)lambda=(2rho-1+o(1)) M lambda
```

left before paying their coefficient sizes. The jet
charge exceeds this by (e-rho+o(1))M lambda. Thus this
product-of-moduli estimate cannot close the proposed
short-window construction in the stated regime, even
when its other height costs are ignored.

This is a failure of that estimate, not a lower bound
on the actual joint congruence index. Dependencies
between the jets could reduce their true cost. A
quantitative bound for that joint image, surviving
root removal, would be new information and could
change this conclusion about the method. Merely
adding more independently priced jets cannot.
The [[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/arithmetic_cover/joint_image_and_transport|exact
normalized common-root lattice]] permits a single-modulus
count with the zero-value fiber removed. Its elementary
image-box and coordinate-fiber estimate still has a deficit
in the same fixed-gap regime. This does not evaluate the
true joint congruence index.

## 4. An exact initial-coefficient obstruction and its escape

Another selector asks for a contact row whose earliest
coefficient has 2-adic valuation below a. Such a row
cannot contain R after its initial monomial is removed.
Even the image of the earliest available coefficient
in the whole integer kernel can be much larger.

Fix r>=2 and ell>=r+3, put M=ell+r+3, and take the
M-1 binary choices

```text
00 1^r 0^(ell-1) 1.
```

Thus c_0=c_1=c_2=1, the next r coefficients rise
successively to 2^r, there is a constant plateau,
and c_(M-1)=2^(r+1). Let Q=sum_(j=0)^ell q_j z^j
range over the actual integer contact kernel:

```text
sum_(j=0)^ell q_j c_(n-j)=0,    ell+1<=n<M.
```

Its constant-coefficient image is exactly

```text
{q_0}=2^(r-1) Z.                                  (6)
```

Here is a direct proof, independent of a modular
kernel. Put u_t=q_(ell-t). Subtract successive
contact equations. The differences of c_n are
2^(n-3) at 3<=n<=r+2, zero on the following
plateau, and 2^r at n=M-1. The resulting equations give

```text
u_0=-2q_0,       u_1=q_0,
u_t=0 (2<=t<=r-1),       q_0=-2^(r-1)u_r.
```

This proves divisibility in (6). The first contact
equation further says
sum_(j=0)^(ell-r-1)q_j=q_0/2^(r-1).
Equality in (6) is attained by the integer coefficients

```text
q_0=2^(r-1),        q_1=1-2^(r-1),
q_(ell-r)=-1,      q_(ell-1)=2^(r-1),
q_ell=-2^r,
```

with all other coefficients zero. These satisfy all
the displayed equations. Their content is one, so
removing integer content does not lower the initial
valuation. No common initial monomial is forced.

Taking ell=floor(5M/8) and r=M-ell-3 gives
v_2(q_0)>=r-1=3M/8+O(1) for every nonzero q_0.
At the logarithmic windows a=O(log M), so the
earliest-coefficient bound fails at the relevant
scale, without a coefficient-height restriction.

It does not rule out choosing a later-leading row.
Indeed the same word has

```text
Q=z-z^2,
P=z[1+sum_(j=3)^(r+2) 2^(j-3)z^j].
```

This row has contact M, degree at most ell, and
coefficient logarithm O(M). Its two-term denominator
is already in the structured class of
[[theory/g1_tower/L768_structured_denominator_model_exit/_index|L768]]. Thus the
family defeats the earliest-image shortcut and has
an explicit different exit; it is not a counterexample
to the cover.

A separate finite control shows why a later-leading
unit is not automatic at every degree. For the thirteen
choices

```text
(0,0,0,0,1,1,0,1,0,0,0,0,1),
```

the contact-fourteen degree-seven denominator lattice
has the following integer basis, in ascending coefficients:

```text
(2,1,-2,-3,2,4,4,-16),
(0,4,-1,-7,-2,8,12,-16).
```

The contact matrix has rank six. The basis's minors
include 8 and 7, so its rank-two sublattice is primitive
and is the whole integer kernel. Every nonzero row
starts either with an even constant or, if that constant
vanishes, with a multiple of four at degree one.
The evidence checks the rank and unimodular integer
kernel directly. This example is at degree seven,
not floor(5*14/8)=8; it does not refute a higher-degree
unit selector or price a row supplied by one.

## 5. The remaining construction

The denominator divisor and correction criterion (3)
give two exact uses of the evaluated image. Their next
use needs actual external carry information to supply
an unbounded Bstar or the correction margin on an
affordable pair, or another class covering profiles
that fail both. A bound on the earliest coefficient
cannot substitute for the full evaluated divisor.

The other unresolved issue is repeated determinant
roots. One may recompute (1) at every correction,
but the sum of those costs must fit the literal
precision budget. A telescoping divisor estimate,
or a different correction that avoids multiplying
large conductors, would advance that link. Neither
is established here. Formal root multiplicity bounds
alone do not settle it.
The same joint-image account constructs a repair with
two polynomial multipliers. Its extra degree reduces
coefficient height but leaves the conductor term in
the sufficient literal price unchanged. Additional
cancellation or arithmetic information is still needed.
