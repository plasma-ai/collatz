---
name: theory/g2_divergence/div/L14341_divisibility_on_short_incoming_paths/_proof
desc: |
  Use one witness per endpoint and group the witnesses by real
  error. Products over equal-size subsets cancel the coefficient
  heights. The incoming multiplier then gives the bound by the
  minimum along the path.
tags: []
sources: []
created: 2026-12-23T00:43:37Z
updated: 2026-12-23T00:43:37Z
---

# theory/g2_divergence/div/L14341_divisibility_on_short_incoming_paths/_proof

***

We prove [[theory/g2_divergence/div/L14341_divisibility_on_short_incoming_paths/_index|the bounds of L14341]]
using the small logarithmic ranges in L14034 and the finite-place
rational Subspace Theorem. Use the notation of the statement.
In particular $\log$ is binary, $x_i=T^i x_0\to\infty$ and
$m_i=\lfloor\log x_i\rfloor$. First prove (2) with an arbitrary
fixed tolerance $\tau>0$ in place of $\eta$.

## 1. Blocks and witnesses

Fix a large integer $L$. By
[[theory/g2_divergence/div/L14034_rational_heights_of_parity_prefixes/_proof|L14034, Section 1]],
under (1) there are disjoint blocks of departures $[r,r+Lm)$,
where $m=m_r$, covering all but $o(N)$ dates in $[0,N)$.
Uniformly on the retained blocks, $m\to\infty$ and
$\log x_{r+t}=m+o(m)$ for $0\le t\le Lm$, including the
right endpoint. These limits are for fixed $L$.

Put $g_t=2^t3^{-J_t(x_r)}$. The log correction term from
the odd steps of the block is at most
$O(Lm\,2^{-m+o(m)})$ by the lower bound on the states.
Multiplying the steps gives $\log g_t=o(m)$. Each increment
of $g_t x_{r+t}$ is either zero or $g_t/3$. Thus
$$
 \log g_t=o(m),\qquad |g_t x_{r+t}-x_r|\le 2^{o(m)}.        \tag{5}
$$

Set aside centers within $\lceil 2Am\rceil$ of either end
of the block. For each remaining center $i$, every allowed
date $j$ lies inside the block since $m_i=m+o(m)$. For each
endpoint date $j=r+t$ admitting a violation of (2) at tolerance
$\tau$ for at least one such center, choose one witness
$(i,b,u,c,d)$. We will cover the endpoint dates and then
enlarge that cover to include every center seeing them.

For a chosen witness put
$$
 y=x_{r+t},\quad z=cu-d,\quad \nu=3^{J_b(u)}2^{-b},\quad
 a=\log c,\quad D=\log\max(1,|\nu z/c-y|),\quad F=g_t\nu z.
$$
Since $[z]_S\le |z|$, violation forces
$$
 2^{a+D+\tau m_i}<|\nu z/c|\le y+2^D.                      \tag{6}
$$
Both $a$ and $D$ are nonnegative. As $\tau m_i\ge1$ eventually,
subtracting $2^D$ gives $a+D\le\log y$ for large $m$.
Also $\nu\ge2^{-b}$, $b\le 2Am$, so (6) gives
$\log |z|=O_A(m)$. Consequently
$$
 v_2(F/c)=t-b+v_2(z)-v_2(c),\qquad
 |v_2(F/c)-t|\le K_A m                                    \tag{7}
$$
for a constant $K_A$ independent of $L$. By (5) and (6),
$$
 |F/c-x_r|\le 2^{D+o(m)},\qquad |F/c|\le 2^{m+o(m)}.         \tag{8}
$$
For a prime $p$ use $|z|_p=p^{-v_p(z)}$. The multipliers
$g_t,\nu$ have no prime factors outside $S$ in either their
numerators or their denominators. Thus
$$
 \sum_{p\in S}\log |F|_p
 =-\log g_t-\log\nu-\log[z]_S
 \le -2a-D-\tau m+o(m).                                   \tag{9}
$$
The sign of $\log\nu$ in (2) is what cancels this term in (9).

## 2. Separation at two

Group the chosen offsets $t$ by the interval
$[D_0,D_0+\tau m/8)$ containing $D$, using consecutive intervals
starting at zero. Since $D\le m+o(m)$ the number of groups is
$O_\tau(1)$ independently of $L$.

Let $q$ be a positive integer to be chosen in terms of $\tau$
alone. In a group try to select $2q$ offsets such that
$$
 \left|\sum_{\ell=1}^{2q} e_\ell t_\ell\right|>C_A q m
 \quad\text{for all nonzero }
 e\in\{-1,0,1\}^{2q},\qquad C_A=2K_A+2.                   \tag{10}
$$
Choose each new offset outside intervals of radius $C_Aqm$
about all signed sums of earlier offsets, including zero.
The last nonzero coefficient of any signed sum gives (10).
If selection stops early, at most $3^{2q-1}$ such intervals
cover the entire group.

Suppose full selections occur for arbitrarily large $N$ at
this fixed $L$. Take a sequence of them and index their
witnesses by $\ell=1,\ldots,2q$ in selection order. Use
$H=\binom{2q}{q}$ coordinates
$$
 U_I=\prod_{\ell\in I} F_\ell
       \prod_{\ell\notin I} c_\ell,\qquad
 I\subseteq\{1,\ldots,2q\},\quad |I|=q.
$$
Every coordinate is nonzero. Its valuation at two equals
$$
 \sum_\ell v_2(c_\ell)+\sum_{\ell\in I}v_2(F_\ell/c_\ell).
$$
Two distinct subsets give a difference of magnitude at least
$m$ by (7) and (10), since the two errors total at most
$2qK_A m$. For every fixed nonzero rational linear form, the
term of least valuation among its nonzero terms is therefore
eventually unique. The form cannot vanish. The same is true
after multiplying the whole vector by any common nonzero scalar.

## 3. Products of the forms

At each finite place in $S$ use the coordinate forms. By (9)
and integrality of the $c_\ell$,
$$
 \sum_{p\in S}\log |U_I|_p\le
 -2\sum_{\ell\in I}a_\ell-qD_0-q\tau m+o(m).              \tag{11}
$$
For the real form indexed by $I$, scan the $2q$ indices in order.
Pair each $\ell\in I$ with the last unused earlier $h\notin I$
if available. Write $u(I)$ for the number of unpaired indices
in $I$. In the product defining $U_I$ replace each paired
$F_\ell c_h$ by $F_\ell c_h-c_\ell F_h$. Expanding gives a
linear form $L_I(U)$ with leading term $U_I$. Every other term
replaces one or more selected indices by smaller indices.
Ordering by the sum of indices gives a triangular matrix with
diagonal one. The forms are independent and depend only on $q$.

Divide the real product for this row by $\prod_\ell c_\ell$.
Each paired factor becomes $F_\ell/c_\ell-F_h/c_h$. Both terms
approximate $x_r$ by (8), so its magnitude is at most
$2^{D_0+\tau m/8+o(m)}$. Each unpaired selected index contributes
at most $2^{m+o(m)}$. Since $D_0\ge0$,
$$
 |L_I(U)|\le
 2^{\sum_\ell a_\ell+q(D_0+\tau m/8)+u(I)m+o(m)}.          \tag{12}
$$

Give each index in $I$ step $+1$ and the others step $-1$,
starting at zero. The unpaired positive steps occur at new
maxima, so $u(I)$ is the maximum partial sum. Reflect the
steps after first hitting $s>0$. This bijects walks reaching
$s$ and ending at zero with walks ending at $2s$. Hence
$$
 \bar u=\frac1H\sum_I u(I)
 =\frac1H\sum_{s=1}^q\binom{2q}{q+s}
 =\frac{4^q-H}{2H}=O(\sqrt q)
$$
by the central binomial coefficient estimate. Every index
occurs in $H/2$ selected subsets. Combining (11) and (12)
and summing the exponents over all rows cancels every $a_\ell$ term.
The result is
$$
 \prod_I\left(|L_I(U)|\prod_{p\in S}|U_I|_p\right)
 \le 2^{H(\bar u-7q\tau/8)m+o(m)}.                         \tag{13}
$$
Fix $q$ large enough that $\bar u<7q\tau/8$.

## 4. Integer vectors and the exceptional centers

Use a single clearing factor
$$
 B=\prod_{\ell=1}^{2q} 2^{b_\ell}3^{J_{t_\ell}(x_r)}.
$$
It makes $V=BU$ integral. Since $B\prod_{p\in S}|B|_p=1$,
homogeneity leaves the entire product (13) unchanged. It need
not preserve any one local bound separately. The times satisfy
$t_\ell\le Lm$, $b_\ell\le2Am$. Thus $\log B=O_{A,q,L}(m)$,
and (6) and (8) imply $\log\|V\|_\infty\le C m$ for a fixed
$C=C(A,q,L)>0$. Here the norm is the largest real absolute
coordinate.

The [[../library/corvaja_zannier_2005_continued_fractions_power_sums/subspace_theorem|finite-place rational Subspace Theorem]]
states that for fixed independent rational linear forms at
each place in $S\cup\{\infty\}$, as many as the dimension, the
nonzero integer vectors with the product of all their absolute
values at most $\|V\|_\infty^{-\rho}$ lie in a finite union of
proper rational subspaces for every fixed $\rho>0$. The vectors
need not be primitive. Apply this with (13), the coordinate
forms and the $L_I$, using
$\rho=H(7q\tau/8-\bar u)/(2C)>0$. This contradicts Section 2,
since a fixed rational subspace would recur along an infinite
subsequence with $m\to\infty$.

For each fixed $L$, selection must therefore stop early in every
group of every retained block once $N$ is large. Enlarge the
covering intervals from Section 2 by $2Am$ at both ends.
Every center with a violation at any given endpoint lies within
this distance of it, even if its own witness differs from the
one chosen. Including the end strips, the loss is $O_{A,\tau}(m)$
centers per block with a constant independent of $L$. Since the
blocks have $Lm$ departures, the upper limiting fraction of
violating centers is $O_{A,\tau}(1/L)$. Letting $L$ increase
proves (2) at tolerance $\tau$. No uniformity in the exceptional
subspaces as $L$ changes is needed.

The same argument with the strips alone shows that, for
every fixed $\delta>0$, outside $o(N)$ centers all nearby
$y=x_j$ satisfy $|\log y-m_i|\le\delta m_i$. Indeed for fixed
$L$ this holds eventually inside each retained block by
Section 1, and the upper limiting fraction lost to strips
is $O_A(1/L)$.

## 5. The minimum and the prime factors of the source

All states from $u$ to $y$ are distinct. A repeat would make
the future of $y$ periodic, contrary to escape. Put
$\lambda=\log(u/y)$ and $R=\log\max(|d|/c,u/v_*)$.
Since $v_*\le\min(u,y)$, $R\ge\max(0,\lambda)$. The correction
product on this incoming path satisfies
$$
 0\le\ln\frac{y}{\nu u}
 =\sum_{\substack{0\le h<b\\ T^h u\ {\rm odd}}}
    \ln\left(1+\frac1{3T^h u}\right)
 \le \min\left(\frac b{3v_*},\ \frac13\sum_{h=1}^{b}\frac1h\right).
$$
Consequently $-\log\nu=\lambda+O(\log(b+2))$ and
$0\le y-\nu u\le by/(3v_*)$ by $1-w\le-\ln w$ for $w>0$.
Thus
$$
 |\nu z/c-y|\le by/(3v_*)+\nu |d|/c
      \le (1+b)2^{R-\lambda}.
$$
Since $R-\lambda\ge0$, (2) at $\tau=\eta/2$ gives
$$
 \log[z]_S\le 2\log c+R+(\eta/2)m_i+O(\log(b+2)).
$$
The last error is at most $(\eta/2)m_i$ for all the allowed
durations at sufficiently late centers, since $b\le A m_i$
and $m_i\to\infty$. This proves (3).

At $b=0$ the cost is $\log c+\log\max(c,|d|)$. For the
coefficient bounds in the statement's discussion it is at
most $(a+f)m_j$. Take $\eta<(\beta-a-f)/2$ and discard also
the $o(N)$ centers where some nearby $m_j<m_i/2$, using the
end of Section 4. This gives the strict threshold there.

For $c=1,d=0$, (3) gives the first inequality of (4).
From a site attaining $v_*$ to $y$ there are at most $b$ steps,
each satisfying $T(v)+1\le(3/2)(v+1)$. This proves the second.
Finally let $\kappa=1-A\log(3/2)>0$. Apply (4) with tolerance
at most $\min(\eta,\kappa/4)$ and use Section 4 with
$\delta=\kappa/4$. Then $v_*\ge 2^{3\kappa m_i/4}-1$ and
$u/[u]_S>1$ for all sufficiently late remaining centers.
Only finitely many exceptional sets of size $o(N)$ have been
combined, proving the simultaneous assertion.
