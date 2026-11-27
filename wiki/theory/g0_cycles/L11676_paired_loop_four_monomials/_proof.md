---
name: theory/g0_cycles/L11676_paired_loop_four_monomials/_proof
desc: "Four monomials represent every paired loop with uniformly bounded coefficients and exact defect valuations."
tags: []
sources: []
created: 2026-10-30T00:00:00Z
updated: 2026-10-30T00:00:00Z
---

# theory/g0_cycles/L11676_paired_loop_four_monomials/_proof

***

For an exponent word B of length k and sum a, set

\[
C(B)=\sum_{i=0}^{k-1}3^{k-1-i}2^{P_i},
\qquad P_i=\sum_{j<i}a_j.
\]

Concatenation satisfies C(BB')=3^{|B'|}C(B)+2^{sum B}C(B').
In particular C((2)^u)=4^u-3^u and C((1)^v)=3^v-2^v.
Expanding the literal runs gives

\[
\begin{aligned}
C(P)&=-6561\,3^{u+v+w}-32768\,2^{2u+v+w}
       +435456\,2^{2u+v}3^w+104976\,2^{2u}3^{v+w},\\
C(Q)&=-6561\,3^{u+v+w}+90112\,2^{2u+v+w}
       +108864\,2^{2u+v}3^w+26244\,2^{2u}3^{v+w}.
\end{aligned}
\]

Adding C(P)+4C(Q) proves the stated identity. After removing -5*3^k,
the last term has exact 2-valuation 2u+5 and both other terms have
strictly larger valuation. This proves the first valuation formula.

For u>0, rewrite the defect difference as
3^(u+v)(c(0,0,w)+5*3^(w+8))-(c(u,v,w)+5*3^k).
Its two summands have valuations 5 and 2u+5. For u=0,v>0 the difference is

\[
(3^v-2^v)\bigl(5\,2^{w+16}+7\,2^9 3^{w+5}\bigr),
\]

with exact valuation 9.

For total counts (t,R), retain the full group Z^2/Z(t,R), whose element
[(k,a)] evaluates as 2^a*3^(-k) modulo H=2^R-3^t. A loop after prefix
(k_j,a_j) contributes the following four terms to the weighted carry:

\[
\begin{split}
-5[(k_j-t,a_j)]&+5[(k_j+k-t,a_j+a-1)]\\
&+7[(k_j+u+v+3-t,a_j+2u+v+9)]
 +[(k_j+u-t,a_j+2u+5)].
\end{split}
\]

The absolute coefficient sum is 18. The rotated wrappers are
Z=(2,1,3,1,1,3) and Z'=(1,1,2,5,1,1), of equal counts (6,11), with
C(Z)+4C(Z')=14867. Combining equal group terms cannot increase the
coefficient norm. Thus the complete expression has norm at most
18n+14867, and multiplication by any binomial [X]-1 gives at most twice
that bound. No gcd restriction or division by a nonunit is used.

The internal positions remain explicit. In particular, long defects can
increase the real height even though the coefficient norm stays bounded.
