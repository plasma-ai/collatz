---
name: research/models_computation/native_source_modules/schur
title: "Native Schur updates and the integral coupled split"
desc: "Complete block updates, denominator-paid unequal-degree lifts, and a sharp endpoint zero family at one ordinary source; useful height remains open."
created: 2026-10-29T07:56:58Z
updated: 2026-10-29T09:15:54Z
---

# Native Schur updates and the integral coupled split

These are author-derived arguments extending [[research/models_computation/native_source_modules/quotients|native quotients]] and
[[research/models_computation/native_source_modules/argument|native modules]]. They supply no independent tier, pillar, uniform height
bound or weaker keystone. All prefixes come from one unchanged positive
ordinary original. In the formulas below, a is 3 or 5 and the positive map
has b=1; signed controls are identified separately.

**Verification.** Author-recorded mathematical argument. The
[local executable evidence](evidence/_index.md) replays the stated finite
domains, including the retained unequal-degree witnesses. No cached
search result, private scratch file or asymptotic inference is needed to
check those witnesses.

## Whole argument and the hard link

The complete native module produces a nonzero integral original value, and
nonperiodicity supplies cofinal unit Hankel orders. A primitive useful form
with its full coefficient price smaller than its dyadic divisor would
contradict ordinary integrality. The missing source-conditioned height is
L11176, still open. Universally conditional on divergent positive ternary
sources, its consumer and vacuity make it L529-equivalent, not a strictly
weaker K. The tools acting on this form are block Schur complements,
integer useful-coset lifting, and the exact integral split below. A finite
normal-order computation does not supply the height hypothesis.

The attempted Schur repair asks whether the complete inverse scalar has a
source-dependent contraction after every odd denominator and original sign
is charged. Its exact update exists, but its innovations have both signs
and its reduced denominators are not monotone. The unequal-degree repair
produces better finite representatives, without an asymptotic bound.
The integral split then identifies exactly which part of a sufficiently
cheap coupled row is source-zero under divergence, and the degree lost on
removing it. The local strict head guard is valid, but the endpoint family
below reaches its boundary exactly. None is a uniform height supplier.

## Block Schur update with singular intermediate orders retained

Let y_j=x_j/a^o_j and H_n=(y_(i+j+1)) for 0<=i,j<n. At a normal order,
put v_n=(2^(n-1),...,1)^T and R_n=v_n^T H_n^(-1)v_n. For any two normal
orders n and n+k, partition

```text
H_(n+k) = [ H_n  B ],     v_(n+k) = [ 2^k v_n ],
          [ B^T  C ]                  [    w    ]
S=C-B^T H_n^(-1)B, d=w-2^k B^T H_n^(-1)v_n.
```

Block elimination, valid because both endpoint matrices are invertible,
gives S invertible and

```text
det H_(n+k)=det H_n * det S,
R_(n+k)=4^k R_n+d^T S^(-1)d.                         (S1)
```

No invertibility of H_(n+1),...,H_(n+k-1) is used. In the normalized
scalar lambda_n=R_n/2^(2n-1), the increment is
d^T S^(-1)d/2^(2(n+k)-1). It is not a nonnegative square unless a
positive-definiteness hypothesis on S has actually been proved.

For R_n=p/q in lowest terms, q>0 and M=2n-1, the completely primitive
pair is (p,2^M q-x0 p)/2^c, c=min(v2(p),M), with c=M if p=0.
Consequently its exact original price divided by its exact dyadic
conductor is

```text
odd(q) * (x0*|p|+|2^M*q-x0*p|)/(2^M*q).              (S2)
```

The second factor is at least one and equals one precisely when
0<=x0 p<=2^M q. Every reduction of the rational sum in (S1) must be
performed before using (S2). Neither det S nor the sum of local Smith
exponents supplies a separate credit.

The exact test covers all orders through 48 at originals 27 and 871 and
through 20 on the signed cycles 5,17 and quinary cycles 13,17. There are
120 normal orders, including 61 unit orders, and 114 updates. At source
871, orders 9,10,11 are singular and the full block 8 to 12 has zero
innovation. At quinary source13, the singular order4 is retained in the
3 to 5 block, again with zero innovation. At 27 the update 1 to 2 has
Schur complement -31/1107 and innovation -3/1271; its denominator loses
a factor41. Positive innovations also occur. Through 48, odd-denominator
bit lengths grow on38 updates and decrease on5 at27; they grow on31
and decrease on10 at871. These defeat monotone Schur-price shortcuts,
not a selected or source-conditioned contraction theorem.

## Unequal degrees and the exact integral split

Let E=sum_(j<m)F_j X^j and Etilde=sum_(j<m)f_j X^j, with
F_j=e_j*((a-1)x_j+1) integral and f_j=e_j/a^o_(j+1). Take integer
A,B,P of degrees below m satisfying

```text
A E+B Etilde-P=0 mod X^m.                            (S3)
```

The degree caps for the three polynomials may differ. Set
I=(B Etilde) mod X^m. Since both A E and P are integral, every
coefficient of I is an ordinary integer. Put P_A=P-I. The two separate
integer forms have the complete values

```text
Z_B=x0 B(2)+I(2)=sum_j B_j*2^j*t_(m-j),
Z_A=x0 A(2)+P_A(2),
t_j=2^j*y_j,      Z_A+Z_B=x0(A+B)(2)+P(2).            (S4)
```

Both Z_A and Z_B lie in 2^m Z. For Z_B this follows from
Z_B=2^m sum_j B_j y_(m-j), since the sum is in Z_(2) and Z_B is
an integer. For Z_A it follows from its integral contact identity.
This is a split in ordinary integers, not a comparison of two unrelated
rational approximations or a discard of the odd clearing.

Use the weighted coefficient norm ||C||_(2)=sum_j |C_j|2^j. Because
f_j>=0 and t_m=x0+sum_(j<m)f_j2^j, coefficient convolution gives

```text
||I||_(2) <= ||B||_(2)*(t_m-x0),
|Z_B| <= t_m*||B||_(2).                             (S5)
```

The complete joint bill is
W=x0(||A||_(2)+||B||_(2))+||P||_(2). If the source diverges, the
held native ratio t_(j+1)/t_j=1+e_j/(a x_j) implies t_m=exp(o(m)).
Hence any sequence of such rows with W<=2^m exp(-epsilon*m),
epsilon>0, has Z_B=0 for all sufficiently large m: (S5) puts its
absolute value strictly below 2^m, while (S4) makes it divisible by
2^m. Removing B leaves the same source value Z_A and conductor, and

```text
x0||A||_(2)+||P_A||_(2)
 <= W + ||B||_(2)*(t_m-x0) <= (1+t_m/x0)*W.           (S6)
```

The cost is only subexponential under divergence. The decisive loss is
degree: P_A can have degree m-1. Also, the original affine pair changes
by a multiple of (1,-x0); its entire content must be recomputed. The
split does not preserve the balanced module degree or primitive affine
content. It therefore supplies no free reduction to the balanced
single-series height theorem.

There is a sharper coefficient consequence. With
T_m=max_(0<=r<m)2^r|f_r|<=t_m,

```text
|I_k| <= 2^(-k)*T_m*||B||_(2).                       (S7)
```

For a divergent source and ||B||_(2)<=2^m exp(-epsilon*m), every
k>=m-epsilon*m/(2log 2) has I_k=0 eventually. The right side is
exp(-epsilon*m/2+o(m))<1 and I_k is integral. Thus removal saves a
terminal interval of length proportional to the hypothesized exponential
discount. It need not save the roughly m/2 positions required to retain
the balanced degree. This is the exact unproved transfer; nonperiodicity
alone does not exclude isolated long windows with low recurrence rank.

The unequal-degree first test uses fixed total coefficient count 3n,
m=2n-2, and lengths
(n,n,n), (3n/2,n/2,n), (n/2,3n/2,n), (n,n/2,3n/2), (n/2,n,3n/2).
Originals27 and871 use n=12,20,28; the four exact control cycles use
n=8,12. Every contact matrix is cleared before its saturated integer
kernel and useful image are computed. A nearest-plane and integer
coordinate descent search returns representatives, never certified minima.
There are70 tests,66 with nonzero image. All66 pass (S4)-(S5).

At27,m54 the balanced polynomial price excess is about8.057 bits;
lengths(14,42,28) reduce it to about0.667. At871,m54 the balanced
excess is about16.701 bits; lengths(14,28,42) reduce it to about1.810.
Both best representatives have A=0 and arise from the single normalized
channel. Their original affine price is exactly the dyadic boundary,
not below it. Three tested normalized components have value zero; the
finite search's three heads also vanish, which does not prove that all
such heads vanish.

## Strict source-local head guard and its sharp endpoint family

For a plus map define

```text
E_m(B)=sum_j |B_j|2^j*(t_m-t_(m-j))/t_m.
```

Monotonicity of t gives

```text
|Z_B/t_m-B(2)| <= E_m(B).                            (S8)
```

Thus E_m(B)<|B(2)| certifies Z_B nonzero. If Z_B=0 and E_m(B)<1,
then the integral head B(2) must be zero. Forty of the tested plus-map
components satisfy the strict nonvanishing guard. Their full prices are
still paid, and none falls below its dyadic divisor.

The strict inequality cannot be relaxed. Fix any actual prefix ending
in an odd step, write O=o_m and let ell be the number of consecutive
odd letters ending there. Let h=x_(m-1), k=x_m, so 2k=a h+1. Set

```text
D=a^(O-ell),
B(X)=D*(a h-kX),
I=(B Etilde) mod X^m.                               (S9)
```

Then I is integral, D is the least clearing of the unscaled convolution,
the joint coefficient vector (B,I) is primitive, and

```text
B(2)=-D,  x0 B(2)+I(2)=0,
deg I=m-1,  E_m(B)=D=|B(2)|,
||B||_(2)=D*(2a h+1).                               (S10)
```

Here is the full denominator proof. Write e_(-1)=0. The coefficient of
the unscaled convolution is
(e_j h-e_(j-1)k)/a^o_j. Before the terminal odd run its denominator
exponent is at most O-ell. On the terminal run, v_a(h-k)>=ell-1:
successive odd-step differences multiply by a/2, and the first difference
is an integer. Therefore those denominator exponents are also at most
O-ell. If O-ell>0, at the last transition01 the coefficient is
h/a^(O-ell), with a not dividing h because an earlier odd step has
occurred. This proves the least clearing. The two coefficients of
a h-kX are coprime because gcd(h,k)=1 and a does not divide k.
The transition coefficient after clearing is prime to a, proving that
the whole polynomial pair has content one. The case D=1 is immediate.
The final coefficient is nonzero for a positive plus-map state, proving
the degree. Finally
t_m-t_(m-1)=2^(m-1)/a^O and t_m=2^m k/a^O, so (S8)'s error is
2Dk*(t_m-t_(m-1))/t_m=D exactly.

For x0=27,m=2 this is B=123-62X, I=41-7X, D=1. Its head is -1
and its source value is -27+41-14=0. This is one fixed positive
ordinary source, not a moving positive lift. The full degree of I is
essential: the construction does not refute a balanced-degree or
exponentially affordable strict-guard supplier.

The denominator and primitive-content formula is checked at390 actual
odd-ending prefixes through time120 on the two ternary originals and
all four signed/quinary control cycles. The plus-map strict-boundary
identity is checked wherever applicable. The signed analogue replaces
the head by -bD; its possible fixed-point zero final coefficient is not
covered by the plus-map degree assertion.

## Failure points, controls and next discriminating test

The endpoint-family removal also has an exact integral obstruction. Fix
deg B<=d<m and let K_(m,d) be the integer lattice of all pairs(B,I)
with I=B Etilde modX^m integral and x0 B(2)+I(2)=0. Its rational
dimension is d, because I is determined by B and the nonzero source
functional gives one rational equation. For j=0,...,d-1 use the adjacent
endpoint at t=m-j. When the last step there is odd, shift (S9) by X^j.
When it is even, use B=a^o_t X^j(2-X), with its complete product I.
The latter clearing is exact: at the final odd digit before the even
tail, the numerator of 2f_k-f_(k-1) is prime to a. If there is no odd
digit the clearing is1. Each resulting full pair is primitive.

These d adjacent pairs are independent over Q: their first nonzero B
coordinates occupy successive positions, with nonzero coefficients.
They thus span the whole rational source-zero hyperplane. Their integer
span need not be K_(m,d). Saturation must include the complete I
coordinates; separate primitive rows do not prove a primitive lattice.

An exact small witness is x0=27,m4,d2. The two adjacent vectors, written
as the three B coefficients followed by the four I coefficients, are

```text
u=(837,-423,0; 279,-48,-47,31),
v=(0,18,-9; 0,6,-1,-1).
```

Both are primitive and source-zero, but
(u+v)/3=(279,-135,-3;93,-14,-16,10) is another integral source-zero
vector outside their integer span: its first coefficient would require
the coefficient1/3 on u. Exact Hermite coordinates give index3 in the
saturated zero lattice. Removing all source-zero components by integral
combinations of u,v alone is therefore invalid even at this fixed source.

Eighteen exact saturation tests include this example, the positive cycle
through1, both ternary originals and the four specified signed/quinary
cycles. At27,m54,d27 the adjacent-lattice index has487 bits; at
871,m54,d27 it has341 bits. These indices do not lower-bound the norm
of an optimal saturated representative. They identify the exact missing
integral operation and disallow a free endpoint-basis removal; they do
not refute saturation-based height control.

The Schur test closes the update identity, not its source-dependent
height bound. A monotone sign or denominator shortcut is false already
on the two fixed positive ternary originals. A selected, nonmonotone
estimate could still work but has no supplied rate. The unequal-degree
test is a constructive finite upper bound only. Its best rows use extra
normalized width and attain equality after primitive original clearing.
It supplies neither an exponential discount nor an effective location
of such a discount.

The integral split explains why cheap normalized coupling can be
source-zero. Directly removing it retains a subexponential price under
divergence but can lose the low-degree hypothesis. The complete
original-image interpolation in [[research/models_computation/native_source_modules/full_conductor|native full conductor]] repairs degree
existence at unit parity orders and preserves the actual primitive pair
after odd clearing, including the index-three endpoint fixture. Its
explicit projection price still needs a source-conditioned bound and
overlap with the affordable orders. The separate wider single-normalized
construction also remains a height question. Its finite fixtures are
already meaningful at (m;na,nb,np)=(54;14,42,28) on27 and
(54;14,28,42) on871: the best rows and their exact complete products
are retained; their d27 is nonunit and is not relabeled an instance of
the unit-order projection. No uniform price transfer is proved.

The local head guard supplies nonvanishing only with a strict paid
margin. Its exact zero family shows why an unpriced limit t_m/t_(m-j)
close to one does not suffice. The next source-specific question is
whether affordability and a balanced contact window force a strict
margin after all endpoint-row components are removed in the saturated
integer lattice. The component removal, its full a^(O-ell) bill, and preservation of the contact degree
must be proved; this is an unrefuted construction question, not a K.

The four control cycles satisfy the corresponding algebra. Their rational
native series lack cofinal normal orders. The integral split and real
subexponential consequence also apply to a hypothetical divergent5x+1
source, so these identities supply no positive-ternary exclusion without
an additional native height input. The signed guard requires monotone t
and is not transported to b=-1. No fixed-ratio root credit, three-ratio
exclusion, arbitrary H1/reset supplier, mixed-phase estimate, original-paid
re-entry, common-endpoint population, or cycle/universal-C occurrence is
deduced from this native calculation. Those seven interfaces stay in the [complete argument](argument.md).
