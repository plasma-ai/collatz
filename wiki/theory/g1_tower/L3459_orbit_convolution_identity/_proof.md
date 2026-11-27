---
name: theory/g1_tower/L3459_orbit_convolution_identity/_proof
desc: Truncation proves the orbit functional; contact gives divisibility, gap collapse and a qualified scalar-divisor transport.
tags: []
sources: []
created: 2026-10-27T14:58:22Z
updated: 2026-10-27T14:58:22Z
---

# theory/g1_tower/L3459_orbit_convolution_identity/_proof

Write $\Phi=\sum c_nX^n$, $Y=\sum y_nX^n$, and $U=QY$.
Truncating $(2-aX)U=Q\Phi+\beta Q$ at degree $D$ gives

$$
 P+\beta Q=(2-aX)U_{\le D}+a u_DX^{D+1}.
$$

At $X=2/a$, after multiplication by $a^D$, this becomes

$$
 \ell(A,B):=A+\beta B=2^{D+1}u_D. \tag{1}
$$

No contact assumption is needed for (1). Under contact through degree
$L-1$, coefficient comparison above degree $D$ gives
$2u_n=a u_{n-1}$ for $D<n<L$. If $Y,Q$ are integral, oddness of
$a$ implies $2^{L-1-D}\mid u_D$. Thus $2^L\mid\ell(A,B)$.

## The positive integer orbit and the sign control

For the positive reset source, the parameter identity is
$\Phi_2(2/3)=-\beta$, with $\beta=3^dM$ and the same positive
integer $M$. The formal coefficients have the explicit form

$$
 y_n=\frac{3^n\beta+\sum_{j=0}^n c_j2^j3^{n-j}}{2^{n+1}}.
$$

The dyadic identity makes the numerator divisible by $2^{n+1}$:
all omitted terms have that divisibility. Thus $y_n$ is an integer.
Nonnegative $c_j$ and positive $\beta$ make it positive. This is the
point where one actual integer bank, rather than a formal word or a
varying finite realizer, supplies the integer orbit convolution.

The recurrence $2y_n=3y_{n-1}+c_n$ gives
$y_{D-k}\le(2/3)^k y_D$. Consequently

$$
 q_0>\sum_{k=1}^D|q_k|(2/3)^k
 \quad\Longrightarrow\quad u_D>0.
$$

A nonzero $Q$ with nonnegative coefficients also has $u_D>0$.
The first implication uses the sign of the source coefficients. On the
actual $3x-1$ cycle starting at 5, the odd-step normalization has
$(y_0,y_1,y_2)=(4,6,8)$ and $\beta=8$. With $D=2$ and
$Q=3-4X$, one has $P=-6X^2$, $(A,B)=(-24,3)$ and
$3>4(2/3)$, yet $u_2=0$. Thus (1) transports to the signed control,
but that cone guard does not. It is not a cycle-exclusion argument.

## A zero interval can give the zero image

Suppose $D\le n<L$ and put $s=n-D$. If
$c_{s+1}=\cdots=c_n=0$, then
$y_{n-k}=(a/2)^{D-k}y_s$ for $0\le k\le D$. Hence

$$
 u_n=y_s(a/2)^D Q(2/a)=y_s B/2^D.
$$

Contact also gives $u_n=(a/2)^{n-D}u_D$. Combining with (1),

$$
 A+\beta B=\frac{2^{n-D+1}y_{n-D}}{a^{n-D}}B. \tag{2}
$$

All images lie on one rational line. They need not generate that line.
The actual finite reset prefix with initial depth 3, later depths
$1,2,2$, and gaps $1,1,1$ has
$\Phi=1+2X+4X^3+O(X^5)$. Its $(D,L)=(1,2)$ image has rank two.
At $(1,5)$, contact forces $2q_1=0$ and $4q_0=0$, so the source
module and image are zero. The evidence constructs and checks a positive
integer realizing this complete finite prefix.

There is a restricted nonzero repair. Suppose $0\le s\le D$,
$c_s\ne0$, $\Phi=F_s+O(X^L)$ with $\deg F_s=s$, and $L>D+s$.
Every contact pair satisfies $P=QF_s$, since their difference has degree
at most $D+s<L$. Thus $\deg Q\le D-s$. Evaluating the monomials
$Q=X^j$, $0\le j\le D-s$, gives scalar multiples
$2^ja^{D-s-j}$ of $(a^sF_s(2/a),a^s)$; these scalars have gcd one.
The full image is exactly that nonzero cyclic group. This degree and
window condition is not supplied cofinally by H1 here.

## Scalar divisors and their possible absorption

Assume $\beta\in\mathbb Z$ and $\Lambda$ has rank two. Write
$\ell(\Lambda)=g\mathbb Z$ and
$\Lambda\cap\ker\ell=\mathbb Z k(-\beta,1)$ with $g,k>0$.
The unimodular coordinate change $(A,B)\mapsto(\ell(A,B),B)$
puts a basis into triangular form with diagonal entries $g,k$. Therefore

$$
 [\mathbb Z^2:\Lambda]=kg,\qquad
 \frac{\operatorname{odd}([\mathbb Z^2:\Lambda])}
      {\operatorname{odd}(k)}=\operatorname{odd}(g). \tag{3}
$$

In particular $g=2^{D+1}\gcd_Q\operatorname{coeff}_{X^D}(QY)$ by (1).
Assume also that $Y$ is integral. If a nonzero later gap image lies in $\Lambda$, (2) implies
$g a^{n-D}\mid 2^{n-D+1}y_{n-D}B$.
Taking the part $r$ of $\operatorname{odd}(g)$ coprime to $a$ gives

$$
 \frac r{\gcd(r,B)}\mid y_{n-D}. \tag{4}
$$

This pays both the possible denominator and absorption by $B$.
No increasing or coprime chain of the surviving divisors is proved.
At the binary cut $(37,74)$ the odd image index is five. Adding
$j$ full dyadic periods, $j=0,\ldots,4$, to the least positive realizer
of the same finite prefix gives the quotients in (3)
$1,1,1,5,1$. Thus complete absorption is not universal either. These
are different finite realizers; they are not one infinite H1 orbit.
For the retained burst realizer, cuts $(40,73),(60,113),(80,145)$ and
$(80,153)$ have odd index one and $k=512,64,1,1$ respectively.

## A Hankel source pair and its limit

Let $H_D=\det(y_{i+j})_{0\le i,j\le D}$. In this determinant,
replace rows $i=D,D-1,\ldots,1$ by twice row $i$ minus $a$ times
row $i-1$. The resulting lower entries are $c_{i+j}$ and the
determinant is $2^D H_D$. Let $C_j$ be the cofactor of column $j$
in its first row, and set $q_{D-j}=C_j$.
Orthogonality to each lower row says
$[X^{D+i}]Q\Phi=0$ for $1\le i\le D$. Thus this is a contact
pair at $L=2D+1$, with

$$
 [X^D]QY=\sum_{j=0}^D C_jy_j=2^D H_D,
 \qquad \ell(A,B)=2^{2D+1}H_D.
$$

This construction has no asserted nonvanishing or paid norm bound.
In the exact tests the $3x-1$ cyclic determinants vanish; the positive
orbit starting at $2^{30}-1$ has zero determinants at
$D=2,3,4,8,16$ but a nonzero one at $D=32$. The tested $5x+1$
orbit of 7 also has nonzero determinants. Nonvanishing alone therefore
cannot provide the target exclusion.

## Exact contact and finite congruence contact

If $P=[Q\Phi]_{\le D}$, it is enough for evaluated precision $e$ that
$v_2([X^n]Q\Phi)\ge e-n$ for $D<n<e$; terms with $n\ge e$
are already divisible by $2^e$ at $2/a$. This defines a legitimate
congruence lattice. It is not the exact contact kernel.
The retained deterministic word with seed zero at $D=8,L=14$ gives
a full-rank nine-dimensional lattice when 700 extra congruence bits
are imposed. The exact contact kernel has rank four. Only four returned
rows of that congruence basis have all contact residuals zero. The driver
reconstructs the word, bases and residuals. An evaluated congruence may
still be a valid certificate; labeling all such rows exact contact is false.

The same driver retains eight paid integral renewal rows at one original
burst bank in `evidence/assets/direction_renewal.json`. They verify the
finite adaptive repair, including gains above 34 and 43 bits at
$(80,145)$ and $(96,172)$. They do not supply a cofinal selector.
The fixed-direction precision limit is proved in
[[theory/g1_tower/L3461_projective_source_quotient/_proof|the full-content quotient argument]].
