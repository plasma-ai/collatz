---
name: research/spine_potential/no_nontrivial_t_cycles_l526/routes/order_carrier_omission_path/ideal_relation/all_cut_cancellation
title: All-cut cancellation and the remaining scalar norm estimate
desc: |
  Combining every ordered cut removes the rational substitution's
  denominator, but the raw norm has unavoidable quadratic dyadic content.
  Exact normalization, primitive coefficients and a common-factor repair
  retain every conductor component. A separated absolute-value majorant
  still cannot supply the strict scalar saving.
tags: []
sources: []
created: 2026-10-21T00:00:00Z
updated: 2026-10-21T12:18:37Z
---

# All-cut cancellation and the remaining scalar norm estimate

[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/order_carrier_omission_path/ideal_relation/_index|..]]

[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/order_carrier_omission_path/ideal_relation/all_cut_cancellation/evidence/_index|evidence/]]: Reconstructs thirteen fixed exponent words, primitive full-rank
coefficients, polynomial rank loss, exact dyadic normalization and
the common-factor repair with full norms. Signed integral and positive
rational controls distinguish global divisibility from size.

***

This is author-recorded work by Plasma AI. The intended output is a
nonzero integer divisible by the original conductor squared, of absolute
value smaller than that square, on the exact integral complement of the
[combined sketch](../../../../whole_conductor_sketch.md). The construction
below cancels the denominator of the
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/order_carrier_omission_path/ideal_relation/contracting_substitution/_index|contracting
substitution]] before taking a norm. Its primitive coefficients, rank loss,
dyadic normalization and a repair covering every rank are explicit.
The attempted absolute-value estimate fails in the stated direction.
No new integral class is excluded and no source floor is consumed.
Every word in the sketch's \(\Omega\) has \(K\ge2\) and is
nonconstant: a positive integral one-letter cycle forces \(e_0=2\),
while a longer constant word is not primitive.

## Exact ordered cuts and global integrality

Let \(w=(e_i)_{i<K}\) have positive integer letters, \(K\ge2\),

\[
 A=\sum_i e_i,\quad \Delta=2^A-3^K,\quad
 S(T)=T^K-2^A,\quad R=\mathbb Z[T]/(S),\quad
 \eta=T\bmod S,\quad h=3-\eta.
\]

Unless a narrower domain is stated, the algebraic identities also hold
for signed rational cycles. Write \(E_{i,j}=\sum_{t<j}e_{i+t}\),
with cyclic indices, and

\[
 B_i(T)=\sum_{j=0}^{K-1}2^{E_{i,j}}T^{K-1-j},\quad
 a_i=B_i(3)/\Delta,\quad
 \Gamma_i(T)=-\sum_{j=0}^{K-1}2^{E_{i,j}}a_{i+j}T^{K-1-j}.
                                                        \tag{1}
\]

Every \(a_i\) has 2-adic valuation zero. The complete unit-forcing
rows \(2^{e_i}a_{i+1}=3a_i+1\), including the closing row, give

\[
 B_i=(3-T)\Gamma_i-a_iS,\qquad
 T B_i-2^{e_i}B_{i+1}=S.                                  \tag{2}
\]

Put \(\beta_i=B_i(\eta)\), \(\gamma_i=\Gamma_i(\eta)\).
Then \(\beta_i=h\gamma_i\) and \(N(h)=-\Delta\), where

\[
                  N(x)=\prod_{z^K=2^A}x(z)
\]

is the determinant on the entire rank-\(K\) algebra. No irreducible
factor is selected. On global denominator one, all \(a_i\) are
integers, hence \(\gamma_i\in R\). This is stronger than being
integral only at primes of the original conductor.

## Degree-one cancellation and its primitive coefficient

Let \(C\) have column \(i\) equal to the ascending coefficient
vector of \(B_i\). Choose an integer solution of

\[
        \sum_i\lambda_iB_i(T)=c(T-3).                       \tag{3}
\]

Evaluation at 3 and then (2) give the exact polynomial identities

\[
        \sum_i\lambda_i a_i=0,\qquad
        \sum_i\lambda_i\Gamma_i=-c.                        \tag{4}
\]

For \(F=(\eta^2+9)/(2\eta)\), one has

\[
 2\eta(F-3)=h^2,\quad
 X=\sum_i\lambda_i\bigl(\beta_i^2+2\eta B_i(F)\bigr)
   =\sum_i\lambda_i\beta_i^2+c h^2=h^2Z,\quad
 Z=\sum_i\lambda_i\gamma_i^2+c.                            \tag{5}
\]

Thus \(X\in R\) without localization. On global integrality,

\[
             Z\in R,\qquad N(X)=\Delta^2N(Z),\qquad
                         \Delta^2\mid N(X).                 \tag{6}
\]

The denominator cancellation has also eliminated \(F\) from (5).
Its contraction of complex radii supplies no further bound on this
expression by itself.

When \(C\) is invertible, the rational kernel of

\[
                 M=[C\mid(3,-1,0,\ldots,0)^{\mathsf T}]
\]

has dimension one. Its signed maximal minors give a kernel vector;
dividing by their positive gcd gives its primitive integer generator.
Every integer solution is an integer multiple of that generator.
In particular there is no uncharged high-dimensional optimization
in (3). Multiplication by \(t\ne0\) scales the norm by \(t^K\).
After stripping powers of 2 from the norm, it scales its absolute
value by \(\operatorname{odd}(|t|)^K\ge1\).

The global integral premise supplies an exact common-minor factor.
Use the integral change of order

\[
 \xi=\eta/2,\quad \widehat R=\mathbb Z[\xi]
       \simeq\mathbb Z[T]/(T^K-2^{A-K}),\quad
 \widehat B_i(T)=2^{-(K-1)}B_i(2T),\quad
 \widehat\Gamma_i(T)=2^{-(K-1)}\Gamma_i(2T).                \tag{7}
\]

The coefficients of \(\widehat B_i\) are integers because
\(E_{i,j}\ge j\). On denominator one the same holds for
\(\widehat\Gamma_i\). Their relation is

\[
 \widehat B_i=(3-2T)\widehat\Gamma_i
                      -2a_i(T^K-2^{A-K}).                  \tag{8}
\]

Let \(\widehat C,G\) be their coefficient matrices and \(H\)
be multiplication by \(3-2\xi\). On global integrality,

\[
 \widehat C=HG,\qquad \det H=-\Delta,\qquad
 [\widehat C\mid H\mathbf e_0]=H[G\mid\mathbf e_0].       \tag{9}
\]

Every maximal minor on the left is therefore divisible by
\(\Delta\). More precisely, if \(D_G\) is the positive gcd
of the maximal minors of \([G\mid\mathbf e_0]\), then the
primitive constant in the normalized version of (3) has magnitude

\[
                 |c'|=|\det G|/D_G,\qquad
                       c'=c/2^{K-1}.                       \tag{10}
\]

This is an exact consequence of the integer lift before any relaxation.
It is not a smallness estimate for \(\det G/D_G\), the other
primitive coefficients, or their quadratic norm. The rational controls
below do not inherit the factor in (9).

## The raw norm is too large, and legal normalization

The constant coefficient of (3) shows

\[
            2^{A-\max_i e_i}\mid c,\qquad 2^{K-1}\mid c.   \tag{11}
\]

Indeed every constant coefficient \(B_i(0)=2^{A-e_{i-1}}\)
has that divisibility, and 3 is odd. In (7), write
\(\widehat\beta_i=\widehat B_i(\xi)\) and
\(\widehat\gamma_i=\widehat\Gamma_i(\xi)\). Formula (5) is

\[
 X=2^{K-1}\widehat X,\qquad
 \widehat X=2^{K-1}\sum_i\lambda_i\widehat\beta_i^2+c'h^2
           =h^2\widehat Z,\qquad
 \widehat Z=2^{K-1}\sum_i\lambda_i\widehat\gamma_i^2+c'.     \tag{12}
\]

Here \(\widehat X\in\widehat R\) for every word, while
\(\widehat Z\in\widehat R\) follows from global integrality.
The two rational algebras are isomorphic under \(\eta=2\xi\),
so their full norms agree. In particular

\[
       N(X)=2^{K(K-1)}N(\widehat X),\qquad
                         N(\widehat X)\in\mathbb Z.        \tag{13}
\]

For \(K\ge5\) and \(A<2K\), a nonzero raw norm satisfies

\[
        |N(X)|\ge2^{K(K-1)}\ge2^{4K}>\Delta^2.             \tag{14}
\]

This refutes the proposed raw-norm saving on every nonzero instance
in that corridor, without assuming an integral cycle exists. Zero
norms do not supply the intended certificate either.

Division by the known power of 2 is legitimate. More generally, for
\(N(X)\ne0\), put

\[
              J=N(X)/2^{v_2N(X)}\in\mathbb Z\setminus\{0\}.
                                                                  \tag{15}
\]

Since \(\Delta\) is odd, (6) gives \(\Delta^2\mid J\)
on denominator one. The repaired sufficient test is
\(0<|J|<\Delta^2\). The failure of (14) does not refute this
different estimate.

## Rank loss is real, and the degree-one norm is zero there

Let \(f=\gcd(B_0,S)\) be monic and \(d=\deg f\).
The monic integer-factor property gives \(f\in\mathbb Z[T]\).
Equation (2) shows that the cut columns span the principal ideal
generated by \(\beta_0\) over \(\mathbb Q\), so

\[
                          \operatorname{rank}C=K-d.        \tag{16}
\]

If \(d>0\), each \(B_i\) vanishes at any root \(z\) of
\(f\), while \(z\ne3\). Equation (3) forces \(c=0\).
Then (5) vanishes at \(z\) for every solution: \(N(X)=0\).
A nonzero algebra element is insufficient in this reducible algebra.

The primitive positive word \((2,3,2,1)\) has

\[
 \Delta=175,\quad (a_i)=(41,37,17,19)/25,\quad
 B_0=(T+4)(T^2+32),\quad f=T+4.
\]

Its primitive degree-one kernel is \((\lambda,c)=(1,-1,2,-2,0)\).
It gives \(X\ne0\) but \(N(X)=0\). Rank loss also occurs
strictly inside the positive corridor: take

\[
 w=(1,2,2)^2(2,1,2)^2,\quad (K,A)=(12,20),\quad
 \Delta=517135,\quad f=T^3+32.
\]

This word is primitive and rational with denominator greater than one.
These are rank controls, not positive integral counterexamples. No
rank-loss theorem at denominator one is inferred from them.

If \(\gcd(K,A)=1\), \(S\) is irreducible over \(\mathbb Q\):
choose \(Au+Kv=1\), put \(\theta=\eta^u2^v\), and obtain
\(\theta^K=2\), \(\theta^A=\eta\). Eisenstein gives degree
\(K\). Thus \(d=0\) on this cell, but irreducibility alone does
not prove nonvanishing of the quadratic \(Z\).

## A repair retaining every rank and every conductor component

For any nonconstant word, \(d\le K-2\). Otherwise the monic
degree-\(K-1\) polynomials \(B_i\) would all equal \(f\);
their next coefficients \(2^{e_i}\) would make every letter equal.
Since the cut span consists of all multiples of \(f\) of degree
less than \(K\), there are integers \(\lambda_i,c\), with
\(c\ne0\), satisfying

\[
             \sum_i\lambda_i B_i=c(T-3)f(T).               \tag{17}
\]

One can compute a rational solution and clear its denominators.
For \(d>0\) this does not assert that an individually primitive
rational basis generates the entire integer kernel, nor that its
\(c\) is minimal. All resulting coefficient costs remain charged.
Evaluation at 3 gives \(\sum\lambda_i a_i=0\), and (2) gives
\(\sum\lambda_i\Gamma_i=-cf\).

Define the integral polynomial value

\[
 Q_f=(2\eta)^d f\left(\frac{\eta^2+9}{2\eta}\right)
     =\sum_{j=0}^d f_j(\eta^2+9)^j(2\eta)^{d-j}\in R.     \tag{18}
\]

All roots of \(S\) have \(v_2(z)=A/K\ge1\). In (18)
the monic leading term has valuation zero; every lower term has
positive valuation. Hence \(v_2Q_f(z)=0\) at every root,
and \(N(Q_f)\) is a nonzero odd integer. When \(\Delta>0\),
the complex contraction \(|F(z)|<|z|\) gives another explanation
of nonvanishing: every root of \(f\) lies on \(|z|=2^{A/K}\).

For an integer \(L\ge0\), set

\[
 X_L=2^L(2\eta)^d\sum_i\lambda_i\beta_i^2+c h^2Q_f
       =h^2Z_L,\qquad
 Z_L=2^L(2\eta)^d\sum_i\lambda_i\gamma_i^2+cQ_f.           \tag{19}
\]

At \(L=0\), this is the cleared all-cut substitution with (17).
The additional \(L\) only charges a scale to the quadratic part;
it is not claimed to improve height. On denominator one,
\(Z_L\in R\) and \(\Delta^2\mid N(X_L)\).
At the old common roots the first summand vanishes and the second
does not, so the old rank-loss zero has been removed.

There is also a complete nonvanishing choice. At every 2-adic root,
each term of \(\Gamma_i(z)\) has valuation at least \(K-1\),
since \(E_{i,j}\ge j\), \(v_2(a_i)=0\) and \(A/K\ge1\).
Write \(v=v_2(c)\), and choose explicitly

\[
 L=\max\left\{0,\left\lfloor
       v-d(1+A/K)-2(K-1)\right\rfloor+1\right\}.          \tag{20}
\]

The first summand of \(Z_L\) then has valuation strictly greater
than \(v\), while \(cQ_f\) has valuation exactly \(v\).
Therefore every component is nonzero and

\[
           v_2N(X_L)=Kv,\qquad
           J_L=N(X_L)/2^{Kv}\in\mathbb Z\setminus\{0\}.
                                                                  \tag{21}
\]

On denominator one, \(\Delta^2\mid J_L\). This works on the
whole nonconstant domain, with no coprime-cell restriction or discarded
factor. It supplies nonvanishing and an exact scalar; it supplies no
upper bound smaller than \(\Delta^2\).

## Why the separated majorant still fails

The natural absolute-value estimate for (19) is

\[
 |N(Z_L)|\le U_L:={}
 \prod_{z^K=2^A}\left(
   2^L|2z|^d\sum_i|\lambda_i|\,|\gamma_i(z)|^2
           +|c|\,|Q_f(z)|\right).                         \tag{22}
\]

It retains every coefficient and conjugate, but it necessarily obeys

\[
 \frac{U_L}{2^{Kv}}\ge
      \left(\frac{|c|}{2^v}\right)^K |N(Q_f)|\ge1.         \tag{23}
\]

The desired comparison is

\[
 0<|J_L|<\Delta^2
       \quad\Longleftrightarrow\quad
                 0<|N(Z_L)|/2^{Kv}<1.                    \tag{24}
\]

Thus (22) cannot prove (24), even after the exact dyadic charge has
been removed. This is a theorem about that majorant, not a lower
bound on the actual absolute norm. It does not rule out cancellation
between the two summands of \(Z_L\), or another arithmetic operation.
For degree one \(f=1\), it already applies with \(L=0\) whenever
\(v_2(c)<2(K-1)\); equivalently \(v_2(c')<K-1\) in (12).
Choosing (20) covers the remaining coefficient valuations at an
explicit scale cost.

The finite evidence reconstructs the negative integral controls
\((1,2)\) and \((1,1,1,2,1,1,4)\), repeated trivial words,
positive rational words, and both rank-loss witnesses. For \((1,2)\),
the primitive coefficients are \((7,-5;2)\) and \(J=-1151\).
For \((1,2,2)\), they are \((4,3,-7;-8)\) and \(J=85439\),
which is not divisible by \(\Delta^2=25\). For the seven-letter
negative integral cycle, \(J/\Delta^2\) has absolute value
\(589881969794819058513511041967200489155\).
These show the exact distinction between denominator removal,
global divisibility and a size bound; they do not refute an unproved
estimate restricted to positive integral cycles.

## Post-mortem and the remaining link

The all-cut operation achieves the proposed denominator cancellation.
Its raw norm has a quadratic dyadic factor that makes the intended
raw comparison false. Removing that factor is legal and retains the
original conductor. The primitive coefficient direction is rigid on
full rank; global integrality gives the exact common-minor factor (9)
but no sufficient height estimate. Rank loss defeats the degree-one
norm, and (17)--(21) repair it without losing a conductor component.
The fully charged absolute-value estimate then fails by (23).

No hardest whole-domain link has moved, and the exact surviving
integral complement is unchanged. A useful retry must prove a
cancellation estimate for the actual \(Z_L\), using the positive
integer unit-forcing states and the primitive coefficient data, or
replace this scalar construction. Another radius contraction, a
smaller uncharged coefficient vector, a proper field norm, or the
separated majorant (22) cannot supply the missing implication.
No such cancellation inequality is established here, and merely
naming (24) is not an easier replacement proof sketch for L526.
