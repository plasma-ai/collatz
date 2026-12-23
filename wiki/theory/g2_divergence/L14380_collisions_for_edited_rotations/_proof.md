---
name: theory/g2_divergence/L14380_collisions_for_edited_rotations/_proof
desc: |
  Reduce modulo the determinant for one row and expand the
  resulting quotient at two and three. Fixed linear forms
  exclude small active moments. For an untouched suffix use
  the full determinant and represent signed moments directly.
tags: []
sources: []
created: 2026-12-23T00:44:08Z
updated: 2026-12-23T00:46:05Z
---

# theory/g2_divergence/L14380_collisions_for_edited_rotations/_proof

***

Use the notation of
[[theory/g2_divergence/L14380_collisions_for_edited_rotations/_index|L14380]].
We use the rational Subspace Theorem only to rule out small
active moments. The remaining collisions can be studied by
the denominator of one periodic average.

## 1. The column sums and the edits

Absorb the rotation into the base $e_0,\ldots,e_{k-1}$,
using cyclic subscripts for $e$. Its column sums are
$$
                h_i=\sum_{a=0}^{t-1}e_{i+aL}\quad(0\le i<L).
$$
A rotation shifts the residue classes of indices modulo $L$
and hence rotates the $h_i$. Both the change bound and the
exceptional interval hypotheses are preserved.

Recall two facts from
[[theory/g2_divergence/L13773_block_collision_reduction_of_the_two_block_problem/_index|L13773 (a)]].
For a nonzero vector in the box, if $j$ is its first nonzero
position, $J/9^j$ reduces to $8^{k-1-j}c_j\ne0\bmod9$.
Thus $J\ne0$. Also, mapping $v\in\{0,\ldots,8\}^k$ to
$\sum_j v_j A_j\bmod D_k$ gives $9^k>D_k$ inputs.
Subtracting two distinct vectors with the same image gives
a collision.

Put $r=8/9$, $u=r^L$ and $E=\sum_{i<k} e_i r^i$.
All congruences modulo $D_m$ below allow division by two
and three. Let $A_j^0$ be the unedited version of $A_j$.
Since $r^k\equiv1\bmod D_k$,
$$
 A_j^0\equiv9^{k-1}r^{-j}E\pmod{D_k},\qquad
 \sum_{j<k}c_j r^{-j}=\frac{J}{8^{k-1}}.                        \tag{2}
$$
For $d\ge0$ let $\delta_i=w_i-e_i$ for $0\le i\le d$.
A change at $i$ appears exactly in the blocks starting at
$j\le i$, as $d\le k-2$. Hence
$$
 \sum_j c_j(A_j-A_j^0)=9^{k-1-d}B,\qquad
 B=\sum_{0\le j\le i\le d}c_j\delta_i8^{i-j}9^{d-i+j}.          \tag{3}
$$
For each $i$ the sum of absolute values is at most
$8\cdot9^d\sum_{a\ge0}r^a=72\cdot9^d$, so
$|B|\le72(d+1)9^d$. Take $B=0$ when $d=-1$.

If a collision is active, let $j_0$ be the first nonzero
position of $c$. Then $j_0\le d$ and
$$
               B/9^{j_0}\equiv
               c_{j_0}\delta_d8^{d-j_0}\not\equiv0\pmod9 .
$$
Only the pair $(j_0,d)$ survives, and $\delta_d=\pm1$.
In particular $B\ne0$. For an inactive collision all
coefficients in (3) are zero.

Reduce the collision modulo $D_L\mid D_k$ and multiply by
$8^{k-1}/9^k$. By (2) and (3) its two terms are congruent
to $JE/9$ and $8^{k-1}B/9^{d+1}$. Modulo $D_L$,
$E\equiv\sum_{i<L}h_i r^i$ and $r^L\equiv1$. Multiplication
by $1/9=1-r$ replaces $h_i$ by
$a_i=h_i-h_{(i-1)\bmod L}$. Thus
$$
 X=J\sum_{i<L}a_i r^i,\qquad
 Y=\frac{8^{k-1}B}{9^{d+1}},\qquad
 X+Y\equiv0\pmod{D_L}.                                        \tag{4}
$$
The denominators divide $9^L$, since $d<L$. Multiplying
(4) by $9^L$ shows that
$$
                    n=\frac{X+Y}{1-u}\in\mathbb Z.             \tag{5}
$$
Here $X$ is the actual sum in (4), with no reduction of its
real or finite-place values.

## 2. Two estimates on the same integer

Suppose along a sequence $L\to\infty$ there are active
collisions with $\ln|J|=o(L)$. Then $Y\ne0$. Split the
nonzero differences in (4) into a bounded number of groups.
For the bounded-change hypothesis one group per nonzero
difference suffices. With exceptional intervals, include
the differences at both boundaries, merge overlapping groups
and split at column zero. Put the other changes in singleton
groups. Writing $j_i$ for a group's initial position and
$s_i+1$ for its span, we have
$$
 X=\sum_i X_i,\qquad X_i=J\alpha_i r^{j_i},\qquad
 \alpha_i=\sum_{a=0}^{s_i}a_{j_i+a}r^a .
$$
The groups can include zero differences. Those with
$\alpha_i=0$ can be dropped. We have
$$
 |\alpha_i|\le9t,\qquad 9^{s_i}\alpha_i\in\mathbb Z,\qquad
 \sum_i s_i\le \text{total exceptional length}+O(1).          \tag{6}
$$
The last estimate uses only boundedly many added boundary
positions. Order the remaining groups by position and fix
their number along a subsequence.

Normalize $|p|_p=p^{-1}$. By expanding (4),
$$
          |X|\le9t|J|,\qquad |X|_2\le1,\qquad |X/u|_3\le1.
$$
For the last bound $r^{i-L}$ has nonnegative valuation at
three for $i<L$. Equations (3) and (5) give
$|n|\le8^k\exp(o(L))$. Since $|1-u|_2=1$ and
$|1-u|_3=9^L$, we also have
$$
 \left|n-X\sum_{h=0}^{t-1}u^h\right|_2
       =\left|\frac{Y+Xu^t}{1-u}\right|_2\le8^{1-k},
 \qquad
 \left|n+X/u\right|_3
       =\left|\frac{Y+X/u}{1-u}\right|_3\le9^{d+1-L}.          \tag{7}
$$
Indeed $|Y|_2\le8^{1-k}$, $|u^t|_2=8^{-k}$ and
$|Y|_3\le9^{d+1}$.

## 3. A fixed rational dependence

Use the coordinates
$$
             n,\qquad Z_{ih}=X_i u^h\quad(-1\le h<t).
$$
The vector cannot vanish, since otherwise (5) would give
$Y=0$. At infinity take the coordinate forms. At two and
three replace the first form by the respective forms in
(7). They are fixed sums in the displayed coordinates,
since $X u^h=\sum_i Z_{ih}$. For every other coordinate
$$
        |Z_{ih}|\,|Z_{ih}|_2\,|Z_{ih}|_3\le 9t|J|9^{s_i}.
$$
The powers of $r$ cancel exactly from this product, and
(6) bounds the cost of the denominator of $\alpha_i$ at
three. Thus even retaining just a subset of the other
coordinates, the product of the three bounds for $n$ and
the retained coordinate products is at most
$$
       8^k\exp(o(L))\,8^{1-k}9^{d+1-L}9^{(t+1)\sum_i s_i}
       \le 9^{-\epsilon L+(t+1)\sum_i s_i+o(L)} .               \tag{8}
$$
This decays exponentially for $\sum_i s_i=o(L)$ and also
for $\sum_i s_i\le\delta L+O(1)$ with
$\delta<\epsilon/(t+1)$.

Here is the exact use of the
[[../library/corvaja_zannier_2005_continued_fractions_power_sums/subspace_theorem|finite-place rational Subspace Theorem]].
For fixed rational linear forms giving a basis at each of
$\infty,2,3$, nonzero integer vectors for which the product
of absolute values of the forms is at most a fixed negative
power of the maximum real coordinate magnitude lie in
finitely many proper rational subspaces.

Choose a rational subspace $V$ of least dimension containing
the vectors for infinitely many indices of our sequence.
Restrict to those indices. Suppose the coordinate form $n$
on $V$ is independent of the span of the forms $Z_{ih}$.
Retain $n$ and a basis of that span chosen from the $Z_{ih}$.
This gives a rational isomorphism of $V$ onto the projected
space. Each omitted $Z_{ih}$ is a fixed rational combination
of the retained $Z$ forms alone. Both replacements in (7)
therefore have coefficient one on $n$ in the projected basis.
Independence holds at every place and (8) still applies.

Clear the projected coordinates by a common product of
powers of two and three. This changes the full product of
form values by a factor of one. The integer vectors have
maximum absolute coordinate $\le\exp(O(L))$ by (3), (5),
(6) and $|j_i+hL|=O(L)$. Hence (8) is below a fixed negative
power of that maximum. In dimension one both replacements
are $n$ itself on $V$ and the product for an integer is at
least one. In higher dimension the theorem gives a proper
rational subspace containing infinitely many projected
vectors. Its inverse image contradicts minimality of $V$,
since the clearing factors are scalars. We conclude that
on this subsequence $n$ is a fixed rational linear
combination of the $Z_{ih}$, possibly zero.

## 4. Excluding that dependence for active collisions

First assume $\sum_i s_i=o(L)$, allowing $t=1$. Substitute
the dependence into $Y=(1-u)n-X$. This writes $Y$ as a sum
of boundedly many terms $F_i r^{e_i}$, where $e_i$ are
integers of absolute value $O(L)$ and the rational $F_i$
have numerator and denominator of size $\exp(o(L))$.
This follows from (6), the fixed coefficients and
$|J|=\exp(o(L))$.

Pass to a subsequence on which every $e_i/L$ has a limit.
Within each group having the same limit factor out one
power of $r$ from that group. The remaining exponents are
$o(L)$, so after addition each coefficient still has
numerator and denominator of size $\exp(o(L))$. Discard
zero groups, passing to a further subsequence so that the
surviving groups are fixed. At least one survives since
$Y\ne0$.

Write $a\le b$ for the extreme surviving limits. The new
nonzero coefficients have valuations $o(L)$ at two and
three. Since $v_2(r)=3$ and $v_3(r)=-2$, the smallest
limit gives the unique lowest valuation at two and the
largest gives the unique lowest at three for all large $L$.
It follows that
$$
                 v_2(Y)=3aL+o(L),\qquad v_3(Y)=-2bL+o(L).
$$
But $B$ is a nonzero integer. By (4),
$v_2(Y)\ge3(k-1)$ and $v_3(Y)\ge-2(d+1)$. Hence $a\ge t$
and $b\le1-\epsilon$, impossible.

For $t\ge2$ and total exceptional length at most $\delta L$,
use the real size of the same dependence instead. All
$Z_{ih}$ have $j_i+hL\ge-L$ and $|\alpha_i|\le9t$, so
$|n|\le(9/8)^L\exp(o(L))$. By (4) and (5),
$$
          \frac{8^{tL-1}}{9^{d+1}}\le |Y|
            \le |n|+|X|\le (9/8)^L\exp(o(L)).
$$
The lower bound is at least $(64/9)^L/8$ because $d+1\le L$.
This contradicts $64/9>9/8$.

In either range, failure of a uniform positive exponential
rate would give active collisions with $\ln|J|/L\to0$
along a sequence of increasing lengths, since $|J|\ge1$.
This proves the active assertion.

## 5. The untouched suffix

The periodic averages $P_i=A_i^0/D_k$ all have the same
reduced denominator $b_0$. In fact (2) multiplies the
numerator modulo $D_k$ by a unit under rotation. An inactive
nonzero vector in the box is a collision exactly when
$$
                             b_0\mid J.                        \tag{9}
$$
To see this, its entire edit contribution vanishes, and
(2) gives
$\sum_j c_jA_j^0\equiv A_0^0 J/8^{k-1}\pmod{D_k}$.
Here we need the original modulus $D_k$.

Take a collision from Section 1. If active it has the
required exponential moment. Otherwise set $m=k-d-1$.
Then $m\ge\epsilon L-1$. If $b_0>9^m/2$, (9) already gives
$|J|>9^m/2$. In the other case choose a multiple $v$ of
$b_0$ in $[9^m/2,9^m)$.

Every integer $|v|<9^m$ can be written as
$\sum_{j<m}8^{m-1-j}9^j c'_j$ with digits in $[-8,8]$.
For $m=0$ the only target is zero. For $m\ge1$ reflect
negative targets by negating the digits. For $v\ge0$
choose $c'_0\in\{0,\ldots,8\}$ by
$8^{m-1}c'_0\equiv v\bmod9$. Both $v$ and $8^{m-1}c'_0$
are in $[0,9^m)$, so $(v-8^{m-1}c'_0)/9$ is an integer
of magnitude below $9^{m-1}$. Induction finishes the
representation. This also proves the example $J=1$ for the
unedited zero base.

Place the digits of the chosen multiple in positions $d+1$
through $k-1$, with zero entries earlier. Its full moment
is $9^{d+1}v$, so (9) gives a collision with $|J|\ge9^k/2$.
These bounds prove (1) after reducing the positive rate if
necessary.

## 6. When every collision passes

If any inactive collision has $|J|\le72k$, then $b_0\le72k$.
As $0\le A_i^0\le D_k$, the integers $y_i=b_0P_i$ lie in
$[0,b_0]$. Cyclic rotation in the defining sum gives
$$
                       8y_{i+1}=9y_i-b_0e_i .
$$
As a divisor of $D_k$, $b_0$ is odd. Reducing modulo eight
therefore recovers $e_i$ from $y_i$, which also determines
$y_{i+1}$. Thus a base
of least cyclic period $p$ needs at least $p$ distinct
states. Conversely, the preceding $\ell$ digits determine
$y_i\bmod9^\ell$ by iterating the identity, since eight
is a unit there. For the least $\ell$ with $9^\ell>72k$
these digits determine the state exactly. It follows that
$$
                    p\le 2^\ell=O(k^{\log_9 2})=o(L).
$$
This contradicts $p=k$. If the column sums are nonconstant
with at most $C$ cyclic changes, a shift by $p$ preserves
the nonempty set of change positions modulo $L$. Each
orbit of this shift has size $L/\gcd(L,p)$, so
$C\ge L/\gcd(L,p)$ and $p\ge L/C$, again impossible.
Together with the active bound this proves the assertion
for every collision in the stated cases.

Finally a passing collision contradicts
[[theory/g2_divergence/L13773_block_collision_reduction_of_the_two_block_problem/_index|L13773 (b)]]
for any integer in the indicated open interval following
all $2k-1$ digits. This gives the integer consequence.
