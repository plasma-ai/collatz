---
name: theory/g1_tower/L13877_formal_dilations_at_radius_one/_proof
desc: |
  Choose a record exponent with controlled growth over the
  next few indices. Isolate a coefficient of the largest
  dilation modulo a prime power.
tags: []
sources: []
created: 2026-12-15T05:25:31Z
updated: 2026-12-15T05:25:31Z
---

# theory/g1_tower/L13877_formal_dilations_at_radius_one/_proof

[[theory/g1_tower/L13877_formal_dilations_at_radius_one/_index|..]]

***

Use the sequence and valuation conditions (1) and (2) of the [[theory/g1_tower/L13877_formal_dilations_at_radius_one/_index|statement]]. The coefficient argument and the height deduction are elementary. The orbit application uses the two results named below.

## A record with controlled growth

Fix nonnegative integers $J,h$ and a real $\epsilon>0$. For $n>J$ put $r_n=t_n/(n-J)$. There are arbitrarily large strict records of $r_n$ satisfying
$$
                       t_{n+h}\le(1+\epsilon)t_n.               \tag{3}
$$
A strict record exceeds every $r_i$ with $J<i<n$. The second condition in (1) makes the record values unbounded. This suffices if $h=0$.

Otherwise suppose every sufficiently late record fails (3). At each such record, once $n$ is large,
$$
 r_{n+h}>(1+\epsilon)\frac{n-J}{n+h-J}r_n
           >(1+\epsilon/2)r_n.
$$
The first index attaining the maximum of $r_i$ for $J<i\le n+h$ is then another strict record, between $n+1$ and $n+h$. Starting with a sufficiently late record $n_0$ and iterating gives records $n_l\le n_0+lh$ with
$t_{n_l}\ge(1+\epsilon/2)^l t_{n_0}$. For any $N\ge n_0$ take $l=\lfloor(N-n_0)/h\rfloor$. Monotonicity gives $t_N\ge t_{n_l}$, contrary to the first condition in (1). This proves (3) at an unbounded sequence of records. Their values $r_n$ tend to infinity.

## A coefficient in the linear terms

Write $F_k=F(X^k)$ using the coefficients in (2). Suppose there is a relation over $\mathbb Q(X)$. Clear denominators and take a nonzero polynomial $P\in\mathbb Z[X,(Y_k)_{k\in I}]$ with $P(X,(F_k))=0$ of least total degree $D$ in the $Y_k$. We have $D\ge1$. Omit unused variables and let $K$ be the largest remaining index. Put
$$
 Q_k=P_{Y_k}(X,(F_i)_{i\in I}).
$$
The derivative in $Y_K$ is a nonzero polynomial of smaller total degree in the $Y_k$, so $Q_K\ne0$. Let $b$ be the smallest exponent with $[X^b]Q_K\ne0$ and put $s=v_p([X^b]Q_K)$.

Take
$$
 h=s+2A,\qquad J>s+(D+1)A,\qquad
 \epsilon>0\ \text{with}\ (K-1)(1+\epsilon)<K.
$$
Use sufficiently late records from (3). For each such $n$ split
$$
 U_k=C+\sum_{j<n}a_j X^{k t_j},\qquad R_k=F_k-U_k,\qquad
 M=n+A+s+1.
$$
All coefficients of $R_k$ are divisible by $p^{n-A}$. Expand $P(X,(F_k-R_k))$ by the binomial formula. Its constant term in the tails vanishes. Terms containing at least two tails vanish modulo $p^M$ since $2(n-A)\ge M$ for large $n$. Thus, coefficient by coefficient,
$$
                  P(X,(U_k))+\sum_{k\in I}R_kQ_k
                     \equiv 0\pmod{p^M}.                       \tag{4}
$$

At degree $K t_n+b$ the term $R_K Q_K$ contributes precisely $a_n[X^b]Q_K$. Each later exponent in $R_K$ would require a coefficient of $Q_K$ below degree $b$. This contribution has valuation at most $n+A+s=M-1$.

For $k<K$, terms of $R_k$ with $j>n+h$ vanish modulo $p^M$ by (2). For $n\le j\le n+h$, the required degree in $Q_k$ is at least
$$
 Kt_n+b-kt_j\ \ge\
 \big(K-(K-1)(1+\epsilon)\big)t_n+b.
$$
This tends to infinity. Each $Q_k$ reduces to a polynomial modulo $p^{s+2A+1}$ because each $F_i$ does. Thus all these coefficients of $Q_k$ vanish modulo that fixed power for large $n$. Multiplying by $a_j$ adds at least $n-A$ to their valuation. The terms with smaller dilations therefore vanish modulo $p^M$ at the specified degree.

## The truncated polynomial cannot cancel this coefficient

Expand $P(X,(U_k))$ into individual products before collecting coefficients. In a product that survives modulo $p^M$, let $j_1,\ldots,j_u<n$ be the indices of the selected series terms, with repetitions. Choices of $C$ contribute no index or degree and $u\le D$. By (2),
$$
 \sum_{\nu=1}^u j_\nu\le M-1+uA\le n+s+(D+1)A.
$$
For $j_\nu>J$ the record property gives $t_{j_\nu}\le r_n(j_\nu-J)$. If at least two indices exceed $J$, then
$$
 \sum_{j_\nu>J}(j_\nu-J)\le n+s+(D+1)A-2J\le n-J-1.
$$
With just one such index the same bound follows from $j_\nu\le n-1$. With none the sum is zero. All the other selected terms together have degree at most $KD t_J$. The degree of the entire product is at most
$$
 \deg_X P+KD t_J+Kr_n(n-J-1)
       = Kt_n-Kr_n+\deg_X P+KD t_J < Kt_n+b
$$
for sufficiently large records. Thus the truncated polynomial has zero coefficient modulo $p^M$ at degree $Kt_n+b$. This contradicts (4).

Finally a relation over $\mathbb C(X)$ would, after clearing denominators, give a nontrivial complex linear dependence among finitely many distinct formal monomials $X^a\prod_k F_k^{e_k}$ indexed by $(a,(e_k))$. Their coefficient matrix has rational entries. Its rows span a finite-dimensional rational vector space, so finitely many rows span all rows. A nontrivial complex kernel of that finite matrix gives a nontrivial rational kernel by elimination. This contradicts independence over $\mathbb Q(X)$.

## Scope of the growth assumptions

Neither condition in (1) can simply be dropped. With $t_n=n$ and $C=0$ the series is $1/(1-3X)$. With $t_n=2^n$ and $C=0$ it satisfies $F(X)=X+3F(X^2)$. In the second example the next exponent of the smaller dilation cancels the term at the larger dilation.

## A height bound at arguments tending to zero

Return to $a_j=3^j$ and write $q=2/3$. Fix $F$, a finite set $I$ of distinct positive integers and an integer $d\ge0$. Whenever the dilates are algebraically independent over $\mathbb Q(X)$, there is a constant $c>0$ such that for all sufficiently large integers $L$, every nonzero $P\in\mathbb Z[(Y_k)_{k\in I}]$ of total degree at most $d$ with
$$
                         P((F(q^{Lk}))_{k\in I})=0
$$
has maximum absolute coefficient $H(P)\ge c(3/2)^L$.

Indeed $t_j\ge j$, so the series converge absolutely at every $|X|<1/3$. The monomials $\prod_k F_k^{e_k}$ of total degree at most $d$ are linearly independent over $\mathbb Q$. As in the finite row argument above, their integer coefficient matrix has full column rank through some finite degree $B$. Thus $Q(X)=P((F_k))$ has a first nonzero coefficient at some $b\le B$, of absolute value at least one. Fix $0<r<1/3$. Summing the absolute coefficient series of the finitely many monomials at $r$ gives a finite constant $C_r$ with
$$
                \sum_{i\ge0}|[X^i]Q|r^i\le C_r H(P).
$$
At $z=q^L<r$ the contribution of all terms after the first to $z^{-b}Q(z)$ has magnitude at most $C_rH(P)z r^{-b-1}$. If $Q(z)=0$ this is at least one. Taking $c=r^{B+1}/C_r$ proves the bound.

## Application to positive shortcut trajectories

On positive integers let $T(2x)=x$, $T(2x+1)=3x+2$ and $x_i=T^i x_0$. Let $t_j$ enumerate the dates with $x_{t_j}$ even, starting at $j=0$. They are infinite in number because during consecutive odd steps the exponent of two in $x_i+1$ drops by one per step. Set
$$
 C=x_0+1,\qquad E(N)=\#\{j:t_j<N\},\qquad
 a=\liminf_{N\to\infty}E(N)/N,\qquad b=\limsup_{N\to\infty}E(N)/N.
$$
Here $F$ has coefficients $3^j$ at the even dates, in addition to $C$. Its convergence radius is $R=3^{-b}$. Indeed $E(N)/N$ is largest between successive increments just after each increment, so $b=\limsup_j(j+1)/(t_j+1)=\limsup_j j/t_j$. The coefficient root test gives the formula.

Use the [[theory/g2_divergence/L13534_squared_log_even_step_floor/_index|even-step lower bound]] $E(N)\gg(\log_2 N)^2$ for all sufficiently large $N$ on the fixed orbit. Since $E(t_n)=n$, this gives $\log(1+t_n)=O(\sqrt n)$. If $a=0$, take arbitrarily large $N$ along which $E(N)/N\to0$. With $n=E(N)$ we have $t_n\ge N$ and $n\to\infty$. Thus (1) holds. In particular the formal theorem and the height bound apply when $R=1$, since then $a=b=0$.

The [[theory/g1_tower/L13726_all_orbit_differential_transcendence_dilate_independence_and_ode_exclusion/_index|formal dilate result in part (a2)]] covers every positive integer orbit that is not eventually periodic and has $R<1$. Its proof compares distinct radii. Part (a1) handles one series and its derivatives when $a=0$. The present coefficient argument adapts the truncation in (a1) and treats several distinct dilations at once when $a=0$. This overlaps (a2) when $a=0<b$ and supplies the case $R=1$ omitted there. It also gives the height conclusion at the end of (c1) for multiple distinct dilations at $R=1$.

For clarity, in the proof of part (a2) one can make the following choices. With $K$ the smallest active dilation, minimal total degree ensures the leading coefficient in its variable does not vanish after substituting the larger dilates. These larger dilates are analytic on a common disk of radius greater than $R^{1/K}$. In the field of meromorphic germs at zero take the monic minimal polynomial of $F(X^K)$ over the subfield of functions meromorphic on this disk. This polynomial is separable. On a closed subdisk of radius still greater than $R^{1/K}$ the poles of its coefficients and the zeros and poles of its discriminant form a finite set. The local branch argument applies to this polynomial without any irreducibility requirement on the original relation after substitution.

In the coefficient estimate there, with $\nu_{\min}$ the least singular exponent, take the integer differentiation order $k>1+|\nu_{\min}|$. Then $O(R^{-n}n^{-k})=o(R^{-n}n^{-\nu_{\min}-1})$. In the last step the continuous ratio function with values in $\{1,3\}$ is uniformly continuous on the compact group. Some neighborhood of the identity therefore preserves its value under translation at every point, giving a common period as in part (a2).

This proves algebraic independence of all distinct positive dilates over $\mathbb Q(X)$ whenever the orbit is not eventually periodic. The finite row argument again gives the assertion over $\mathbb C(X)$. For every integer $k\ge2$ this excludes any nonzero polynomial equation over $\mathbb Q(X)$ among $F(X),F(X^k),\ldots,F(X^{k^m})$ for finite $m$. Conversely an eventually periodic trajectory has eventually periodic parity. Each period of length $u$ with $v$ even dates multiplies the corresponding series block by $3^vX^u$, so geometric summation gives $F(X)=A(X)\in\mathbb Q(X)$. For example it satisfies the nonlinear equation
$$
              F(X^k)-F(X)^2+A(X)^2-A(X^k)=0.
$$

The proof gives no joint independence for derivatives of several dilates. The height bound concerns arguments tending to zero. It gives no algebraic independence at the fixed argument $2/3$ and excludes no escaping orbit.
