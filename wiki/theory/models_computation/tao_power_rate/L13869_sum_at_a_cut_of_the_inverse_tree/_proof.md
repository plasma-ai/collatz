---
name: theory/models_computation/tao_power_rate/L13869_sum_at_a_cut_of_the_inverse_tree/_proof
desc: |
  Control the normalized cost until a stopped walk
  reaches bounded height. Count disjoint sets of
  predecessors to bound the contribution of small
  labels. Integrating over the starting height gives
  a difference of logarithms that cancels by a shift
  of the bits.
tags: []
sources: []
created: 2026-12-14T13:53:53Z
updated: 2026-12-14T13:53:53Z
---

# theory/models_computation/tao_power_rate/L13869_sum_at_a_cut_of_the_inverse_tree/_proof

[[theory/models_computation/tao_power_rate/L13869_sum_at_a_cut_of_the_inverse_tree/_index|..]]

***

Use the notation of the statement. Call $x$ a visitor
if $x\in V$, and a unit if $3\nmid x$. Write
$w_-=\min w>0$, $w_+=\max w$. Since one and two
form a cycle, $x\in V$ exactly when $Tx\in V$.
Thus the natural density $\rho$ exists by
[[theory/models_computation/tao_power_rate/L13778_the_law_of_tilted_minima/_proof|L13778, the density of an invariant set]].

## 1. The cut

Grow the inverse tree from one with total zero.
At $z$ use $2z$ and, when $z\equiv2\bmod3$,
$(2z-1)/3$. Omit the child one at two. These
are exactly the steps back along paths to a first
visit to one. The path of each visitor is unique.
On adding a child $x$ the total increases from
$M(Tx)$ to $M(x)=M(Tx)+c(x)$. Stop on first
reaching or exceeding $n$. This produces $B_n$,
since $M(Tx)<n$ forces $x\in V$. Each increase
is at least $w_-$, so the depth is bounded and
the tree is finite. To obtain $A_n$ one can drop
multiples of three as soon as they occur. The only
child of such a site is another multiple of three.

Put $N=n^{1/a}$. If $x\in B_n$ and $Tx>1$ then
$n>M(Tx)\ge w_-(x/2)^a$. The remaining possibility
$x=2$ is absent for $n>c(2)$. Hence for large $n$
$$
                 B_n\subset (1,KN],\qquad K=2w_-^{-1/a}.
                                                               \tag{4}
$$

## 2. Fixed initial segments

For $k\ge1$, among $1\le x\le2^k$ the number
with $\mathbf1_V(x)\ne\mathbf1_V(x+1)$ is
$O(2^k/\sqrt k)$. Indeed the two starts cannot
meet, so apply the full period estimate of
[[theory/models_computation/tao_power_rate/L13744_one_edge_component_mass_and_pair_fusion_equivalence/_proof|L13744 (b1), Step 3]]
at displacement one for the positive shortcut.
Only this part of that result is used. Taking
$k=\lceil\log_2 X\rceil$ bounds the number of
changes through $X$ by $o(X)$.

Fix any integer $h\ge1$. For $0\le s<t\le1$,
shifting by one changes the count of visitors in
one residue in $(sX,tX]$ to that in the next
residue with error $o(X)$, including at most two
endpoint changes. Summing the $h$ counts gives
$\rho(t-s)X+o(X)$ by the density. Hence for every
$r\bmod h$,
$$
 \frac1X\#\{x\in V:sX<x\le tX,\ x\equiv r\bmod h\}
                    \longrightarrow \rho(t-s)/h .             \tag{5}
$$

Write $J_i(x)$ for the number of odd $T^j x$ with
$0\le j<i$ and $W_i(x)=3^{J_i(x)}2^{-i}$.
Adding $2^i$ to $x$ preserves the first $i$ parities
and adds the odd integer $3^{J_i(x)}$ to $T^i x$,
by following the same affine steps. Thus every
parity word of length $l$ selects one class modulo
$2^l$, by lifting one bit at a time.

Truncate $M$ and $Z$ to indices $i<m$, $m\ge1$,
retaining the stop at $\tau(x)$ in $M$. Apply (5)
with $h=q2^{m+d}$. Since $q$ is odd, each residue
modulo $q$ and each word of $m+d$ parities select
one class together. Such a word determines all
the weights $w(T^i x)$ for $i<m$ by the same
parity rule starting at $i$. For these indices
$$
                    T^i x=xW_i(x)+O_m(1)
$$
by composition. The starts hitting one by time
$m$ are finite by inverse branching. Apart from
these, for each word the normalized truncated cost
differs from $\sum_{i<m}w(T^i x)W_i(x)^a$ by
$o(1)$ as $x\to\infty$. Thus (5) gives (2) for
the two truncations, including the factor $\rho$.

## 3. The rest of the cost

For $0<p\le1$ with $ap<1$, subadditivity gives
$$
 \mathbb E Z^p\le w_+^p\sum_{i\ge0}
              \left(\frac{1+3^{ap}}{2^{1+ap}}\right)^i<\infty .
                                                               \tag{6}
$$
Indeed $\mathbb E W_1^s$ is strictly convex in $s$
and equals one at zero and one. This proves almost
sure finiteness. The marks need no independence
from the products.

On a visitor the states through the first visit
are distinct. By the distinct segment bound in
[[theory/models_computation/tao_power_rate/L13807_sharp_joint_first_arrivals/_proof|L13807, §1]],
their reciprocals have bounded sum with an absolute
constant. Consequently, for $0\le i\le\tau(x)$,
$$
 \frac{T^i x}{x}
   =W_i(x)\prod_{\substack{0\le j<i\\T^j x\ {\rm odd}}}
                   \left(1+\frac1{3T^j x}\right)
   \le C W_i(x) .                                             \tag{7}
$$

For an upper bound on the mass of bad starts in
(2), sample uniformly through $2^k$ as in §2.
This costs a factor at most two since $2^k\le2X$.
The first $k$ actual parities are independent fair
bits on this full period. Put
$$
 \theta=\log_2 3,\qquad \gamma=1-\theta/2>0 .
$$
For another sequence of fair bits use $J_i,W_i$
as in the statement. Fix a large $H<k$ and set
$$
       V_i=k+\log_2 W_i,\qquad
       \sigma=\min\{i:V_i\le H\}.
$$
By the first bound of
[[theory/models_computation/tao_power_rate/L13790_critical_odd_count/_proof|L13790, §2 (3)]],
we can couple this sequence and the uniform start
so that, except with probability $O(H^{-1})$,
$$
     |J_i(x)-J_i|\le C_1(1+V_i)^{1/4}
                         \qquad(0\le i\le\sigma).             \tag{8}
$$
The stopping time is finite almost surely by the
negative drift, and $H-1<V_\sigma\le H$.

Except with probability $O(e^{-\eta m})$ for some
$\eta>0$, we have both
$$
 \begin{aligned}
 W_i(x)&\le 2^{-\gamma i/2} &&(m\le i\le k),\\
 W_i&\le 2^{-\gamma i/2} &&(i\ge m).
 \end{aligned}
$$
Indeed failure at $i$ requires more than
$(1/2+\gamma/(2\theta))i$ ones. For a fair word
the exponential Markov bound with parameter $t>0$
has base $(1+e^t)e^{-t(1/2+\gamma/(2\theta))}/2$,
below one for small $t$. Sum over $i$ for each
sample separately, without conditioning on visiting.

On these good events, for $k\le i\le\sigma$ and
$k\ge m$, $V_i\le k$ and
$$
  \log_2 W_i(x)\le -\gamma i/2+O((1+k)^{1/4})
                             \le -\gamma i/3
$$
for large $k$. Thus (7) bounds the ratio by
$C2^{-\gamma i/3}$ from $m$ through $\sigma$
up to first arrival. If $\sigma<\tau(x)<\infty$,
apply (8) at the crossing itself, even if $\sigma<k$.
Then
$$
            T^\sigma x\le C2^{H+O((1+H)^{1/4})}.
$$
Only the count estimate is needed at $\sigma$.
Among the finitely many visitors in this range
the maximum remaining cost $C_H$ is finite for
fixed $H,a,w$.

It follows on the good events for every visitor that
$$
 \frac1{x^a}\sum_{m\le i<\tau(x)}c(T^i x)
   \le C^a w_+\sum_{i\ge m}2^{-a\gamma i/3}
                            +\frac{C_H}{x^a}.                \tag{9}
$$
For fixed $H$ and any positive tolerance the last
term exceeds it on a set of mass tending to zero
as $X\to\infty$. Next let $m$ and $H$ tend to
infinity. The upper limit of the mass where the
tail exceeds any fixed tolerance tends to zero.
Testing first against bounded Lipschitz functions,
(9) thus allows removal of the truncation in §2.
The fair sums converge almost surely by (6).
This proves (2).

## 4. Small labels prime to three

Put $D=2^{2^{256}}$. By
[[theory/models_computation/tao_power_rate/L13782_first_visits_in_ternary_classes/_proof|L13782, §4 at zero prescribed trits]],
for every positive odd unit $z$ and real $X\ge Dz$
at least $X/(Dz)$ odd integers in $(X/4,X)$ visit
$z$ under odd returns. One return from an odd $u$
takes it to the odd part of $3u+1$ in $v_2(3u+1)$ shortcut
steps, where $v_2$ counts factors of two. Hence
these are visits under $T$. Taking $z=1$ shows
$\rho\ge 1/D$.

For any unit $x>2$ take $z=x$ if $x$ is odd.
If $x$ is even, choose $1\le j\le4$ so that
$2^jx\equiv1\bmod3$ but $2^jx\not\equiv1\bmod9$.
The two candidates modulo three differ in exponent
by two and cannot both give one modulo nine.
Then $z=(2^jx-1)/3$ is an odd unit greater than
one, and $T^j z=x$. In either case $z\le16x/3$.
For $X\ge16Dx/3$ at least $3X/(16Dx)$ positive
starts through $X$ therefore visit $x$.

Take $X=\sqrt\epsilon N$ with
$0<\sqrt\epsilon\le3/(16D)$. For large $n$ the
bound applies to all $x\in A_n$ with $x\le\epsilon N$.
No start visiting $x>2$ can have visited one
earlier. The starts counted for these $x$ are
disjoint since the remaining cost decreases
strictly up to one and crosses the threshold only
once. Each counted $y$ lies in $V$ and satisfies
$M(y)\ge n$, hence $M(y)/y^a\ge\epsilon^{-a/2}$.
Summing and applying (2) to this closed upper tail
gives
$$
 \limsup_{n\to\infty}
 \sum_{\substack{x\in A_n\\ x\le\epsilon N}}\frac1x
   \le \frac{16D}3\,\rho\Pr(Z\ge\epsilon^{-a/2}) .
                                                               \tag{10}
$$
This tends to zero as $\epsilon\downarrow0$.

## 5. Small multiples of three

For $x\in B_n$ divisible by three write
$x=2^k u$ with $u=6l+3$ odd. Put
$$
      z=Tu=9l+5,\qquad v=(8z-1)/3=24l+13 .
$$
Then $M(z)\le M(Tx)<n$ and
$$
      0<n-M(z)\le \sum_{i=0}^k c(2^i u)
                      \le \frac{w_+ x^a}{1-2^{-a}} .
$$
From $z$ use the inverse branch
$$
                 2z,\ 4z,\ v,\ 2v,\ 4v,\ \ldots .
$$
All these labels are units greater than one and
$Tv=4z$. Their increasing totals diverge. The
first label $y$ with $M(y)\ge n$ belongs to $A_n$.
Through $v$ the labels are at most $4z\le8x$.
For a later $y$ we have
$w_-(y/2)^a\le M(y/2)-M(z)<n-M(z)$.
Thus $y\le C_2 x$ for a fixed $C_2$ depending
only on $a,w$.

Each $y$ arises from at most two $x$. The cases
$y=2z,4z$ are distinguished by residues one and
two modulo nine, so together give at most one
$z$. For $y=2^i v$, $i\ge0$, the odd part of $y$
determines $v$ and hence $z$. Each $z$ fixes $u$,
and the increasing totals from $z$ through
$u,2u,4u,\ldots$ allow just one crossing.
Consequently
$$
 \sum_{\substack{x\in B_n\setminus A_n\\x\le\epsilon N}}\frac1x
       \le 2C_2\sum_{\substack{y\in A_n\\y\le C_2\epsilon N}}\frac1y .
$$
By (10) the same vanishing upper limit at the
small end holds for $B_n$.

## 6. The constant

Use (2) with $X=KN$ from (4). Write $u=x/N$,
$z=M(x)/x^a$ on visitors. For $x>1$ the cut
condition is exactly
$$
              u^a(z-w(x))<1\le u^a z .
$$
On $\epsilon\le u\le K$ the factor $X/x=K/u$
is bounded. The limiting $u=KU$ has density $1/K$
there. Given the bits, both threshold equalities
have zero mass by continuity of this uniform law.
So do the two interval endpoints. Thus the limit
of the sum in (3) over this range is
$$
        \frac{\rho}q\int_\epsilon^K
          \Pr\{u^a(Z-w_0)<1\le u^a Z\}\,\frac{du}u .
$$
By §§4–5 we may send $\epsilon$ to zero.
Since $Z-w_0\ge 2^{-a}w_-$, the integrand
vanishes above $K$. For fixed bits the interval
of integration contributing to the event runs
from $Z^{-1/a}$ to $(Z-w_0)^{-1/a}$. Integrating
first in $u$ by nonnegativity gives the limit
$$
                 \frac{\rho}{qa}\mathbb E\ln\frac{Z}{Z-w_0}.
$$
Let $Z'$ denote the same series on the bits
starting at $e_1$. Then $Z-w_0=W_1^a Z'$.
The variables $Z,Z'$ have the same law and
integrable logarithms by (6) and $Z\ge w_-$.
Hence
$$
      \mathbb E\ln\frac Z{Z-w_0}
        =\mathbb E(\ln Z-\ln Z')-a\mathbb E\ln W_1
        =\frac a2\ln(4/3).
$$
The cancellation uses stationarity even when the
marks overlap. This proves (3). Sum the classes
one and two modulo three to obtain (1).

If any start misses one, take its odd part $u$
and make one odd return. The result is an odd unit
$z$ missing one, since $3u+1$ is prime to three.
All starts visiting $z$ also miss one. The count
in §4 gives $1-\rho\ge1/(Dz)>0$. Thus $\rho=1$
exactly when all starts reach one. Substitution
in (1) and (3) proves both equivalences.
