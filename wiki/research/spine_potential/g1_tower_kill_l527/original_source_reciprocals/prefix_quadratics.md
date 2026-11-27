---
name: research/spine_potential/g1_tower_kill_l527/original_source_reciprocals/prefix_quadratics
desc: Positive quadratic forms in complete prefixes, their exact conductor price, and tested determinant-two and determinant-23 repairs.
tags: []
sources: []
created: 2026-10-28T05:20:00Z
updated: 2026-10-28T05:20:00Z
---

# research/spine_potential/g1_tower_kill_l527/original_source_reciprocals/prefix_quadratics

These are author deductions. The exact finite constructions enlarge the
positive diagonal family in [[research/spine_potential/g1_tower_kill_l527/original_source_reciprocals/prefix_weights|positive weighted prefix powers]], but do not prove
an estimate on cofinal prefixes of one integer H1 orbit.

## Full quadratic coefficient and source prices

Take two consecutive primitive complete prefix forms

\[
U=aX+b,\quad V=cX+d,\quad \Delta=ad-bc>0,
\quad U(M)=2^N n,\quad V(M)=2^{N+K}m.
\]

Here a,c,n,m are odd, M,n,m are positive integers, K>0, and
v2(Delta)=N. Keep every ordinary letter and the original clock.
For primitive integers A,B,C with A,C>0 and D=AC-B^2>0, set

\[
P=AU^2+2BUV+CV^2,\quad T=\operatorname{cont}(P),\quad G=P/T.
\]

The constant and leading coefficients p0,p2 of P are positive. Thus

\[
\begin{aligned}
p_0&=Ab^2+2Bbd+Cd^2,\\
p_1&=2(Aab+B(ad+bc)+Ccd),\\
p_2&=Aa^2+2Bac+Cc^2,\\
\|G\|_1&=(p_0+|p_1|+p_2)/T,\\
TG(M)&=2^{2N}(An^2+2^{K+1}Bnm+2^{2K}Cm^2).              \tag{1}
\end{aligned}
\]

Strict positivity follows because U and V have no common real root.
Negative middle coefficients are allowed, so the positive-coefficient
norm formula for diagonal powers cannot be reused.

## Every positive quadratic has this representation

For any primitive positive integral quadratic G=g2 X^2+g1 X+g0, define

\[
\begin{aligned}
Z_A&=2(d^2g_2-cdg_1+c^2g_0),\\
Z_B&=-2bdg_2+(ad+bc)g_1-2acg_0,\\
Z_C&=2(b^2g_2-abg_1+a^2g_0),\\
q_0&=\gcd(Z_A,Z_B,Z_C).
\end{aligned}
\]

Then the primitive positive definite Gram coefficients and full content
are exactly

\[
(A,B,C)=(Z_A,Z_B,Z_C)/q_0,\qquad
T=2\Delta^2/q_0,\qquad AU^2+2BUV+CV^2=TG.                \tag{2}
\]

The Z matrix is twice the congruence transformation of G's positive
matrix by the adjugate of the matrix of U,V; it remains positive definite.
Expansion proves the last identity. Its left side has integer
coefficients, and G is primitive, so T is an integer and is exactly the
coefficient content. In particular q0 divides 2 Delta^2.

Therefore unrestricted cross terms impose no extra restriction beyond
positivity of a quadratic. The conductor in (2) records the cost of
rewriting that quadratic in the chosen prefix coordinates.

Put disc(G)=4g2 g0-g1^2>0. The exact discriminant and divisibility budgets
are

\[
\begin{aligned}
T^2\operatorname{disc}(G)&=4\Delta^2D,\\
T&\mid2\Delta^2,\qquad T\mid2\Delta D,
\qquad T\mid2\Delta\gcd(\Delta,D).                       \tag{3}
\end{aligned}
\]

For the first divisibility, substitute the integer adjugate coordinates
into P; then T divides Delta^2 gcd(A,2B,C), whose last factor divides two.
For the second, the two directional derivatives that annihilate U and V
show that T divides every coefficient of 2 Delta(BU+CV) and
2 Delta(AU+BV). Apply the adjugate of the Gram matrix. The results are
2 Delta D U and 2 Delta D V; their complete coefficient gcd is
2 Delta D since U,V are primitive. Combining the two divisibilities
gives the third.

For every odd prime p,

\[
v_p(T)\le\min\{2v_p(\Delta),\
v_p(\Delta)+\lfloor v_p(D)/2\rfloor\}.                   \tag{4}
\]

Indeed the discriminant in (3) is integral. Thus a squarefree D has odd
content dividing out2(Delta); extra odd determinant content requires
square factors in D. Signed cross terms do not supply that content freely.

## Low primitive precision consumes the automatic input precision

If nu=v2(G(M))<N, then (2) gives exactly

\[
v_2(q_0)=1+\nu,\qquad v_2(T)=2N-\nu.                    \tag{5}
\]

The identities Z_C=2a^2 G(-b/a) and Z_A=2c^2 G(-d/c) give order
1+nu for both entries: their evaluation points agree with M modulo
2^N and 2^(N+K), respectively. Also

\[
Z_B=-(c/a)Z_C+\Delta G'(-b/a).
\]

The second term has order at least N>=1+nu. All three entries are
divisible by 2^(1+nu), and the first and third have exactly this order.
This proves (5). Automatic raw divisibility by 2^(2N) in (1) therefore
does not manufacture primitive bits for a chosen low-precision G.

## A source-only saturation control

Integer translation gives another exact description:
G(M+Y)=hY^2+jY+z is primitive positive precisely when h,z are positive
integers, j^2<4hz and gcd(h,j,z)=1. Its source value is z and

\[
\|G\|_1=h+|j-2Mh|+z-Mj+M^2h.                            \tag{6}
\]

Positive high-precision quadratics can nearly saturate the integer
consumer without using an itinerary. Choose z=2^v>=4M^4 and set

\[
h=\lceil z/M^2\rceil,\quad \delta=M^2h-z,\quad
q=\lfloor\delta/M\rfloor+1,\quad c=Mq-\delta.
\]

Then 0<=delta<M^2, 1<=q,c<=M and

\[
P_0(X)=hX^2-qX+c,\quad P_0(M)=z,\quad
4hc>q^2,\quad \|P_0\|_1\le z/M^2+2M+1.                 \tag{7}
\]

The full content divides the pure power z, so it is binary and cancels
between source valuation and height. Consequently

\[
\eta(\operatorname{prim}P_0)\ge\log_2M
-\tfrac12\log_2(1+(2M+1)M^2/z).                          \tag{8}
\]

The upper bound log2 M comes from integer evaluation, so these ratios
approach it. Representation (2) does not turn this source-only
construction into orbit information. On the complete Core-one fixture,
one such quadratic has source valuation 550 and gain about136.900889,
but the full reciprocal image is about2^110.457744 with a largest
residue of423 bits. Increasing gain alone need not improve the coupled
reciprocal construction.

## A fixed determinant that improves a finite source

Take

\[
P_B=(BU+V)^2+2U^2,\qquad (A,B,C)=(B^2+2,B,1).            \tag{9}
\]

This has Gram determinant two. On a good reset where
V=R U+C0 with integral R, it becomes ((B+R)U+C0)^2+2U^2;
choosing B near -R cancels the later prefix coefficient. This is why
the unweighted later-prefix norm bound does not extend to cross terms.

For q3=3^L, L<=min(v3(a),v3(c)), polynomial divisibility by q3 is

\[
(B+d/b)^2\equiv-2\pmod {q_3}.                            \tag{10}
\]

Both roots lift from modulo three, since the roots are units and the
derivative 2x is a unit. Determinant one has no such ternary roots.
On each class (10), minimize the exact convex integer function

\[
H(B)=\max\{((a+b)B+c+d)^2+2(a+b)^2,
             ((a-b)B+c-d)^2+2(a-b)^2\}.                  \tag{11}
\]

This equals the coefficient norm because p0,p2>0. The continuous
minimum lies between the two quadratic centers; if a=b, the second
term is constant. Adjacent comparisons and binary search on the
arithmetic progression give an exact raw-norm minimum. Full content is
removed afterward and can exceed the requested ternary power. A single
requested L does not optimize the final primitive gain over every B and L;
the complete optimizer is in [[theory/g1_tower/L3599_short_reset_positive_quadratics/_proof|the cofinal short-reset reduction and exact norm comparison]].

On the complete Unit source in [[research/spine_potential/g1_tower_kill_l527/original_source_reciprocals/joint_weight_precision|the joint source/content congruence]], L=6 selects
B=-6565 and full content T=13122=2*3^8. Its primitive polynomial is

\[
G=3486784401X^2-116716302X+1122209.
\]

At M=497502103 it has source valuation33, norm3604622912, and gain
about0.626399. Its complete primitive residue vector is

\[
(23812152771,-2329195544515,29259984751360,-26954601359616),
\]

and the exact image is

\[
\frac{12022807430959573589804840282895}
{12386310863922703284143186098050102670655488}.
\]

The largest residue is45 bits and log2(image) is about-39.906110;
the unweighted quadratic on the same original poles had gain about
-16.286440, largest residue60 bits and log2(image) about-7.621897.

On Core-one from [[research/spine_potential/g1_tower_kill_l527/original_source_reciprocals/prefix_weights|positive weighted prefix powers]], L=23 selects
B=-617676648753324 and full content T=847288609443=3^25. The primitive
coefficients in increasing order are

\[
\begin{aligned}
G_0&=451114985549645246891090108949197439382993,\\
G_1&=-126203130200357860421007491064599667806781233562,\\
G_2&=8826591103464731319304226621615963394386213162426073.
\end{aligned}
\]

Its norm is8826717307046046662714292875998118103003217383042628,
source valuation179 and gain about3.219895. The full image has binary
logarithm about-132.617889. Against the retained diagonal comparator,
gain and image improve but the largest residue grows from192 to199 bits.
This is a finite tradeoff, not dominance under every source budget.

## The binary ceiling and a tested repair

At the original source, (9) gives

\[
P_B(M)=2^{2N}((Bn+2^Km)^2+2n^2),\qquad
v_2(G(M))=2N+\mathbf1_{B\ {
m even}}-v_2(T).             \tag{12}
\]

For odd B the bracket is odd; for even B it is two modulo four.
In particular K>N+1 prevents every member of (9) from reaching the
high-source branch v2(G(M))>=N+K. This is a uniform family limitation,
not a finite search failure.

Replacing two by23 gives a specific repair, since -23 is one modulo
eight and one modulo three. Roots exist at all binary precisions:
starting with odd roots modulo eight, the two lifts modulo2^(r+1)
from an r-bit root have identical square modulo2^(r+1), and pairing
r-bit roots differing by2^(r-1) provides the required bit for r>=3.
Ternary roots lift uniquely as above. Thus one can impose

\[
\begin{aligned}
B&\equiv\rho_2-2^Km/n\pmod {2^r},&\rho_2^2&\equiv-23\pmod {2^r},\\
B&\equiv\rho_3-d/b\pmod {3^L},&\rho_3^2&\equiv-23\pmod {3^L}.
\end{aligned}                                           \tag{13}
\]

Every root branch is combined by CRT, and the analogue of (11) with23
is minimized on each progression. For r>=1, B is odd. The leading
coefficient (Ba+c)^2+23a^2 is then odd, so v2(T)=0 and
v2(G(M))>=2N+r. The binary repair is real; its remaining cost is the
size of a representative of (13), full odd content and the residue lift.
Since23 is squarefree, (4) still bounds odd content by out2(Delta).

The exact first test on Unit and Core-one used
L in {0,floor(L_max/2),L_max}, r in {0,K+1,2K+2}, and all roots.
Every branch with r>0 had negative primitive gain; the best values were
about-2.581361 and-5.018290, respectively. This is a finite scope, not
a general obstruction to determinant23.

A separate actual long-gap source tests the boundary that (12) misses:

\[
\begin{aligned}
M&=525286556649367,&N&=(0,8,49),&S&=(0,6,13),\\
B_{\rm prefix}&=(0,1,2443),
&m&=(525286556649367,1495835546083549,1487657).
\end{aligned}
\]

Its depths are(6,7,40), complete gaps(E,E), and all55 letters
O^6 E O^7 E O^40 have the specified ordinary parities. The last pair
is U=729X+1,V=1594323X+2443, with N=8,K=41. Every determinant-two
candidate has source valuation at most17<49. The determinant23 test
at r=42 reaches valuation58 on every root branch. Its raw-norm winners
are:

| L | B | full content | primitive norm | largest residue bits |
| --- | --- | --- | --- | --- |
| 0 | -1022406071251 | 1 | 557047921224006068700494519996 | 90 |
| 6 | 590360638559187 | 729 | 254772752771613407664416808659244 | 110 |

Their gains are about-20.406858 and-24.825455; their full image logarithms
are about40.559589 and60.491520. The repaired source threshold is paid
for by a worse primitive norm and reciprocal image on this exact test.

## Scope, controls and the remaining estimate

The exact tests include140 full reciprocal lifts,3031 direct primitive
positive-form content cases and22 complete CRT raw-norm minima. They
check all coefficients, both methods of all-prime residue clearing,
actual source evaluation, full content, and the relevant identities
(1)-(5),(12)-(13). Every check raises explicitly under optimized Python.
The full lift formula is retained in [[research/spine_potential/g1_tower_kill_l527/original_source_reciprocals/joint_weight_precision|the joint source/content congruence]].

Change-of-basis algebra also holds on the signed and quinary controls;
no positive-bank inequality or H1 conclusion is transferred to them.
The source-seven old guard is still9(M-1)/512 and still vanishes at M=1.
The new positive quadratics are nonzero there without altering that
identity. No family of finite ordinary realizers is asserted to be one
infinite integer orbit.

For determinant23, the missing estimate is a simultaneous root class (13)
close enough to the norm-minimizing interval, with full content retained.
Modular solvability alone does not provide it. The short-reset connection
in [[theory/g1_tower/L3599_short_reset_positive_quadratics/_proof|the cofinal short-reset reduction and exact norm comparison]] makes the binary repair unnecessary on
cofinal H1-selected determinant-two pairs: their primitive precision is
already high. It also gives a finite exact ternary root-distance functional
and a complete all-B optimum when the complete toll is a power of three.
The remaining estimate there is the ordinary primitive norm. A reciprocal
implementation additionally pays its entire source lift; the direct
integer-polynomial consumer uses its actual primitive coefficient norm.
The whole-H1 supplier remains equivalent to L527 by the integer consumer
and the vacuity of its H1 premise when L527 holds. No strictly weaker
keystone or independent standing is claimed.


## Complete optimum of the determinant-two family

The [[theory/g1_tower/L3599_short_reset_positive_quadratics/_index|exact root-class norm comparison]] supplies the all-integer optimality certificate used in the following finite calibration. It also supplies cofinal positive high-source numerators under H1; their ordinary norm remains the open estimate.


On the Unit and Core-one data of [[research/spine_potential/g1_tower_kill_l527/original_source_reciprocals/prefix_weights|positive weighted prefix powers]] and
[[research/spine_potential/g1_tower_kill_l527/original_source_reciprocals/joint_weight_precision|the joint source/content congruence]], C_i=1. Optimizing all L, both parities and
both root classes requires54 and190 complete progression minima,
respectively. The long-gap fixture of [[research/spine_potential/g1_tower_kill_l527/original_source_reciprocals/prefix_quadratics|positive quadratic cross terms]]
requires26. The finite ceiling in (8) equals the best actual ratio
exactly in all three cases, certifying the global optimum over every B.

For Unit the globally optimal polynomial is the previously retained
B=-6565 example, with gain about0.626399. For Core-one a global optimum
is

\[
B=-617673396334404,\qquad T=4782969=3^{14},
\]

with primitive coefficients in increasing order

\[
\begin{aligned}
G_0&=80101683965982598013794959375068176647020759771,\\
G_1&=-347234151612581984822922427950389487004657018974,\\
G_2&=376307807061932432546183515516924774060952966451.
\end{aligned}
\]

Its source valuation is179 and its exact norm is

\[
803643642640497015382900902842382437712630745196.
\]

The norm lies strictly between2^159 and2^160, so its gain lies between
9.5 and10 (about9.931412). The complete primitive residue vector is

\[
\begin{aligned}
(&52295006636933012513282437292242155814482236896059002934673609,\\
&-8020365938742230935925419418556615966168888978891490789020811465,\\
&137105692666305926243787421383565412233559654569321182050276868096,\\
&-129137621734200628320375284402301038423205247827325750264190730240).
\end{aligned}
\]

Its largest entry has217 bits and the exact full image obtained from
these residues has logarithm about-147.135544. This improves the gain
of the tested L=23 candidate, but uses a larger residue vector.
On the long-gap source the global determinant-two gain is about
-0.290733 at B=-2178 with T=243 and source valuation17; it still misses
the high-source branch there, exactly as (1) predicts.

The full optimizer replay passed4155 explicit obligations on270
progression minima. A separate replay checked(1)-(4) at13 original
adjacent pairs, with729 explicit obligations and the signed B range
-8 through8. These finite controls supplement the all-B proof and
the separately retained infinite selector; they do not certify H1.

The arithmetic equations retain one original positive integer throughout.
For the negative-offset map, the positive bank and toll premises are not
transferred. For multiplier five, L3598's positive concentration margin
is absent. The source-seven old root remains exactly as recorded in
[[research/spine_potential/g1_tower_kill_l527/original_source_reciprocals/prefix_quadratics|positive quadratic cross terms]]. Bounded control cycles are not excluded.
