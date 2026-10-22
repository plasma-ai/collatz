---
name: research/spine_potential/no_nontrivial_t_cycles_l526/routes/mixed_exponent_prime_frontier/word_sensitive_selection/periodic_residual
title: A periodic-block residual selector
desc: |
  An exact conductor divisor annihilates two periodic coefficient
  sequences. Residual valuations select omitted prime powers, and
  a two-monomial residual gives a small-determinant bound while the
  full complementary conductor is retained.
tags: []
sources: []
created: 2026-10-20T19:33:33Z
updated: 2026-10-20T19:33:33Z
---

# A periodic-block residual selector

**Standing.** Author-recorded proof by Plasma AI. The hypotheses on the
word decomposition are substantive; they are not known for every
integral word. This argument is elementary and uses no unverified
source theorem.

## The actual block numerators

Let \(u,v\ge2\) be coprime integers and \(d=uv\). Let a positive word
be a concatenation
\[
 w=B_0B_1\cdots B_{d-1},
\]
where every block has length \(k\) and exponent sum \(a\).
Write
\[
 X=2^a,\quad Y=3^k,\quad
 C_b=\rho(B_b),\quad K=kd,\quad A=ad,\quad
 D=|X^d-Y^d|.
\]
The usual numerator of a block is taken with its own prefixes starting
at zero. The concatenation identity is exactly
\[
 \rho(w)=\sum_{b=0}^{d-1} C_b X^bY^{d-1-b}.                 \tag{1}
\]
In particular every powers-of-three suffix factor is retained.

Suppose integer sequences \(U_0,\ldots,U_{u-1}\) and
\(V_0,\ldots,V_{v-1}\), and integer residuals \(r_b\), satisfy
\[
 C_b=U_{b\bmod u}+V_{b\bmod v}+r_b.                         \tag{2}
\]
Define
\[
 T=\sum_{b<d}r_bX^bY^{d-1-b},\qquad
 H=\frac{(X^d-Y^d)(X-Y)}
          {(X^u-Y^u)(X^v-Y^v)}.                           \tag{3}
\]
The integer \(H\) is positive and divides \(D\).

To verify these facts, use
\[
 Z^n-1=\prod_{m\mid n}\Phi_m(Z).
\]
As \(\gcd(u,v)=1\), the indices dividing both \(u\) and \(v\)
consist only of 1. Hence
\[
 H(X,Y)=
 \prod_{\substack{m\mid uv\\m\nmid u,\ m\nmid v}}\Phi_m(X,Y), \tag{4}
\]
where the polynomials are homogenized. This is a monic integral
polynomial dividing \(X^d-Y^d\). Positivity follows directly from
(3), whether \(X>Y\) or \(X<Y\).
Its degree is
\[
 M=(u-1)(v-1)=d-u-v+1.
\]
For later use,
\[
                       H>\min(X,Y)^M.                     \tag{5}
\]
Indeed, for \(q=X/Y>1\), the quotient \(H/Y^M\) equals
\[
 \frac{1+q^u+\cdots+q^{u(v-1)}}
      {1+q+\cdots+q^{v-1}}>1.
\]
Interchanging \(X,Y\) handles \(X<Y\). They are never equal.

## Annihilation and whole-conductor transfer

The homogeneous sum of the \(u\)-periodic part of (2) is
\[
 \left(\sum_{i<u}U_iX^iY^{u-1-i}\right)
 \frac{X^d-Y^d}{X^u-Y^u}.
\]
The second factor contains \(H\), by (4). The same argument applies
to the \(v\)-periodic part. Consequently
\[
 \rho(w)\equiv T\pmod H,\qquad
 \gcd(H,\rho(w))=\gcd(H,T).                                \tag{6}
\]
This is integer polynomial divisibility. It does not conjugate a
vanishing residue or assume that the algebraic components are coprime
after reduction.

Put \(g=\gcd(D,\rho(w))\), \(G=\gcd(H,T)\), and \(Q=D/H\).
Then
\[
                         g\mid QG.                       \tag{7}
\]
For a prime \(p\), write \(e=v_p(D)\), \(m=v_p(H)\), and
\(s=v_p(\rho)\). Its exponent in \(g\) is \(\min(e,s)\),
while its exponent in \(QG\) is
\(e-m+\min(m,s)\), which is at least \(\min(e,s)\).
This proves (7), including primes shared by \(H\) and \(Q\).

Thus every prime-power component omitted from \(H\) is bounded by
its full exponent in \(Q\); every component inside \(H\) is bounded
by \(G\). In particular \(G<H\) proves \(g<D\).

## Exact local selection and orders

Every prime divisor of \(D\) is at least 5. For \(p\mid H\), let
\[
 m=v_p(H),\qquad s=v_p(T).
\]
If \(s<m\), (6) proves the exact equality
\[
 v_p(\rho(w))=s.
\]
The selected divisor of the **original** conductor is
\[
 p^{s+1}\mid D,\qquad p^{s+1}\nmid\rho(w),\qquad
 g\le D/p^{\,v_p(D)-s}.                                   \tag{8}
\]
The valuation of \(T=0\) is infinite; no selection is made then.
If \(s\ge m\), (6) alone supplies no upper bound on \(v_p(\rho)\).

All local quantities can be determined in the actual quotient. Put
\[
 q=XY^{-1}\in\mathbb Z_p^\times,\quad
 h=\operatorname{ord}_p(q),\quad
 c=v_p(X^h-Y^h).
\]
For \(n\ge1\), define
\[
 e_n=
 \begin{cases}
 0,&h\nmid n,\\
 c+v_p(n/h),&h\mid n.
 \end{cases}
\]
The odd-prime binomial lifting identity gives
\[
 v_p(X^n-Y^n)=e_n,\qquad
 m=e_d+e_1-e_u-e_v,\qquad
 \operatorname{ord}_{p^N}(q)=h\,p^{\max(0,N-c)}.            \tag{9}
\]
In particular \(e=e_d\) at the original conductor, and its order
is \(h p^{v_p(d)}\). Here \(p\nmid h\). Formula (9) includes the
coalescing case \(p\mid uv\). For example, if \(h>1\) divides \(u\)
and \(p\mid v\), then \(m=v_p(v)\); replacing it by \(e_d\)
would generally be wrong.

In the
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/order_carrier_omission_path/torsion_carrier/_index|exact
whole-conductor algebra]], let \(h_0=3-\eta\).
The congruence ideals
\[
 I_{p,N}=(h_0,p^N)
\]
have quotient \(\mathbb Z/p^N\mathbb Z\) when \(p^N\mid D\);
\(I_{p,1}\) is a prime ideal. Formula (8) says precisely that
\(\beta_w\notin I_{p,s+1}\). These are quotient congruence
ideals, not an assertion about powers of a prime ideal in a
Dedekind domain.

## One and two residual monomials

If just one \(r_b=\epsilon 2^\lambda3^\mu\) is nonzero, where
\(\epsilon\in\{1,-1\}\) and \(\lambda,\mu\ge0\), then
\(\gcd(H,T)=1\), since \(H\) is prime to 6. Every prime of \(H\)
has numerator valuation zero, and
\[
                            g\le Q<D.                    \tag{10}
\]
This gives an omitted prime without knowing the factorization of \(H\):
choose any prime divisor of the explicitly constructed \(H>1\).
Factoring it makes that selection constructive at a particular word.

More generally suppose there are exactly two residual terms,
\[
 T=\epsilon\alpha X^bY^{d-1-b}
   +\epsilon'\beta X^{b'}Y^{d-1-b'},
\quad
 \alpha=2^\lambda3^\mu,\quad
 \beta=2^{\lambda'}3^{\mu'},
\]
with positive \(\alpha,\beta\) and signs \(\epsilon,\epsilon'\).
The terms may occupy the same position, in which case they are
added there. Let
\[
 J=k(\lambda-\lambda')+a(\mu-\mu'),\qquad J\ne0.
\]
Modulo \(G=\gcd(H,T)>1\), division only by units gives
\[
 2^\ell3^n=\sigma,\quad
 \ell=a(b-b')+\lambda-\lambda',\quad
 n=-k(b-b')+\mu-\mu',\quad
 \sigma=-\epsilon'/\epsilon .
\]
Together with \(2^{ad}3^{-kd}=1\), its determinant is
\[
                    ad\,n+kd\,\ell=dJ.                   \tag{11}
\]
The separation \(b-b'\) cancels exactly.

For completeness, map \(\mathbb Z^2\) to the subgroup generated by
2 and 3 modulo \(G\). The relation vectors \((ad,-kd)\) and
\((2\ell,2n)\) generate a sublattice of \(\mathbb Z^2\) of
index \(2d|J|\), contained in the kernel. Thus the image has
at most \(2d|J|\) elements.
If \(L=\lfloor\sqrt{2d|J|}\rfloor\), the \((L+1)^2\)
distinct integers \(2^i3^j\), \(0\le i,j\le L\), cannot all
have different residues. Their nonzero difference has absolute
value less than \(6^L\) and is divisible by \(G\). Therefore
\[
 G<6^{\lfloor\sqrt{2d|J|}\rfloor},\qquad
 g<Q\,6^{\lfloor\sqrt{2d|J|}\rfloor}.                      \tag{12}
\]
For \(G=1\), the same strict bound holds directly.
This recovers the
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/s_unit_ascent_path/parse_collapse/source_comparison|two-relation
gcd bound]] with an explicitly extracted residual relation.

If \(H>6^{\lfloor\sqrt{2d|J|}\rfloor}\), (12) excludes the
word. More precisely \(G<H\) ensures a prime \(p\mid H\) with
\(v_p(T)<v_p(H)\), which (8) selects. No assertion that this
prime is the greatest prime factor is needed.

The condition \(J\ne0\) must not be dropped. With \(J=0\) the
residual relation is parallel to the cell relation, and the lattice
bound above is unavailable. Likewise, three arbitrary residual terms
do not give the binomial relation (11). Those are explicit remaining
cases, not covered by (12).
