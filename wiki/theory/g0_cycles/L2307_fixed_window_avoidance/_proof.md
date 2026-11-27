---
name: theory/g0_cycles/L2307_fixed_window_avoidance/_proof
desc: "Two residue cylinders fix the valuations while near-critical completions raise all real states."
tags: []
sources: []
created: 2026-10-27T11:09:00Z
updated: 2026-10-27T11:15:00Z
---

# theory/g0_cycles/L2307_fixed_window_avoidance/_proof

Write $N(z)=|z|/(2^{v_2(z)}3^{v_3(z)})$ for nonzero rational $z$.
Every fixed window form has the shape

$$
L(X)=\frac{AX+B}{2^s},\qquad A,B\in\mathbb Z.
$$

If $A=0$, its nonzero norm is a positive integer. The forms with $A\ne0$
have only finitely many roots.

For $t\ge1$, let $r_t=1/(2^t-3)$ be the constant-exponent fixed point.
Choose $f$ so that pulling $r_f$ backwards through $W$ gives a value
$X_2$ that is not any of these roots. Choose $b$ so that $X_3=r_b$ is
not a root either. These choices exist because the fixed points, and
their images under an invertible affine map, are all distinct.

Choose a fixed $T$ sufficiently large. In any closed literal source
containing $W,f^T$ just after $X$ and $b^T$ just before it,

$$
v_2(X-X_2)\ge E(W)+fT,\qquad v_3(X-X_3)\ge T.
$$

Here exponents on words mean repetition. To see the first bound, solve
the literal future recurrence backwards; each inverse step contributes
its power of two and divides by a power of three. For the second bound,
iterate the past affine map forwards around its fixed point. All states
and these fixed points are integral at both 2 and 3. Choose $T$ so that
these errors, after multiplication by each nonzero $A$, have valuation
strictly larger than $AX_2+B$ or $AX_3+B$, respectively. The two valuations
of every nonconstant form are then fixed, independently of the completion.

Complete the word as

$$
W,\ f^T,\ 1^r,\ [A_{\rm drop}],\ b^T.
$$

For an integer $n$ tending to infinity, choose arbitrarily large $K,E$
with $E\in\mathbb Z$ and

$$
\lambda=E-K\log_2 3\in(1/(2n),1/n).
$$

The irrationality of $\log_2 3$ follows from prime factorization. Its
integer rotation is dense: pigeonhole gives nonzero rotation increments
arbitrarily close to zero; their consecutive multiples form arbitrarily
fine nets on the circle. Every tail of the orbit is a translate of the
same dense orbit, so the required $K$ can be arbitrarily large.
Set

$$
r=K-|W|-2T-1,\qquad
A_{\rm drop}=E-E(W)-(f+b)T-r.
$$

As $K$ grows, $A_{\rm drop}$ grows like $(\log_2 3-1)K$. It can therefore
be chosen positive and strictly larger than every other exponent. Its
unique occurrence makes the word primitive.

The usual affine composition has multiplier $3^K/2^E=2^{-\lambda}<1$
and positive translation, hence a positive rational fixed point. Every
cyclic state has a representation with odd numerator and denominator
prime to six: its unreduced numerator is
$\sum_{j=0}^{K-1}3^{K-1-j}2^{s_j}$, where $s_j$ is the exponent prefix,
and the denominator is $2^E-3^K$. Both are odd and prime to three. All
successive rows therefore have precisely the stated valuation, not just
a divisible numerator. Reducing gives a common denominator prime to six.
A repeated state would give a repeated exponent word, contradicting its
unique largest exponent.

Multiplying the literal rows gives

$$
\prod_i\left(1+\frac1{3x_i}\right)=2^\lambda,
\qquad x_i\ge\frac1{3(2^\lambda-1)}.
$$

Thus every state tends to infinity. The nonconstant selected forms grow
in real magnitude with fixed prime valuations. Every such norm eventually
exceeds one; the constant forms are zero or already nonstrict.

It remains to prove properness without assuming anything about integer
cycles. The fixed prefix and suffix have bounded affine coefficients.
The long one-run has map $z\mapsto(3/2)^r(z+1)-1$. The following drop
satisfies $(3/2)^r2^{-A_{\rm drop}}=C2^{-\lambda}$ for a fixed positive
constant $C$. Consequently the total affine translation is bounded above
by a constant independent of $K$ and $n$, and

$$
X=O((1-2^{-\lambda})^{-1})=O(n).
$$

The state $z$ at the beginning of the one-run is also $O(n)$. Its endpoint
$z_r$ is odd at 2, and
$z_r+1=(3/2)^r(z+1)$, so $v_2(z+1)\ge r+1$.
The first adjacent difference in that run is $(z+1)/2$, with nonnegative
3-adic valuation. Its norm is at most $O(n)2^{-r}<1$ when $K$ is chosen
sufficiently large. This pair is outside $W$ and is nonzero. If the source
were integral, its nonzero integer difference would have norm at least
one. Hence the reduced denominator is greater than one. This proves all
clauses simultaneously.

## Exact examples and scope

For $W=(1,1,2,1)$, take all 675 primitive zero-sum coefficient vectors
of supremum at most three on its five states, up to sign. The choices
$f=4,b=3,T=6$ have residue centres $X_2=-917/1053$ and $X_3=1/5$.
The negative centre is a residue limit, not a cycle vertex. The completions
$(K,E,r,A_{\rm drop})=(306,485,289,149)$ and
$(15601,24727,15584,9096)$ have two exact zero forms, no strict window
form, least nonzero window norm one, and a strict pair at labels $(10,11)$
with norm below $10^{-6}$. The evidence checks literal closure, positivity,
valuation stability, and that pair.

The proof constructs proper rational cycles. It is compatible with the
integer $3x-1$ and $5x+1$ controls; it asserts no integer exclusion.
The original all-label selector would have to see outside the fixed window.
