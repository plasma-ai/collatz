---
name: theory/g1_tower/L3891_full_prefix_packets/_proof
desc: "All-overlap contact gcd, complete Hessenberg expansion and a sparse repair of a vanishing prefix derivative."
tags: []
sources: []
created: 2026-10-28T04:10:04Z
updated: 2026-10-28T04:10:04Z
---

# theory/g1_tower/L3891_full_prefix_packets/_proof

***

This is an author-recorded algebraic proof. Let \(n\ge2\),
\(1\le r<n\), \(B=2^J\), \(J\ge0\), and \(z\) be an integer.
For integers \(A_0,\ldots,A_r\), set
\[
 f(q)=A_0+\sum_{k=1}^r A_kq^k+Bq^n-Bzq^{n+1}\pmod{q^{2n}}.
                                                               \tag{1}
\]
An orbit packet uses \(z=-2(2^g-1)\), \(g\ge1\), with a legal
positive source prefix satisfying \(\sum_{k=0}^rA_k=B-1\).
The algebraic statements do not require that additional restriction.

## Complete maximal-minor gcd

The contact row indexed by \(1\le l<n\) is
\[
 B(P_l-zP_{l-1})+\sum_{k=l}^r A_kP_{n+l-k}=0.
                                                               \tag{2}
\]
At an odd prime not dividing \(z\), columns \(0,\ldots,n-2\)
give an upper triangular minor with diagonal \(-Bz\), a unit.
If the prime divides \(z\), columns \(1,\ldots,n-1\), reduced
modulo that prime, give an upper triangular minor with diagonal
\(B\), again a unit. Hence
\[
 \operatorname{odd}(g_{\min})=1.
                                                               \tag{3}
\]
At a normal cut, [[theory/g1_tower/L3890_contact_content_split/_index|L3890]]
therefore gives \(K=\operatorname{odd}(h_n)\).
There is no separation assumption such as \(n\ge2r\) in (3).
The absence of deposits after \(n+1\) in the contact window is essential.

## Every prefix convolution term

Reverse the columns of the Hankel matrix. Its lower part is the
bidiagonal matrix with diagonal \(B\) and subdiagonal \(-Bz\);
the upper part contains the whole prefix. Let \(D_m\) be its
leading \(m\)-square determinant, with \(D_0=1\). First-row
expansion of this upper Hessenberg matrix gives, for \(m\le n\),
\[
 D_m=\sum_{k=1}^m(Bz)^{k-1}f_{n-k+1}D_{m-k}.
\]
Extend the resulting scalar recurrence beyond \(n\) if desired,
and set \(d_m=D_m/B^m\). Its generating function is
\[
 \sum_{m\ge0}d_mt^m=
 \frac1{1-t-\sum_{k=1}^r(A_k/B)z^{n-k}t^{n-k+1}}.
                                                               \tag{4}
\]
Expanding in powers of the prefix term, followed by
\((1-t)^{-j-1}\), gives the complete finite formula
\[
 d_n=1+\sum_{j=1}^{\lfloor n/(n-r+1)\rfloor}B^{-j}
 \sum_{\substack{1\le k_1,\ldots,k_j\le r\\
                 K_0=k_1+\cdots+k_j\ge(j-1)n+j}}
 \binom{K_0-(j-1)n}{j}z^{jn-K_0}\prod_{\ell=1}^j A_{k_\ell}.
                                                               \tag{5}
\]
The tuples are ordered. The Hankel determinant is
\[
 h_n=(-1)^{n(n-1)/2}B^n d_n.                             \tag{6}
\]
The summands can cancel. Retaining the first \(r=15\) coefficients
of the actual seed \(9\), inserting the packet at \(n=16\), and
taking \(z=-2\), gives successive terms
\[
 1,-19/8,31/2,-397/8,70,-56,28,-8,1.
\]
Their sum is \(-1/2\); the complete odd index is one. This is a
modified continuation, not the seed's actual future.

If \(n\ge2r\), only \(j=1\) contributes, so
\[
 h_n=(-1)^{n(n-1)/2}B^{n-1}
 \left(B+z^{n-r}V_r(z)\right),\quad
 V_r(z)=\sum_{k=1}^r kA_kz^{r-k}.                        \tag{7}
\]
For nonzero \(z\), \(V_r(z)=z^r[tA'(t)]_{t=1/z}\).
With the legal prefix \(A(q)=3q^2+4q^3\), \(B=8,z=-2\),
one has \(V_3(-2)=0\). Thus \(|h_n|=8^n\) and \(K=1\)
for every \(n\ge6\). A nonempty prefix need not produce a large
odd dividend.

## A contact pair surviving the zero derivative

Assume \(n\ge2r\) and \(z\ne0\), and define
\[
 D=\sum_{k=1}^r A_kz^{r-k},\quad
 U(q)=\frac{D-z^rA(q)}{1-zq},\quad
 P=U+Bz^rq^n,\quad C=A_0P+A U+BDq^n.
                                                               \tag{8}
\]
The numerator of \(U\) vanishes at \(1/z\); its coefficients are
\[
 U_j=\sum_{k=j+1}^r A_kz^{r+j-k}\quad(0\le j<r).
\]
Thus \(\deg U<r\) and \(\deg C\le n\). Substituting (8), the
terms of order \(n\) cancel by the defining relation for \(U\),
leaving exactly
\[
 Pf-C=B^2z^rq^{2n}(1-zq).                              \tag{9}
\]
This holds whether \(V_r(z)\) vanishes or not. In the zero-derivative
example, division by \(-2\) gives
\(P=-1+2q+8q^2-32q^n\), with weighted one-norm
\((53/9)3^n+32\cdot2^n\) at multiplier three.

For nonnegative \(A_k\), put \(x=2/3\) and assume \(|z|x>1\).
Summing the absolute coefficient geometric series yields
\[
 \|P\|_{\omega,1}\le
 |z|^r\left[\frac{3^nA(x)}{|z|x-1}+B2^n\right].        \tag{10}
\]
At \(z=-2\), writing \(B=2^J\) and \(S_r=A_0+A(2/3)\), this implies
\[
 \frac{\|P\|_{\omega,1}}{3^n2^J}
 \le3S_r2^{r-J}+2^r(2/3)^n.                            \tag{11}
\]
There is no hidden constant depending on the growing prefix.

Changing the whole source by a sign changes \(h_n\) by that sign
to power \(n\), and changes no absolute index. The determinant and
contact identities are independent of the odd multiplier \(a\).
The size estimate (10) uses \(|z|(2/a)>1\); at \(a=5,z=-2\)
that hypothesis fails and (10) is not transferred. The next claim's
actual-source bound explains why none of these packet formulas,
including the overlapping case, is itself a cofinal H1 supplier:
[[theory/g1_tower/L3892_full_tail_schur/_index|the full later tail must remain]].
