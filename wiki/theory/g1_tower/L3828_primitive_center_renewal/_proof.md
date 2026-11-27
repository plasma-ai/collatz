---
name: theory/g1_tower/L3828_primitive_center_renewal/_proof
desc: "Reduced denominator, valuation telescope and adjugate identities prove the primitive renewal account."
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T00:00:00Z
---

# theory/g1_tower/L3828_primitive_center_renewal/_proof

***

This is the author-recorded proof of [[theory/g1_tower/L3828_primitive_center_renewal/_index|L3828]]. All logarithms
are base two. Valuations of nonzero rationals mean numerator valuation
minus denominator valuation; the positive centered banks are nonzero.

## The price of a prescribed core

The primitive ratio is x/y, so

\[
 R=\frac{m+q}{M+q_0}=\frac{3^Sx}{2^Ny}.
\]

As gcd(x,y)=1, reduction of this last ratio cancels precisely
\(g=2^{\min(v_2(x),N)}3^{\min(v_3(y),S)}\). Its denominator is
\(r_0=2^Ny/g\). Write reduced centers \(q_0=u/t,q=v/w\), with
positive denominators. The unreduced denominator of R is w(Mt+u), and

\[
 r_0\le w(Mt+u)\le(M+1)H(q_0)H(q).
\]

Multiplication by out(x-y) proves the price inequality. For fixed x,y,
the capped valuations are bounded by their uncapped values, proving the
fixed finite-core consequence even when both centers are free to move.
Also g/y<=2^v2(x)<=x, which gives 2^mu<=x/out(x-y).

## Transport through every complete edge

The affine identity gives

\[
 m_{i+1}+q_{i+1}=3^{D_i}(m_i+q_i)/2^{K_i}>0.
\]

With q0 fixed the ratio of the two cleared coordinates is unchanged.
Reduction therefore leaves the same positive primitive ordered pair.
This includes rational changes in the clearing multiplier: if A=ga,
B=gb, gcd(a,b)=1, and cA,cB are integers for positive rational c,
Bezout implies cg is an integer and gcd(cA,cB)=cg.

For one edge suppress subscripts and put q=u/w reduced. The next raw
numerator is n=3^D u-Cw over denominator 2^K w. Since
\(\gcd(n,w)=\gcd(3^D,w)\), only ternary factors of w cancel. If w
is even then n is odd and v2(m+q)<0, so e=0. If w is odd, use

\[
 n=w\{3^D(m+q)-2^Km_{\rm next}\}.
\]

Below K its binary valuation is v2(m+q); at or above K exactly K
binary denominator factors can cancel. This remains true when n=0:
e=K, and all remaining denominator factors cancel. Consequently
\(w_{\rm next}=2^Kw/(2^e3^f)\), with f=min(D,v3(w)).

The centered-bank binary valuation decreases by K on each edge.
Summing its truncated positive parts gives
\(\sum e_i=\min(v_2(m_p+q_p)^+,N_j-N_p)\). Ternary denominator
valuations telescope as stated. Since H(q)=w max(1,|q|), the exact
margin identity follows. If w_p is odd, the nonzero integer
m_p w_p+u_p has absolute value at most (m_p+1)H(q_p), so

\[
 v_2(m_p+q_p)^+\le\log((m_p+1)H(q_p)).
\]

For even w_p this positive valuation is zero. Finally,
\(\log(3)v_3(w_p)+\log\max(1,|q_p|)\le\log H(q_p)\).
Discarding the nonnegative final term proves the claimed upper gain.
This does not assert that adaptive starting heights have already been
paid once elsewhere.

## Signed renewal and all common content

For coprime a,b, elimination of one basis column shows that d=gcd(X,Y)
divides both a Delta and b Delta. Thus d divides |Delta|. The new
primitive difference is Q=(aQ1+bQ2)/d. Multiplicativity of out on
nonzero integers gives

\[
 \frac{x}{\operatorname{out}(Q)}
 =\frac{X}{\operatorname{smooth}(d)\operatorname{out}(aQ_1+bQ_2)}
 \le (|a|+|b|)\max(x_1,x_2).
\]

Together with the prescribed-core bound this proves the renewal price.
Outside common content cancels from this ratio; it is not a free gain.

Conversely, given any positive primitive x,y, put

\[
 A=xy_2-x_2y,\qquad B=x_1y-xy_1,\qquad
 h=\gcd(|A|,|B|,|\Delta|).
\]

The adjugate identity gives A v1+B v2=Delta(x,y). Divide all three
coefficients by h and reverse their signs if necessary to get d>0.
If a prime divided both resulting a,b, primitiveness of (x,y) would
make it divide d, contradicting gcd(a,b,d)=1. The pair a,b is therefore
coprime, d divides |Delta|, and the full content is exactly d. No positive
primitive rational direction is excluded by this unrestricted operation.

Every such core can be realized on any fixed positive endpoint banks:
for rational A0>0, take q0=A0-M and q=3^S x A0/(2^N y)-m. This is a
parameterization, not a bound on either reduced center height.

## Consequence for a basis chosen at earlier prefixes

A core born at prefix p from centers q0,qp satisfies

\[
 x\le2^{N_p}(m_p+1)H(q_0)H(q_p).
\]

Indeed a common denominator is at most the product of the two reduced
denominators, and primitive reduction can only decrease the first
coordinate. If log(m_p/M)<=(log(3)-1)N_p+c, then
log x<=log(3)N_p+log H(q0)+log H(qp)+O(M,c).
Hence birth clocks, both birth heights, and log(|a|+|b|) all o(N_j)
cannot create a fixed positive fractional margin at N_j. This statement
does not cover macroscopic birth clocks, large coefficients eliminated
before a final form, or an independently proved telescope for repeated
renewals. A coefficient that disappears from a primitive form is not
charged a second time; one used by a moving-target theorem still needs
that theorem's actual height hypothesis.

## Verification and controls

The proof above is author-recorded, with no independent verification.
[[research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/two_place/endpoint_directions/word_returns/primitive_joint/center_renewal/controls|Finite controls]] and [[research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/two_place/endpoint_directions/word_returns/primitive_joint/center_renewal/evidence/_index|re-runnable evidence]]
check the algebra on original integer words. The algebra alone also holds
for other affine maps where its hypotheses hold. It supplies no universal
Collatz estimate and does not close the positive-word supplier.
