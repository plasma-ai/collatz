---
name: theory/g1_tower/L770_value_discounted_evaluation_repair/_proof
title: Evaluated divisors and simple-root model exclusion
desc: |
  A homogeneous determinant derivative gives an exact model-denominator
  divisor. Centered representatives also price a local correction,
  with its coefficient cost discounted by signed literal growth.
tags: []
sources: []
created: 2026-10-20T23:05:42Z
updated: 2026-10-20T23:05:42Z
---

# Evaluated divisors and simple-root model exclusion

This is the author proof of
[[theory/g1_tower/L770_value_discounted_evaluation_repair/_index|L770]],
by Plasma AI. The local algebra is elementary. The only project
premise is the stated fixed-denominator and signed-growth part of L766.

## 1. Integer representatives with a value-dependent height

Let D be a positive odd integer, gcd(x,D)=1, and
0<q=x/D<1/4. For every integer N and t>=0 there is
F in Z[z] such that

```text
deg F<=t,      F(q)=N/D^t,
||F||_infinity <= |N/D^t|+D/2.                    (1)
```

For t=0 use the constant N. For t>0 choose f_t in the
centered residue interval [-(D-1)/2,(D-1)/2] so that
N-f_t x^t is divisible by D. This is possible because
x is a unit modulo D. Replace N by (N-f_t x^t)/D
and continue at degree t-1. The final integer is f_0.
The construction gives D^t F(q)=N with the original N.
All coefficients except the constant have magnitude at
most (D-1)/2. If w=N/D^t, then

```text
|f_0| <= |w|+(D-1)q/[2(1-q)] < |w|+D/6.
```

This proves (1), including negative N and N=0. The
coefficient bound depends on the real value w as well
as on its denominator; it does not grow as D^t.

We also use the following exact division estimate. If
A=(Dz-x)B with integer polynomials, then

```text
||B||_infinity <= ||A||_infinity/(D-x).            (2)
```

Descending from the leading coefficient gives
B_(i-1)=(A_i+x B_i)/D, and the geometric sum with
ratio x/D proves (2). The zero polynomial is harmless.

## 2. Removing one root while preserving contact

Let v=(P,Q), w0=(U,V) be integer rows of degrees
delta<=beta and heights C1,C2>=1. Let their formal
contact with the same integer series H be at least M.
Assume Q(q)!=0 and PV-UQ vanishes at q. Homogenize
Q to degree delta and V to degree beta, and let g be
any positive integer dividing both Qh and Vh. Put

```text
t=beta-delta,       a_0=Qh/g,
w=Vh/(g D^t)=a_0 V(q)/Q(q).
```

Here a_0 is a nonzero integer. Section 1 supplies an
integer polynomial F of degree at most t with F(q)=w.
Both entries of a_0 w0-Fv vanish at q. Since Dz-x is
primitive, Gauss's lemma gives the integer row

```text
w1=(a_0 w0-Fv)/(Dz-x).                            (3)
```

Its degree is at most beta-1. Its contact remains at
least M: its residual multiplied by Dz-x is
a_0(VH-U)-F(QH-P), divisible by z^M. Since Dz-x has
nonzero constant coefficient, division over the ring of rational formal power series
does not change the order at zero. The resulting
residual has integer coefficients as well.

For Delta=PV-UQ, taking determinants in (3) gives

```text
det(v,w1)=a_0 Delta/(Dz-x).                        (4)
```

Thus exactly one root at q is removed. If Delta has
a simple root there, v(q) and w1(q) are independent.
The construction does not assert this conclusion for
a repeated root.

The raw coefficient estimate from (1)-(3) is

```text
||w1|| <= [|a_0| C2+(t+1)C1(|w|+D/2)]/(D-x).     (5)
```

## 3. The literal value discounts the correction

Now take the logarithmic-family point and u=2^d/D.
Suppose the two rows have zero literal forms for the
same nonzero y. As both original denominator values
are nonzero, this means

```text
y=-(1-u)P(q)/Q(q)=-(1-u)U(q)/V(q).
```

Put Y=|y|. Because q<1/4 and 0<1-u<1,

```text
|Q(q)| <= (4/3) C1/Y,
|V(q)| <= (4/3) C2/Y.
```

Consequently

```text
|a_0| <= (4/3) C1 D^delta/(gY),
|w|   <= (4/3) C2 D^delta/(gY).
```

Inserting these in (5), and using D-x>3D/4, yields

```text
||w1|| <= (16/9)(t+2) C1 C2 D^(delta-1)/(gY)
           +(2/3)(t+1)C1
        <= 2(t+2)C1[1+C2 D^(delta-1)/(gY)].        (6)
```

This is the value-dependent coefficient price. It
charges both input heights. Scaling the rows by large
integers does not supply a free divisor discount.

## 4. The two integer-form margins

Suppose, for a contradiction, that the original seed
nu is rational. L766 proves that the reduced denominator
of y=y_k divides a fixed odd integer and, with E=E_k,

```text
H(y)<=C_nu 2^E,       H(y)/|y|<=C_nu,
k<E<3k.                                            (7)
```

These statements apply at the anchors in this claim
and to either sign. All constants below may depend
on the hypothetical fixed rational seed and word,
but not on n or the supplied rows.

The same identity also gives eventual 3-integrality.
If nu=A_0/B_0 and A_j is the cumulative number of
ones before run j, L766 writes
y_j=(A_0 3^A_j+B_0 C_(r_j))/(B_0 2^r_j), with an
integer carry C_(r_j). The numerator is divisible
by 3^min(A_j,v_3(B_0)). Since A_j tends to infinity,
the finite 3-part of the denominator disappears.

For an integer row of degree at most ell and height C,
contact M gives the literal integer form

```text
I=B(D-2^d)P^h+A DQ^h,       y=A/B,
v_2(I)>=aM,
|I|<=4H(y) C D^(ell+1).                            (8)
```

The actual tail is 2-integral, and the formal contact
and v_2(q)=a prove the valuation, including I=0.
The geometric sum at the real q proves the height
bound. These are the same elementary identities as
L766, with this claim's longer window length.

The length M=ceil(8k/d) fits in the depth-d plateau
eventually. Since a=h+O(1), beta<=5M/8+o(M), and
the two coefficient logarithms are o(Md), (7) gives
for either original row

```text
aM-E-(beta+1)h-log_2 C_i
  >= [(3/8)(alpha-1)+o(1)]Md -> +infinity.          (9)
```

Hence both original integer forms must be zero.
Section 3 therefore applies. Construct w1 by (3).
It has degree at most beta-1 and contact M. By (4)
and the simple-root hypothesis its evaluated vector
is independent of v(q). Since v has zero literal
form and Q(q)!=0, the literal form I1 of w1 is nonzero.

Using (6)-(8), its absolute value is bounded by a
fixed constant times

```text
(t+2) C1 [2^E D^beta + C2 D^(delta+beta-1)/g].     (10)
```

The first term in (10) is strictly below 2^(aM)
by (9), even with the factor t+2=O(M). The second
is strictly below 2^(aM) by the displayed divisor
margin in the claim. Both ratios tend to zero.
Thus eventually 0<|I1|<2^(aM), contrary to
v_2(I1)>=aM. This proves alternative (B).

## 5. Exact arithmetic scope

One may use only the 3-part of the divisor: if

```text
G=min(v_3(Qh),v_3(Vh)),
```

then log_2 g>=G log_2 3. In particular the sufficient
3-adic price is

```text
G log_2 3-(delta+beta-M)h-(h-a)M
  -log_2(C1*C2)-log_2(t+2)+h -> +infinity.         (11)
```

When delta+beta=M+O(M/sqrt(d)) and
log(C1*C2)=O(M sqrt(d)), a large enough constant
times M sqrt(d) on the left's valuation term can
pay (11). This is a sufficient conditional scale;
it is not a lower bound on any actual profile.
Evaluated valuations include tied-face cancellation.

This common-3-part condition must not be described
as a new class of balanced 3-integral survivors.
Section 6 shows that such a survivor has
G<=v_3(Sh), with a bound incompatible with (11)
on these windows. Rows satisfying (11) therefore
already give a 3-adic rejection. The full-divisor
correction remains valid, with its stated price.

Repeated roots require further corrections and
their actual heights and common divisors. Formula
(4) alone supplies no bound on the total cost.
The theorem neither repeats a generic conductor
bound nor infers a lift from a modular residue.

## 6. An exact divisor of the rational model denominator

This argument gives alternative (A), independently
of the correction's coefficient price. Keep the
same degree and contact conventions and suppose
the common literal model is eta=A/B, reduced with
B>0. Put F_0=D-2^d. Let Ph,Qh and Uh,Vh denote
the homogeneous values at their respective degrees.
Then

```text
B F_0 Ph=-A D Qh,       B F_0 Uh=-A D Vh.           (12)
```

Let c=g/gcd(g,B F_0). Equation (12) shows that c
divides Ph and Uh; it also divides Qh and Vh.

Since the determinant has contact M and one root
at q, write

```text
Delta=z^M(Dz-x)S,
s=delta+beta-M-1>=0,       Sh=D^s S(q)!=0.
```

All coefficients of S are integers, by primitive
division. Homogenize the two rows to degrees
delta and beta. With capital variables X,Y, the
determinant identity is

```text
P^h(X,Y)V^h(X,Y)-U^h(X,Y)Q^h(X,Y)
  =X^M(DX-xY)S^h(X,Y).                            (13)
```

Differentiate (13) with respect to Y and evaluate
at (x,D). Every term on the left contains an
undifferentiated row entry divisible by c, so c
divides the result. The right side is
-x^(M+1)Sh. As gcd(g,B F_0) divides B F_0, this gives

```text
g divides B F_0 x^(M+1)Sh.
```

Consequently the exact positive integer

```text
Bstar=g/gcd(g,F_0 x^(M+1)Sh)                      (14)
```

divides B. No factorization or bound on the model's
real sign is used in (14).

Under hypothetical rationality of the original seed,
(9) makes both supplied rows equal the actual y_k.
Its denominator divides one fixed odd integer by
L766. Hence their Bstar values must be bounded.
This contradicts (A), proving that alternative.

The size of the outside-{2,3} part of g gives a
convenient sufficient condition. Write

```text
g_out=g/[2^v_2(g) 3^v_3(g)].
```

Because g_out is coprime to x, (14) gives
B>=Bstar>=g_out/(F_0 |Sh|). The determinant's coefficient
height is at most 2(delta+1)C1 C2. Dividing by R
with (2), then evaluating at q, gives

```text
|Sh| <= (8/3)(delta+1)C1 C2 D^s/(D-x)
      <4(delta+1)C1 C2 D^(s-1).
```

Since F_0<D, it follows that

```text
B>=Bstar > g_out/[4(delta+1)C1 C2 D^s].           (15)
```

Thus log_2 g_out-s h-log_2(C1 C2)-log_2(delta+1)
tending to infinity suffices for the fixed-denominator
exit. This is a quantitative common-divisor condition,
not a near-unit assertion or a restriction merely on
prime support.

Finally, if the common model is 3-integral, (14)
implies

```text
min(v_3(Qh),v_3(Vh)) <= v_3(Sh),                  (16)
```

because F_0 and x are units at 3. The bound on Sh
above makes (16) incompatible with (11) eventually:
the difference includes (h-a)M+h-O(log M), which
tends to infinity since 2<h-a<3. A proposed large
common-3 profile with a simple root is therefore
rejected before it becomes a balanced survivor.

If the determinant root is repeated, Sh=0 in (14),
and this first-derivative certificate is Bstar=1.
It supplies no denominator growth. Neither (15)
nor the nonzero-Sh bound may be applied in that case.

## 7. Numerator carries preserve the denominator certificate

Keep fixed actual row degrees delta,beta, and let

```text
J=D^(delta+beta-1)(Delta/R)(q)=x^M Sh.
```

Replace P by P+RT and U by U+RW, where
deg T<=delta-1 and deg W<=beta-1, leaving Q,V
unchanged and retaining those actual row degrees.
The new determinant is

```text
Delta_new=Delta+R(TV-WQ).
```

Homogenizing to the fixed degrees gives

```text
J_new=J+T^h(x,D)Vh-W^h(x,D)Qh = J modulo g.
```

The expression for the certificate is
Bstar=g/gcd(g,F_0 xJ). It is therefore unchanged,
even if the actual order of contact at zero falls.
If the original determinant root was repeated, then
J=0 and Bstar=1. Making that root simple by changing
only the numerators cannot produce a nontrivial
certificate.

For a proper preceding-run transition at the same
depth, deg P<deg Q=delta and deg U<deg V=beta.
First replace P by Q+gamma zP, and U by V+gamma zU,
where gamma is 1 or 2. Their determinant becomes
gamma z Delta. The degrees of the rows and both
denominators are unchanged, and

```text
J_previous=gamma xJ/D.
```

This is an integer: properness puts an extra factor
D in J. Modulo g_out, gamma x/D is a unit.
The subsequent integer leading-carry reductions
change only the numerators by multiples of R.
Consequently the outside-{2,3} part of Bstar is
invariant under such a proper backward transition.
Following one pair's same-depth carries cannot
supply growth of that part of the certificate.

This statement is about fixed-degree numerator
reductions and proper backward transitions. It
supplies no height bound for corrections changing
both entries, and it does not assert that the
original formal contact survives a reduction.
A uniform supplier would need additional information
about fresh contact pairs or a separately priced
correction.
