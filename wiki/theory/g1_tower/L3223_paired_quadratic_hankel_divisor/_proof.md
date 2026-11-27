---
name: theory/g1_tower/L3223_paired_quadratic_hankel_divisor/_proof
desc: "All-order prime-to-six divisors of the paired quadratic moment rectangles. Proof."
tags: []
sources: []
created: 2026-10-27T21:00:00Z
updated: 2026-10-27T21:00:00Z
---

# theory/g1_tower/L3223_paired_quadratic_hankel_divisor/_proof

***

The moments satisfy

$$
f_{k+2}=q^4r^k f_k,\qquad
\frac{f_{2\ell+1}}{f_{2\ell}}=qr^\ell,\qquad
\frac{f_{2\ell+2}}{f_{2\ell+1}}=r^{\ell+1}.
$$

We prove the divisor identity locally at every prime $p>3$,
including its full prime-power valuation.

## The residue-field rank

Let $s$ be the multiplicative order of $r$ in $\mathbb F_p$.
For $1\le h\le2s$, the $h$ by $h+1$ moment rectangle has
full row rank. Suppose otherwise, with $h$ minimal.
Write $\mu_j=f_{1+j}$ and $\mathcal L(X^j)=\mu_j$.
A left null vector supplies a nonzero polynomial $P$ of degree
at most $h-1$ such that

$$
\mathcal L(PX^j)=0\quad(0\le j\le h).
$$

Minimality says the polynomials of degree at most $h-1$
orthogonal to $1,\ldots,X^{h-2}$ form a one-dimensional space.
For $h=1$ it is the constant polynomials with no equations.
The recurrence gives

$$
\mathcal L(X^2Q(X))=q^4r\,\mathcal L(Q(rX)).
$$

Applying it to $X^jP(X)$ shows that both $P$ and $P(rX)$
belong to that one-dimensional space. Hence $P(rX)=\lambda P(X)$.
All nonzero exponents of $P$ lie in one residue class modulo $s$.
Since $\deg P\le2s-1$, $P$ is either a monomial or
$X^a(A+BX^s)$. A monomial cannot annihilate nonzero moments.

In the two-term case the equations for $j=0,1$ require
$f_{k+s}/f_k=f_{k+s+1}/f_{k+1}$, with $k=1+a$.
For even $s$, this ratio changes by $r^{s/2}=-1$.
For odd $s$, the square of its change is $q$ or $q^{-1}$,
depending on parity. The displayed adjacent moment ratios verify
these statements directly. Equality is impossible because
$q-1=-1/3$ is nonzero modulo $p$.

## Divided differences on both residue branches

Unit row and column scalings put the rectangle with $w=h+1$
into the evaluation matrix with columns

$$
1,w,t,wt,t^2,wt^2,\ldots
$$

at

$$
t_i=r^i,\qquad w_{2\ell}=r^\ell,\quad
w_{2\ell+1}=qr^\ell,\qquad 0\le i<h.
$$

There are $2s$ different pairs modulo $p$, indexed by
$i\bmod 2s$, with two different $w$-values above each of the
$s$ possible $t$-values. For even $s$ their ratio is $-1$;
for odd $s$ its square is $q$ or $q^{-1}$.
Thus the two branches remain separated at every prime $p>3$.

On one branch $i=a+2s\ell$, the points lie on an integral
analytic series $w=W_a(t)$ satisfying
$W_a(t)^2=\gamma_a t$, with $\gamma_a=1$ or $q^{-1}$.
Successively solve the square-root equation in powers of $t-t_a$:
only the unit $2w_a$ is divided out. At the nodes, this series
has the required values because $w_{a+2s\ell}/w_a=r^{s\ell}$
is congruent to one.

Within each branch replace evaluation rows by the divided
differences on its first one, two, and successive nodes.
They are integral at $p$: divided differences of an integral
power series on these congruent nodes are integral.
Modulo $p$ they become its Taylor coefficients at the common
residue. These are Hasse coefficients; no factorial division is used.

The determinant valuation removed is

$$
\begin{aligned}
V
&=\sum_{d\ge1}(h-2sd)_+\nu_p(r^{2sd}-1)\\
&=\sum_{j\ge1}(h-2j)_+\nu_p(r^j-1)
 =\nu_p(D_h).
\end{aligned}
$$

The first line counts all pair differences within branches.
For the second, $r^j-1$ has positive valuation exactly when
$s\mid j$, and $r^{sd}+1$ is a unit at the odd prime $p$.
This retains every higher prime power.

Write $h=2sk+t$, $0\le t<2s$. Every branch has $k$
Taylor rows, with an extra row on the first $t$ branches.
The column functions have the form $a(T)+wb(T)$, where

$$
\deg a\le\lfloor h/2\rfloor,\qquad
\deg b\le\lfloor(h-1)/2\rfloor.
$$

Vanishing of the first $k$ coefficients on both branches above
each $T$-value forces $a$ and $b$ to be divisible by
$(T^s-1)^k$. Subtract the two branch equations: their series
difference is a unit, so $b$, then $a$, vanishes to order $k$.
The roots of $T^s-1$ are simple since $p\nmid s$.
After division, the $t$ extra equations are, up to nonzero
row factors, the first $t$ evaluation rows with $t+1$ columns.
The residue-field lemma gives rank $t$. For $t=0$, only the
constant coefficient of $a$ remains.
The divided matrix therefore has a one-dimensional nullspace
and full row rank $h$.

One normalized maximal minor is a unit, proving that the
original maximal-minor ideal has exactly valuation $V$.
Extra columns cannot increase that ideal's valuation, and the
same integral divided-difference transformation applies to every
extra column $t^j$ or $wt^j$. Thus the valuation is unchanged
for every $w\ge h+1$. Localizing at all $p>3$ proves the claim.

## The full image index

The two rectangles of
[[theory/g1_tower/L3221_evaluated_contact_image_ideal/_index|L3221's image formula]]
have dimensions $c$ by $N+1$ and $c+1$ by $N$.
The hypothesis $c\le N-2$ puts both within the proved range.
Since $z=2(2/3)^D$ is a unit in $\mathbb Z[1/6]$,
their quotient divisor is

$$
D_{c+1}/D_c
=R_c=\prod_{1\le j\le\lfloor c/2\rfloor}(3^{3j}-2^{3j}).
$$

[[theory/g1_tower/L3222_convex_contact_image_places/_index|L3222 supplies the exact denominator and the two remaining prime factors]].
Together they give

$$
\det L=2^P3^{e_{N-c}}R_c.
$$

For $c=N-2$, the denominator is $3^{DN+4}$.
The square boundary $c=N-1$ is excluded from the odd formula.
The common coordinate content $d$ of $L$ is coprime to six,
but may depend on $D$. Dividing it changes the determinant by
$d^2$. An individual vector can have additional dyadic content;
that division must reduce its precision by the same number of bits.

The two-place calculation extends to other convex sequences;
the product $R_c$ does not. In particular $q=2/5$ gives an
extra prime-to-ten factor three already for the two by three
rectangle: $q-1=-3/5$ is no longer a unit at that prime.
No source-height estimate follows from the determinant alone.
