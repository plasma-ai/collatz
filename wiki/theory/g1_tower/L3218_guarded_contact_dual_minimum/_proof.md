---
name: theory/g1_tower/L3218_guarded_contact_dual_minimum/_proof
desc: "The complete source-consistent dual lattice determines guarded paired gain within the universal factor 28. Proof."
tags: []
sources: []
created: 2026-10-27T18:00:00Z
updated: 2026-10-27T18:00:00Z
---

# theory/g1_tower/L3218_guarded_contact_dual_minimum/_proof

***

Let $K=\ker A^t\subset\mathbb R^{D+1}$ and $\pi(u)=V^tu$.
Rank two makes the quotient $h(z)=\min_{u\in K,\pi(u)=z}\|u\|_1$
a norm. Its dual is

$$h^*(p,q)=\max_{u\in K,\|u\|_1\le1}(p,q)\pi(u)
=\min_\lambda\|p+q\beta-A\lambda\|_\infty=\Gamma(p,q).$$

For completeness, the last equality is finite-dimensional norm duality:
the restriction of a linear functional to $K$ has norm at most any
extension's infinity norm. Extend a norming functional on $K$ to the
whole finite-dimensional normed space by successively assigning its value
on one new coordinate in the interval forced by the norm inequality.
The lower endpoints do not exceed the upper endpoints by the triangle
inequality. Such an extension has unchanged norm. Two extensions differ
by an element of $K^\perp=\operatorname{im}A$, proving the equality.
The maxima and minima are attained; with rational data the optimal faces
have rational points, so minimum-cost rational lifts exist.

The source lattice and its dual are exactly

$$\Lambda=\{(a,b)\in\mathbb Z^2:a\rho+b\equiv0\pmod Q\},\qquad
\Lambda^*=\{(p,q)/Q:p,q\in\mathbb Z,\ p-q\rho\in Q\mathbb Z\}.$$

This follows by testing the basis $(1,-\rho),(0,Q)$.
For a nonzero dual vector, at least one pairing with two independent
primal vectors is a nonzero integer. Hence one primal cost is at least
$Q/\Gamma(p,q)$. Minimizing the dual cost gives $G\le J$.

## Elementary plane transference, with guards paid

This argument applies to any norm on a real plane and any full lattice.
Let $s$ be the shortest nonzero dual norm. Choose a shortest nonzero
primal vector $v$; it is lattice-primitive. There is a primitive dual
functional $\ell$ vanishing on $v$ and a lattice vector $w_0$ with
$\ell(w_0)=1$. Write $d=h^*(\ell)\ge s$.

A real minimizer $y$ of $\ell(y)=1$ has norm $1/d$. The vector
$w_0-y$ is parallel to $v$. By adding an integer multiple of $v$ to
$w_0$, obtain $w$ with

$$h(w)\le 1/d+h(v)/2.$$

Shortestness gives $h(v)\le h(w)$, so both costs are at most
$2/d\le2/s$. They form a lattice basis since $\ell(w)=1$.

In source coordinates $(a,m)$, where $(a,b)=(a,mQ-\rho a)$,
at least one basis column has odd first coordinate. Add that column to
the other if the other's first coordinate is even. The result is a
primitive odd-first basis with maximum cost at most $4/s$.
L3206 then supplies two independent primitive ternary-guarded vectors
with cost at most seven times the odd-first paired minimum, hence at
most $28/s$. Here $s=J/Q$, proving $G\ge J/28$.

Primitivity is preserved on returning to physical coordinates:
$\gcd(a,m)=1$ and odd $a$ imply $\gcd(a,mQ-\rho a)=1$.
The ternary guard says $a\equiv0\pmod3$, $m\not\equiv0\pmod3$.
Its physical value at any integer is nonzero. Minimum rational lifts,
after least denominator clearing $L$, have complete image gcd exactly
$L$; dividing it leaves precisely the quoted cost and precision.

## Root price and an explicit value-$Q$ construction

Let a contact lift $v$ of $(1,-M)$ cost $R$, with $M\equiv\rho\pmod Q$.
Every pin has $p-Mq\in Q\mathbb Z$. If this difference is nonzero,
duality gives $\Gamma(p,q)\ge Q/R$. If it is zero, its norm is
$|q|\Gamma(M,1)$. This proves both root-price assertions.

There is also a useful direct construction. Let $u$ be a rational
unit-cost maximizer for $\Gamma_M=\Gamma(M,1)$ and set
$u^*=Qu/\Gamma_M$, $a^*=\sum u_k^*$. Choose $a_0\equiv3\pmod6$
within distance three of $a^*$, and $a_1=a_0+6$. The vectors
$u^*+(a_i-a^*)v$ have images $(a_i,Q-Ma_i)$, cost at most
$Q/\Gamma_M+9R$, and determinant $-6Q$. Both are primitive,
guarded and have exact value $Q$ at $M$. Consequently

$$\frac{\Gamma_M}{1+9R\Gamma_M/Q}\le G\le\Gamma_M.$$

This direct lower bound can be poor while $G$ is large. Allowing
$aM+b=mQ$ instead of $m=1$ is essential to the full lattice theorem.

## Dyadic pin content and the single-form exception

A shortest dual vector is primitive in coordinates $(l,q)$ with
$p=Ql+\rho q$. Therefore

$$\gcd(p,q)=\gcd(Q,q)=2^j,\qquad0\le j\le H.$$

Dividing by this gcd shortens the valid source precision to $H-j$ and
divides the dual cost by $2^j$. If $j<H$, the reduced denominator is
odd; if $j=H$, the congruence is vacuous. This price cannot be removed.
The exact TM endpoint minima at $N=40,H=46$ and $N=80,H=89$ are unique
up to sign and have pins

$$(-3960778,6289194),\qquad(-54854629189196,48907379095948),$$

with gcds two and four. The evidence checks all possible improving pins
and all ties, rather than inferring minimality from a reduced sample.

For the source $-5/3$ with word $10111\ldots$, $\alpha=1,\beta=5/3$.
If $3p+5q\ne0$ for a consistent pin, its absolute value is at least
$Q$, so its endpoint dual norm is at least $Q/3$. If $3p+5q=0$,
the pin is an integer multiple of $(-5,3)$ and has norm at least two.
Thus $J=2$ when $Q\ge8$. Yet the single guarded form $(3,5)$ has
cost three and gain $Q/3$. Its value at the rational source is zero.
The paired upper bound cannot be extended to every single-form strategy.

No asymptotic H1 estimate is part of this norm theorem. Its algebra also
works for the signed and multiplier controls; the actual-integer
arithmetic needed to exclude the positive three-map orbit is additional.
