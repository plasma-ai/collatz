---
name: theory/models_computation/L14517_finite_counts_for_eighteen_rational_bases/_proof
desc: |
  Fix a greedy prefix to adjust the test length. Project
  differences of block sums onto a prescribed fraction of
  the blocks. Integer vectors or a recurrence for the last
  few digits bound the resulting moments.
tags: []
sources: []
created: 2026-12-24T02:15:13Z
updated: 2026-12-24T02:15:13Z
---

# theory/models_computation/L14517_finite_counts_for_eighteen_rational_bases/_proof

[[theory/models_computation/L14517_finite_counts_for_eighteen_rational_bases/_index|..]]

We prove the [claim](_index.md) with the separation argument of
[[theory/models_computation/L14478_mahler_counts_in_rational_bases/_proof|L14478, Section 2]]
and the [finite inequalities](evidence/_index.md).
All discrete norms of counts use counting measure. A Fourier
average over frequencies uses probability measure.

## 1. The initial digits

Throughout, $2\le q<p<q^2$ are coprime, $\beta=p/q$,
$D=\lfloor\beta\rfloor<q$ and $\alpha=\log_q p$.
For $g_i=\lfloor\xi\beta^i\rfloor$ and $y_i=q\{\xi\beta^i\}$,
successive tests give
$$
 d_i=qg_{i+1}-pg_i=\lfloor\beta y_i\rfloor,\qquad
 y_{i+1}=\beta y_i-d_i .
$$
Since $0\le d_i\le D$, reduction modulo $q$ determines $d_i$
from $g_i$. In the infinite test the floor $g_0$ therefore
determines $\xi=\lim_i\beta^{-i}g_i$.

Let $W_u$ consist of the greedy words of length $u$ obtained
by this digit rule from all $y_0\in[0,1)$. Every factor of a
surviving word belongs to the corresponding $W_u$. On a
cylinder of length $u$ the map to $y_u$ has slope $\beta^u$
with image $[0,x)$ for some $0<x\le1$, by induction. Splitting
that image into the next digit intervals adds at most $\beta x$
cylinders. Summing over the images, whose lengths sum to
$\beta^u$, gives $|W_u|\ll\beta^u$ by a geometric sum.

For a block $w$ of length $u$ define
$$
 C_u(w)=\sum_{i=0}^{u-1}p^{u-1-i}q^i w_i .
$$
We have $0\le C_u(w)<p^u$ since $D\le p-q$. For the full word
$d$, iteration gives $q^Ng_N=p^Ng_0+C_N(d)$. The interval of
possible floors contains at most $q^h+1$ consecutive integers.
If it contains $q^h+1$, set the largest aside. The remaining
interval has diameter below $q^h$. Each word determines at most one
remaining floor by reduction modulo $q^N$, since $N\ge h$.
At $t=0$ this already gives the claim from $|W_h|\ll\beta^h$.

A block of length $u$ beginning at $s$ contributes to $g_0/q^N$
the phase below. The notation $\phi_s$ suppresses $u$ and $N$.
$$
 \phi_s(C_u(w)),\qquad \phi_s(x)=-D_s x/q^{N-s}\pmod1,\qquad
 D_s p^{s+u}\equiv1\pmod{q^{N-s}} .
 \tag{1}
$$
This follows by inserting its contribution
$q^sp^{N-s-u}C_u(w)$ in $C_N$.

## 2. Separating block differences

Set $M=q^{N-h}$. For a fixed number $l\ge1$ of blocks of
common length $u\gg h$ with $N=O(h)$, suppose
$$
 s_1\ge u,\qquad s_{j+1}-s_j\ge2u,\qquad N-s_l\ge2u,
 \qquad p^{ul}\le M q^{-\eta h}
 \tag{2}
$$
for fixed $\eta>0$. Then for all sufficiently large $h$,
integers $|x_j|\ll p^u$ with
$\|\sum_j\phi_{s_j}(x_j)\|\ll 1/M$ all vanish. Here the norm
is distance to the nearest integer.

This is the separation lemma of L14478 below two. We give
the range check for the remaining bases. Along a sequence of
counterexamples remove zero entries and pass to fixed remaining
size $l\ge1$. Deleting entries preserves (2), since the gaps
can only grow and the left side of the last inequality can
only decrease. Let $P=q^N$, $B=p^{s_l+u}$, $R_j=q^{s_j}$,
$K_j=p^{s_l-s_j}$. Take the least absolute residue $v$ of
$\sum_j R_j D_{s_j}x_j$ modulo $P$, so $|v|\ll P/M$. Put
$$
 X_0=Bv,\qquad X_j=K_jR_jx_j,\qquad
 Y=X_0-\sum_{j=1}^l X_j\equiv0\pmod P.
$$
Take the coordinate forms at infinity and primes dividing $p$.
At primes dividing $q$ replace $X_0$ by $Y$. These bases of
forms have determinant one. The product of their absolute
values on this nonzero vector is at most
$$
 \frac{B|v|\prod_j K_jR_j|x_j|}
      {B(\prod_j K_j)P(\prod_j R_j)}
 \ll q^{-\eta h}.
$$
The height is at most $q^{O(h)}$. The
[[../library/corvaja_zannier_2005_continued_fractions_power_sums/subspace_theorem|finite-place rational Subspace Theorem]]
gives a fixed nontrivial integer relation $\sum a_jX_j=0$
on a subsequence. If some $a_j\ne0$ for $j>0$, choose the
last such index. Divide by $K_j$ and reduce modulo $p^{2u}$,
which divides $B/K_j$ and all earlier $K_i/K_j$. This forces
$p^{2u}\mid a_jx_j$, impossible by size. Otherwise $v=0$.
Dividing the congruence for $Y$ by $R_1$ gives
$q^{2u}\mid x_1$, again impossible since $p<q^2$.
Coprimality suffices for both steps.

## 3. Counting at a variable deadline

Let $G=2m$, $z=1-1/k$ as in the [tables](_index.md). For
ordered $G$-tuples of length $u$ words put
$$
 \Delta=\sum_{j=1}^m C_u(w_j)-\sum_{j=m+1}^G C_u(w_j).
$$
Let $c_u(x)$ count tuples in $W_u^G$ with $\Delta=x$ and
$E_u$ count those with $\Delta=0\bmod q^u$.
We use bounds
$$
 \|c_u\|_k\ll L^u,\qquad E_u\ll R^u
 \tag{3}
$$
with the second used for the second table and Section 7. For
$k=\infty$ the maximum of $c_u$ occurs at zero by
Cauchy-Schwarz applied to the count of sums of $m$ words.

We prove the bounds for any exponent $\gamma$ strictly
larger than
$$
 \gamma_*=
 \begin{cases}
 \log_q L/(G-\alpha z)&\text{first table},\\
 (\log_q L+c\log_q R)/4&\text{second table}.
 \end{cases}
 \tag{4}
$$
Fix $t>0$. Put $H=\lfloor th\rfloor$, $n=N-h=\lfloor cth\rfloor$.
Fix the first $h-H$ digits in $O(\beta^{h-H})$ ways by
Section 1. We use the actual greedy language for this cost.
The remaining segment begins at its original date in (1).

In the first table take $J=G$ groups on the remaining
$P=H+n$ digits. In the second take $J=3$ groups on $P=H$
digits, leaving the last $n$ digits as the fourth group.
In both cases
$$
 n=\alpha zP/J+O(1).
$$
Take a large fixed integer $b$ with $b/k$ integral, using
$b/k=0$ for $k=\infty$. Put $u=\lfloor P/(Jb+2)\rfloor$.
Fix the first $u$ and the last $P-(Jb+1)u$ of these $P$ digits
in at most $q^{P-Jbu}$ ways. Assign the intervening $Jb$
blocks of length $u$ cyclically to the $J$ groups. Enlarge
the choices to independent words from $W_u$ and, in the
second table, an independent word from $W_n$.

For each group of blocks sum its phases to $\Phi$ and use
the index $\lfloor M\{\Phi\}\rfloor$ modulo $M=q^n$. The
terminal group in the second table has the exact index
$-p^{-N}C_n(w)\bmod M$ by (1). For each fixed prefix and
buffers, every surviving word has its sum of indices in a
common set of at most $J+2$ residue classes. Indeed $Mg_0/q^N$
ranges over an arc of length at most one modulo $M$, the fixed
phases translate the arc, and the rounding errors sum to less
than $J$. Count all independent choices with index sum in
these classes.

Write $F_i(a)$ for the sum of $\exp(2\pi\mathrm{i} a v/M)$
over choices in group $i$ with their indices $v$. By character
orthogonality and Hölder, the count for each residue is at most
$$
 \prod_{i=1}^G B_i^{1/G},\qquad
 B_i=M^{-1}\sum_{a\bmod M}|F_i(a)|^G .
$$
Here $B_i$ counts ordered equal sums of $m$ indices on each
side modulo $M$. At the terminal group $B_G=E_n$ since
$p$ is a unit modulo $M$.

For any of the $J$ other groups let $s_1,\ldots,s_b$ be its
starts. Undoing the rounding gives
$$
 B_i\le\sum_{x\in\mathcal D}\prod_{j=1}^b c_u(x_j),\qquad
 \mathcal D=\left\{x\in\mathbb Z^b:
 |x_j|\le mp^u,\quad
 \left\|\sum_j\phi_{s_j}(x_j)\right\|\le m/M\right\}.
$$
Projection onto any $b/k$ coordinates is injective on
$\mathcal D$. Indeed subtract two vectors agreeing there.
On the remaining $l=bz$ coordinates the differences meet
the size and phase bounds of Section 2. Both ends have
at least $u$ fixed digits in the $P$ segment, and starts
are spaced by at least $Ju$. Also
$$
 \log_q M-\alpha ul=\alpha z(P/J-bu)+O(1)
 \ge 2\alpha zu/J+O(1).
$$
This suffices in (2) since $u\gg h$ for fixed $b,t$.
For $k=\infty$ the set contains just the zero vector.

For finite $k$ let $\mathcal I$ be all subsets of size
$b/k$. Each position occurs in the fraction $1/k$ of
these subsets. Hölder followed by injectivity gives
$$
 B_i\le\prod_{I\in\mathcal I}
 \left(\sum_{x\in\mathcal D}\prod_{j\in I}c_u(x_j)^k
 \right)^{1/|\mathcal I|}
 \le\|c_u\|_k^b .
$$
The same bound holds at infinity. Up to constants depending
on the fixed parameters, the total count is therefore at most
$$
 1+\beta^{h-H} q^{P-Jbu} L^{Jbu/G}
 \begin{cases}
 1&\text{first table},\\
 R^{n/4}&\text{second table}.
 \end{cases}
$$
Write $a=1+c$ in the first table and $a=1$ in the second.
Then $P-Jbu=2u+O_{J,b}(1)$ and $P/h\to at$. Bound $Jbu$ by
$P$ in the power of $L$ since $L\ge1$. The upper limit of
the base-$q$ logarithm divided by $h$ is at most
$(1-t)\theta+t\gamma_*+2at/(Jb+2)$. Choose $b$ so that
$2a/(Jb+2)<\gamma-\gamma_*$ before letting $h$ grow.
Bounded $h$ costs a constant and $q^h\le qX$.

## 4. Finite word tests

For the first twelve rows of the first table the following
data give the cutoff $a$, depth $d$ and numerator of $L$.

| $p/q$ | $a$ | $d$ | $10^8L$ |
|---|---:|---:|---:|
| $7/3$ | 8 | 2 | 5296300113 |
| $8/3$ | 8 | 2 | 19177655020 |
| $9/4$ | 6 | 2 | 3915204490 |
| $11/4$ | 6 | 2 | 16802206258 |
| $13/4$ | 6 | 1 | 76007533685 |
| $11/5$ | 6 | 2 | 3504871521 |
| $12/5$ | 6 | 2 | 6072132837 |
| $13/5$ | 8 | 2 | 2002985594 |
| $14/5$ | 8 | 2 | 3410258165 |
| $16/5$ | 6 | 1 | 37864230381 |
| $17/5$ | 6 | 1 | 74152941400 |
| $18/5$ | 6 | 1 | 176425927516 |

For the second table we use depth three for $L$.
Only $7/3$ needs a residue depth for $R$, namely six.

| $p/q$ | $a$ | $10^8 L$ | $10^8 R$ |
|---|---:|---:|---:|
| $5/3$ | 14 | 357112223 | 342428497 |
| $7/4$ | 14 | 415965615 | 394145694 |
| $9/5$ | 14 | 456676980 | 429626919 |
| $8/5$ | 14 | 316097160 | 306493646 |
| $7/3$ | 10 | 1365802214 | 998428181 |

Generate the greedy digits $e_i$ from $x_0=1$,
$e_i=\lfloor\beta x_i\rfloor$, $x_{i+1}=\beta x_i-e_i$.
Every $W_u$ avoids the factors
$$
 e_0\cdots e_{j-1}v,\qquad j<a,\quad e_j<v\le D.
$$
Indeed a start below one stays below the corresponding
orbit of one until its first differing digit, which must
be smaller. Test just these forbidden factors, reversing
them and the reading direction for $L$, reading forward
for $R$. Keep the longest suffix read that is a proper
prefix of a forbidden word, including the empty prefix.
Every shorter candidate is a suffix of that one. Reject
on a completed forbidden word and accept all other states.
The forward test for $7/3$ keeps all prefix lengths below
$a$ of the digits of one. In other cases identify equivalent
states by refining according to the successor classes for
each digit, with rejection separate, until stable.
The enlarged languages suffice for (3) by monotonicity
of the counts.

## 5. Lifting an integer vector

First treat all twelve $L$ bounds in the first table and
both bounds at $7/3$ in the second. For $L$ put $(r,s)=(p,q)$
and use norm order $k$. For $R$ put $(r,s)=(q,p)$ and
use order $\infty$. Denote this order by $k'$.
For a tuple $\tau$ of $G$ states let $F_u(\tau,y)$
count allowed tuples from those states with
$$
 s^{1-u}\Delta=y\bmod r^u .
$$
The normalization is a modular unit. At the initial tuple
folding integer counts into residue classes can only increase
their $k$ norm. For $R$, the count at zero bounds $E_u$.

Write $\sigma$ for the signed sum of the first digits read,
positive on the first $m$ slots and negative on the others.
Write $\tau'$ for the successor tuple. The normalized value
is $\sigma+(r/s)y'$ modulo $r^u$, where $y'$ is the
remaining normalized value. This follows by taking off the
last digit for $L$ or the first for $R$. Thus for each
allowed digit tuple with $\sigma\equiv y\bmod r$ the child
argument is $s(y-\sigma)/r\bmod r^{u-1}$.

Set $W=r^d$. For $u\ge d$ let $H_u(\tau,w)$ be the $k'$ norm
of the counts over $y\equiv w\bmod W$. For any vector $V$
on these coordinates put
$$
 A_j(V,\tau,w)=
 \sum_{\sigma\equiv w\bmod r}
 V\left(\tau',s(w+jW-\sigma)/r\bmod W\right),
 \qquad 0\le j<r ,
 \tag{5}
$$
summing all allowed digit tuples with multiplicity.
When $u>d$, partition the lifts of $w$ by their residues
$w+jW\bmod rW$. For each fixed tuple of digits the remaining
arguments run bijectively over the child lifts, since $s$
is a unit. The triangle inequality on each part gives
$$
 H_u(\tau,w)\le\|(A_j(H_{u-1},\tau,w))_{j<r}\|_{k'} .
 \tag{6}
$$

For the four binary rows in the second table one can keep
the whole string of signed digit sums. On the left two such
strings with the same $\Delta$ coincide. Indeed the last
difference is divisible by $p$ and at most four in absolute
value, and $p\ge5$. Cancel that digit and divide by $p$
repeatedly. Encode the signed sums $\sigma$ as digits
$\sigma+2$ in base five, least significant first in reading
order. Now (6) holds with $r=5$ and with (5) summing only
$\sigma+2\equiv w\bmod 5$ and using child column
$\lfloor(w+jW)/5\rfloor$. This is just deletion of the
first digit. On the right $\Delta=0\bmod q^u$ forces each
signed digit sum to vanish, starting at the first digit
since $|\sigma|\le2<q$. Count paths using only these
transitions from the initial tuple.

Within each half sort the states. Exchange halves if needed
to put them in lexicographic order. Exchange negates the
child column modulo $W$, or takes $w$ to $W-1-w$ for the
base-five encoding. The reason is the bijection permuting
the words and negating every signed sum. For equal halves
keep the column unchanged. It suffices to run (6) on sorted
parents, sorting each child after computing its argument.

The [integer vectors](evidence/_index.md) are positive on
the support at length $d$ and zero off it. At every row and
column they satisfy
$$
 \|(A_j(V,\tau,w))_{j<r}\|_{k'}\le T V(\tau,w)
 \tag{7}
$$
for $T=L$ or $R$ as appropriate. For $k'=a'/b'$ the finite
check rounds each $A_j^{a'/b'}$ up to a multiple of
$10^{-12}$, sums and raises to $b'$ before comparing with
$(TV)^{a'}$. Integer powers and maxima need no rounding.
Thus $H_d\ll V$ and (6) gives $H_u\ll T^{u-d}V$ by induction.
Taking the norm over columns at the initial tuple proves
the required estimates. For the binary forward count the
positive vector on reachable rows instead satisfies
$\sum V(\tau')\le R V(\tau)$ over the allowed zero-sum
transitions. Iterating from the constant one gives the
second bound in (3).

## 6. Two bounds from short continuations

For $19/5$ take $(l,m,\lambda)=(2,32,3.649467245)$.
For $21/5$ take $(l,m,\lambda)=(1,64,4.110844450)$.
We prove (3) with $L=\lambda^{2m}$ and $k=\infty$.

Use the exact greedy language. A cylinder with image
$[0,x_j)$ has type $j$. Digits below $e_j$ reset to type
zero and digit $e_j$ goes to type $j+1$. Indeed
$q^j x_j\equiv p^j\bmod q$ is an integer prime to $q$,
so $x_j$ never vanishes. Write $W_u^{(j)}$ for words
ending in type $j$ and $V_j$ for length $l$ continuations
from $j$ to zero. For $j\le u$, the set $W_u^{(j)}$
is $W_{u-j}^{(0)}$ followed by the fixed first $j$ digits
of one. Also $|V_j|\le\beta^l$ since each such cylinder
starting inside $[0,x_j)$ has length $\beta^{-l}$.

Let $S_u^{(j)}(a)$ sum $\exp(2\pi\mathrm{i}a C_u(w)/p^u)$
over $W_u^{(j)}$, and let $M_u$ be the normalized $2m$
norm of $S_u^{(0)}$ over $a\bmod p^u$. The analogous norm
for type $j$ is $M_{u-j}$ by the fixed suffix description.
Define $b_j^{2m}$ as the number of ordered $2m$-tuples
from $V_j$ with $\Delta=0\bmod p^l$. Then
$$
 M_{u+l}\le\sum_{j=0}^u b_j M_{u-j}.
 \tag{8}
$$
Indeed write the frequency as $a+c'p^u$ with
$0\le a<p^u$ and $0\le c'<p^l$. Concatenation replaces
$C_u(w)$ by $p^lC_u(w)+q^uC_l(v)$. For each $j$ the
sum factors into $S_u^{(j)}(a)$ times a sum over $V_j$.
For fixed $a$ the average over $c'$ of the latter sum's
$2m$ power in absolute value is at most $b_j^{2m}$.
Orthogonality keeps exactly the congruent tuples since
$q$ is invertible, and the remaining phases have modulus
one. The triangle inequality over $j$ gives (8).

The [finite computation](evidence/_index.md) checks
$$
 \sum_{j=0}^{14} b_j\lambda^{-l-j}
 +(\beta/\lambda)^l\frac{\lambda^{-15}}{1-1/\lambda}<1 .
$$
For each $j$ convolve the histogram of $C_l(v)\bmod p^l$
with itself $m$ times in the cyclic group and sum the squares
to get $b_j^{2m}$. Use upper roots rounded to multiples of
$10^{-15}$. The tail uses $b_j\le |V_j|\le\beta^l$.
Even with rounding and this tail, the gaps below one
exceed $162647\cdot10^{-15}$ for $19/5$ and
$177321\cdot10^{-15}$ for $21/5$.
Consequently (8) gives $M_u\ll\lambda^u$ by induction,
starting with $0\le u<l$. The norm for all types together
is at most $\sum_{j=0}^u M_{u-j}\ll\lambda^u$. Its $2m$th
power counts the congruences modulo $p^u$, including every
integer equality. This proves (3).

## 7. Sixth and fourth moments together at $7/3$

Take $L=52.96300113$ from the first table in Section 4
and $R=9.98428181$ from the second. Thus for the six-word
differences $\|c_u^{(6)}\|_3\ll L^u$ and for the four-word
congruences $E_n^{(4)}\ll R^n$. The cutoffs eight and ten
can differ since each estimate applies to genuine greedy words.

Take $c=4\alpha/27$, $t>0$ and use $H,n,M$ as in Section 3.
Fix the initial $h-H$ digits. Take a large fixed multiple
$b$ of six and put $u=\lfloor H/(9b/2+2)\rfloor$.
Inside the next $H$ digits fix the first $u$ and the last
$H-(9b/2+1)u$, again leaving both buffers of length at
least $u$. Assign the $9b/2$ intervening blocks of length
$u$ cyclically to nine groups numbered modulo nine. This
leaves a separate terminal segment of length $n$.

As in Section 3, round the phase sum for each group to an
index and take the exact terminal index. For each fixed
prefix and buffers we need at most eleven total residues.
Let $F_i$ be the Fourier sums for the nine groups and $T$
the terminal Fourier sum. For one total residue the count
of independent choices is bounded by
$$
 \mathbb E\left[|T|\prod_{i\bmod9}|F_i|\right]
 =\mathbb E\left[|T|\prod_{i\bmod9}|F_i F_{i+4}|^{1/2}\right]
 \le(\mathbb E |T|^4)^{1/4}
    \prod_{i\bmod9}(\mathbb E |F_i F_{i+4}|^6)^{1/12}.
$$
The expectation averages over frequencies modulo $M$.
Each group occurs in exactly two pairs. Hölder applies
since $1/4+9/12=1$. The terminal factor is $O(R^{n/4})$.

Each pair uses $b$ blocks with gaps $4u$ or $5u$ between
successive starts. Its sixth moment counts equal sums of
three paired indices on each side modulo $M$. Now there are
six rounding errors on each side. The phase distance in
Section 3 is at most $6/M$ and each difference is bounded
by $3\cdot7^u$. Projection onto any $b/3$ positions is
injective. Indeed, subtracting two vectors leaves at most
$2b/3$ nonzero coordinates, each of size at most $6\cdot7^u$
with phase distance at most $12/M$, and
$$
 n-\alpha(2b/3)u=
 \frac{4\alpha}{27}(H-9bu/2)+O(1)
 \ge\frac{8\alpha}{27}u-O(1).
$$
This gives the linear margin in (2). Hölder over the
$b/3$-subsets gives a bound $\|c_u^{(6)}\|_3^b\ll_b L^{bu}$
for each sixth moment.

Thus the count is bounded up to a constant by
$$
 1+\beta^{h-H}3^{H-9bu/2}L^{9bu/12}R^{n/4}.
$$
Here $9bu/12\le H/6$. For
$$
 \gamma_*=\frac{\log_3 L}{6}+\frac{\alpha\log_3 R}{27},
 \qquad\gamma=0.73961402 ,
$$
the scalar check below gives $\gamma_*<\gamma$.
Choose $b$ so large that $2/(9b/2+2)<\gamma-\gamma_*$.
For instance $b=150000000$ gives a left side below
$0.000000002963$ while $\gamma_*<0.739614016794$.
The buffer cost fits this margin as in Section 3. This
proves the mixed bound for every fixed $t$.

## 8. Scalar comparisons and reciprocals

For both tables and Section 7 the
[scalar checks](evidence/_index.md) give
$\gamma_*<\gamma<\theta$. For reproducibility,
remove powers of two from the logarithm argument to obtain
$1\le x<2$. Put $v=(x-1)/(x+1)$ and sum $2v^j/j$ over odd
$j$ through 39, with the remaining positive tail at most
$2v^{41}/(41(1-v^2))$. Use the same bounds for $\ln 2$.

For the common deadline the same bounds give $c>1/20$
and $\theta-\gamma>20c\cdot0.0071$ for the seven bases
listed together on the card. At $7/3$ with Section 7 they
give $c>1/20$ and $\theta-\gamma>20c\cdot0.006$.
Use lower bounds for $\theta$ and upper bounds for $c$
in the savings. Taking $t=1/(20c)$ gives the stated date.

At $7/3$ let $c_1=\alpha/(9-\alpha)$ and $c_2=\alpha/6$
be the two table parameters. The same rational bounds give
$c_1<c<c_2$ for $c=4\alpha/27$ and
$$
 (1-c_1/c)\theta+(c_1/c)\cdot0.73961402<0.741709 .
$$
Apply Section 7 with parameter $tc_1/c$ for the test at
$h+\lfloor tc_1h\rfloor$. This gives the other claimed
exponent for every fixed $t$. At $h+\lfloor tc_2h\rfloor$
one may use Section 7 with parameter $t$ directly since
additional tests can only reduce the count.

Finally apply the finite bound at $t=1$. Section 1 gives
at most one infinite survivor per counted floor.
The initial floor zero would force every floor to vanish,
hence $\xi=0$, so the reciprocal set is bounded. Given
$0<\delta<1$, put $Y=\delta^{-1/(1+\gamma)}$. Cover
$[0,1/Y]$ by $O(1+1/(Y\delta))$ intervals of length
$\delta$. The remaining points come from $\xi<Y$ and
need $O(Y^\gamma)$ intervals by the count from the origin.
This proves the asserted upper box dimension.
