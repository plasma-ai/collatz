---
name: research/spine_potential/g1_tower_kill_l527/normalized_tail/integral_sources/full_fibers/arithmetic_scope
desc: |
  Conditional first-minimum and spacing arguments, exact metric controls,
  and clock minors isolate the source arithmetic still needed for escape.
tags: []
sources: []
created: 2026-10-27T22:38:00Z
updated: 2026-10-28T02:40:37Z
---

# research/spine_potential/g1_tower_kill_l527/normalized_tail/integral_sources/full_fibers/arithmetic_scope

These are author-derived conditional arguments and exact controls for
[[theory/g1_tower/L3306_full_source_metric_criterion/_index|L3306's complete source metric]].
They do not establish a cofinal
metric estimate for a literal reset word. The
[logical scope discussion](logical_scope.md) retains the distinction
between a missing arithmetic input and a prohibition on finding one.
The [volume and bank-duality analysis](volume_duality/_index.md)
keeps the odd index, exact integral evaluation kernel, functional
content and actual divergent-bank drift in the same normalization.
It proves those identities without supplying their cofinal estimates.

## Universal norm domination and legal approximation

The norm hypothesis in L3306 holds for every integral source combination,
at the same fixed bank Y. An inequality only on the displayed basis
rows is insufficient. For example, take Y=1, V0=0 and

$$
 I=\begin{pmatrix}1&0\\0&1\\1&1\end{pmatrix},\qquad
 G=\begin{pmatrix}1&1/10&0\\1&0&1/10\\-2&0&0\end{pmatrix}.
$$

Each basis image obeys |u+v|<=||G_i||_1. But the integral combination
s=(1,0,1) has value 3 and graph norm 11/10. Its quotient metric is

$$
 S=\frac1{160200}
 \begin{pmatrix}1001&-601\\-601&1001\end{pmatrix}.
$$

The independent unit images have squared costs 1001/160200. Using
basis-only domination would therefore give the false conclusion
1<=sqrt(3*1001/160200). The source identity proves the needed universal
inequality for actual polynomial graphs; cancellation between arbitrary
graph rows must not be ignored.

In odd kernel approximation the denominator must be an odd integer.
For a nonnegative error coefficient T and requested error epsilon>0,
q=2 ceil(T/epsilon)+1 works: coordinate rounding in multiples of 1/q
has total graph error at most T/q<epsilon. In contrast, 2T+1 need
not be integral. At T=1/6 it equals 4/3; rounding -1 down in those
steps gives -3/2, with an illegal even denominator. This is a
legality requirement, not an assertion that the real minimum is attained.

## Root-line index and a sufficient escape test

Let M be the full two-primary image lattice, of index 2^beta in Z^2,
and suppose an ordinary integer Y is compatible at precision V:

$$
 M\subseteq\Lambda=\{(u,v)\in\mathbb Z^2:uY+v\equiv0\pmod{2^V}\}.
$$

The primitive root line L=Z(1,-Y) lies in Lambda. Since
[Lambda:M]=2^(beta-V), the injection
L/(L intersect M) into Lambda/M gives

$$
 L\cap M=2^sL,\qquad 0\leq s\leq\beta-V.
$$

Every nonroot image has ordinary integer value of absolute size at
least 2^V. The universal graph inequality and odd approximation
transfer this lower bound to the complete quotient norm. The index
argument supplies no reverse bound on s and no equality M=Lambda.

Now suppose the quotient Euclidean norm C2 obeys, on every
positive-integer root line,

$$
 C_2(h)\geq A|h|_2,\qquad \det K\leq\Theta\,3^{4n},
$$

where K is a lattice Gram matrix. A Gauss-reduced matrix
(a,c;c,b) has a<=b and 2|c|<=a, hence det K>=3a^2/4.
Its first vector h1 therefore satisfies

$$
 C_2(h_1)\leq U=(4\Theta/3)^{1/4}3^n.
$$

The Euclidean escape condition

$$
 \lambda_1^{\rm Eucl}(M)>U/A
$$

forces h1 off every positive-integer root line. If, in addition,
max(1,Y)sqrt(N_graph) U<2^V, the strict slack permits an actual odd
source lift with nonzero value at Y, and integer size closes the
contradiction. This is sufficient; no converse or equivalence with
L527 is proved.

Two exact metric families delimit this argument. First, for D>=2 put

$$
 M_D=\{v\equiv u\pmod{4^D}\},\qquad
 C_2(u,v)^2=(u+v)^2+(9/4)^{2D}(u-v)^2.
$$

The determinant of its lattice Gram matrix is 4*3^(4D).
On v=-Yu, Y>=1, the root-line bound holds with A=(9/4)^D.
The shortest Euclidean vector is (1,1), and it is also a metric
shortest vector, with cost 2: any vector off u=v has
|u-v|>=4^D. Taking n=D and Theta=4, the escape threshold U/A is
(16/3)^(1/4)(4/3)^D>sqrt(2). Thus this escape condition fails,
although the first form Y+1 avoids every positive-integer root and
is cheap. These data are an abstract norm model, not a claimed
compatible positive Collatz bank.

Second, a nested family can retain one fixed integer bank. Set

$$
 \begin{split}
 Y&=1,\quad V=2D,\quad M_D=\{u+v\equiv0\pmod{4^D}\},\\
 C_2(u,v)^2&=(9/8)^{2D}(u+v)^2+2^{2D}(u-v)^2.
 \end{split}
$$

In the basis (1,-1),(4^D/2,4^D/2), its Gauss matrix is
diag(4*4^D,(81/4)^D), again of determinant 4*3^(4D).
The graph h maps to ((9/8)^D(u+v),2^D(u-v)) and dominates
|u+v| for every real h. All positive root lines have lower bound
A=2^D. The first vector remains the same integer root at every
cut; the second is too expensive for the closing criterion.
Thus the displayed anisotropy, determinant and nesting conditions
are compatible with the integer world. Stronger literal-source
estimates remain possible.

## Cofinal precision needs a spacing hypothesis

Let X be in Z_2, let nonnegative integer precisions V_i increase to
infinity, and let integral
rank-two lattices M_i be contained in

$$
 \Lambda_{V_i}(X)=\{(u,v):v-Xu\in2^{V_i}\mathbb Z_2\}.
$$

Suppose positive thresholds T_i satisfy, eventually,

$$
 T_iT_{i+1}<2^{V_i},\qquad V_i-\log_2T_i\longrightarrow+\infty.
$$

If lambda1(M_i)<=T_i at every sufficiently late i, choose nonzero
short vectors p_i. Their consecutive determinants are divisible by
2^V_i, but have absolute value at most T_i T_(i+1)<2^V_i.
They vanish, so all those vectors lie on one fixed primitive
integer line p=(q,r). Write p_i=k_i p. Then

$$
 v_2(r-Xq)\geq V_i-v_2(k_i)
 \geq V_i-\log_2T_i+\log_2|p|_2\longrightarrow+\infty.
$$

Thus r=Xq. The nonzero primitive vector cannot have q=0, and X
is rational. Contrapositively, irrational X forces lambda1(M_i)>T_i
cofinally. No nesting of the M_i is needed.

For 0<c<1/2, thresholds T_i=C 2^(cV_i) work if
limsup V_(i+1)/V_i<1/c-1. Neither this spacing nor the required
metric rates follows from cofinal rank. L3312 gives a literal H1
source with unbounded successive normal-degree ratios, together
with a paid first-form repair for that particular family.

At all integer precisions, irrationality does imply
lambda1(Lambda_V(X))>2^(V/2-1) infinitely often, by the same
argument with V_i=i. It does not imply such a bound on an arbitrary
sparse cofinal sequence. For example,

$$
 X=\sum_{j\geq1}2^{j!}
$$

is irrational: its binary digits have unbounded zero gaps and
infinitely many ones, so are not eventually periodic. At
V=(k+1)!, the truncation vector
(1,sum_(j<=k)2^(j!)) belongs to Lambda_V(X) and has norm less
than 2^(k!+1) for k>=2. This is below 2^(cV) eventually for
every fixed c>0. Noninteger rational X also has a bounded rational
root vector. Neither control is asserted to be a literal reset source.

## The real-place lower bound charges the full prefix

Let the full source series f be analytic on a neighborhood of
|z|<=r, where r>xi=2/3. Put S=f(xi), F_r=max_(|z|=r)|f(z)|.
Let B,C have degree at most n, let Bf-C have contact order at
least N, and suppose u=3^n B(xi), v=3^n C(xi) obey uY+v=0.
For the weighted coefficient norm ||B||_xi=sum |B_j|xi^j put
Cfull=3^n(||B||_xi+||C||_xi).

The maximum principle applied to (Bf-C)/z^N, followed by the
degree bound on B,C, gives

$$
 C_{\rm full}\geq
 \frac{|u|\,|S+Y|}{\max(1,F_r)}
 (r/\xi)^{N-n}.
$$

Indeed, the value at xi is B(xi)(S+Y), whereas the circle norm
of Bf-C is at most
max(1,F_r)(r/xi)^n Cfull/3^n. For the complete original-prefix
graph n=D+o+d and N=L+o+d, so the exponent is L-D.
Removing the prefix before charging it would change this bound.
At anchor zero, f=z^d Phi and Y=2^d M give
Phi_2(2/3)=-(3/2)^dY=-3^dM; Y and M cannot be interchanged.
Useful asymptotic bounds and analyticity for arbitrary H1 sources
remain additional inputs. Weakness of this estimate does not
refute all real-place approaches.

## Normalization does not by itself remove height

Write formal convergents as v_i=(P_i,Q_i), with
v_i=a_i v_(i-1)+v_(i-2), and let l_i be the leading coefficient
of Q_i. After making the denominators monic, w_i=v_i/l_i obeys

$$
 w_i=\alpha_i w_{i-1}+\beta_i w_{i-2},\qquad
 \alpha_i=a_i l_{i-1}/l_i,\quad \beta_i=l_{i-2}/l_i.
$$

The normalized Wronskian is plus or minus 1/(l_i l_(i-1)), and

$$
 \prod_{i=m+2}^{n}\beta_i
 =\frac{l_m l_{m+1}}{l_{n-1}l_n}.
$$

Elementary telescoping therefore leaves endpoint denominators.
A useful primitive-transition bound would require further arithmetic,
not just this identity. Finite poor approximants do not imply that
later cuts fail.

Larger support gaps also do not force each normalizing minor to
be a pure power of the coefficient clock. Define c[p_j]=y^j,
other coefficients zero, p_0=0 and t_j=popcount(j) modulo two.
For the square-gap schedule p_j-p_(j-1)=(j+1)^2+t_j,
the matrix T_D=(c[D+r-s])_(0<=r,s<D) has

$$
 \det T_{51}=y^{183}(-1-y^2+3y^3-3y^4+y^5).
$$

For p_j-p_(j-1)=2^j+t_j, it has

$$
 \det T_{65}=y^{324}(1+y).
$$

Both specialize at y=2 to a power of two times 3. Replacing the
series by Phi(z^K) and D by KD splits the matrix, after equal
row and column permutations, into K identical blocks. Its
determinant is the Kth power of the original determinant.
Thus arbitrarily large minimum support gaps still allow an odd
cofactor 3^K. This is a family of exact finite counterexamples,
not a cofinal failure theorem for one word or for every source.
The [evidence entry point](evidence/_index.md) reconstructs both
polynomial determinants and independently checks their integer
specializations, together with the metric and denominator controls.
