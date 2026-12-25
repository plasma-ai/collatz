---
name: theory/g2_divergence/L14540_polynomial_divisibility_in_escape_windows/_proof
desc: |
  Select separated arrival dates and use two applications
  of the Subspace Theorem. Match individual factors at the
  real place and stop blocks when the height changes.
tags: []
sources: []
created: 2026-12-24T05:44:38Z
updated: 2026-12-24T05:44:38Z
---

# theory/g2_divergence/L14540_polynomial_divisibility_in_escape_windows/_proof

***

Use the [notation of L14540](_index.md). Our arithmetic input is the
[[../library/corvaja_zannier_2005_continued_fractions_power_sums/subspace_theorem|finite-place rational Subspace Theorem]]
in the following form. In fixed dimension $D\ge2$ take a fixed
basis of rational linear forms $L_{j,v}$ at each place $v$ of
$S\cup\{\infty\}$. For each fixed $\gamma>0$ the nonzero integer
vectors $V$ satisfying
$$
 \prod_v\prod_{j=1}^D |L_{j,v}(V)|_v
                  \le\|V\|_\infty^{-\gamma}
$$
lie in finitely many proper rational subspaces. Use the maximum
norm, the usual real absolute value and $|p|_p=p^{-1}$.
We will have products bounded by $2^{-cm}$ and cleared log norms
at most $C'm$, with $c,C'>0$ fixed in each application. Thus
$\gamma=c/C'$ suffices. We also use the small range blocks of
L14034 for the rare gains assertion in Section 5.

## 1. Local cover

Enlarge $S$ to contain 2 and 3. Put $\eta=\min(1,\epsilon)/2$,
$\lambda=(d+1)^{-2}$. Choose $n$ so large that
$3d\sqrt n<n\lambda\eta/4$. Put $K=n(d+1)$, $M=(d+1)^{2n}$.
Choose $\tau>0$ with $1000 M K\tau<\min(1,\lambda\eta)$ and take
$\delta=\tau/4$. All subsequent little-oh errors are at fixed
parameters, including fixed integer $L\ge1$.

Consider a block of at most $Lm$ departures starting at $r$,
$m=m_r\to\infty$, with all its states including the final one satisfying
$|\log x_{r+t}-m|\le\tau m$. Consider only witnesses with both the
center and the tested endpoint inside this block. Their offsets
$t=j-r$ are covered by $O_{d,\epsilon,A}(1)$ intervals of length
$O_{d,\epsilon,A}(m)$, independently of $L$. This assertion needs no
escape hypothesis.

Write $J_t(v)$ for the odd count among the first $t$ departures
from $v$. Put $X=x_r$ and $g_t=2^t3^{-J_t(X)}$. For the chosen
incoming path put $\nu=3^{J_b(u)}/2^b$ and $G=g_t\nu$.
The shortcut product correction on either path is exponentially small
in $m$. Indeed $|m_i-m|\le\tau m+1$ at a tested center, so all
incoming heights are within $2\tau m$ of $m$. In particular

$$
 \begin{aligned}
 |\log G|&\le 5\tau m,& |G u-X|&\le 2^{5\tau m},\\
 |v_2(G)-t|&=b\le 2A m,& |\log u-m|&\le2\tau m.
 \end{aligned}                                               \tag{3}
$$

Indeed $g_t x_{r+t}/X$ and $x_{r+t}/(\nu u)$ are products of
$1+1/(3v)$ over odd departures $v$ on the respective paths.
Their logarithms are $O_{L,A}(m2^{-(1-2\tau)m})$, and their
quotient is $Gu/X$. Both $G$ and its inverse are supported on
2 and 3. The
coefficients of $F$ have absolute value at most $2^{\tau m}$ and
$\log[F(u)]_S\ge\eta m$.

Choose one witness per offending endpoint and group these by the nonempty set
$B=\{a\in[0,d]\cap\mathbb Z:[Z^{d-a}]F(Z)\ne0\}$.
Choose $n$ offsets in a group satisfying

$$
  \left|\sum_i e_i t_i\right|>C m
 \quad(0\ne e\in[-2d,2d]^n\cap\mathbb Z^n),\qquad
 C=100K(1+A).                                                \tag{4}
$$

In the local proof the selection index $i$ runs from 1 to $n$. If greedy
selection stops early then the asserted cover follows, since each
forbidden value for a new offset lies within $Cm$ of a signed bounded
linear combination of earlier offsets divided by a nonzero integer
of magnitude at most $2d$. There are at most
$4d(4d+1)^{n-1}$ such intervals per support, also covering any
previous choices by taking differences. It suffices to rule out full selections
along any sequence with $m\to\infty$. Fix the support on a subsequence.
Write $c_{i,a}=[Z^{d-a}]F_i$, $Y_i=G_i u_i$.

Form a vector with one coordinate for each pair of arrays
$a\in B^n$, $s\in\{0,\ldots,d\}^n$,

$$
 V_{a,s}=\prod_i c_{i,a_i}G_i^{a_i}Y_i^{s_i}.
                                                               \tag{5}
$$

Its dimension $D=(|B|(d+1))^n$ is at most $M$. Clearing powers
of two and three by one common scalar gives an integer vector
of log norm $O_{L,A,n,d}(m)$. This clearing preserves the product
of norms of bases at infinity and all primes of $S$.

## 2. Equal powers of the multipliers

No fixed nonzero rational form in (5) vanishes infinitely often.
Clear its fixed denominators and group terms by $k_i=a_i+s_i$.
Within any nonempty group, factor out $\prod_i G_i^{k_i}$. The rest
is an integer sum of terms $b_s\prod_i c_{i,k_i-s_i}u_i^{s_i}$
with fixed nonzero integer $b_s$ and distinct arrays $s$.

Let $h$ be the largest $\sum_i s_i$ in this sum. On dividing by
$X^h$ its leading part is

$$
 \sum_{\sum s_i=h} W_s,\qquad
 W_s=b_s\prod_i c_{i,k_i-s_i}G_i^{-s_i}.                      \tag{6}
$$

Define $W_s$ by the same formula also for the lower terms.
By (3) each $|W_s|\le 2^{7K\tau m}$ for large $m$.
Its exact contribution after division is
$W_s X^{\sum_i s_i-h}\prod_i(Y_i/X)^{s_i}$.
The last product differs from one by $O_{n,d}(2^{(-1+5\tau)m})$,
and lower terms lose at least one power of $X$. Thus the total
error is at most $2^{(-1+20K\tau)m}$ for large $m$.
The leading numbers $W_s$ have pairwise
2-adic valuations separated by more than $m$ by (4), since the date
errors contribute at most $2And\,m$, the coefficients at most
$n\tau m$ on either side and the $b_s$ only a fixed amount.
Consequently no fixed proper rational subspace contains these
vectors infinitely often.

If the integer sum were zero infinitely often, (6) would have
absolute value at most the error bound. At infinity use the sum
in place of one coordinate and retain all other coordinates.
Each unaltered real coordinate costs at most $2^{7K\tau m}$,
and the product over $S$ of finite norms of each coordinate
is at most $2^{5K\tau m}$ by integrality of the coefficients and
the product formula for the $G_i$. Thus the total product is at
most $2^{(-1+20K\tau+12MK\tau)m}$. After common clearing the log
norm is $O_{L,A,n,d}(m)$. The finite-place rational Subspace
Theorem contradicts the valuation separation. For one term the
product formula gives the same contradiction directly.

Hence each nonempty group's integer sum is eventually nonzero.
Its valuation at two lies between zero and $3Km$ by size.
After restoring $\prod_i G_i^{k_i}$, (4) separates the valuations
of the different groups even allowing the $b$-step incoming shifts
in (3). Indeed the incoming durations can cost at most
$4And\,m$ in the valuation difference, leaving at least
$(C-4And-3K)m$ of separation. Their sum cannot vanish. This
proves the claimed independence.

## 3. Bases at the finite places

In each local vector $(c_{i,a}G_i^aY_i^s)_{a,s}$ replace one
coordinate (take the least $a$) on the diagonal $a+s=d$ by
the sum over that diagonal,

$$
                    G_i^d F_i(u_i).
$$

Take products of these local bases over the $n$ indices, using
the same basis at every prime in $S$. These are fixed independent
linear forms in (5) since each local replacement has determinant
one. For an unaltered local entry the log of the product of its
finite norms is at most $10d\tau m$ by (3) and integrality.
For the sum the same bound holds with a saving of $\eta m$.
At each index a fraction
$1/(|B|(d+1))\ge\lambda$ of the tensor rows uses that sum.
The summed log cost over all $D$ forms is at most

$$
                     Dn(10d\tau-\lambda\eta)m.               \tag{7}
$$

## 4. Basis at infinity

For each $(a,s)$ in (5), scan the indices in increasing order.
At index $i$ match as many of the $s_i$ factors $Y_i$ as possible
to unused earlier slots, of which index $j$ offers $d-s_j$.
Offer the new slots at $i$ only after matching. Choose slots in a
fixed order. Replace each matched factor $Y_i$ by $Y_i-Y_j$,
keeping all prefactors in (5). Expansion stays in the same $a$
array and within the allowed exponent box. Each changed monomial
has smaller $\sum i s_i$, so the forms are triangular with diagonal
one. By (3) each matched difference costs at most $2^{6\tau m}$.
For $U(s)$ unmatched factors the total real log cost per form is
at most $(U(s)+20K\tau)m$.

The mean of $U(s)$ is at most $3d\sqrt n$. Indeed the number
unmatched through each step is the largest positive deficit so
far, comparing cumulative demand through that step to previous
slots. It is bounded by $d+\max_{0\le h\le n}\sum_{i\le h}(2s_i-d)$.
Under uniform independent $s_i$ the latter partial sums are centered
with variance at time $n$ at most $nd^2$. The elementary $L^2$
maximal inequality gives the stated bound. Indeed for the maximum
absolute partial sum $Z$ and the terminal sum $W$, stopping at the
first crossing of $t$ gives
$t\Pr(Z\ge t)\le\mathbb E(|W|\mathbf1_{Z\ge t})$ by conditioning.
Integration gives $\mathbb E Z^2\le2\mathbb E(|W|Z)$, so
$\mathbb E Z\le2d\sqrt n$ by Cauchy-Schwarz.

Together with (7) the log product is at most

$$
            Dm(3d\sqrt n+20K\tau+10nd\tau-n\lambda\eta)<-c Dm
$$

for some fixed $c>0$. Apply the same Subspace Theorem to (5).
Its proper subspaces were excluded above. This proves the local
cover. The independence argument is necessary here. The date
separation alone does not distinguish two coordinates on the
same diagonal of the local array.

## 5. Counting centers

Write $y_i=\log x_i$, $w_i$ for the buffer before departure $i$,
$Q_i$ for cumulative lower clipping loss and $V_i=P_i+Q_i$.
Let $R_i$ sum $\log(1+1/(3x_h))$ over odd departures $h<i$.
The path has distinct positive states since it tends to infinity.
Consequently $R_N=O(\log(2N))$ by the harmonic sum. Summing the
buffer updates and multiplying the shortcut steps gives
$$
 y_i=y_0+\theta(w_i+P_i-Q_i)+R_i.
$$
Since $y_N\ge0$ and $0\le w_i\le1$,
$$
 \begin{aligned}
 V_N&\le2P_N+O_x(\log(2N)),\\
 \max_{i\le N}m_i&\le\theta P_N+O_x(\log(2N)),\\
 |y_t-y_r|&\le\theta(1+V_t-V_r)+R_t-R_r\quad(r\le t).
 \end{aligned}
$$

Fix an integer $L\ge2$. Start a fixed tail late enough to meet
the local height threshold and to have $m_i>100/\tau$ thereafter.
At date $r<N$ put $m=m_r$ and end the block at the first of
$N$, $r+Lm$ or a date $t>r$ with $|y_t-m|\ge\tau m/2$.
Continue from that endpoint. Include both endpoint states in
the height test and assign departures to half-open blocks.
One step changes log height by at most one, so all states
in this block satisfy the local bound $|y_t-m|\le\tau m$.

Discard $\lceil2Am\rceil+1$ departures at each end, or the whole
block if shorter. In the interior every allowed $j$ lies inside
the block, even for the final block, since $m_i\le2m$. Enlarge
the covering intervals of Section 1 on both sides by $2Am$.
Together with the discarded strips they cover all bad centers
in the block at cost at most $C_1 m$, with $C_1$ depending only
on $d,\epsilon,A$. On the remaining centers all allowed $u$
also satisfy $\log u\ge m_i/2$ by the block and incoming bounds.

Full length blocks cost at most $C_1 N/L$. For a block stopped
by height, $|y_t-y_r|\ge\tau m/2-1$, so its cost is at most
a constant times $V_t-V_r+R_t-R_r$. These increments sum without
overlap. The last truncation costs at most $C_1\max_{i\le N}m_i$.
Including the fixed initial portion, we get
$$
 E_N\le C_1 N/L+C_2P_N+O_{x,d,\epsilon,A}(\log(2N))
                    +O_{x,d,\epsilon,A,S,L}(1),
$$
where $C_2$ also depends only on $d,\epsilon,A$. First take the
upper limit of $(E_N-C_2P_N)/N$, then let $L$ grow. This proves
(1). The count also covers centers having any allowed $u$ with
$\log u<m_i/2$.

For the separate rare gains hypothesis, use
[[theory/g2_divergence/div/L14034_rational_heights_of_parity_prefixes/_proof|L14034, proof Section 1]].
For every fixed integer $L\ge2$, on the indicated horizons
that argument retains disjoint blocks of length $Lm$ starting
at $r$ with $m=m_r$ tending uniformly to infinity and
$y_{r+t}=m+o(m)$ uniformly through the endpoint. Only $o(N)$
departures are outside the blocks. Its gain test stops at $N$
exactly as here. Use the same strips and enlarged intervals on
the retained blocks. The cost is at most $C_1 N/L+o(N)$ for fixed
$L$, again including centers with an allowed source of log height
below $m_i/2$. Letting $L$ tend to infinity proves the assertion.

## 6. Polynomial images and parity words

Use the enlarged prime set containing two and three. Under
either hypothesis for (2) we may discard $o(N)$ centers so that
there is no witness for this enlarged set and every allowed $u$
has $\log u\ge m_i/2$. We can also discard a fixed initial part
to make $m_i$ sufficiently large. Then
$u>2^{\delta m_i}+1$, so different digit vectors in (2) give
different positive integers by uniqueness of base $u$ expansion.

If two integers share the first $l$ departure parities, their
difference is divisible by $2^l$. Indeed their difference after
$l$ steps is their initial difference multiplied by $3^J/2^l$,
where $J$ counts the odd steps. A collision in (2) therefore
gives a nonzero value of the difference polynomial with the
forbidden divisibility. This proves (2).

Finally take $Q$ of degree between two and $d$ with nonnegative
integer coefficients at most $2^{\delta m_i/4}$. For
$0\le h\le\delta m_i/8$ write
$$
 2^h T^h u=3^J u+D_h,\qquad 0\le D_h\le3^h-2^h.
$$
The bound follows by summing the possible odd terms
$2^j3^{h-1-j}$ for $0\le j<h$. Use
$F(Z)=2^h Q(Z)-3^J Z-D_h$. Its coefficients are bounded by
$2^{3\delta m_i/8}+2\cdot3^{\delta m_i/8}\le2^{\delta m_i}$
for large $m_i$. Also $Q(u)\ge u^2>2^h u\ge T^h u$ since
$T(v)\le2v$ on positive integers. Thus $F(u)\ne0$.
Equal words from $Q(u)$ and $T^h u$ would give $2^l\mid F(u)$,
again impossible.
