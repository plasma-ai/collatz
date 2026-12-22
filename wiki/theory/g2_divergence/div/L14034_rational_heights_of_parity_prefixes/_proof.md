---
name: theory/g2_divergence/div/L14034_rational_heights_of_parity_prefixes/_proof
desc: |
  Bound total logarithmic range on consecutive blocks.
  Products of separated displacements give independent forms
  with a small product at three places. A reduced lattice basis
  then gives odd denominators at every precision.
tags: []
sources: []
created: 2026-12-17T06:09:22Z
updated: 2026-12-17T06:09:22Z
---

# theory/g2_divergence/div/L14034_rational_heights_of_parity_prefixes/_proof

***

We prove [[theory/g2_divergence/div/L14034_rational_heights_of_parity_prefixes/_index|the simultaneous estimate]]
using the finite-place rational Subspace Theorem and a
two-dimensional lattice argument.

Use the shortcut map $T$ with $Tx=x/2$ for even $x$ and
$Tx=(3x+1)/2$ for odd $x$. All logarithms are binary. Fix a positive
integer $x_0$ with $x_i=T^i x_0\to\infty$. Write $y_i=\log x_i$ and
$m_i=\lfloor y_i\rfloor$. For integers $j,h\ge0$ put
$$
 H_j(h)=\min\{\max(c,|d|): c,d\in\mathbb Z,\ c>0,\ c\text{ odd},
                         \ 2^h\mid cx_j-d\}.
$$
The numerator may have either sign or be zero. The exact representative
$(1,x_j)$ is allowed.

**Theorem.** Along a sequence of horizons $N\to\infty$, suppose that
for every fixed $\epsilon>0$,
$$
 B_N(\epsilon)=
 \#\{0\le i<N:\max_{0\le t\le\min(m_i,N-i)}
                     (y_{i+t}-y_i)\ge\epsilon m_i\}=o(N).
 \tag{1}
$$
Then for every fixed $A,\delta>0$, all but $o(N)$ centers $0\le i<N$
satisfy
$$
 \left|\log H_j(h)-\min(h/2,m_j)\right|\le\delta m_j
 \tag{2}
$$
simultaneously for all integers $j\ge0$ with $|j-i|\le A m_i$ and
all integers $h\ge0$. Only the test in (1) stops at $N$. Neither $j$
nor $j+h$ in (2) is required to be at most $N$.

On rationals with odd denominator use the parity of the numerator.
Two such rationals have equal parity precisely when their difference
is divisible by two in the $2$-adic integers. Each common departure
multiplies that difference by $1/2$ or $3/2$, lowering its valuation by
one unless it is zero. Thus the congruence defining $H_j(h)$ says
exactly that $d/c$ follows the next $h$ parities from $x_j$. Canceling
a common divisor preserves the congruence because that divisor is odd.

The arithmetic input is the **finite-place rational Subspace Theorem**,
as stated by Corvaja and Zannier (2005), p. 741. See the
[[../library/corvaja_zannier_2005_continued_fractions_power_sums/subspace_theorem|statement and normalization]].
For each $v\in\{\infty,2,3\}$ fix $D$ independent rational linear
forms $L_{1,v},\ldots,L_{D,v}$ in $D$ variables. For fixed $\gamma>0$
the nonzero integer vectors $U$ satisfying
$$
 \prod_{v\in\{\infty,2,3\}}\prod_{\ell=1}^D |L_{\ell,v}(U)|_v
          \le\|U\|_\infty^{-\gamma}
$$
lie in a finite union of proper rational subspaces. Use the usual
absolute value at infinity and $|z|_p=p^{-v_p(z)}$ for nonzero $z$,
where $v_p(p)=1$. The norm $\|U\|_\infty$ is the maximum of the
absolute values of the coordinates. No primitivity is required.

## 1. Blocks of small logarithmic range

Each step changes $y_i$ by at most one. Start at a fixed date after
which all $m_i\ge8$. Partition the departures up to $N$ into consecutive
intervals, each of length $\lfloor m_r/4\rfloor$ at its left endpoint
$r$, truncating the last as needed. Include both endpoint states when
taking the range or the largest forward gain
$$
 u=\max_{r\le s\le t\le r'}(y_t-y_s)
$$
on an interval with right endpoint $r'$. Throughout it
$m_r/2\le m_i\le2m_r$.

If $u\ge4\epsilon m_r$, take the first $\lceil u/2\rceil$ dates
starting at a maximizing $s$. All precede $t$ by the step bound.
Each sees a gain of at least $u/2\ge\epsilon m_i$ by $t\le N$ in
at most $m_i$ steps. These dates are disjoint across intervals.
The sum of $u$ on such intervals is at most $2B_N(\epsilon)$.
The remaining intervals contribute $O(\epsilon N)$ since each complete
one has length at least $m_r/8$ and the last has $m_r\le y_0+N$.
Taking $N$ to infinity and then $\epsilon$ to zero gives $\sum u=o(N)$.

The maximum on an interval is at most $y_r+u$ and the minimum at
least $y_{r'}-u$. Summing $2u+y_r-y_{r'}$ telescopes. Thus the sum
of the ranges is $o(N)$, and in particular $\max_{i\le N}m_i=o(N)$.

Fix an integer $L\ge2$. From the same initial date form consecutive
blocks of $Lm_r$ departures, restarting at each new left endpoint
$r$. At most two blocks share departures with a short interval
starting at $s$. Indeed if a block begins inside that interval then
$Lm_r\ge Lm_s/2$, so the block covers the rest of the interval.
Split each block at the short interval boundaries. Its range is at
most the sum of the ranges on the pieces, so the sum of the block
ranges is at most twice the sum of the short ranges.

Discard the final incomplete block and all blocks starting before
$\sqrt N$. They cost $o(N)$ dates by the maximum bound. Also discard
blocks of range greater than $\epsilon_N m_r$, where $\epsilon_N$
tends to zero so slowly that the sum of the ranges is $o(\epsilon_N N)$.
Their total length is $o(N)$ for this fixed $L$. On the retained
blocks $m=m_r\to\infty$ uniformly and $y_{r+t}=m+o(m)$ for
$0\le t\le Lm$.

Write $w_i=x_i\bmod2$, $\theta=\log 3$,
$J_t=\sum_{0\le s<t}w_{r+s}$ and $g_t=2^t3^{-J_t}$. Multiplication
of the shortcuts gives
$$
 y_{r+t}-y_r=\theta J_t-t+
    \sum_{0\le s<t}w_{r+s}\log(1+1/(3x_{r+s})).
$$
The last sum is at most $O(Lm\,2^{-m+o(m)})$. Hence
$\log g_t=o(m)$ uniformly. Also
$$
 g_{t+1}x_{r+t+1}-g_t x_{r+t}
       =w_{r+t}2^t3^{-J_{t+1}} .
 \tag{3}
$$
The sum of these increments on the block is at most $2^{o(m)}$.

## 2. Excluding excessive divisibility

Fix $0<\eta<1$. Call a date $j$ exceptional if some integers $c>0,d$,
with $R=\max(c,|d|)$, satisfy
$$
 z=cx_j-d\ne0,\qquad v_2(z)\ge2\log R+\eta m_j .
 \tag{4}
$$
Here $c$ may be even. We prove that only $o(N)$ centers $i<N$ have
an exceptional date $j\ge0$ within $A m_i$ steps. The use of all
denominators will give the upper bound for odd denominators in (2).

Choose a positive integer $q$ so large that, with $D=\binom{2q}{q}$,
$$
 \frac{4^q-D}{2qD}<\eta .
 \tag{5}
$$
This is possible by the central binomial coefficient estimate
$D\sim4^q/\sqrt{\pi q}$. The choice is independent of $L$.

In a retained block try to select $2q$ exceptional dates $r+t_i$
so that
$$
 \left|\sum_{i=1}^{2q}e_i t_i\right|>4qm
 \quad\text{for every nonzero }e\in\{-1,0,1\}^{2q}.
 \tag{6}
$$
At each step avoid intervals of radius $4qm$ about all signed sums
of the previously selected offsets, including zero. This enforces (6)
by considering the last selected offset with nonzero coefficient.
If the choice stops early, at most $3^{2q-1}$ such intervals cover
all exceptional offsets in the block.

Suppose a complete selection occurs along a sequence of retained blocks
with $m\to\infty$ and $L$ fixed. Use subscripts $i=1,\ldots,2q$ for
the chosen witnesses $c_i,d_i,z_i,R_i$ in (4), and put $b_i=\log R_i$.
Since $|z_i|\le R_i(x_{r+t_i}+1)$, (4) gives
$$
 b_i\le (1-\eta)m_{r+t_i}+1,\qquad
 0\le v_2(z_i)-v_2(c_i)\le 2m+o(m).
 \tag{7}
$$
The lower bound uses $v_2(c_i)\le b_i$. Write $J=J_{Lm}$ and
$W=\theta J$. Form the integers
$$
 F_i=2^{t_i}3^{J-J_{t_i}}z_i,\qquad
 U_S=\prod_{i\in S}F_i\prod_{i\notin S}c_i
 \quad(S\subseteq\{1,\ldots,2q\},\ |S|=q).
$$
All coordinates are nonzero and $\log\|U\|_\infty=O_{q,L}(m)$.
Their valuations at two are
$$
 v_2(U_S)=\sum_i v_2(c_i)+
          \sum_{i\in S}(t_i+v_2(z_i)-v_2(c_i)).
$$
In the difference of two valuations, the offset sums differ by more
than $4qm$ by (6). Each sum of the remaining $q$ terms lies between
zero and $2qm+o(m)$ by (7). Thus the valuations differ by at least
$2qm-o(m)$. In any fixed nontrivial rational linear combination of
the coordinates the term of least valuation is eventually unique
among the nonzero terms. The combination cannot vanish. Thus each
fixed proper rational subspace contains only finitely many of these
vectors.

Use coordinate forms at two and three. Since
$t_i-\theta J_{t_i}=o(m)$, the contribution of $F_i$ to
$v_2+\theta v_3$ is at least $W+2b_i+\eta m-o(m)$. Consequently
$$
 \log(|U_S|_2|U_S|_3)
 \le -qW-2\sum_{i\in S} b_i-q\eta m+o(m).
 \tag{8}
$$

At infinity we use the cancellation in (3). For distinct $i,j$,
$$
 \begin{aligned}
 |F_i c_j-c_i F_j|&\le 2^{W+b_i+b_j+o(m)},\\
 |F_i c_j|&\le 2^{W+b_i+b_j+m+o(m)} .
 \end{aligned}
 \tag{9}
$$
Indeed $F_i=3^J g_{t_i}(c_i x_{r+t_i}-d_i)$. In the difference
the state terms involve $c_ic_j$ times the change in $g_t x_{r+t}$
between the two offsets. The remaining terms after removing $3^J$
are bounded by $R_i R_j(g_{t_i}+g_{t_j})$. The second bound follows
directly from $y_{r+t_i}=m+o(m)$.

For each $S$ scan indices in order from $1$ to $2q$. Match each
$i\in S$ to the most recent unused earlier $j\notin S$ if possible.
Let $u(S)$ count the unmatched members of $S$. In $U_S$ replace each
matched $F_i c_j$ by $F_i c_j-c_i F_j$. The expanded product is a
linear form $L_S(U)$ with leading term $U_S$. Every other term swaps
one or more members of $S$ for smaller indices. Ordering the subsets
by the sum of their indices makes the matrix triangular with diagonal
one. These are fixed independent forms. There are $u(S)$ remaining
factors of each type, so (9) gives
$$
 |L_S(U)|\le 2^{qW+\sum_{i=1}^{2q}b_i+u(S)m+o(m)} .
 \tag{10}
$$

Give indices in $S$ step $+1$ and the others step $-1$. The unmatched
positive steps occur precisely at new maxima of the partial sums,
starting at zero. Thus $u(S)$ is the maximum. Reflecting the steps
after the first visit to level $l>0$ bijects paths reaching that level
and ending at zero with paths ending at $2l$. Hence
$$
 \sum_S u(S)=\sum_{l=1}^q\binom{2q}{q+l}=\frac{4^q-D}{2}.
$$
Each index belongs to exactly $D/2$ subsets. Therefore the individual
height terms in (8) and (10) cancel on multiplication, even though
the witnesses can have different heights. We get
$$
 \prod_S \bigl(|L_S(U)|\,|U_S|_2\,|U_S|_3\bigr)
 \le 2^{(\sum_S u(S)-qD\eta)m+o(m)} .
$$
By (5) and the norm bound this is at most $\|U\|_\infty^{-\gamma}$
for some fixed $\gamma>0$ and all sufficiently large $m$. Indeed if the exponent is $-\kappa m+o(m)$ and
$\log\|U\|_\infty\le C m$ with $C>0$, take
$\gamma=\kappa/(2C)$. The Subspace Theorem contradicts the exclusion of every fixed proper
rational subspace above.

For this fixed $L$ the selection must therefore stop early on every
retained block for all sufficiently large $N$. Discard centers within
$2Am$ of either block end. Every remaining center sees only dates
inside its block since $m_i\le2m$. Enlarge each of the covering
intervals by $2Am$ at both ends. Together with the end strips they
cost $O_{q,A}(m)$ centers per block, with constant independent of $L$.
As the blocks have length $Lm$, the upper limiting fraction of centers
seeing (4) is $O_{q,A}(1/L)$. Now send $L$ to infinity. This proves
the assertion about (4) without any uniformity in the exponent or
exceptional subspaces of the Subspace Theorem.

## 3. Odd denominators and all precisions

Take a center outside the exceptional set just proved and any allowed
date $j$. Write $x=x_j$, $m=m_j$, $Q=2^h$. For $0\le h\le2m$ every
nonzero vector $(c,d)$ in the lattice
$$
 \Lambda=\{(c,d)\in\mathbb Z^2: Q\mid cx-d\}
$$
has sup norm at least $2^{h/2-\eta m/2}$. For $c=0$ the norm is at
least $Q$. Otherwise change signs to make $c>0$. If $cx=d$, the
norm is at least $x\ge2^m$. In every other case the bound follows
from $v_2(cx-d)\ge h$ and the absence of (4).

Let $\lambda$ be the shortest nonzero Euclidean length in $\Lambda$.
The square $\{0,\ldots,\lfloor\sqrt Q\rfloor\}^2$ has more than $Q$
points. Two give the same residue $cx-d$ modulo $Q$, so their
difference gives $\lambda^2\le2Q$. In the lattice basis
$(1,x),(0,Q)$ a shortest vector
has coprime coordinates, since otherwise it could be shortened.
Complete it to a basis by Bézout's identity. Subtract a nearest
integer multiple of the first vector from the second so that the
parallel component has length at most $\lambda/2$. The perpendicular
component has length $Q/\lambda$ by the determinant. Both basis
vectors now have length at most $2Q/\lambda$. Their first coordinates
generate $\mathbb Z$ since $(1,x)\in\Lambda$. At least one is odd,
and changing its sign if needed gives a positive odd denominator.
Thus
$$
 2^{h/2-\eta m/2}\le H_j(h)\le 2Q/\lambda
             \le 2^{h/2+\eta m/2+1}\qquad(0\le h\le2m).
$$
An even first coordinate cannot simply be divided by two at the same
precision. For example, at the integer $x=3\cdot2^{m-1}$ with
$h=m\ge4$, the lattice contains $(2,0)$ while every odd $c$ has
$cx\equiv Q/2\bmod Q$. The minimum height with odd denominator
there is $Q/2$.

At $h=0$ the height is one. For $h\ge2m$ monotonicity and $(1,x)$ give
$$
 m-\eta m/2\le\log H_j(h)\le\log x<m+1.
$$
In fact $H_j(h)=x$ whenever $h\ge2m+2$. Any cheaper pair would give
$0<|cx-d|\le(x-1)(x+1)<2^{2m+2}$. The cutoff is sharp for general
integers. At $x=2^{m+1}-1$ with $m\ge2$, the cheaper pair
$(2^m+1,2^m-1)$ has residual $2^{2m+1}$.

Choose $0<\eta<\min(1,\delta)$. Discard also centers
$i\le A\max_{s\le N}m_s+\sqrt N$, at cost $o(N)$ by Section 1.
Every allowed $j$ then exceeds $\sqrt N$, so $m_j\to\infty$ uniformly
by escape. The error $\eta m_j/2+1$ is at most $\delta m_j$ for
large $N$. The absence of (4) gives this for every $h$ at once,
which proves (2).

The theorem leaves open whether one fixed escaping orbit can satisfy
(1). A contradiction from (2) would require a fixed proportional
deviation near a positive fraction of centers on the same horizons.
Isolated dates are allowed. The argument gives no exclusion of cycles.
