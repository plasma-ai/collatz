---
name: theory/models_computation/L14499_coupled_mahler_count/_proof
desc: |
  Count the last segment exactly modulo a power of two.
  Use three groups of earlier blocks and project the differences
  in each group onto two sevenths of its blocks.
tags: []
sources: []
created: 2026-12-23T07:14:28Z
updated: 2026-12-23T07:14:28Z
---

# theory/models_computation/L14499_coupled_mahler_count/_proof

[[theory/models_computation/L14499_coupled_mahler_count/_index|..]]

We prove the [claim](_index.md) using
[[theory/spine_potential/L13533_joint_projection_half_floor/_index|L13533(a)]]
and two [integer witnesses](evidence/_index.md).

## 1. The digit languages

Write $\beta=3/2$, $\alpha=\log_2 3$,
$g_i=\lfloor\xi\beta^i\rfloor$ and $y_i=2\{\xi\beta^i\}$.
For $0\le i<N$, the conditions $0\le y_i,y_{i+1}<1$ give
$$
 d_i=2g_{i+1}-3g_i=\lfloor\beta y_i\rfloor=g_i\bmod2,
 \qquad y_{i+1}=\beta y_i-d_i .
$$
Thus $g_0$ fixes the digits and all the floors through $N$.
For the infinite test it fixes $\xi=\lim_i\beta^{-i}g_i$.

Starting at $y=1$ gives the first fourteen digits
$P=10100000100100$. For $l=11,14$ let $W_l(u)$ consist of
binary words of length $u$ avoiding each of the factors
$$
 P_0\cdots P_{j-1}1\qquad(0\le j<l,\ P_j=0).
$$
Every length $u$ block of a surviving word lies in both
languages. Indeed, starting at any $y_i<1$ the coordinates
stay below those from one until the first different digit,
which can only be smaller.

Use $W_{14}$ on the initial blocks and $W_{11}$ on the final
segment. The table gives the next state for each bit read.
The left columns read a word from its last digit to its first,
the right columns from first to last. Start at zero, accept
every state and reject on a dash.

| State | Left 0 | Left 1 | Right 0 | Right 1 |
|---|---|---|---|---|
| 0 | 0 | 1 | 0 | 1 |
| 1 | 2 | - | 2 | - |
| 2 | 3 | 4 | 0 | 3 |
| 3 | 5 | 6 | 4 | - |
| 4 | 7 | - | 5 | - |
| 5 | 8 | 6 | 6 | - |
| 6 | 9 | - | 7 | - |
| 7 | 10 | - | 8 | - |
| 8 | 0 | 6 | 0 | 9 |
| 9 | 3 | - | 10 | - |
| 10 | 3 | 11 | 0 | - |
| 11 | 12 | - | | |
| 12 | 13 | - | | |
| 13 | 3 | 6 | | |

To reconstruct the table reverse the forbidden factors on
the left only. Keep the longest suffix read that is a proper
prefix of a forbidden factor, including the empty prefix.
All shorter candidates are suffixes of it, so this suffices
to detect any forbidden ending. On the right number states by
prefix length. On the left merge states with identical allowed
continuations by refining the single accepting class according
to the classes of its two successors, with rejection separate,
until stable. Number the reachable classes in breadth first
order, taking zero before one.

## 2. The two estimates

For a length $u$ word in its original order define
$$
 C(w)=\sum_{i=0}^{u-1}3^{u-1-i}2^i w_i,\qquad
 \Delta=C(w_1)+C(w_2)-C(w_3)-C(w_4).
$$
Let $c_u(x)$ count ordered quadruples in $W_{14}(u)^4$ with
$\Delta=x$. Let $E_u$ count ordered quadruples in
$W_{11}(u)^4$ with $\Delta=0\bmod 2^u$. We use
$$
 \|c_u\|_{7/2}\ll L^u,\qquad E_u\ll R^u,\qquad
 L=\frac{267490555}{10^8},\quad R=\frac{261942026}{10^8}.
 \tag{1}
$$
All discrete norms here use counting measure.

The two computations share a recurrence. Use the parameters
$$
 (p,q,d,k)=(3,2,5,7/2)\ \text{on the left},\qquad
 (p,q,d,k)=(2,3,12,\infty)\ \text{on the right}.
$$
For a tuple $s$ of four states, count words read from the
respective states in the indicated direction. Let $F_u(s,z)$
count the quadruples with $q^{1-u}\Delta=z\bmod p^u$, using
modular inverses. Put $F_0(s,0)=1$ modulo one. At the initial
tuple the left counts combine the integer counts $c_u(x)$
within residue classes, which can only increase their
$7/2$ norm. The right count at zero is precisely $E_u$.

Write $a=(a_1,a_2,a_3,a_4)$ for the first bits read,
$\sigma=a_1+a_2-a_3-a_4$ and $s(a)$ for the successor tuple.
Only allowed choices are summed, with their full multiplicity.
On the left $C(w'a)=3C(w')+2^{u-1}a$ for a single bit $a$.
On the right $C(aw')=3^{u-1}a+2C(w')$. Thus the normalized
difference is $\sigma+(p/q)z'$ if the remaining normalized
difference is $z'$. For $0\le r<p$ this gives
$$
 F_u(s,pt+r)=
 \sum_{\sigma\equiv r\bmod p}
 F_{u-1}\left(s(a),qt+q(r-\sigma)/p\bmod p^{u-1}\right).
 \tag{2}
$$
In particular the right shifts include $-3,0,3$.

Put $W=p^d$. For $u\ge d$ let $H_u(s,w)$ be the $k$ norm
of the $F_u(s,z)$ for $z\bmod p^u$ with $z=w\bmod W$.
For $k=\infty$ take their maximum. For $w=pt+r$ in
$[0,W)$ and $0\le c<p$ write
$$
 A_c(V,s,w)=
 \sum_{\sigma\equiv r\bmod p}
 V\left(s(a),q(t+cW/p)+q(r-\sigma)/p\bmod W\right).
$$
For $u>d$ split the lifts of $w$ according as the quotient
on division by $p$ is $t+cW/p\bmod W$. For each fixed bit
tuple, the child argument in (2) runs bijectively through
the lifts of the indicated child residue, since $q$ is a
unit modulo $p^{u-1}$. The triangle inequality within each
class, then the norm over the disjoint classes, gives
$$
 H_u(s,w)\le
 \left\|\big(A_c(H_{u-1},s,w)\big)_{0\le c<p}\right\|_k .
 \tag{3}
$$

## 3. Checking the witnesses

Within each pair of states sort the states. If the first
pair is now lexicographically larger, exchange the two pairs
and negate the residue modulo the current modulus. This
preserves the counts by permuting words and changing the
sign of $\Delta$ on exchange. It also preserves their norms
over lifts. Use these rules on every child of a sorted row.
For equal pairs keep the residue unchanged. Induction in
(3) is only needed for the sorted parents.

The vectors $V$ have rows in lexicographic order of these
sorted tuples, and columns in increasing residue order.
The [evidence](evidence/_index.md) specifies the two files.
To recover the support of $F_d$, list the residues of
$\sum_{i<d}a_i(p/q)^i\bmod W$ from each state, with bits
$a_i$ in reading order, starting at $i=0$. For each row
take all differences of the two pair sums of residues.
The stored positive entries occupy this support in row order.
Set the other entries to zero.

| Side | Rows | Columns | Positive entries | Zero entries |
|---|---:|---:|---:|---:|
| Left | 5565 | 243 | 1081627 | 270668 |
| Right | 2211 | 4096 | 7128704 | 1927552 |

The finite checks are $V>0$ exactly where $F_d>0$ and the
following inequalities at every coordinate, including zeros.
Write $A_c=A_c(V,s,w)$ and $v=V(s,w)$. On the left put
$S=10^{12}$ and $U_c=\lceil\sqrt{S^2 A_c^7}\rceil$. Check
$$
 (10^8)^7 (U_0+U_1+U_2)^2\le S^2(267490555v)^7 .
 \tag{4}
$$
On the right check
$$
 10^8\max(A_0,A_1)\le261942026v .
 \tag{5}
$$
These are integer comparisons. Since $U_c\ge S A_c^{7/2}$,
(4) gives $\|(A_c)_c\|_{7/2}\le Lv$. Equation (5) gives
the analogous maximum bound with $R$.

Now $H_d=F_d$ is bounded by a fixed multiple of $V$.
By (3), monotonicity and homogeneity, $H_u$ is bounded by
that same multiple of $L^{u-d}V$ or $R^{u-d}V$ respectively.
On the left take the norm over the $243$ columns of the
initial tuple. On the right take its column at zero.
Absorbing the finitely many shorter lengths proves (1).

## 4. The cut at the interval length

Put
$$
 h=\max(1,\lceil\log_2 X\rceil),\quad
 n=\lfloor 5\alpha h/21\rfloor,\quad N=h+n,\quad M=2^n .
$$
The floors in $[A,A+X)$ lie in at most $2^h+1$ consecutive
integers. Count in an interval of $2^h$ consecutive integers
and allow one extra floor. Iteration gives
$$
 2^N g_N=3^N g_0+C(d_0\cdots d_{N-1}).
$$
Hence a word determines at most one floor in this interval.
A block $w$ of length $u$ starting at $s$ contributes
$2^s3^{N-s-u}C(w)$ to the last term. Its contribution to
$g_0/2^N$ modulo one is therefore
$$
 \phi_{s,u}(C(w))=-D_{s,u} C(w)/2^{N-s},\qquad
 D_{s,u}3^{s+u}\equiv1\bmod 2^{N-s}.
$$
In particular the last $n$ digits starting at $h$ contribute
an exact multiple of $1/M$. Their index modulo $M$ is
$-3^{-N} C(w)\bmod M$.

Fix $0<\epsilon<1/2$ and take $h$ large. Put
$$
 u=\lfloor(1-\epsilon)h/21\rfloor,\qquad
 B=h-21u\in[\epsilon h,\epsilon h+21).
$$
Fix the first $B$ digits in at most $2^B$ ways. Split
$[B,h)$ into $21$ blocks of length $u$, assigning successive
blocks cyclically to three groups of seven. Allow each block
to vary independently in $W_{14}(u)$ and the last segment
in $W_{11}(n)$. This enlarges the set before counting.

For each group sum its phases to $\Phi$ and take the index
$\lfloor M\{\Phi\}\rfloor$. The sum of the three indices and
the exact terminal index is restricted to at most five
residues modulo $M$. Indeed, after removing the fixed phases,
$Mg_0/2^N$ ranges in an arc of length one modulo $M$ and
the three rounding errors sum to less than three.

For $i=1,2,3,4$ let $n_i(a)$ be the number of choices giving
index $a$ for group $i$, with the terminal segment as group
four. With $\mathrm{i}^2=-1$, write
$$
 S_i(t)=\sum_{a\bmod M} n_i(a)\exp(2\pi\mathrm{i}at/M),\qquad
 B_i=M^{-1}\sum_{t\bmod M}|S_i(t)|^4 .
$$
Character orthogonality and Hölder bound the count for any
one residue by $\prod_i B_i^{1/4}$. Each $B_i$ counts
ordered quadruples of choices whose two pair sums of indices
agree modulo $M$. In particular $B_4=E_n$, since $-3^{-N}$
is a unit modulo $M$.

## 5. Projection onto two sevenths

In any one of the first three groups let $s_j$ be its seven
block starts in order. Since $0\le C(w)\le3^u-2^u$, each
quadruple counted by $B_i$ gives a vector of block differences
in
$$
 \mathcal D=\left\{x\in\mathbb Z^7:
 |x_j|\le 2\cdot 3^u,\quad
 \left\|\sum_j\phi_{s_j,u}(x_j)\right\|\le 2/M\right\}.
$$
The norm denotes distance to the nearest integer. The error
comes from subtracting two sums of two rounding errors.
Thus $B_i\le\sum_{x\in\mathcal D}\prod_j c_u(x_j)$.

For all sufficiently large $h$, projection onto any two
coordinates is injective on $\mathcal D$. Subtract two
vectors agreeing there and apply L13533(a) to the remaining
five coordinates in increasing order. Take scale $2^h$,
terminal date $N$, exponents $e_j=s_j+u$ on the retained
list, bounds $Y_j=4\cdot3^u$ and parameter $M/2$.
The distance is at most $4/M$ and $2^N3^{e_5}\le 2^{4h}$.

The first exponent is at least $B+u$, and all interior gaps
of starts and exponents are at least $3u$. The final gap
from a start to $N$ is at least $n+u$. Thus the base-two
logarithms of the required powers of three and two exceed
$\log_2 Y_j$ by at least
$$
 \min\{\alpha B,\ (3-\alpha)u,\ n-(\alpha-1)u\}-2.
$$
For the product the margin in base-two logarithms is
$$
 \log_2(M/2)-\sum_{j=1}^5\log_2 Y_j
 =n-11-5\alpha u\ge \frac{5\alpha}{21}B-12.
$$
Since $u\le h/21$ the final gap gives
$n-(\alpha-1)u\ge (4\alpha+1)h/21-1$.
For fixed $\epsilon$ both margins exceed $ch$ for some fixed
$c>0$ once $h$ is large.
All hypotheses of separation hold, so the vectors coincide.

Let $\mathcal P$ consist of the $21$ pairs of positions.
Each position occurs six times. Hölder on the $21$ factors
and injectivity on each pair give
$$
 B_i\le
 \prod_{P\in\mathcal P}
 \left(\sum_{x\in\mathcal D}\prod_{j\in P} c_u(x_j)^{7/2}
 \right)^{1/21}
 \le \|c_u\|_{7/2}^{7}.
$$
Indeed $6(7/2)/21=1$, and on a pair one can sum over all
integer values of the projected coordinates.

## 6. Exponents

Together (1) and the four moments give a total bound
$$
 1+O_\epsilon\left(2^B L^{21u/4}R^{n/4}\right).
$$
The base-two logarithm of the expression inside the
parentheses is at most $(\epsilon+\gamma)h+21$ with
$$
 \gamma=\frac14\left(\log_2 L+
             \frac{5\log_2 3}{21}\log_2 R\right)<0.4859378 .
$$
For a rational check of the strict inequality, for each
$x=2,3,L,R$ set $t=(x-1)/(x+1)$. Sum $2t^j/j$ for odd
$1\le j\le39$ and bound the remaining positive tail of
$\ln x$ by $2t^{41}/(41(1-t^2))$. Divide the upper bounds
by the lower bound for $\ln2$.

Taking $\epsilon=10^{-7}$ keeps $\epsilon+\gamma$ below
$0.485938$. The trivial floor count covers bounded $h$,
and $2^h\le2X$.
This proves the translated estimate. Section 1 gives the
infinite count.

The scalar check also allows a variant with $b=3500000$
blocks per group. Take $u=\lfloor h/(3b+2)\rfloor$, fix
the first $u$ bits and the last $h-(3b+1)u$ bits before
$h$, and distribute the intervening blocks cyclically.
Use seven equal classes of positions per group and project
onto each pair of classes. The first exponent is at least
$2u$ and the product margin is at least
$10\alpha u/21-2-10b/7$, again linear in $h$ for fixed $b$.
The same Hölder bound with power $b$ gives coefficient at
most $\gamma+2/(3b+2)<0.485938$. The seven-block choice
keeps the separation dimension smaller.

Finally $g_0=0$ forces $\xi=0$ in the infinite test, so
the reciprocal set with zero added is bounded. Put
$\eta=0.485938$ and $Y=\delta^{-1/(1+\eta)}$ for
$0<\delta<1$. Cover $[0,1/Y]$ by $O(1+1/(Y\delta))$
intervals of length $\delta$. All remaining points
come from $\xi<Y$ and require at most $O(Y^\eta)$
intervals by the count at $A=0$. This gives upper box
dimension at most $\eta/(1+\eta)<0.327025$.
