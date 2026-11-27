---
name: theory/g1_tower/L3982_affine_mode_image/_proof
desc: Strict assignment faces, saturation away from six and the exact specialized irrationality condition.
tags: []
sources: []
created: 2026-10-29T03:14:08Z
updated: 2026-10-29T03:14:08Z
---

# theory/g1_tower/L3982_affine_mode_image/_proof

***

Use the complete Thue--Morse source after the original prefix 1110:

    epsilon_n=popcount(n) mod 2, E_n=sum_(j<=n)epsilon_j,
    r=2/3, q=2^10/3^8, C=16r^7,
    c0=-51/5, c1=(56/5)(32/27)^5,
    z0=2^38/3^27, z1=(32/27)z0,
    f_n=r^E_n q^binom(n,2)(c0 z0^n+c1 z1^n),
    xi=-(35+C sum_(n>=0) f_n)/27,
    alpha_k=35+C sum_(n<2k) f_n, A_k(X)=27X+alpha_k,
    nu(k)=v2(A_k(xi))=20k^2+67k+11+epsilon_k,
    b(k)=16k^2+37k, v3(alpha_k)=-b(k).

The source sum is two-adic. Its word is
1^(7+5i+epsilon_i)0(11010)^(5+i), for i>=0, after 1110.
[[theory/g1_tower/L3969_bounded_defect_coefficient_lift/_index|L3969 identifies these complete coefficients with that literal word]].
All polynomials use the same original variable X. All results below are
author-recorded. No assertion about arbitrary H1 words is implicit.

## Affine mode determinants and their primitive image

### All-order coefficient faces

Use the complete alpha_k and original X defined above. Put

    T_(k,l)=C r^E_(2k+j) q^binom(2k+j,2) c_s z_s^(2k+j),
    l=2j+s,  s in {0,1}.

For N>=2,a>=1 define the affine determinant D_(N,a)(X) with rows
k=a,...,a+N-1: its first column is A_k(X), and its remaining columns
are T_(k,0),...,T_(k,N-2). Let P_(N,a) be its full primitive
integer coefficient pair, up to sign.

The following proof uses only pair balance of the defect word:
epsilon_(2k)=eta_k, epsilon_(2k+1)=1-eta_k, where eta_k is any binary
sequence. The TM source takes eta_k=epsilon_k. It does not assume that
an arbitrary H1 word has this grammar.

Define

    delta(k,j)=eta_(k+j/2) if j is even, and 1 if j is odd,
    B_l=5j^2+(33+5s)j+floor(j/2)+11+28s,
    v(k,l)=20k^2+(10l+67)k+B_l+delta(k,j).

Directly from the full terms, v2(T_(k,l))=v(k,l). In a determinant
of these modes the unique least binary permutation pairs increasing
rows with decreasing columns: interchanging a crossed pair improves
the bilinear part by at least 10, while the binary defects change the
cost by at most two. With the constant or X column present, that
column is uniquely assigned the largest row, since its valuation is
zero and every mode valuation strictly increases with the row.

At the source, A_k(xi)=-sum_(l>=0) T_(k,l). The first N-1 summands
are canceled exactly by the retained columns. For l>=N-1 the same
strict permutation argument applies, and the determinant valuation
strictly increases with l. Therefore the source value is nonzero and

    H_(N,a)=v2(P_(N,a)(xi))
      =sum_(i=0)^(N-1) v(a+i,N-1-i)
       -sum_(i=0)^(N-2) v(a+i,N-2-i).             (H)

Both primitive coefficients are odd. Their ternary faces are

    v3(constant P_(N,a))=0,
    v3(slope P_(N,a))=J_a=16a^2+37a+3.            (I)

To prove (I), factor from row k the valuation -16k^2-47k.
The constant column then has valuation 10k, while mode (j,s) has
row slope -(16j+6s), up to a defect of size one. Adjacent mode
slopes differ by at least six, so the minimum is uniquely the
increasing-row/increasing-mode assignment, with A at row a. The X
column instead has valuation 16k^2+47k+3 and has the same optimal
assignment. The difference between the two minima is b(a)+3.
The minimum coefficient valuation is that of the constant coefficient.
Full primitive division removes that common three-power and does not
alter the difference. This proves (I), including all earlier deposits.

Writing the bounded defect sum in (H) as W_(N,a), one also has

    H_(N,a)=20a^2+(50N+17)a+25N^2+12N-37+B_(N-1)+W_(N,a),
    -(N-1)<=W_(N,a)<=N.

In particular H_(N,a+1)-H_(N,a)>=40a+48N+38>0, and at fixed a,
H_(N,a)=(105/4)N^2+O_a(N). These statements follow from the written
valuation formulas, not from the finite prices.

### Exact image of two adjacent directions

Fix N,a and write P_(N,a)=c+dX and P_(N,a+1)=c'+d'X. Let H=H_(N,a)
and J=J_a. Both slopes are odd, H_(N,a+1)>H, and J_(a+1)>J.
Consequently their nonzero coefficient determinant Delta satisfies

    v2(Delta)=H,  v3(Delta)=J.

For the binary identity use
d'P_(N,a)(xi)-dP_(N,a+1)(xi)=Delta; the two terms have distinct
valuations. The ternary identity follows from (I), with one unique
least term in cd'-dc'. Write |Delta|=2^H 3^J Q, gcd(Q,6)=1.

The integer span L of the two primitive coefficient pairs is contained in

    Lambda_(H,J)={(u,v) in Z^2:
                 u+v xi == 0 mod 2^H,  3^J divides v}.              (J)

This target lattice has index 2^H 3^J in Z^2: one basis is
(2^H,0),(-3^J xi_H,3^J), for an integer residue xi_H modulo 2^H.
Thus [Lambda:L]=Q. Saturating L by integers coprime to six gives
exactly Lambda. More concretely, Q times every vector of Lambda
is an integer combination of the two inputs. If that vector is
primitive, full coefficient gcd division removes Q again. This is
an explicit paid lift, not an assumed free prefix-content dividend.
Every cofactor input, lift and final polynomial uses the same X.

This is the exact saturation away from six of the specified
two-generator span. Further primitive division by two or three can
leave the displayed lattice; it is not being identified with every
possible primitive output. The guarded subimage just described is
already enough for the equivalence below.

The constants of both inputs are units modulo three. A primitive
vector in Lambda whose constant coefficient is a three-unit has no
integer root, since its slope is divisible by three. Such a guard
does not imply that its actual two-adic source value is nonzero.

### Finite repair and its exact remaining condition

Four adjacent primitive directions at a=1,2,3,4 were combined by exact
integer LLL lifts. Their integer spans, even before extra saturation,
have index exactly 2^H 3^56 in all the following tests. Selecting
positive-coefficient vectors gives:

| N | input minimum H | selected actual H | log2 norm | gain |
|---|---:|---:|---:|---:|
| 4 | 731 | 736 | 410.764777 | 325.235223 |
| 8 | 2297 | 2302 | 1195.610940 | 1106.389060 |
| 12 | 4699 | 4703 | 2396.012561 | 2306.987439 |
| 16 | 7946 | 7950 | 4019.160080 | 3930.839920 |

Mixed-sign, integer-root-free vectors sometimes improve these numbers
slightly; every actual valuation and full gcd is retained. Aligning
input precisions also gives positive finite gains. These are selected
vectors and upper bounds on minima, not shortest certificates.

The two-input lifting factors Q have about 872.36,3714.67,9758.74,
20197.02 bits at these four orders. Their exact removal is verified
by multiplying the selected lattice basis by Q and reconstructing it
from the two original primitive coefficient pairs. The large Q is
neither ignored nor charged as output height after primitive division.

**Proved reduction:** at fixed a, this affine image supplies guarded,
actual-nonzero primitive forms of unbounded gain if and only if the
actual xi is irrational.

For completeness, this is an elementary rank-two case of
[[theory/g1_tower/L3979_guarded_image_value_rank/_index|L3979, which characterizes guarded gain by specialized value rank]].
If xi is irrational, the shortest nonzero vector in Lambda_(H,J)
tends to infinity as H tends to infinity: otherwise one fixed bounded
integer pair recurs and evaluates to zero. A Gauss-reduced basis has
second length at most 2 det(Lambda)/(sqrt(3) times first length).
Since J is fixed, both lengths are o(2^H). The source xi is odd.
The displayed lattice basis shows that Lambda contains a vector
with both coordinates odd and constant coefficient a three-unit:
add (2^H,0) to (-3^J xi_H,3^J). Express that vector in the reduced
basis and reduce its two integer coordinates modulo six. This gives
a combination with coefficients in {0,...,5}, the same residue
class modulo six, and norm o(2^H). Its common coefficient divisor
is coprime to six. Dividing by that divisor therefore stays in
Lambda, preserves the three-unit guard, and cannot decrease gain.
Irrationality makes its value nonzero. Conversely, if
xi=s/t in lowest terms, with t odd, a nonzero value gives

    v2(P(xi))-log2||P||_1 <= log2 max(|s|,|t|).

This follows by applying the ordinary integer size bound to
t P(xi)=tu+sv. Exact-zero directions are separate, not nonzero
witnesses. Thus the finite repair reaches the specialized arithmetic
gap; it does not discharge it by coefficient rank or local index.

**Counterexample to an index-only inference.** For any fixed integer M
and J>=1, the primitive forms

    2^V-3^J M+3^J X,
    2^(V+1)-3^(J+1) M+3^(J+1) X

have actual valuations V,V+1 at M and coefficient determinant
2^V 3^J. Their image already has the optimal index, with Q=1, at
every V. Yet all nonzero primitive forms at M satisfy the integer
ceiling. No unbounded guarded gain follows. The test at M=7,5,1
finds the primitive zero directions X-M and rejects them; at M=-1
the zero direction X+1 has positive coefficients but is still not
an actual-nonzero witness. These are controls on the proposed
inference, not claims that the integers realize the TM word.

## Integrality and controls

For a positive integer M and nonzero integer polynomial P(M),
v2(P(M))<=log2||P||_1+deg(P)log2 M. The same M must realize every
prefix. A formal two-adic word or independently chosen finite realizers
does not satisfy that requirement. The special TM identities are extra
hypotheses, not consequences of recurrent deep pd anchors.

The root Delta(s)=9(s-7)/4096 remains an actual zero at seven.
Reflection to 3x-1 changes the signs of constants and can turn a
negative-root guard into a positive root; its cycle 5,7,10,5 is retained.
Replacing three by five changes both prime costs and multiplier
coefficients; the cycle 1,3,8,4,2,1 does not satisfy this growing grammar.
No ternary formula is asserted for multiplier five. Exact-zero source
forms are not actual-nonzero certificates, even when a negative rational
source admits a positive-coefficient zero such as X+1.
