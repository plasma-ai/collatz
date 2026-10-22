---
name: research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/arithmetic_cover/image_index_and_root_descent
title: Exact image index and iterated root prices
desc: |
  A binary family has the full 3-power literal-congruence index.
  Polynomial relations can be cheap where constant relations are
  exponentially costly. An iterated division theorem prices all
  determinant roots, while a nonbinary conductor prevents a
  universal conclusion from short starting rows alone.
tags: []
sources: []
created: 2026-10-21T02:59:53Z
updated: 2026-10-21T02:59:53Z
---

# Exact image index and iterated root prices

This author-recorded argument by Plasma AI advances the
[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/arithmetic_cover/_index|arithmetic
cover]] through a complete conditional price for repeated roots.
It also separates three candidate suppliers. A universal reduction
of the literal 3-adic congruence index is false. A uniform small
constant relation between evaluated denominators is false even
for short binary contact rows. Relations whose polynomial degree
fits the row-degree gap avoid that second failure, but their total
price still needs a supplier on the uncovered profiles.

All statements below concern the literal point q=x/D, with
D=3^d, x=2^a and 1/8<q<1/4, unless a wider algebraic scope is
stated. No source theorem or unproved source claim is used.

## 1. A full image at every 3-power modulus

Let M,t,ell be integers with

```text
2<=t<=M/2,       beta=M-t,       beta<=ell<=M-2.
```

Take the binary coefficient word c_i=1 for i<t and c_i=2 for
t<=i<M. Its only nonzero bit is b_(t-1)=1. The rows

```text
v=(1+z^t, 1-z),
w=((1+z^t-2z^beta)/(1-z), 1-2z^beta)              (1)
```

are integer polynomial contact-M rows. Their degrees are t,beta,
their heights are at most two, and

```text
det(v,w)=-2z^M.                                   (2)
```

For contact of v, use the exact series (1+z^t)/(1-z), whose
first M coefficients are the specified word. For w, multiply
its numerator by 1-z and use (2). The numerator quotient in
(1) is integral because its dividend vanishes at z=1.

Every rational contact-M row r of degree at most ell is uniquely
Fv+Gw, where

```text
deg F<=ell-t,       deg G<=ell-beta.
```

Indeed the two Cramer numerators are divisible by z^M by contact;
division by (2) gives polynomial coefficients with these degree
bounds. Conversely every such combination has the required contact.
The contact space therefore has dimension 2ell+2-M. At degree
ell-1 its dimension is 2ell-M, including the boundary ell=beta.
Thus this family has the full contact rank used by the
[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/arithmetic_cover/joint_image_and_transport|joint-image
calculation]], rather than a rank-one exceptional kernel.

Use that page's actual normalized integer lattice Lambda_ell,
with Q_i=t_i W_i and t_i=c_(ell+1)/c_(ell+1-i). Here t_i is
one or two. The two rows

```text
2 z^(ell-t) v,       2 z^(ell-beta) w
```

belong to Lambda_ell: every denominator coefficient has the
required divisibility, and contact identifies the numerator
with its truncation. Homogenizing both rows to degree ell,
their evaluated two-by-two determinant is

```text
-8 x^(2ell),                                      (3)
```

which is a 3-adic unit. Consequently evaluation of Lambda_ell
surjects onto (Z/3^N Z)^2 for every N>=1. This is an integer
image statement, proved by two exhibited integer preimages.
It is not an inference that a modular kernel vector lifts.

For integers u,v with at least one a 3-adic unit, the congruence
`u P^h+v Q^h=0 modulo 3^N` therefore has exact index 3^N
inside Lambda_ell. In particular, for every rational y=A/B
with 3 not dividing B, the literal functional

```text
B(D-2^d)P^h+A DQ^h                               (4)
```

has this full index. The conclusion holds for its actual
preceding-run-compatible residue just as for any other A.

This refutes a universal saving in the congruence index from
binary ratios, full contact rank and compatibility of the
literal functional with the past. It does not count lattice
points in a height box, give a lower bound for their shortest
representatives, or cover a row-dependent valuation stratum.
It also does not obstruct the whole arithmetic cover: v has
the bounded positive model (1+q^t)/(1-q)<2 and is already
handled by the signed-height exit. A proposed index saving
restricted to the still-uncovered models is a separate claim.

## 2. Why constant relations are the wrong uniform parameter

Set M=2p, with p>=4, and choose 1<=s<=p/4. In the same binary
word put

```text
A=1+z+...+z^(p-1),       B=1-2z^p,
C=1+z^p,                E=1-z,
v=(A,B),                w0=(C,E),
w=z^s v+(Dz-x)w0.                                (5)
```

Both v,w have contact M, maximum degree p+s<=5M/8 and
height at most D+x+2. Their determinant is
`2z^M(Dz-x)`. At q their denominator-value ratio is q^s.
Thus every nonzero constant integer relation between those
values has primitive coefficient magnitudes x^s,D^s.
There is no bound D^K with K fixed as s grows, despite the
short rows and only one determinant root.

The polynomial relation F=z^s, b=1 instead fits the degree
gap exactly, and

```text
(w-z^s v)/(Dz-x)=w0.                              (6)
```

It restores independent evaluations with no coefficient-height
increase. An expensive constant relation is therefore not an
intrinsic conductor. The degree of its replacement belongs in
the price; here the allowed degree gap pays all of it.

## 3. A total price for the repeated-root branch

[[theory/g1_tower/L772_iterated_evaluation_root_repair/_index|L772]]
proves a finite descent for any nonzero determinant of integer
contact rows. A common root of both coordinates is divided out
first. Otherwise order the rows by degrees delta<=beta and
choose an integer b!=0 and integer polynomial F with

```text
deg F<=beta-delta,       F(q)Q(q)=b V(q).           (7)
```

A nonzero numerator coordinate may replace the denominator
coordinate when necessary. The replacement `(b w-Fv)/(Dz-x)`
is integral, retains contact and has degree at most beta-1.
The determinant loses exactly one copy of Dz-x. Its complete
coefficient-height charge is

```text
T=max(1,(|b|+||F||_1)/(D-x)),                      (8)
```

where the one-norm charges polynomial multiplication. Common-row
root divisions have charge one. If C is the initial height,
the height throughout the descent is at most C Pi, where Pi
is the product of all charges, through the last root.

There is always some relation (7). With Qh,Vh homogenized at
their respective degrees, take c=gcd(|Qh|,|Vh|), b=Qh/c,
and represent Vh/(c D^(beta-delta)) by a degree-at-most-beta-delta
integer polynomial at q. Centered residues give an exact
representative. Existence does not bound its price.

There is nevertheless an exact arithmetic test for the size of
this relation charge. With t=beta-delta put

```text
kappa=(|Qh|+|Vh|/D^t)/gcd(|Qh|,|Vh|).
```

Every admissible b is a multiple of Qh/gcd(Qh,Vh). The minimum
of `|b|+||F||_1` lies between kappa and
`kappa+(D/2)(t+sum_(j=1)^t q^j)`. The latter is at most
`kappa+(t+1)D/2` here, and a centered representative supplies
it. These are bounds for the relation charge, not a claim that
the repaired row cannot have additional coefficient cancellation.
The whole evaluated profile and the full gcd determine kappa;
no modular lift or factorization is needed to compute it.

For a pair of maximum degree L and initial height C, its
initial root multiplicity mu satisfies

```text
D^mu<=2(L+1)C^2.                                  (9)
```

Thus L=O(M), log C=o(Md), and a fixed-power bound
`|b|+||F||_1<=D^K` at every division suffice for
`log(C Pi)=o(Md)`. The more general condition is the actual
total `log Pi=o(Md)`. A cheap initial division alone is not
that condition.

On the ordinary windows M=ceil(8k/d), L<=5M/8+o(M), this
condition is a literal non-equality class. The final two
evaluated rows are independent, so at least one of their
literal forms for y_k is nonzero. All rows retain contact M.
Using the supplied fixed-rational-seed bound
`H(y_k)<=C_nu 2^(3k+2)`, the original literal estimate gives

```text
aM-log_2|I|
 >= [(3/8)(log_2(3)-1)+o(1)]Md -> +infinity.        (10)
```

This contradicts `v_2(I)>=aM`. The supplied seed-height and
contact interfaces keep their author-recorded standing, as
stated in the cover. Formula (10) is not transferred to the
different short windows of the one-model theorem.

In particular, on these logarithmic-depth windows, L=O(M) is
bounded by a fixed power of D. A fixed-power bound for kappa
at every stage therefore supplies the fixed-power relation bound
in (9), including the additive degree-gap charge. This is a
fully priced arithmetic class for repeated roots. Its cofinal
supply on every remaining profile is not proved.

Adding polynomial shifts and then saturating their constant
integer coefficient span does not, by itself, provide (7).
Every row in the resulting rational span remains in Q[z]v+Q[z]w;
if v(q),w(q) span a line, its evaluation is on that same line.
Constant-span saturation can strengthen an arithmetic divisor,
as L771 states, but it cannot restore independent evaluations.
The R-division in (6)-(8) is the additional operation being priced.

## 4. A higher derivative does not replace the missing price

There is no direct repeated-root replacement of the first-derivative
denominator certificate by the first nonzero higher derivative.
Use the proper binary row v=(A,B) and w0=(C,E) in (5), and put

```text
v1=g v+R w0,       v2=v1+R v,       R=Dz-x.         (11)
```

Their determinant is `-2z^M R^2`; both evaluated rows equal
g v(q). Their common literal model is
`-(D-2^d)A(q)/(D B(q))`, independently of g.
Take d=6, p=4 and g=11^r, r>=1. The model's denominator is
not divisible by eleven: D^p-2x^p is nonzero modulo eleven.
Both denominator values in (11) have valuation r at eleven,
while the second Hasse derivative of the determinant at q
is `-2D^2 q^M`, an eleven-adic unit. Consequently neither
`r-v_11(Delta''(q)/2)` nor a positive fixed fraction of this
quantity is a lower bound for the model-denominator valuation.
The literal column scaling changes neither fact at eleven:
both D and D-2^d are units there.

This failure persists after constant coefficient-span saturation.
Modulo eleven, the rows are R w0 and R(w0+v), whose coefficient
vectors are independent because det(v,w0)=2z^M is nonzero in
F_11[z]. The coefficient-span index is therefore prime to eleven;
saturation cannot remove the exhibited eleven-part of the
evaluation ideal or introduce it into the determinant's leading
nonzero jet. These are binary contact rows, but their positive
model is already covered. This is a counterexample to the proposed
higher-derivative certificate, not to the arithmetic cover.

The iterative construction does handle (11): subtracting and
dividing first recovers v, and one more degree-compatible
relation recovers w0. Its full price still includes g at the
second step. The example distinguishes a valid descent from
an invalid denominator assertion.

## 5. The remaining conductor and the next supplier

Shortness and a simple determinant root alone cannot bound
the graded relation price. A self-contained comparison is

```text
B=1-z^p,       A=B+zR,       z^M=T B+S,
v=(A,B),       w=(S-zRT,S).                        (12)
```

These rows have contact M with A/B, determinant `z^(M+1)R`,
degrees p and M-p+2 when p>=3 and M>=2p, and height at most
D+x+2. The Taylor coefficient at z is -x, so this is not a
binary coefficient word. At q the common model is one.
Write M=lp+r with 0<=r<p. Then S=z^r, and the reduced
ratio required by (7) is

```text
S(q)/B(q)=x^r D^(p-r)/(D^p-x^p).                  (13)
```

Its numerator is coprime to D^p-x^p. Every integer polynomial
F evaluated at q has denominator a power of D, so every
integer b in (7) is divisible by D^p-x^p. Thus the charge
in (8) is at least `(D^p-x^p)/(D-x)`, regardless of how F
is chosen within the degree gap. When p is a positive fraction
of M, its logarithm has order Md. The exact relation size
therefore exposes the existing nonbinary conductor instead
of hiding it in a formal division.

## 6. Arithmetic division also needs an image-lifting argument

A different possible response to large kappa is to divide a
row's evaluated common content before choosing its partner.
Divisibility of both evaluated coordinates does not by itself
permit that operation within the integer contact lattice.

For the binary bits `(0,0,0,0,1,1,0,1,0,0,0,0,1)`, take
M=14, ell=7 and q=128/729. In the normalized coordinates the
integer vector and its row are

```text
W=(8,2,-4,-3,1,2,2,-8),
P=8+12z+4z^2-8z^3+24z^5+60z^6-4z^7,
Q=8+4z-8z^2-12z^3+8z^4+16z^5+16z^6-64z^7.         (14)
```

It has contact fourteen. Let A_0,...,A_5 be the six rows
of the normalized contact matrix, and let f be the integer
linear functional W -> D^7 P_W(q). Direct arithmetic gives

```text
f=(2,1,0,3,0,3,4,1) mod 5,
f=A_1+A_2+A_3+A_4+4A_5 mod 5.                    (15)
```

Thus every integer normalized contact row has P^h divisible
by five. This also holds for every ordinary integer contact
row: multiplying that row by eight puts its denominator
coefficients in the normalized lattice, and eight is a unit
modulo five.

For (14), both homogeneous values are 20 modulo 25. Their
quotients by five are therefore 4 modulo five. No integer
contact-fourteen row of degree at most seven can have evaluated
pair `(P(q)/5,Q(q)/5)`. This is a failure of arithmetic
division before any coefficient-height estimate, at a prime
outside {2,3}.

The normalized evaluation image has exact index `5*2^106`
at degree seven and `2^102` at degree eight. At degree eight the same
divided rational pair does have an integer preimage; the
retained HNF check verifies this directly. Thus (14) is not
a counterexample to an operation with extra degree, much
less to the arithmetic cover. A replacement must prove both
liftability in the true integer image and an affordable
height for the lift. A modular division followed by an
assumed lift would repeat the nonliftable-residue error.

A uniform sublinear-degree successor is false as well.
[[theory/g1_tower/L782_binary_graded_image_delay/_index|L782]]
gives affordable binary period rows for which division by five
requires a combined degree increase and contact loss of
3M/16+O(1). This obstruction concerns the full integer image,
not a chosen basis or a coefficient-height box. The examples
also have bounded positive models, so the restricted supplier
on uncovered profiles remains open. The
[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/arithmetic_cover/graded_image_lifting|selective
replacement]] distinguishes relative-gcd membership, which is
exact, from its height, and gives an affordable polynomial-factor
replacement through all roots of an explicit binary family.
A further prescribed binary family requires a polynomial
combination to avoid a large constant-factor extraction; a
uniform useful polynomial-reduction supplier is still open.

## 7. Proof map and remaining supplier

The theorem sought is a cofinal affordable row with nonzero
literal form for every arbitrary-choice logarithmic-depth word.
The supplied contact and height bounds turn that theorem into
irrationality of the original seed. Its candidate proof chains
retain distinct open steps:

| Candidate | Held steps and standing | Deciding supplier and its status |
| --- | --- | --- |
| Arithmetic separation | The true integer kernel and full evaluated preceding-run test are author-recorded. | A universal congruence-index discount is refuted by (1)-(4). A restricted estimate on uncovered profiles still needs short representatives and genuinely external past information. |
| Signed model size | L766 gives signed real growth and the one-model exit; L767-L768 give the stated structured denominator exits, all tier 0. | Universal sparse supply is refuted by L769, tier 0. The remaining dense large-factor class and excessive effective degree are still unclassified; no discarded real-size estimate is renewed. |
| Growing model denominator | L770-L771 give the simple-root divisor, transport rules and constant-span saturation, tier 0. | Polynomial recombination cannot create growth by transport alone. The direct higher-jet replacement is refuted by (11). A useful supply of fresh pairs or arithmetic divisors remains open. |
| Evaluation repair | L772 gives full root descent and an explicit total relation charge, tier 0. | Constant relations are defeated by (5), and polynomial relations repair that family. Small initial height alone cannot bound the graded charge by (12). Unconditional sublinear-degree image lifting is refuted by L782. Relative targets have exact membership, but subleading constant-span height is false even after saturation. A useful primitive polynomial replacement with the full descent price is still unsupplied on all uncovered profiles. |

The supported choice is to use degree-compatible polynomial
relations, with the full product price, in place of constant
projective-height bounds or bare coefficient-span saturation.
The new class covers both simple and repeated determinant roots
whenever that price is subleading. No result here makes it
subleading on all remaining binary, past-compatible profiles.

The next substantive question is whether a large kappa along
every available descent forces an existing literal exit using
the binary ratios and genuinely external past, or whether an
affordable primitive normalization or a different starting pair
avoids that large charge. A relation may use vacant degree below
the original cap, but its whole product price must still be paid.
A proposed answer must distinguish (12) and the already
covered binary controls, and must pay every subsequent division.
The full-index example rules out an unconditional congruence-index
discount as that missing distinction; it leaves a restricted
statement on uncovered profiles open.
