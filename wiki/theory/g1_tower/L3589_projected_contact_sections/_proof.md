---
name: theory/g1_tower/L3589_projected_contact_sections/_proof
desc: Counting residual coefficient arrays, removing common x-minus-two factors, and explicit dimension inequalities give the stated finite sections.
created: 2026-10-27T01:05:27Z
updated: 2026-10-27T01:05:27Z
---

# theory/g1_tower/L3589_projected_contact_sections/_proof

Give each $A_j(x,q)$ the stated degree bounds. Set $B_x$ to the
truncation through $q$-degree $n$ of

$$
A_1f_x+(3q-2)\sum_{j=2}^r A_jf_x^j.
$$

There are $v=r(n+1)(D+1)$ unknown integer coefficients. Requiring the
coefficients of $q^{n+1},\ldots,q^{N-1}$ to vanish gives at most
$m=(N-n-1)(D+rJ+1)$ integer equations. A row has total absolute
coefficient sum at most

$$
R=(J+1)+5\sum_{j=2}^r(J+1)^j,
$$

since $\|f_x\|_1=J+1$ and $\|3q-2\|_1=5$.

On the box $\{0,\ldots,K\}^v$, each output coordinate takes at most
$RK+1$ values, including signed rows. The hypothesis gives

$$
(K+1)^v>K^v\geq((R+1)K)^m\geq(RK+1)^m.
$$

Two arrays have the same image. Their nonzero difference provides a
section with total coefficient norm at most $vK$ and the required
contact order.

Divide out every common factor $x-2$ of all $A_j$. The truncation
$B_x$ shares each factor, so this integral division preserves contact.
For every polynomial $W$ in both variables,

$$
\|(x-2)W\|_1\geq2\|W\|_1-\|xW\|_1=\|W\|_1.
$$

The operation therefore does not increase any needed coefficient norm
or degree. It terminates with at least one $A_j(2,q)$ nonzero.
Specializing $x=2$ increases the total norm by at most $2^D$, proving
$\sum_j\|P_j\|_1\leq S$.

All coefficients of $f=f_2$ are nonnegative, so $\|f\|_1=F$ even
when exponents repeat. Submultiplicativity, followed by truncation,
gives $\|B\|_1\leq ST$; subtraction gives $\|H\|_1\leq2ST$.
It also gives $\|P_1\|_1+\|B\|_1\leq S(1+T)$.

For the quadratic choice, $N-n-1\leq9n/5$. Thus

$$
20v-21m\geq n(62J/5+451/5)+40(D+1)>0.
$$

This implies $v>m$ and $20(v-m)\geq m$, so $K=(R+1)^{20}$
is sufficient.

For the degree-released choice, $N-n-1\leq(r-1/2)n$. Substitution
of $D=4r^2(J+1)$ gives

$$
\begin{aligned}
8rv-(8r+1)m
&\geq n\bigl((4r^3+5r^2+r/2)J
              +(3r+1/2)(4r^2+1)\bigr)\\
&\quad+8r^2(D+1)>0.
\end{aligned}
$$

Again $v>m$ and $8r(v-m)\geq m$, proving the stated box bound.
For fixed $r$, $D=O(J+1)$, $\log K=O(\log(J+2))$ and
$\log T=O(J+1)$. All displayed positive bounds consequently have
logarithm $O(J+\log n+\log(J+2))=o(n)$ when $J=o(n)$.

None of these steps prevents both $P_1(2/3)$ and $B(2/3)$ from
being zero. For example, in the quadratic case dividing their common
$3q-2$ changes the residual to $P_1^*f+P_2f^2-B^*$, whose
specialization is genuinely quadratic. It is not the same affine
root certificate.
