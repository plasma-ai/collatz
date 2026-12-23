---
name: theory/g0_cycles/unit_support/L14484_smooth_odd_return_graphs/_proof
desc: |
  Bound all possible Pell indices by a cyclotomic argument.
  Screen one denominator per radicand and check both signs
  on every surviving power.
tags: []
sources: []
created: 2026-12-23T04:45:56Z
updated: 2026-12-23T04:45:56Z
---

# theory/g0_cycles/unit_support/L14484_smooth_odd_return_graphs/_proof

***

The [[theory/g0_cycles/unit_support/L14484_smooth_odd_return_graphs/_index|smooth graph classification]]
uses an elementary reduction and a finite enumeration. We need no
lower bound on a cycle length or on its smallest site.

## The reduction

Call a positive integer smooth if all its primes are at most $P$.
Take positive smooth odd $y,z$ prime to three with
$3y+\sigma=2^a z$, where $a\ge1$ and $\sigma=\pm1$. Write
$$
 X=6y+\sigma,\qquad X^2-1=12\cdot2^a yz=DY^2
$$
with $D$ squarefree and $Y>0$. Thus $3\mid D$, $3\nmid Y$ and
both $D$ and $Y$ are smooth. Conversely we can test each solution
by computing $y=(X-\sigma)/6$, checking its domain and computing
the next odd site.

For each occurring $D$, let $\alpha=x_1+y_1\sqrt D$ be the least
unit above one of norm one in $\mathbb Z[\sqrt D]$. This minimum
exists because the constant coefficient $(u+u^{-1})/2$ increases
with $u>1$ and is integral. Division by powers of $\alpha$ leaves
a unit in $[1,\alpha)$, necessarily one. Write
$\beta=\alpha^{-1}$ and $\alpha^j=X_j+Y_j\sqrt D$.
The geometric sum for $\alpha^j-\beta^j$ gives
$U_j=Y_j/y_1\in\mathbb Z$ and $U_d\mid U_j$ if $d\mid j$.
Indeed the quotient is a conjugation invariant integer combination
of powers of $\alpha$ and $\beta$.

## A ceiling on the index

If $P\ge5$ and $Y_n$ is smooth, then $n\le(P+1)/2$.
Suppose otherwise, so $n\ge4$. With $\mu$ the Möbius function and
$\varphi$ Euler's totient, take the homogeneous cyclotomic value
$$
 H=\prod_{\zeta\text{ primitive of order }n}(\alpha-\zeta\beta)
   =\prod_{d\mid n} U_d^{\mu(n/d)}.
$$
The equality follows by factoring $\alpha^d-\beta^d$ over roots of
unity. Each factor has modulus at least
$\alpha-\beta=2\sqrt{x_1^2-1}\ge\sqrt{12}$. For $s=\varphi(n)\ge2$
we have $3^s>2s^2$ by induction and $s^2\ge n/2$ by the prime power
formula, since only the factor $2^1$ can contribute less than one to
$\varphi(n)^2/n$. Hence $|H|>n$.

For a prime $q\mid U_n$ let $r$ be its first positive index in $U_j$.
It is at most $n$ and $q\le P$. The following cases give
$q\mid U_j$ exactly at the multiples of $r$.

* For odd $q\nmid Dy_1$, in a field containing $\sqrt D$ modulo $q$
  the test is $\alpha^{2j}=1$. Frobenius sends $\alpha$ either to
  itself or to $\beta$. Thus $r$ divides $(q-1)/2$ or $(q+1)/2$,
  so $r<n$.
* For odd $q\mid Dy_1$, binomial expansion gives
  $U_j\equiv jx_1^{j-1}\pmod q$ with $q\nmid x_1$. Hence $r=q$.
  If $r=n$, then $q\ge5$ and
  $U_q\equiv qx_1^{q-1}\pmod{q^2}$. The intermediate terms each
  contain $qDy_1^2$ and the last contains $(Dy_1^2)^{(q-1)/2}$.
* At two the recurrence $U_{j+2}=2x_1U_{j+1}-U_j$ with
  $U_0=0$, $U_1=1$ gives $r=2$.

For $r<n$ we have $q\mid Y_r$ and $q\nmid X_r$. In the expansion
of $U_{rk}/U_r$ the linear term is $kX_r^{k-1}$. The terms at odd
indices $j\ge3$ have valuation at least
$v_q(k)+j-1-v_q(j)>v_q(k)$ by
$j\binom kj=k\binom{k-1}{j-1}$. Therefore
$$
 v_q(U_{rk})=v_q(U_r)+v_q(k).
$$
In the Möbius sum the constant cancels and
$v_q(k)=\sum_{a\ge1}\mathbf1_{q^a\mid k}$ contributes one exactly
when $n/r$ is a positive power of $q$, zero otherwise. The case
$r=n=q$ contributes one as well. All primes in the product for $H$
divide $U_n$, so $|H|$ divides $n$, a contradiction.

## A denominator that divides every solution

Here is the continued fraction argument for the finite screen.
Write $a_0=\lfloor\sqrt D\rfloor$, $m_0=0$, $d_0=1$ and iterate
$$
 a_j=\left\lfloor\frac{a_0+m_j}{d_j}\right\rfloor,\quad
 m_{j+1}=a_jd_j-m_j,\quad d_{j+1}=(D-m_{j+1}^2)/d_j.
$$
These are the digits of $\sqrt D$ since the complete quotient is
$(\sqrt D+m_j)/d_j$. For $j\ge1$ this quotient exceeds one and its
conjugate lies in $(-1,0)$, first by direct substitution and then
by subtracting the digit and inverting. In particular
$0<m_j\le a_0$ and $a_0-m_j<d_j\le a_0+m_j$. Integrality follows
by induction from $m_{j+1}\equiv-m_j\pmod{d_j}$.

Write $p_i/q_i$ for the convergents from the usual recurrence
$z_i=a_i z_{i-1}+z_{i-2}$ with initial pairs at $-2,-1$ equal to
$(0,1)$ for $p$ and $(1,0)$ for $q$. Substituting the complete
quotient into the convergent formula for $\sqrt D$ gives
$$
 p_{j-1}=m_jq_{j-1}+d_jq_{j-2},\qquad
 Dq_{j-1}=m_jp_{j-1}+d_jp_{j-2}.
$$
Subtracting after multiplication by $p_{j-1}$ and $q_{j-1}$ gives
$p_{j-1}^2-Dq_{j-1}^2=(-1)^jd_j$ by the determinant recurrence.

Every positive Pell solution $x,y$ gives a convergent since
$|x/y-\sqrt D|<1/(2y^2)$. Indeed for $y>1$ the two finite continued
fractions of $x/y$ differ by splitting the final digit into one less
and a final one. Their preceding convergents have denominators $b<y$
and lie on opposite sides by the determinant formula. Appending a
real tail greater than one covers the interval from $x/y$ to each
mediant with the preceding convergent, of length
$1/(y(y+b))>1/(2y^2)$. For $y=1$, $D=x^2-1$ gives initial digits
$x-1,1$. Thus the first $L\ge1$ with $d_L=1$ gives the fundamental
solution, since the convergent numerators increase and norm minus
one is impossible modulo three.

In particular $L$ is even and $m_L=a_0=m_1$. The recurrence reverses
about this segment. In detail $d_{L-1}=D-a_0^2=d_1$, and
$m_{j-1}=a_{j-1}d_{j-1}-m_j$ with
$a_{j-1}=\lfloor(a_0+m_j)/d_{j-1}\rfloor$ for $j\ge2$, by
$0\le a_0-m_{j-1}<d_{j-1}$. This gives $m_{L+1-j}=m_j$.
Consequently $m_{k+1}=m_k$ at $k=L/2$. An earlier equality
would reflect the same recurrence back to $d_{2k'}=1$ at twice
that earlier index $k'$, contradicting minimality.

Set $p=p_{k-1}$, $q=q_{k-1}$. We have $d_k\mid2m_k$, hence
$d_k\mid2p$. The number $(p+q\sqrt D)^2/d_k$ is an integral unit
of norm one since $p^2-Dq^2=\pm d_k$. It exceeds one and is less
than $\alpha^2$ by comparison with convergent $L-1$. Thus it equals
$\alpha$, proving $q\mid y_1$ by $y_1=2pq/d_k$.

## Enumeration

Take $P=67$. Enumerate the $2^{18}$ squarefree products of primes
through $67$ containing three. On each, find $k$ as above and track
$q_{k-1}$ modulo the largest power of each prime through $67$ at
most $2^{32}$. A zero residue leaves that radicand for exact testing.
Otherwise these residues give all small prime valuations exactly.
Discard only if
$$
 \sum_{p\le67\text{ prime}}v_p(q_{k-1})\lceil\log_2 p\rceil
 <\lfloor(k-1)/2\rfloor.
$$
This implies a prime above $67$ since the recurrence gives
$q_i\ge2^{\lfloor i/2\rfloor}$ for $i\ge0$. Every $Y_n$ then
has that prime.

For each retained radicand compute the first norm-one convergent
in full integers. If $y_1$ is smooth and prime to three, test all
powers $1\le n\le34$. For smooth $Y_n$ prime to three test each
sign directly as in the reduction. For each source follow the
resulting edges until the next site is missing, repeated or below
the source. Count a cycle only upon return to its least member.

The [enumeration](evidence/_index.md) gives the following results.
Both signs use the same list of radicands.

| Sign | Edges | Largest input | Cycles in odd order |
| --- | ---: | ---: | --- |
| $+1$ | 394 | 1205545875499 | $(1)$ |
| $-1$ | 352 | 1527430445875 | $(1)$, $(5,7)$, $(17,25,37,55,41,61,91)$ |

All odd sites of a cycle are prime to three by their incoming
equations. Thus a cycle outside these lists must have an odd site
with a prime factor at least $71$.
