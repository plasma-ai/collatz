---
name: theory/g1_tower/L8897_critical_quadratic_image/_proof
title: "Proof: Paid quadratic images for complete critical-growth words"
desc: "A clipped bivariate count supplies a nonzero polynomial image of degree at most two with positive paid margin, while leaving its value at the original bank uncontrolled."
tags: []
sources: []
created: 2026-10-28T10:15:00Z
updated: 2026-10-28T10:15:00Z
---

# Proof: Paid quadratic images for complete critical-growth words

***

Write $H(A)$ for the largest absolute coefficient of a polynomial.
Since $\log_2(3/2)<3/5$, every monomial $X^\alpha Y^\beta$
of $F^k$, $0\le k\le2$, satisfies
$\beta\le(3/5)\alpha+C$ for a word-dependent constant $C$.
The assertion for $k=2$ follows by adding the bounds for the factors.
No infinite real evaluation is used.

Take the $n=3(L+1)^2$ coefficients of

$$
 P=\sum_{k=0}^2\sum_{a,b=0}^L p_{k,a,b}X^aY^bZ^k
$$

as variables, and kill every coefficient of $P(X,Y,F)$ of total
degree at most $N$. All possible rows lie in

$$
 \alpha,\beta\ge0,\qquad \alpha+\beta\le N,\qquad
 \beta\le(3/5)\alpha+L+C.
$$

The lattice-point count is its area plus $O(L)$; translating the fixed
intercept by $C$ also costs only $O(L)$. Thus

$$
 m\le {N^2\over2}-{(N-L)^2\over2(1+3/5)}+O(L)
   ={723\over256}L^2+O(L)<n.
$$

There are at most $2N+1$ monomials of $F$ in this range, each with
coefficient of absolute value one. Matrix entries have magnitude at most
$B=(2N+1)^2$. Map coefficient vectors in $\{0,\ldots,H\}^n$ to
their contact rows. Each row takes at most $2nBH+1\le3nBH$ values.
If $H^{n-m}>(3nB)^m$, two vectors collide and their nonzero difference
has height at most $H$. Here

$$
 \limsup {m\over n-m}\le{241\over15},\qquad
 \log(3nB)=4\log L+O(1).
$$

Consequently $H=L^{70}$ suffices at every sufficiently large $L$.
The threshold may depend on the word.

Remove $(Y-2)^t$ maximally. Integral division follows from monicity.
For $A(Y)=(Y-2)B(Y)$ the coefficients obey
$b_i=(b_{i-1}-a_i)/2$, with $b_{-1}=0$. The geometric sum of
these absolute weights is less than one, so $H(B)\le H(A)$.
This also holds with coefficients indexed by $X,Z$.
Since $Y-2$ is a unit in $\mathbb Q[\![X,Y]\!]$, total formal order is
unchanged. With $P_0=P/(Y-2)^t$,

$$
 U(X,Z)=P_0(X,2,Z)\ne0,\qquad
 H(U)\le L^{70}(2^{L-t+1}-1).
$$

Now write $U=(3X-2)^sQ$ maximally. The primitive polynomial $3X-2$
divides integrally by Gauss's lemma, so $Q\in\mathbb Z[X,Z]$.
For $A(X)=(3X-2)B(X)$, backward substitution gives

$$
 b_{i-1}=\sum_{k\ge0}{2^k\over3^{k+1}}a_{i+k}.
$$

The sum is finite and its absolute weights sum to at most one.
Hence $H(Q)\le H(U)$ and $Q(q,Z)\ne0$.

If $U(X,f(X))=\sum e_aX^a$, the total-order condition before
specializing implies $a+v_2(e_a)\ge N+1$.
For one division, $h_a=(3h_{a-1}-e_a)/2$ proves inductively
$a+v_2(h_a)\ge N$. Repetition loses at most $s$ bits. All
quotient coefficients remain integral, so the evaluations converge
at $q$ and $v_2(Q(q,f(q)))\ge N+1-s$.

Set $\ell=L-s$, $T=N+1-s$ and $V=3^\ell Q(q,Z)$.
Multiplication by the odd denominator does not change this valuation.
Every coefficient and denominator is paid by

$$
 W=\sum_{k,a}|Q_{k,a}|2^a3^{\ell-a}
 \le9\,3^\ell L^{70}(2^{L-t+1}-1).
$$

It follows that

$$
 T-\log_2W\ge
 (11/4-\log_2 3-1)L+(\log_2 3-1)s+t-O(\log L)
 \ge {3\over20}L-O(\log L),
$$

using $3^5<2^8$. The normalized $Q$ need only have exponential
height $2^{L+1}L^{70}$, and its certified contact is $N+1-s$.
Polynomial original height, unchanged contact, and nonzero specialization
must not be asserted simultaneously after these divisions.

Eventually $V$ has degree one or two: a nonzero constant image would
contradict $2^T\le |V|\le W$. Nothing in this argument excludes a
root at $f(q)$, in particular a fixed negative integer bank.


## Verification record

Author-recorded argument. No external value theorem, independent review, or
whole-target proof is asserted. Finite exact evidence supplements the proof.
