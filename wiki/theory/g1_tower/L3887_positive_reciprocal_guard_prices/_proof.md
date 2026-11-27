---
name: theory/g1_tower/L3887_positive_reciprocal_guard_prices/_proof
desc: Positive quadratic guards can gain from odd content, while exact-source square and split-norm padding have explicit primitive height prices.
tags: []
sources: []
created: 2026-10-28T01:33:20Z
updated: 2026-10-28T01:33:20Z
---

# theory/g1_tower/L3887_positive_reciprocal_guard_prices/_proof

These are author arguments at the nonzero original-source supplier for
L527. The starting data and exact residue multiplier are in
[[theory/g1_tower/L3885_fixed_source_reciprocal_moment_price/_index|lower moment source guards]]. The purpose is to repair the failed
maximal-order reciprocal construction by releasing moments and supplying
a numerator that cannot vanish at a positive integer. No cofinal H1
supplier is established.

## Sparse circuits and the actual primitive numerator

Keep one positive integer bank M and its complete original prefixes

\[
 F_i(X)=3^{S_i}X+B_i=3^{S_i}(X+Q_i),\qquad
 F_i(M)=2^{N_i}m_i,
\]

where the banks are odd and the Q_i are distinct increasing nonnegative
poles. Let f_i be the primitive integral polynomial proportional to F_i,
with positive leading coefficient. Its removed content is odd, so
v_2(f_i(M))=N_i. Its coefficients are nonnegative, including f_0(X)=X.

Fix r moment conditions, of orders 0 through r-1, on k+1 residues. A
nonzero vector supported on exactly r+1 poles S is a scalar multiple of
the barycentric circuit

\[
 c_i=\frac{C}{\prod_{j\in S,\ j\ne i}(Q_j-Q_i)}
 \quad(i\in S),\qquad c_i=0\quad(i\notin S).
\]

It has exact reciprocal image

\[
 \sum_i\frac{c_i}{X+Q_i}
 =\frac{C}{\prod_{i\in S}(X+Q_i)}.
\]

After putting the image over the denominator from all k+1 prefixes and
removing every coefficient content, its primitive source numerator is
exactly

\[
 G_S(X)=\prod_{i\notin S}f_i(X).                       \tag{1}
\]

Indeed the rational numerator is a nonzero scalar multiple of the
right-hand side, and a product of primitive integral polynomials is
primitive. This also accounts for any unused initial source factor X.
At the positive integer M it is nonzero. The nonnegative coefficients
give

\[
 \|G_S\|_1=\prod_{i\notin S}\|f_i\|_1,\qquad
 v_2(G_S(M))=\sum_{i\notin S}N_i.
\]

Thus its precision-to-height ratio is

\[
 \frac{2^{v_2(G_S(M))}}{\|G_S\|_1}
 =\prod_{i\notin S}\frac{2^{N_i}}{\|f_i\|_1}.           \tag{2}
\]

When there is at least one unused pole, the degree-normalized logarithm
is the average of the unused single-prefix gains. With no unused pole,
the numerator is the constant one. An isolated circuit therefore supplies
no new gain beyond those prefixes. A signed combination of circuits can
have different cancellation and is not covered by (2).

Circuits also solve the fractional one-norm relaxation at a fixed nonzero
image. Split each real residue into positive and negative variables and
minimize their sum subject to the r moment equations and the prescribed
image. An extreme minimizer has at most r+1 nonzero variables. Opposite
signs at one pole would cancel and decrease the objective. The Vandermonde
moment matrix has every r columns independent, so a nonzero moment-kernel
vector requires at least r+1 poles. Consequently an optimal fractional
vector is a circuit. This statement concerns a real one-norm optimization;
it supplies neither a short integral lift nor an optimum for the actual
primitive source gain.

The exact first test checked all 164 circuits: eleven each for the Unit,
Shallow, Core-one and seed-seven four-pole fixtures in
[[theory/g1_tower/L3886_paid_bank_residue_norm/_index|adaptive bank residues]], and 120 for the seven-pole unit-gap fixture
with depths 6 through 12, six gaps E, and the single finite bank
M=12426344074706372503. Its clocks are
(0,8,17,27,38,50,63). Every primitive numerator and ratio in (1)-(2)
agreed exactly. In the last fixture the best fractional support at order
r was (0,1,...,r-1,6). These finite sources assert no infinite integer
realization.

## Positive guards, full content, and a failed raw bound

Positive definite numerators escape the minimum-sign interpolation
obstruction: their residues alternate at every pole, giving k sign
changes even when only r<k moments vanish. Exact clearing still matters.
For G_L(X)=L^2(X-M)^2+1, every late pole value is a dyadic unit. The
least residue multiplier therefore has binary valuation
A_k=sum_(i<k)N_i. The growing-degree family
(X-M)^(2h)+1, 2h<=k, pays the same multiplier and has source value one;
its real auxiliary diverges at a fixed earliest pole. The full proofs are
in [[theory/g1_tower/L3885_fixed_source_reciprocal_moment_price/_index|lower moment source guards]].

The exact L=1,2,3 tests give multiplier valuations 25, 201, 133, 7 and
140 on the Unit, Shallow, Core-one, seed-seven and seven-pole Unit
fixtures respectively. The alternative G(X)=X^2+7 has source valuations
3,3,6,3,3 and multiplier valuations 22,198,127,4,137. Releasing moments
does not by itself remove the pole-clearing charge.

For a sum of two squares

\[
 g(X)=(aX-b)^2+c^2,\qquad c\ne0,
\]

the raw ratio 2^{v_2(g(M))}/||g||_1 is at most two. But if t is the full
coefficient content and G=g/t, its primitive ratio is exactly the raw
ratio multiplied by the odd part of t. The explicit counterexample to a
primitive bound of two is

\[
 (a,b,c,M)=(5,1,8,5),\qquad
 G(X)=5X^2-2X+13,\qquad
 G(5)=128,\quad\|G\|_1=20.
\]

The primitive ratio is 32/5. All outside content must be removed before
evaluating a claimed price.

There is an unbounded finite family of such positive guards. For even
r>=2 set

\[
 c=2^r,\quad a=c+1,\quad b=c+1-2^{r/2},\quad M=b.
\]

Then a divides b^2+c^2, while gcd(a,2b)=1. Hence the content of
(aX-b)^2+c^2 is exactly a, and

\[
 G(X)=aX^2-2bX+\frac{b^2+c^2}{a}
\]

is primitive and strictly positive on the real line. At M=b its raw value
is c^2(b^2+1); because b is odd and a is odd,

\[
 v_2(G(M))=2r+1,\qquad
 \|G\|_1=\frac{(a+b)^2+c^2}{a}\le8c,
\]

so its primitive ratio is at least c/4. The r=2,4,8,16,32 cases were
checked exactly. The ordinary sources here change with r. This family
refutes a uniform primitive quadratic bound independent of the source;
it does not produce growing gain at one fixed source or prove any H1
statement.

## Padding an already captured root

The simpler repair

\[
 g(X)=a^2(X-M)^2+c^2,\qquad c\ne0,
\]

has content exactly gcd(a,c)^2: the leading and constant coefficients
reduce its content calculation to gcd(a^2,c^2). After full division,
write A=a/gcd(a,c), C=c/gcd(a,c). The primitive polynomial is
A^2(X-M)^2+C^2. Its source value is C^2, and its coefficient one-norm
is at least C^2. Therefore

\[
 \frac{2^{v_2(G(M))}}{\|G\|_1}\le1.                   \tag{3}
\]

This kills the proposed square-padding operation on an exact source root,
not arbitrary positive quadratic numerators. The first test used
M in {1,5,7,13,497502103} and (a,c) in
{(1,1),(5,8),(12,64),(21,12)}; full content and (3) held exactly.

## A split quadratic norm repair with arbitrarily high precision

The form U^2+7V^2 permits cancellation at two, unlike U^2+V^2 with
unequal valuations. Its elementary powers provide an explicit stronger
repair. Put

\[
 \pi=\frac{1+\sqrt{-7}}2,\qquad
 \pi^j=\frac{u_j+v_j\sqrt{-7}}2,\qquad j\ge1.
\]

The recurrence is

\[
 u_{j+1}=\frac{u_j-7v_j}2,\qquad
 v_{j+1}=\frac{u_j+v_j}2,\qquad u_1=v_1=1.
\]

Induction gives odd integers u_j,v_j with u_j congruent to v_j modulo
four and u_j^2+7v_j^2=2^{j+2}. In particular v_j is nonzero. For an
integer a define

\[
 P_{j,a}(X)=(2a(X-M)+u_j)^2+7v_j^2.                    \tag{4}
\]

It is strictly positive at every real X and takes the exact value
2^{j+2} at the original M. Thus its coefficient content t is a power
of two, since t divides that value. After full primitive division the
precision-to-height ratio is unchanged and equals

\[
 \frac{2^{j+2}}
 {(2|a|+|u_j-2aM|)^2+7v_j^2}.                         \tag{5}
\]

The coefficient one-norm formula in (5) follows by expanding the square;
its constant coefficient is positive. Over real a, the minimum of
2|a|+|u_j-2aM| is |u_j|/M for M>=1. Over integers, a minimum occurs
at zero or at the two integer neighbors of u_j/(2M), with sign agreeing
with u_j. This is a convex piecewise-linear function whose only breakpoints
are zero and u_j/(2M); checking those neighbors is exhaustive.

In particular every member of (4), even before imposing the integer
choice of a, satisfies

\[
 \frac{2^{v_2((P_{j,a}/t)(M))}}{\|P_{j,a}/t\|_1}
 \le\frac{u_j^2+7v_j^2}{u_j^2/M^2+7v_j^2}
 \le M^2.                                             \tag{6}
\]

This calculation prices this specified source-root padding family. It
does not prohibit an H1-dependent construction from forcing a contradictory
gain through additional arithmetic. For M=1 the ratio is at most one;
the constant choice a=0 reduces to the primitive polynomial one.

The exact first test minimized (5) over all integer a by the finite rule
above, then applied the complete reciprocal residue multiplier from
[[theory/g1_tower/L3885_fixed_source_reciprocal_moment_price/_index|lower moment source guards]] to the resulting primitive polynomial.
On each of the four original fixtures it used every distinct exponent
in {4,16,64,N_k,2N_k,2 bitlength(M)+8}. Representative nonconstant
outputs are:

| Fixture | j | Primitive source valuation | Coefficient height bits | Largest residue bits |
| --- | ---: | ---: | ---: | ---: |
| Unit | 64 | 62 | 62 | 123 |
| Unit | 66 | 66 | 66 | 127 |
| Shallow | 546 | 546 | 545 | 1169 |
| Shallow | 556 | 556 | 551 | 1165 |
| Core one | 282 | 282 | 282 | 485 |

Every seed-seven optimum was constant. The source value, exact integer
choice, full polynomial content, complete integral residue lift and
identity of the recovered primitive numerator all passed rational and
integer checks. Arbitrarily high literal source precision is thus
available in this family, but its primitive height and residue price
are not a growing source bound.

## Remaining construction and controls

The failed interlacing family has a concrete repair: more residue sign
changes with a positive numerator. Centered-plus-one padding fails its
full clearing test, and a raw sum-of-squares bound fails after odd-content
division. The split norm reaches high source precision but has the exact
price (5)-(6). These distinct outcomes leave the primitive high-precision
numerator branch open.

The next operation is to couple a source-selected positive numerator with
its least full residue multiplier and the actual image. For primitive
G and an odd pole denominator H, the exact multiplier is the least common
multiple of |P_i|/gcd(|P_i|,|G_H(-a_i)|), as derived in
[[theory/g1_tower/L3885_fixed_source_reciprocal_moment_price/_index|lower moment source guards]]. The unresolved estimate concerns this
combined quantity, the original source value and ||G||_1, across complete
H1 prefixes. The adaptive bank calculation in [[theory/g1_tower/L3886_paid_bank_residue_norm/_index|adaptive bank residues]]
shows why coefficient minima alone cannot replace useful precision.

The original seed-seven guard is still
Delta(u)=9(u-7)/4096=9(M-1)/512 and is zero at M=1. Constructing a
different positive polynomial does not make that old guard nonzero.
The signed reset 8(-1)=9(-1)+1 does not satisfy the positive-source
real inequalities. The quinary reset 32=25+7 satisfies analogous finite
algebra with the clearing prime five but has bounded depths. No estimate
above converts either control into an orbit contradiction. Integer
evaluation and full ordinary coefficient content, rather than formal
or two-adic realization alone, enter every claimed source price.

## Verification record

The argument is author-recorded. The finite exact controls are reproducible
through the shared evidence entry point named on the claim card. They
supply no independent review and no estimate on an infinite H1 source.
