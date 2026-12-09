---
name: research/models_computation/source_arithmetic_tools/mahler/exponent_pade
title: "Padé contacts in the triangular exponent variable"
desc: "An odd constant and a coefficient cone give positive-original nonvanishing with a complete price; short useful contacts at the actual source remain open."
tags: []
sources: []
created: 2026-10-30T09:09:51Z
updated: 2026-12-09T06:46:49Z
---

# Padé contacts in the triangular exponent variable

These are author-derived conditional arguments and finite witnesses. They
do not prove a uniform source exclusion. The construction uses the same
complete source as the
[[research/models_computation/source_arithmetic_tools/mahler/even_blocks|even-block tail construction]],
but a different polynomial contact space. Its formal variable is the
quadratic base itself, not a translation of the sequence index.

## Source and the proposed implication

Retain all constants and both exponential components:

```text
q=1024/6561, r=2/3, z=2^38/3^27, rho=32/27,
c0=-51/5, c1=(56/5)rho^5, c=2^11/3^7,
epsilon_l=popcount(l) mod 2, E_l=sum_(i<=l)epsilon_i,
h_l=z^l r^E_l(c0+c1 rho^l), C(l)=l(l-1)/2,
G(Q)=sum_(l>=0)h_l Q^C(l), S=G(q) in Q_2,
xi=-(35+cS)/27.
```

The two terms at C(0)=C(1)=0 are added, not identified or omitted.
Every h_l lies in Z[1/3] and has v2(h_l)=38l+E_l. Its exact
denominator divides 3^(30l+E_l+15). The real series also converges.

For integers D>=1 and D<R<2D+2, consider the entire integral module

```text
P_(D,R)={(A,B) in Z[Q]^2:deg A,deg B<=D,
                            A G-B=0 mod Q^R}.
```

Let H_A be the coefficient supremum of A and H that of the complete
pair (A,B). A sufficient useful class is

```text
A(0) odd, 4|A(0)|>=H_A.                         (U)
```

The proposed chain is:

1. Construct contacts in this complete module, with (U), on cofinal
   D and R=3D/2+O(1).
2. Prove log2 H <= eta D+o(D), for some eta<15-8log2(3).
3. The argument below makes the entire primitive original pair
   same-sign and gives precision minus height tending to infinity.
   Under xi=M for one fixed positive ordinary M, this contradicts
   the ordinary integer bound, including M+1.
4. A separate unchanged-source encoding and full price transfer are
   still needed at every native application interface.

**[GAP E1]** The cofinal bound in steps 1 and 2 is not proved. The
homogeneous short-contact count below does not place a vector in (U).
The statement is sufficient for excluding positive ordinary values of
this calibration. No converse, strict weakening of the full arithmetic
target, or independently confirmed keystone is asserted. The construction
brings a sparse rational coefficient matrix, a single constant-term
parity condition and an explicit real coefficient cone into use; it
does not inherit a bound for them from the earlier contact modules.

## Full conductor, sign and price

Write A G-B=Q^R F(Q). Every coefficient of F is in Z_2, so convergence
at q gives v2(A(q)S-B(q))>=10R. The exact source identity is

```text
27 A(q) xi+35 A(q)+c B(q)=-c(A(q)S-B(q)).
```

Clear the complete pair on the left by Delta=3^(8D+7), and divide its
whole integer content g. A(0) odd makes A(q) a binary unit. Hence the
first cleared coordinate is odd, g is odd, and the primitive pair
(a,b) has the guaranteed precision

```text
v2(a xi+b)>=K0=11+10R.                          (1)
```

Using the least denominator instead gives the same primitive pair.
No coefficient-selected extra valuation is substituted for K0.

Nonvanishing at positive originals follows from an independent real
calculation. The exact constants satisfy

```text
15<h_0<16, c1<27, rho*z<1/16,
h_l>0, sum_l h_l < c1/(1-rho*z)<29.
```

Put delta=1/4-q/(1-q)=1441/22148. Under (U),

```text
|A(q)|>=delta H_A>0.
```

Each coefficient of A G has absolute value at most 29 H_A. Since
the entire first R coefficients cancel, the real remainder satisfies

```text
|A(q)G(q)-B(q)|<=29 H_A q^R/(1-q).
```

For R>=2, 29 q^R/(1-q)<15delta, whereas G(q)>15. Therefore B(q)
has the same sign as A(q). Both complete original coordinates
27A(q) and 35A(q)+cB(q) have that sign. Clearing and full content
division preserve it. In particular aM+b is nonzero for every
positive ordinary integer M. This is a sign statement about the
real evaluation of finite polynomials; it does not equate the real
and binary infinite sums.

Finally, q<1/6 and 0<c<1 give the full price

```text
max(|a|,|b|) <= 43 H 3^(8D+7)/g <=43 H 3^(8D+7).
```

If xi=M>0, (1) and nonvanishing imply

```text
2^(11+10R) <= |aM+b| <=43(M+1)H 3^(8D+7).        (2)
```

Thus the cofinal rate in the sketch would contradict one fixed M.
It pays both polynomials, all evaluation denominators, the original
factor M+1 and the whole pair content. It does not require a Newton
odd-minimum test or an unknown small integer lift of a prescribed image.

## What homogeneous coefficient counting does supply

Let L=max{l:C(l)<R}. Multiplying the R coefficient equations by
3^(31L+16) clears their source denominators. Each integer coefficient
then has absolute value at most C0=29*3^(31L+16). There are
N=2D+2 variables and rank at most R. Comparing integer points in a
box with their images gives a nonzero contact with

```text
H <= (3 N C0)^ceil(R/(N-R)).
```

For fixed 1<R/D<2 this is log2 H=O(sqrt(D)+log D). A nonzero contact
has A nonzero because R>D. If both evaluations vanish at q, divide
both polynomials by 6561Q-1024. Gauss's lemma keeps the coefficients
integral; its nonzero constant preserves formal contact order; division
from the leading coefficient bounds the new supremum by H/5537.
Repeated division terminates with a nonzero complete pair. It supplies
neither the odd constant nor positive-original nonvanishing.

This leaves a specific affine lattice and cone acquisition problem.
The exact controls below show that positivity, sparse support, these
coefficient-height bounds and even the binary deposit valuations do
not alone supply the missing useful rate.

## Fixed positive originals defeat the generic promotion

One elementary control starts at M=1895 and T=-(27M+35)/c=-54675.
Set T_1=T and, for l>=1,

```text
d_l = T_l mod 1024^l, 0<=d_l<1024^l,
T_(l+1)=6561^l(T_l-d_l)/1024^l.
```

Every T_l is a negative integer and

```text
T-sum_(l=1..m)d_l q^C(l)=q^C(m+1)T_(m+1).
```

The right side tends to zero in Q_2. The positive real series also
converges, since log2 d_l<=10l and C(l) grows quadratically. At
(D,R)=(32,48) a retained short contact has an odd constant but
primitive original pair (1,-1895), up to sign. Its source value is
zero. It fails (U), and demonstrates why the parity condition alone
does not replace the positive-original consumer.

A stronger control preserves the actual binary deposit valuations
and rapid positive real decay. Fix the one ordinary integer

```text
M*=692223836235623, T=-(27M*+35)/c,
v_l=38l+E_l, hhat_0=h_0, T_1=T-h_0.
```

Direct rational calculation gives T_1<0 and v2(T_1)=39=v_1.
For l>=1 define

```text
d_l=40l+50, k_l=10l+v_(l+1)+1,
a_l=[3^d_l T_l-2^(k_l-1)] mod 2^k_l,
hhat_l=a_l/3^d_l,
T_(l+1)=q^(-l)(T_l-hhat_l).
```

The bracket is the least nonnegative integer residue. It is defined:
the denominator of T_l divides a power of 3 no larger than 3^d_l.
The next denominator exponent is at most d_l-8l, so induction keeps
this property. The residue construction gives, exactly,

```text
hhat_l>0, v2(hhat_l)=v_l,
T_(l+1)<0, v2(T_(l+1))=v_(l+1),
T-sum_(i=0..l)hhat_i q^C(i)=q^C(l+1)T_(l+1).
```

Since E_(l+1)<=l+2, k_l<=49l+41. The numerator is less than
2^k_l, and 3^(40l+50)>2^(60l+75), whence

```text
0<hhat_l<2^(-11l-34).
```

Thus the series has positive real coefficients, real sum below 17,
the same triangular support, the same exact binary valuations as the
actual source, and coefficient denominators of logarithmic size O(l).
Its binary value is T and its original is exactly M*. Equation (2)
therefore gives a lower bound for **every** contact of this control
that satisfies (U):

```text
H >= 2^(11+10R)/(43(M*+1)3^(8D+7)).              (3)
```

For R=3D/2+O(1), (3) rules out any rate eta<15-8log2(3).
The homogeneous O(sqrt(D)) bound still holds. The failure is therefore
in promoting a homogeneous relation to the useful cone, not in that
count or in the consumer. The altered denominator and numerator
arithmetic mean this is not the actual Thue source, an actual native
orbit, or a refutation of [GAP E1]. An actual-source proof must use
more than the properties shared by this control.

## Exact first tests and remaining attack

The selected complete actual-source rows are:

| D,R | Coefficient bit height | Guaranteed K0 | Actual K | Primitive bit height | Actual margin |
| --- | ---: | ---: | ---: | ---: | ---: |
| 16,24 | 271 | 251 | 484 | 486 | -2 |
| 32,48 | 376 | 491 | 801 | 793 | 8 |
| 64,96 | 514 | 971 | 1433 | 1335 | 98 |

Each has odd A(0), satisfies (U), and yields a same-sign primitive
pair. The positive measured margins use exact extra valuation; all
three guaranteed K0 minus height margins remain negative. No rate or
minimum norm is inferred. The stronger profile control has selected
same-sign rows at (16,24) and (32,48) with coefficient bit heights
411 and 557 and primitive margins -139 and -173. Every row includes
both complete polynomial coordinates and its full individual refund.

The next meaningful test is a bound for the actual integral coefficient
cone using the exact numerator
M_l=(7*2^(28+5l)-51*3^(15+3l))/5 and its exact denominator
3^(30l+E_l+15). A uniform proof from positivity, sparse support,
bounded coefficient growth or the binary profile alone is refuted.
The original even-block useful-tail, integral-fiber and confluent
suppliers remain alternatives; none is discharged by this construction.

The [[research/models_computation/source_arithmetic_tools/mahler/cone_lifting|free odd-constant lifting argument]]
gives an explicit whole-price construction from a strict real section and
integer correction vectors. It also identifies an actual constant ideal
with a non-3 factor and a positive-original control preserving both exact
valuation profiles. The joint source-specific lifting rate remains open.

## Native scope and evidence

All seven
[[research/models_computation/source_arithmetic_tools/mahler/applications|native consumers retain their separate original-source obligations]].
No arbitrary GE history or H1 tape has been represented here. GE_bin's
R_*, all three ratios, mixed-block phase, complete reset banks, fixed-u0
stabilization, native re-entry and common-endpoint population remain
open. C still requires admissible generation and universal occurrence
of a nonzero affordable form at the unchanged original.

The three positive zero fixtures and the signed cycles through 5 and
17 and quinary cycles through 13 and 17 have full primitive zero forms
(1,-M), up to sign, or the zero pair. Such forms fail the same-sign
conclusion; no representation satisfying the new acquisition conditions
is supplied for them. The profile control further shows that positive
real deposits and matching local valuations are not that representation.

From the repository root run

```sh
uv run --no-sync python -O wiki/research/models_computation/source_arithmetic_tools/mahler/evidence/main.py --part exponent_pade
```

The exact replay takes a few seconds. It checks six supplied polynomial
rows against every full rational coefficient equation, all original
pairs, sign or zero-root predicates, guaranteed and actual precision,
and 21 complete endpoints of the profile control. It makes no shortest
vector or full-basis assertion. The universal conditional argument and
the infinite control rely on the proofs above, not on the finite sample.
