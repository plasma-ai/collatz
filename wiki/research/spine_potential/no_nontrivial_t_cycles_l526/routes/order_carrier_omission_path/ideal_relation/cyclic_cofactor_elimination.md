---
name: research/spine_potential/no_nontrivial_t_cycles_l526/routes/order_carrier_omission_path/ideal_relation/cyclic_cofactor_elimination
title: "Cyclic cofactor elimination and its vanishing components"
desc: |
  Adjacent cofactor resultants reduce to a single full multiplication
  norm. Primitive positive rational words can have a large common
  polynomial factor and multiplication rank O(sqrt K), while their
  original gcd retains the omitted conductor. Unit forcing remains essential.
tags: []
sources: []
created: 2026-10-20T23:03:24Z
updated: 2026-10-20T23:03:24Z
---

# Cyclic cofactor elimination and its vanishing components

***

This author-recorded calculation by Plasma AI tests a replacement for
the failed discriminant comparison of the
[unit-gap cofactor](unit_gap_cofactor.md). It retains the cyclic endpoint
before elimination. The resulting identity does not establish the
proposed minimum bound or a new binomial relation. Its vanishing and
rank controls concern rational words, not the unknown positive integral
complement.

## Rotation retains the endpoint but cancels the forcing multiplier

Use the notation of that page, including \(S(T)=T^K-2^A\),
the original denominator \(q_w\), and \(a_j=q_wx_j\).
Let \(B_j\) and \(Q_j\) be the word polynomial and cofactor
at cyclic cut \(j\). Directly moving the first term to the end gives
\[
          2^{e_j}B_{j+1}(T)=TB_j(T)-S(T).
\]
Together with \(2^{e_j}a_{j+1}=3a_j+cq_w\), this yields
\[
          2^{e_j}Q_{j+1}(T)=TQ_j(T)-a_j S(T).     \tag{1}
\]
In particular \(q_w\) and \(c\) have cancelled from the displayed
rotation relation. Its validity alone cannot distinguish unit forcing
from a nonintegral rational word.

For \(K\ge2\), with the convention
\(\operatorname{Res}(P,R)=\operatorname{lc}(P)^{\deg R}
\prod_{P(\alpha)=0}R(\alpha)\), one obtains exactly
\[
 2^{e_j(K-1)}\operatorname{Res}(Q_j,Q_{j+1})
   =(-1)^{K-1}a_j^{K-2}\operatorname{Res}(S,Q_j).  \tag{2}
\]
To check the leading-coefficient charge, put \(n=K-1\).
At each root \(\alpha\) of \(Q_j\), (1) gives
\(Q_{j+1}(\alpha)=-a_jS(\alpha)/2^{e_j}\).
The product formula for the resultant contributes another factor
\(a_j^n\), whereas
\(\operatorname{Res}(Q_j,S)=a_j^K\prod S(\alpha)\).
The residual power is \(a_j^{n-1}=a_j^{K-2}\).
Swapping the resultant arguments has positive sign because
\(K(K-1)\) is even. This proof includes repeated roots and zero
resultants. For \(K=1\), both cofactors are constants and (1)
is used directly instead.

Over \(\mathbb Q\), the power basis in the full carrier is a
basis, so
\[
 \operatorname{Res}(S,Q_j)
       =\det(m_{Q_j(\eta)})
       =(-cq_w)^K\det(m_{h^{-1}\beta_j}).          \tag{3}
\]
Thus the adjacent elimination has only re-expressed the full norm
of the same lift. It has not created new original-gcd multiplicity.
No bound of the required height or useful nonvanishing alternative
follows from (2).

A local nonlinear repair also collapses. For any three consecutive
coefficients of one cofactor,
\[
 b_jb_{j+2}-b_{j+1}^2
  =cq_w2^{2E_j}\big((2^{e_j}-3)a_j-cq_w\big)
  =cq_w2^{2E_j+e_j}(a_j-a_{j+1}).                \tag{4}
\]
The first equality follows by substituting the two coefficient gaps;
the second is the exact branch equation. On an integral word this
is a rescaled adjacent orbit difference. Nonvanishing at distinct
cycle entries supplies no height saving or binomial. It is not an
additional independent congruence.

## Primitive words can make every adjacent resultant vanish

Take the two-period word of
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/order_carrier_omission_path/ideal_relation/large_gcd_families|the
proved primitive rational control]], with coprime \(p,q\ge8\),
\(d=2pq\), \(K=3d\), \(A=5d\), and decoration \(b_j\in\{0,1\}\).
Put \(X=32\), \(Y=T^3\), and
\[
 \mathcal U(Y)=Y^{2p}-X^{2p},\quad
 \mathcal V(Y)=Y^{2q}-X^{2q},\quad
 \mathcal W(Y)=Y^2-X^2,
\]
\[
 \mathcal L(Y)=\mathcal U(Y)\mathcal V(Y)/\mathcal W(Y),\qquad
 \mathcal G(Y)=\frac{Y^d-X^d}{\mathcal L(Y)}.       \tag{5}
\]
These are monic integer polynomials. The two factors in the denominator
of (5) have gcd \(\mathcal W\), and their roots are contained in
those of \(Y^d-X^d\), so \(\mathcal L\) divides that polynomial.

The literal three-letter blocks give the polynomial identity
\[
 B(T)=\frac{T^2+4T+8}{2}\,P(T^3),\qquad
 P(Y)=\sum_{j=0}^{d-1}(1+b_j)X^jY^{d-1-j}.        \tag{6}
\]
The possible half in (6) causes no issue over \(\mathbb Q[T]\);
the literal \(B\) has integer coefficients. In fact
\[
       \gcd_{\mathbb Q[T]}(S,B)=\mathcal G(T^3),  \tag{7}
\]
with monic gcd. Here is a proof of exactness, not only divisibility.
At \(Y=X\zeta\), \(\zeta^d=1\), the value of
\(P\), after dividing by the nonzero scalar
\(X^{d-1}\zeta^{d-1}\), is
\[
          \sum_{j=0}^{d-1}(1+b_j)\zeta^{-j}.
\]
The constant part is supported only at \(\zeta=1\).
The even marked positions contribute \(q\) if
\(\zeta^{2p}=1\), and zero otherwise. The odd marked positions
contribute \(p\zeta^{-1}\) if \(\zeta^{2q}=1\), and zero
otherwise. When just one is present, the value is nonzero. Their
common support is \(\zeta^2=1\). At 1 the value is \(d+p+q\);
at \(-1\) it is \(q-p\ne0\). Thus the zero set is exactly
the complement of these two supports, the root set of \(\mathcal G\).

The factor \(T^2+4T+8\) has complex root modulus \(\sqrt8\),
whereas all roots of \(S\) have modulus \(2^{5/3}>\sqrt8\).
It contributes no common root. Since \(S\) is squarefree, the
zero-set calculation proves (7), including every multiplicity in the
gcd. Equation (1) shows the same common factor for every cyclic cut.
Also \(T-3\) is coprime to \(S\), so
\[
                 \gcd(S,Q_j)=\mathcal G(T^3)
\]
for every \(j\). Thus all the adjacent resultants in (2) vanish.
The words are primitive, positive, and satisfy \(K<A<2K\), but
their original denominator is greater than one. No nonvanishing
assertion with the additional hypothesis \(q_w=1\) is refuted here.

## The rank reduction and its exact conductor cost

For any squarefree monic \(S\) and any polynomial \(Q\),
multiplication by \(Q\) on \(\mathbb Q[T]/S\) has kernel
dimension \(\deg\gcd(S,Q)\). Indeed, writing
\(S=DS_0\), \(Q=DQ_0\), with \(\gcd(S_0,Q_0)=1\), the
condition \(S\mid Qf\) is exactly \(S_0\mid f\).
Representatives \(S_0f_0\), \(\deg f_0<\deg D\), give the
kernel. This uses the full algebra; it does not assume it is a field.

Equations (5)--(7) therefore prove
\[
 \dim\ker(m_{Q_j(\eta)})=6(p-1)(q-1),\qquad
 \operatorname{rank}(m_{Q_j(\eta)})=6(p+q-1).      \tag{8}
\]
For \(p=n,q=n+1\), the rank is \(12n=O(\sqrt K)\),
although \(K=6n(n+1)\). This is a genuine low rank, not merely
a count of distinct coefficient values. It still does not bound the
whole conductor.

To see the cost of projecting to the nonvanishing factors, put
\(G(T)=\mathcal G(T^3)\), \(S_0=S/G\), and \(B_0=B/G\).
All are integer polynomials: division by a monic integer divisor is
integer polynomial division. Let
\[
 F_\ell=32^\ell-27^\ell,\quad
 L=F_{2p}F_{2q}/295,\quad G_3=G(3)=\Delta/L>0.
\]
Then, exactly and without dropping common prime powers,
\[
 \begin{split}
 |S_0(3)|&=L,\\
 g&=G_3\,\gcd(L,B_0(3)),\\
 q_w&=L/\gcd(L,B_0(3)).
 \end{split}                                      \tag{9}
\]
The active polynomial has degree \(6(p+q-1)\), but the discarded
factor has value
\[
              G_3>2^{A-10(p+q)-1}.               \tag{10}
\]
This is the elementary bound \(\Delta>2^{A-1}\) and
\(L<2^{10(p+q)}/295\) proved on the family page, weakened
slightly for convenience. The factor in (10) is part of the original
gcd, not an optional exceptional component. Replacing \(g\) by
\(\gcd(L,B_0(3))\) would discard almost all of it.

The family page's elementary whole-gcd relation bound also remains in
force. For \(p=n,q=n+1\), every signed relation modulo the original
\(g\), with nonzero determinant \(N=|Av+Ku|\), satisfies
\[
                 N>\frac{(A-10(2n+1)-1)^2}{18}.   \tag{11}
\]
Thus even the actual rank \(12n\), rather than a nominal support
count, cannot replace \(K\) in a uniform bound \(N\le C A\,
\operatorname{rank}(m_{Q(\eta)})\) on this rational family.
The factor 18 includes the negative sign. Equation (11) does not
address an estimate restricted to \(q_w=1\).

At \((p,q)=(8,9)\), the exact control has \((K,A)=(432,720)\),
kernel dimension 336, rank 96, and original denominator of bit length
162. The literal word and polynomial gcd are replayed in the
[evidence](evidence/_index.md); no large resultant is expanded.

## Post-mortem and remaining obligation

The rotation elimination was meant to combine all cyclic cofactors
while retaining the closing equation. Identity (1) succeeds at that
representation, but cancels the forcing multiplier; (2) reduces its
nonlinear resultant to one full norm. The primitive rational family
shows that even all adjacent determinants can vanish, and (9) gives
the exact original-conductor price of discarding the vanishing factors.
The local quadratic repair (4) gives only an adjacent difference.
These operations supply no quantitative improvement on the integral
complement.

Reopening this elimination requires more than a nonzero resultant on a
subclass. A proposed certificate must use \(q_w=1\) before it is
cancelled, retain every factor in (9), prove its nonvanishing or a
useful binomial alternative, and show a net saving after the degree,
index and height charges. The regular case in (3) still has rank
\(K\), and no such saving is established there. The sign condition
also remains: the attained minus control has \(q_w=1\) but does
not satisfy positive plus forcing.

The present operations have been tested and fail to prove the proposed
minimum estimate. No other construction with controlled constants is
provided here. The exact unit-gap estimate on the original positive
integral complement remains the hard implication; the cofactor
representation and the low-rank control do not discharge it.
