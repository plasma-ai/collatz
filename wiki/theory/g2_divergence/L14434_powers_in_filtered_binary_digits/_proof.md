---
name: theory/g2_divergence/L14434_powers_in_filtered_binary_digits/_proof
desc: |
  Growth at the terminal site excludes fixed points on long
  powers. Group terms at comparable cumulative lengths and
  apply the rational Subspace Theorem. The valuation at three
  rules out a relation involving any positive limiting length.
tags: []
sources: []
created: 2026-12-23T03:06:24Z
updated: 2026-12-23T03:06:24Z
---

# theory/g2_divergence/L14434_powers_in_filtered_binary_digits/_proof

***

Use the notation of
[[theory/g2_divergence/L14434_powers_in_filtered_binary_digits/_index|L14434]].
The only imported theorem is the finite-place rational Subspace
Theorem in Section 4 below.

If (2) fails for fixed $R,\epsilon$, take a sequence $k\to\infty$
with $\sum_i |V_i|=o(k)$ and all the other hypotheses, including
(1). Indeed we can require this sum divided by $k$ to be less
than $1/m$ at some $k\ge m$ for every positive integer $m$.
Pass to a subsequence with $s$ fixed and all ratios
$\ell_i/k$ convergent, where $\ell_i=a_i|V_i|$. Write
$r_0=0$ and $r_i=\ell_1+\cdots+\ell_i$, so $r_s=n$.

## 1. Size of the terminal value

Put $b(z)=\sum_{j=0}^h b_j z^j$ and
$Y_t=\sum_{j=0}^h b_j X_{t+j}$ for $0\le t\le n$.
The bound on $n$ gives all states through $X_{n+h}$.
Since $8X_{i+1}=9X_i-w_i$, the integers $Y_t$ satisfy
$$
           8Y_{t+1}=9Y_t-d_t,\qquad |d_t|\le8k .             \tag{3}
$$
Also $0<X_j\le\lambda^j X$ and
$U_k=(64/9)^k/(64(1-\lambda^{-k}))$. Thus
$$
 |Y_0|\le8k\lambda^h X
 \le\exp\big(k\ln(64/9)+h\ln\lambda+O(\ln k)\big).             \tag{4}
$$

We recall the two calculations in
[[theory/g2_divergence/L13773_block_collision_reduction_of_the_two_block_problem/_proof|Sections 2 and 3 of L13773]].
The integer $J=8^h b(\lambda)$ is nonzero. At the first
$j$ with $b_j\ne0$, the quotient $J/9^j$ reduces to
$8^{h-j}b_j\not\equiv0\bmod9$. For $0\le i\le2k-1$ put
$$
 \sigma_i=\frac19\sum_{i\le u<2k-1}\lambda^{i-u}w_u .
$$
The finite geometric sum gives $0\le\sigma_i<1$, including
$\sigma_{2k-1}=0$. Since $8\sigma_{i+1}=9\sigma_i-w_i$,
$$
 X_i=\lambda^i(X-\sigma_0)+\sigma_i,\qquad
 \left|Y_n-\lambda^n(X-\sigma_0)J/8^h\right|\le8k .
$$
By $X>L_k$ and $|J|\ge1$, the logarithm of the absolute
value of this main term is at least
$$
 (k-h)\ln8+(n-k)\ln\lambda-\ln72 .
$$
Now (1) says $(n-k)\ln8\ge\epsilon k-(k-h)\ln\lambda$.
Substitution gives a lower bound of
$$
 (k-h)\left(\ln8-\frac{(\ln\lambda)^2}{\ln8}\right)
       +\frac{\epsilon k\ln\lambda}{\ln8}-\ln72 .
$$
The first term is nonnegative. In particular $|Y_n|\ge e^{c k}$
for some $c>0$ and all sufficiently large $k$ in the sequence.

## 2. Size at the start of a power

For a rational $z$ let $H(z)$ be the maximum of the absolute
numerator and positive denominator in lowest terms. For a base
$V=v_0\cdots v_{p-1}$ define
$$
 A(V)=\sum_{j=0}^{p-1}9^{p-1-j}8^jv_j,\qquad
 c(V)=\frac{A(V)}{9^p-8^p} .
$$
Iteration of (3) maps $x$ to $(9^p x-A(V))/8^p$ on this word.
Its fixed point $c(V)$ satisfies
$$
 |c(V)|\le8k,\qquad H(c(V))\le8k\,9^p ,
$$
since the weights in $A(V)$ sum to $9^p-8^p$. For
$c_i=c(V_i)$ this gives $\ln H(c_i)=o(k)$, as each
$|V_i|=o(k)$. The endpoints $x=Y_{r_{i-1}}$, $y=Y_{r_i}$ of
the entire power satisfy
$$
                 8^{\ell_i}(y-c_i)=9^{\ell_i}(x-c_i).        \tag{5}
$$

Work backwards from $Y_n$. Suppose $|y|\ge e^{c' k}$ for
some fixed $c'>0$ along the subsequence for all large $k$.
If $\ell_i=o(k)$ then
$|x-c_i|=\lambda^{-\ell_i}|y-c_i|\ge e^{c' k-o(k)}$.
If $\ell_i/k$ has positive limit, write $c_i=P_i/Q_i$ in
lowest terms. Since $y\ne c_i$, (5) makes $Q_ix-P_i$ a
nonzero integer divisible by $8^{\ell_i}$. Hence
$$
                   |x-c_i|\ge 8^{\ell_i}/Q_i .
$$
Again this grows at least exponentially in $k$. In both cases
subtracting $|c_i|\le8k$ leaves $|x|$ at least exponential,
possibly with a smaller positive exponent. There are only $s$
steps. We conclude that for some $c_0>0$,
$$
                        |Y_0|\ge e^{c_0 k}                   \tag{6}
$$
eventually on this subsequence. This argument permits the
coefficients to have either sign.

## 3. Grouping the terms

Set $u_i=(8/9)^{r_i}$. Multiply (5) by $u_{i-1}/9^{\ell_i}$
to obtain $u_i(y-c_i)=u_{i-1}(x-c_i)$. Summing gives
$$
            Y_0+\sum_{i=1}^s (u_i-u_{i-1})c_i=u_sY_n .        \tag{7}
$$
Split each summand into $u_ic_i$ and $-u_{i-1}c_i$.
Group these $2s$ terms by the limit of $r_j/k$ for the
factor $u_j$ they contain. Keep $Y_0$ separate. By taking
a further subsequence we can assume each group sum either
vanishes throughout or never vanishes. Drop the former.

Each remaining group has a distinct limiting value $\alpha$
and a representative length $m_\alpha=r_j$ with
$m_\alpha/k\to\alpha$. Its sum has the form
$$
       G_\alpha=(8/9)^{m_\alpha}q_\alpha,\qquad
       q_\alpha\ne0,\qquad \ln H(q_\alpha)=o(k).               \tag{8}
$$
Indeed, after division by the representative factor, each
term is a signed center times $(8/9)^{r_l-m_\alpha}$ with
$r_l-m_\alpha=o(k)$. Each such rational has numerator and
denominator of size at most $\exp(o(k))$. There are boundedly
many, so the product of their denominators and the resulting
numerator have the same bound. Cancellation can only decrease
the height bound. In particular $v_3(q_\alpha)=o(k)$ and
$|q_\alpha|\le\exp(o(k))$.

## 4. The fixed rational relation

For a prime $p$ use $|p|_p=p^{-1}$. We use the
[[../library/corvaja_zannier_2005_continued_fractions_power_sums/subspace_theorem|finite-place rational Subspace Theorem]]
in fixed dimension $D\ge2$. For $D$ fixed independent rational
linear forms at each of $\infty,2,3$, and any fixed $\tau>0$,
the nonzero integer vectors $v$ satisfying
$$
         \prod_{p\in\{\infty,2,3\}}\prod_{j=1}^D
               |L_{j,p}(v)|_p\le\|v\|_\infty^{-\tau}
$$
lie in finitely many proper rational subspaces. Here the norm on
the right is the largest ordinary absolute value of a coordinate.

Take the vector $z=(Y_0,(G_\alpha)_\alpha)$ in increasing order
of $\alpha$, of fixed dimension $D\le s+2$. At infinity and
three use the coordinate forms. At two replace the first
coordinate form by the sum of all coordinates. Its coefficient
on $Y_0$ is one, so the forms remain independent. By (7) this
sum has two-adic absolute value at most $8^{-n}$ because
$Y_n$ is integral. We also have $|Y_0|_3\le1$. For every
other coordinate the factor $(8/9)^{m_\alpha}$ has product of
the three absolute values equal to one. The remaining product
for $q_\alpha$ is at most $H(q_\alpha)$, by writing it in
lowest terms and bounding the contributions at two and three
by its denominator. Thus the product of form values on $z$
is at most $|Y_0|8^{-n}\exp(o(k))$.

Let $B$ be the product of the reduced denominators of all
$q_\alpha$, taking $B=1$ for an empty product. Then $B=\exp(o(k))$
and $v=9^n Bz$ is an integer vector since $m_\alpha\le n$.
The scaling multiplies the product of form values by at most
$B^D$, as the power of nine cancels between infinity and three.
By (4) and (1),
$$
         \prod_{p\in\{\infty,2,3\}}\prod_{j=1}^D
               |L_{j,p}(v)|_p
          \le |Y_0|8^{-n}\exp(o(k))\le\exp(-\epsilon k+o(k)).
$$
If $D=1$ this contradicts $|v|_\infty|v|_2|v|_3\ge1$ for
a nonzero integer. Otherwise $\|v\|_\infty\le\exp(Ck)$ for
some fixed $C>0$ by (4), (8) and $n<2k$. We may use
$\tau=\epsilon/(2C)$. One proper subspace contains infinitely
many vectors, so a fixed nonzero rational linear relation
holds on that subsequence. Dividing out $9^n B$ gives the
same relation on $z$.

If any group with $\alpha>0$ occurs with nonzero coefficient,
take the largest such $\alpha$. Its term, including the fixed
coefficient, has three-adic valuation $-2\alpha k+o(k)$.
Every other group present has strictly larger valuation for
large $k$, and the term in the integer $Y_0$, if present,
has valuation bounded below. A unique least valuation rules
out a zero sum. Only $Y_0$ and at most one nonzero group
with $\alpha=0$ remain. That group has absolute value at most
$\exp(o(k))$ by (8), so it cannot balance (6) at any fixed
nonzero ratio. Neither coordinate can vanish alone. This
contradiction proves (2).
