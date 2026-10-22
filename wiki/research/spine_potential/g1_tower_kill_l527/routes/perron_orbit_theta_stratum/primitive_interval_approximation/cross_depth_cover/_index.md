---
name: research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/cross_depth_cover
title: A paid overlapping cover across logarithmic depth changes
desc: |
  Clearing a single depth change costs O(M+d) coefficient bits.
  Complete cheap contact cores therefore cover every late start and
  have formal rank two cofinally, for every choice word. Their actual
  evaluated separation remains an unsupplied arithmetic condition.
tags: []
sources: []
created: 2026-10-21T00:00:00Z
updated: 2026-10-21T22:20:35Z
---

# A paid overlapping cover across logarithmic depth changes

[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/_index|..]]

[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/cross_depth_cover/evidence/_index|evidence/]]: Exact one-change clearing, full ambient lattice saturation, physical
overlap, literal valuation and finite error controls. Explicit paid
boundary pairs test both rounding cases. Cofinal rank is proved in
the owning argument, not inferred from these finite computations.

***

For every arbitrary-choice logarithmic-depth word, the construction
below supplies an overlapping family of integer contact lattices whose
complete cheap cores have formal rank two at arbitrarily late starts.
It pays coefficient height, the odd clearing denominator and the
literal valuation on the same rows, including windows that cross a
depth change. The deciding failures would be a clearing cost of order
Md, a lost literal valuation, or a rank-one chain that did not glue
across the change of evaluation point. The explicit formulas exclude
all three. This is an author-recorded argument by Plasma AI.

The result supplies the cover missing from the
[overlap argument](../affordable_lattice_width/projected_binary_selection/model_gluing.md).
It does not turn formal independence into independence at a rational
evaluation point. That last arithmetic condition remains open, as
does the full [[theory/spine_potential/L527_g1_tower_kill/_index|L527 target]].
In particular, the conclusion is not another exclusion of all the
arbitrary-choice words.

## 1. Ordered coefficients at every start

Retain the actual word and the normalization used by the
[literal consumer](../literal_span_separation/_index.md):

```text
d_j=floor(log_2(j+1))+6,       a_j=floor(log_2(3^d_j))-2,
b_j in {0,1},                g_j=a_j-d_j+b_j,
q_j=2^a_j/3^d_j,             w_j=2^b_j q_j,
v_j=1-(2/3)^d_j.
```

Thus 1/8<q_j<1/4, 1/8<w_j<1/2 and 1/2<v_j<1.
The word is `1^(d_0)0^(g_0)1^(d_1)0^(g_1)...`.
[[theory/g1_tower/L824_normalized_cluster_seed_irrationality/_proof|L824,
Section 6]] supplies its DIV*/TENDING membership at author standing.
Here b_j=2-epsilon_j in that proof. Its exact fixed-denominator and
signed-height consequences are consumed at the same standing below.

For a start k write d=d_k, D=3^d, x=2^a_k, q=x/D and
F=D-2^d. Define the rational formal series

```text
G_k(t)=sum_(j>=0) f_(k,j)t^j,
f_(k,j)=v_(k+j) product_(0<=i<j) w_(k+i),
h_(k,j)=f_(k,j)/(v_k q^j),
H_(k,M)(z)=sum_(j<M)h_(k,j)z^j.                    (1)
```

These definitions preserve the order of every bit. Their constant
coefficient is h_(k,0)=1. A finite iteration of the actual affine
recurrence y_j=w_j y_(j+1)-v_j gives

```text
y_k+v_k H_(k,M)(q)
  = [product_(j<M)w_(k+j)] y_(k+M).                (2)
```

Equation (2), not a real infinite sum, is the literal identity.
The separate real series G_k converges at t=1 and lies in (0,2).
No equality between that real sum and the literal seed is assumed.

Set M=ceil(16k/d). Eventually M<k+1, so d_(k+j) is either d
or d+1 throughout the window, including its endpoint. Suppose the
first larger depth occurs at local index ell. Put

```text
delta=a(d+1)-a(d) in {1,2},
lambda=2^delta/3,       kappa=(3^(d+1)-2^(d+1))/(3F),
c_j=2^(sum_(i<j)b_(k+i)).
```

If the window crosses the change, its coefficients are exactly

```text
h_(k,j)=c_j                                for j<ell,
h_(k,j)=kappa c_j lambda^(j-ell)             for j>=ell.   (3)
```

The factor kappa is essential: the additive term changes at the
new run as well as the multiplicative term. If no change occurs,
only the first line is needed. Every h_(k,j) is integral at 2.
An explicit positive odd common denominator and an integer bound are

```text
Gamma=F 3^M,       Gamma h_(k,j) in Z for 0<=j<M,
0<h_(k,j)<2*4^j,
Gamma<=D 3^M,     |Gamma h_(k,j)|<=A_0=2D 12^M.    (4)
```

For the coefficient bound, use w_i<1/2 in (1) and q>1/8.
Formula (3) proves the denominator assertion directly. In particular,
log_2 Gamma=O(M+d), not O(Md). The primes in F are paid in that
bound; F is not called a unit outside a fixed set of primes.

## 2. The integer lattice and its complete cheap core

Let L=floor(5M/8), u=L+1 and r=M-L-1. Use the full lattice

```text
Lambda_k={ (P,Q) in Z[z]^2 : deg P,deg Q<=L,
                            Q H_(k,M)-P=0 mod z^M }.       (5)
```

It is the integer kernel of the M coefficient equations
Gamma(QH-P)=0, in all 2u coefficients of P and Q. This is
a saturated lattice in Z^(2u), of rank at least 2u-M and at
most u. A unimodular row-Hermite transformation of the transpose
of that full integer equation matrix supplies an exact integer
basis from its zero rows. This full ambient construction matters:
the denominator projection alone can have additional integrality
conditions on P. Individually clearing a rational nullspace basis
does not certify saturation.

The reduced-basis prefix proof in
[complete affordable spans, Section 2](../affordable_lattice_width/_index.md)
applies to any integer lattice in these 2u coordinates. It uses no
binary-coefficient hypothesis. With a fixed certified reduced basis,
let V_B be its last-cutoff prefix at coefficient height B. Then

```text
S_B subset V_B subset S_(F_L B),
F_L=2u 2^ceil(t/2),    t=rank(Lambda_k)<=u,           (6)
```

where S_B spans every lattice member of height at most B.
All generators have their original contact and degree. Equation (6)
is a completeness and price assertion, not an assertion that the
entire lattice has a short basis.

For T=floor(sqrt(d)), h_0=2^(MT), put

```text
B_c=u A_0 h_0,              U_k=V_(B_c),
B_0=F_L B_c,               H=D^floor(M/4).           (7)
```

Then log_2 B_0=MT+O(M+d+log M)=o(Md). Thus every generator
of U_k is an original height-H row eventually. The same reduced
basis may be used for both cutoffs, so U_k is also contained in V_H.

Here is a cube construction paying every coefficient in (7). Define
the integer r by u matrix

```text
A_(h,j)=Gamma h_(k,L+1+h-j),
0<=h<r, 0<=j<=L.
```

For W in ker_Z A with ||W||_infinity<=h_0, set

```text
Q=Gamma sum_(j<=L) W_j z^j,
P=Gamma [(sum_j W_j z^j) H_(k,M)]_(degree<=L).       (8)
```

Both entries are integral, have contact M and have height at most
B_c by (4). This is the exact integer membership map used by the
count, not the constant-depth weight map with denominators omitted.
It is injective on W. Surjectivity onto all lattice rows is not
required; (6) covers these rows and every other affordable row.

The image of [0,h_0]^u under A has at most
(2u A_0)^r(h_0+1)^r elements. Two points in one fiber differ
by a row of (8) lying in U_k. Since u-r=M/4+O(1) while

```text
r log_2(2u A_0)/log_2(h_0+1)=O(M/T+d/T)=o(M),       (9)
```

the cube has a nonzero such difference eventually. Hence U_k is
nonempty for every sufficiently large k, uniformly in the bits.

## 3. Rank-one models still have a strict overlap margin

Suppose U_k has rank one over Q(z), and let (P_*,Q_*) be a
coprime rational representative. Set

```text
p=max(deg P_*,deg Q_*),
e=min(M,ord_z(Q_* H_(k,M)-P_*)),
v=M-e,                  ell_*=p+v.
```

Every row on this rational-function line is a polynomial multiple
of the representative, and contact M forces its multiplier to be
divisible by z^v. The cap-L space on that line therefore has
dimension u-ell_*. In particular e>=M-L>0 and Q_*(0)!=0.
These assertions follow from coprimality, not from a denominator-unit
assumption on an unreduced row.

Within each cube fiber above, projection onto u-ell_* suitable
coordinates is injective on its affine span. Its cardinality is at
most (h_0+1)^(u-ell_*). The image bound consequently gives

```text
ell_* <= r+r log_2(2u A_0)/log_2(h_0+1)
       =3M/8+o(M).                                (10)
```

The common model has contact e=M-v, with its lost contact v
retained in (10). Polynomial division here is only an analytic
identification of a common model; no divided row is used without
a price in the literal argument.

Take all sufficiently late integer starts k. The windows form an
overlapping cover, and M_(k+1)/M_k tends to one, including when d
increases. Consecutive rank-one models satisfy

```text
p_k+p_(k+1)<min(e_k-1,e_(k+1))                     (11)
```

eventually, by (10). For example the first difference is at least
5M_k/8-3M_(k+1)/8-1-o(M_k), which tends to infinity.

Change to the single physical variable t before gluing. The local
model F_k=P_*/Q_* becomes

```text
Psi_k(t)=v_k F_k(q_k t).
```

It has the same degree and contact e_k with G_k(t) in (1).
The true series obey G_k(t)=v_k+w_k t G_(k+1)(t).
After subtracting the constant and dividing by w_k t, the
numerator degree of a model is still at most p_k, and its contact
is e_k-1. The cross-difference with Psi_(k+1) has degree at
most p_k+p_(k+1) and vanishes to the larger order in (11).
Therefore it is identically zero:

```text
Psi_k(t)=v_k+w_k t Psi_(k+1)(t).                   (12)
```

This includes q_(k+1)!=q_k and v_(k+1)!=v_k. Keeping the old
evaluation point or omitting the change in v would not give (12).

## 4. Formal rank two occurs cofinally for every choice word

If every sufficiently late U_k had formal rank one, (12) would
glue one fixed rational function Psi_K to G_K through windows
ending arbitrarily far to the right. It would follow that
G_K is a rational formal power series over Q.

But its coefficients have exact 3-adic valuations

```text
v_3(f_(K,j))=-sum_(i=0)^j d_(K+i).                 (13)
```

Indeed v_3(w_i)=-d_i and v_3(v_i)=-d_i, with the latter
numerator 3^d_i-2^d_i prime to 3. There is no sum of terms in
a coefficient of G_K that could cancel this valuation. Since
d_i tends to infinity, the negative quantity in (13) grows faster
than every linear function of j in magnitude.

For completeness, coefficients a_j of a rational formal series
over Q always satisfy v_3(a_j)>=-A-Cj for some constants A,C.
Normalize its denominator to constant one and choose C>=0 with
v_3(Q_i)>=-C for every nonconstant coefficient. Increase A to
cover the finite numerator and initial coefficients. The recurrence
a_j=-sum_(i>=1)Q_i a_(j-i), after the numerator ends, preserves
the lower bound because -C-A-C(j-i)>=-A-Cj for i>=1.
This contradicts (13).

Thus U_k has formal rank two at arbitrarily large k, for every
bit sequence. This is a universal statement proved by (4)-(13),
not an inference from the finite controls. It applies to this
logarithmic all-runs depth family. TENDING alone is not an
all-runs depth-growth hypothesis.

## 5. The same rows meet the literal height and error interfaces

Suppose the original literal seed is one fixed rational nu. Its
moving values y_k=A_k/B_k have B_k dividing one fixed odd B and

```text
c_nu 2^E_k <= |y_k| eventually,
H(y_k)<=C_nu 2^E_k,         k<=E_k<3k.              (14)
```

These are the signed normalization bounds of the cited literal
consumer. Let (P,Q) be any integral member of (5), with coefficient
height at most F_L H. Since h_(k,j) is integral at 2, contact M
gives v_2((QH-P)(q))>=a_k M. In (2), every factor w_(k+j)
has valuation at least a_k, and the actual y_(k+M) is integral
at 2. Therefore the cleared integer

```text
I=B_k D^(L+1)[y_k Q(q)+v_k P(q)]
 =A_k D^(L+1)Q(q)+B_k F D^L P(q)
```

obeys

```text
v_2(I)>=a_k M,
|I|<=4 H(y_k) F_L H D^(L+1),
a_k M-log_2[4 H(y_k) F_L H D^(L+1)]
  >=(2 log_2 3-3)k-o(k) -> infinity.              (15)
```

The margin follows from M=ceil(16k/d), a_k=log_2 D+O(1),
L=floor(5M/8) and log_2 H=floor(M/4)log_2 D. All extra
clearing and core costs in (4)-(7) are o(k). Hence I=0 on
every such paid row eventually under the hypothetical seed.
There is no division by Q(q), so no denominator valuation is lost.

The actual real error is bounded on the same row. From (1),
v_k h_(k,j)q^j<2^(-j). Finite convolution therefore gives

```text
v_k |Q(q)H_(k,M)(q)-P(q)|
 <=2^(1-M) sum_(i<=L)|Q_i|(2q)^i.                 (16)
```

Only the terms with i+j>=M enter this error. Their geometric
tail gives (16); no convergence of a rational model is used.

Common evaluation zeros can also be removed at a paid price.
If both entries vanish at q, the primitive polynomial R=Dz-x
divides them in Z[z]. Replace (P,Q) by z(P,Q)/R. This keeps
the cap, increases contact, and multiplies coefficient height
by at most 1/(D-x). The bound follows by solving polynomial
division from the highest coefficient downward. Repeating removes
every common R factor. Keep the old generators and append these
rows. Formal rank is unchanged, all rows remain inside height H
eventually when starting from U_k, and the evaluated image is
nonzero. No rational saturation or unpriced weight change is used.

Consequently, on the cofinal formal-rank-two windows proved above,
an independent evaluated pair at q would contradict (15). If the
evaluated image remains one line, its common scalar must instead be
separated from -y_k/v_k by a paid row or an actual value bound.
Neither conclusion follows from formal rank two. They are the exact
remaining supplier on this extended window family. Its coefficients
are (3), not binary products across the change; a theorem for pure
constant-depth windows does not automatically cover them.

## 6. Controls, scope and the next discrimination

For a concrete crossing put d=10, k=23, M=16 and take all local
bits zero. The change is at local index ell=8, delta=2, and

```text
P_0=174075-58025(z+z^2+...+z^7)-57001z^8,
Q_0=174075-232100z,
P_1=z^8,              Q_1=z^8(1-z).
```

Both rows have contact 16 and cap 10, and

```text
P_0 Q_1-P_1 Q_0=z^16(1024+57001z).                (17)
```

Thus they separate at the actual q=8192/59049. Their heights
are at most 232100, below D^4. This is an exact finite control,
not an instance of the asymptotic length M=ceil(16k/d).

More generally, for constant zero bits on a window centered on one
depth change, its local comparison model is

```text
P/Q=sum_(j<ell)z^j+kappa z^ell/(1-lambda z).
```

After multiplying this model pair by 3F, its determinant with
(z^ell,z^ell(1-z)) is

```text
z^(2ell)[2^d+(2^delta F-(3D-2^(d+1)))z].           (18)
```

For delta=1 its bracket at q is 2^d-x<0; for delta=2
it is 2^d+(D-2^(d+1))q>0. This tests both rounding cases.
The [evidence](evidence/_index.md) checks these rows, arbitrary-bit
crossing identities, odd clearing, actual error and literal valuation,
full ambient lattice certificates, physical-variable overlap and (13).
Omitting F from Gamma or omitting kappa from (3) fails its controls.

The cover construction resolves a composition gap. It does not
resolve the separate polynomial-determinant construction or the
evaluated-line supplier. Retrying a disjoint constant-depth cover
cannot produce the gluing conclusion; the new input is the paid
single-change normalization and the common physical variable.
The next deciding theorem is evaluated separation, or a sufficient
same-window scalar bound, on the cofinal rank-two cores above.
The same fixed seed is kept throughout. General DIV*/TENDING words
outside the logarithmic family still require a different height
and coverage argument. All standing here remains author-recorded.
