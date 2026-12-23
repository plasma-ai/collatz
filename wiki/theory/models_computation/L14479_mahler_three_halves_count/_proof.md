---
name: theory/models_computation/L14479_mahler_three_halves_count/_proof
desc: |
  A fourfold difference count for eight states controls the third norm
  by a finite integer certificate. Projection onto one third of the
  blocks gives the count in translated intervals.
tags: []
sources: []
created: 2026-12-23T04:46:21Z
updated: 2026-12-23T04:46:21Z
---

# theory/models_computation/L14479_mahler_three_halves_count/_proof

[[theory/models_computation/L14479_mahler_three_halves_count/_index|..]]

We prove the [claim](_index.md) using
[[theory/spine_potential/L13533_joint_projection_half_floor/_index|L13533(a)]]
and the [integer certificate](evidence/_index.md).

## 1. A finite word condition

Write $\beta=3/2$, $\alpha=\log_2 3$,
$g_i=\lfloor\xi\beta^i\rfloor$ and $y_i=2\{\xi\beta^i\}$.
When $0\le y_i,y_{i+1}<1$ we have
$$
 d_i=2g_{i+1}-3g_i=\lfloor\beta y_i\rfloor=g_i\bmod 2,\qquad
 y_{i+1}=\beta y_i-d_i.
$$
Hence in the infinite test $g_0$ determines all $g_i$ and
$\xi=\lim_i g_i\beta^{-i}$. For a finite test we count only
distinct $g_0$.

Starting with $y=1$ gives the first eight digits $10100000$.
Each block of digits from a start below one is lexicographically
at most the corresponding prefix through length eight. Until
the first differing digit the real coordinates stay ordered.
The resulting exclusions include
$$
 11,\quad 10101,\quad 101001,\quad 1010001,\quad 10100001 .
$$
Forbid just these words and let $W_u$ be the resulting length
$u$ language. To read from right to left use the following
transitions, starting at zero. All states accept and a dash
rejects. The final column lists the possible longest suffixes
of the input read so far that are proper prefixes of reversed
forbidden words.

| State | 0 | 1 | Suffixes |
|---|---|---|---|
| 0 | 0 | 1 | empty |
| 1 | 2 | - | 1 |
| 2 | 3 | 4 | 10 |
| 3 | 5 | 4 | 100 |
| 4 | 6 | - | 101, 1001, 10001, 100001 |
| 5 | 7 | 4 | 1000 |
| 6 | 3 | - | 1010, 10010, 100010, 1000010 |
| 7 | 0 | 4 | 10000 |

The longest suffix suffices since every shorter candidate is
a suffix of it. Appending a bit either completes a forbidden
word or gives the indicated new suffix class.

## 2. A third norm of fourfold differences

Set
$$
 C(w)=\sum_{i=0}^{u-1}3^{u-1-i}2^i w_i,\qquad
 c_u(x)=\#\{(w_1,w_2,w_3,w_4)\in W_u^4:
 C(w_1)+C(w_2)-C(w_3)-C(w_4)=x\}.
$$
We claim
$$
 \|c_u\|_3\ll R^u,\qquad R=276730657/100000000 . \tag{1}
$$
For an ordered tuple $s$ of four states, count words read
from those states. Write $F_u(s,z)$ for their fourfold count
after multiplying the difference by $2^{1-u}$ modulo $3^u$
and asking for residue $z$. This is a modular inverse power
when $u>1$. At the all-zero tuple summing counts in each residue
class before cubing only increases the sum of cubes.

For the first bits read, namely the last digits in forward
order, let $a=(a_1,a_2,a_3,a_4)$,
$\sigma=a_1+a_2-a_3-a_4$ and $s(a)$ the next state tuple.
Omit rejected choices throughout. Appending one digit to a
forward word multiplies the old $C$ by three and adds that
digit times $2^{u-1}$. Thus the normalized difference becomes
$3z'/2+\sigma$ and
$$
 F_u(s,3t+r)=
 \sum_{\sigma\equiv r\bmod3}
 F_{u-1}\left(s(a),2t+2(r-\sigma)/3\bmod 3^{u-1}\right)
 \qquad(0\le r<3).
$$

For $u\ge2$ let $N_u(s,w)$ be the third norm of the vector
of $F_u(s,z)$ over $z\equiv w\bmod9$. For $w=3t+r$,
$0\le t,r<3$, and $0\le c<3$ define
$$
 A_c(V,s,w)=
 \sum_{\sigma\equiv r\bmod3}
 V\left(s(a),2(t+3c)+2(r-\sigma)/3\bmod9\right).
$$
For $u\ge3$, split a lift of $w$ into the three cases in
which its quotient on division by three is $t+3c\bmod9$.
For fixed $a$ the new argument runs bijectively through all
lifts of the displayed child residue, since two is invertible
modulo $3^{u-1}$. The triangle inequality in each case gives
$$
 N_u(s,w)^3\le\sum_{c=0}^2 A_c(N_{u-1},s,w)^3.
$$

The [witness](evidence/assets/vector.txt) encodes a nonnegative
integer vector $V$. Its $666$ rows are the lexicographically
ordered pairs $P\le Q$ of nondecreasing pairs from the eight
states. Its nine columns correspond to $w=0,\ldots,8$.
Sort the first two and last two states separately. If the
first pair exceeds the second, exchange the pairs and negate
$w$ modulo nine. These rules define all ordered entries.
The [check](evidence/_index.md) verifies at every one of the
$8^4\cdot9$ coordinates that
$$
 V(s,w)>0\iff F_2(s,w)>0,\qquad
 100000000^3\sum_{c=0}^2 A_c(V,s,w)^3
       \le (276730657 V(s,w))^3. \tag{2}
$$
The support test uses the value $a+6b\bmod9$ for two bits
read in order $a,b$. There are no unchecked zero entries.
Since $N_2=F_2$, some fixed constant $C$ gives $N_2\le CV$.
Positivity and homogeneity give $N_u\le CR^{u-2}V$.
Taking the norm over the nine classes at the initial tuple
proves (1).

## 3. Four groups and three projections

Put
$$
 h=\max(1,\lceil\log_2 X\rceil),\quad
 N=\left\lceil h/(1-\alpha/6)\right\rceil,\quad M=2^{N-h}.
$$
The possible floors in $[A,A+X)$ lie in at most $2^h+1$
consecutive integers. Cover them by two intervals of $2^h$
consecutive integers. On each, a length $N$ word fixes at
most one floor by iterating the recurrence modulo $2^N$.
A block $w$ of length $u$ starting at $s$ contributes
$$
 \phi_s(C(w))=-D_s C(w)/2^{N-s}\pmod1,\qquad
 D_s 3^{s+u}\equiv1\pmod{2^{N-s}}
$$
to $g_0/2^N$. Indeed $2^N g_N=3^N g_0+C(d_0\cdots d_{N-1})$,
and the block contributes $2^s3^{N-s-u}C(w)$ to the last term.

Fix a large multiple $b$ of three, then take $h$ large.
Use $u=\lfloor N/(4b+2)\rfloor$, skip $u$ initial bits and
split the next $4bu$ bits into blocks of length $u$ in four
cyclically alternating groups. At least $u$ bits remain.
Fix the two exterior strings in at most $2^{2u+O_b(1)}$ ways.
Allow blocks to vary independently in $W_u$.

Within each group bucket the phase sum $\Phi$ as
$\lfloor M\{\Phi\}\rfloor$ modulo $M$. The sum of the four
bucket indices has at most six possible residues, since the
floor interval gives an arc of length $1/M$ and each rounding
costs less than $1/M$. Let $n_i(a)$ count the tuples in group
$i$ in bucket $a$ and put
$S_i(t)=\sum_a n_i(a)\exp(2\pi iat/M)$.
By character orthogonality and Hölder the count for each
residue is at most
$$
 \prod_{i=1}^4\left(M^{-1}\sum_{t\bmod M}|S_i(t)|^4\right)^{1/4}.
$$

Each fourth moment counts tuples of four choices in that
group with equal pair sums of buckets. Consequently the
vector of differences of the two pair sums of block values
belongs to
$$
 \mathcal D=\left\{x\in\mathbb Z^b:
 |x_j|\le2\cdot3^u,\quad
 \left\|\sum_j\phi_{s_j}(x_j)\right\|\le2/M\right\}
$$
where $s_j$ are the block starts and the norm is distance to
an integer. Here $C(w)\le3^u-2^u$. The moment is bounded by
$\sum_{x\in\mathcal D}\prod_j c_u(x_j)$.

Projection onto **any** $b/3$ coordinates is injective on
$\mathcal D$ for large $h$. To see this, subtract two candidates
agreeing there. Apply L13533(a) to the remaining $2b/3$ entries,
with scale $2^h$, terminal date $N$, exponents $s_j+u$,
tolerance parameter $M/2$ and bounds $Y_j=4\cdot3^u$.
The distance is at most $4/M$. The first exponent and the
final distance from a start to $N$ are at least $2u$, and
internal gaps are at least $4u$. Hence the individual bounds
have exponential slack since $4>3$. For the product use
$$
 N-h-\tfrac23 b u\alpha\ge
 \tfrac{\alpha}{6}(N-4bu)\ge \alpha u/3 .
$$
This absorbs the fixed factors in $\prod Y_j$ and $M/2$ and
leaves a positive multiple of $h$ in the logarithm for fixed
$b$. Also $2^N3^N=2^{O(h)}$. Thus all differences vanish.

Partition the $b$ coordinates into three sets $B$ of equal
size. Hölder and the injectivity just proved give
$$
 \sum_{x\in\mathcal D}\prod_j c_u(x_j)
 \le \prod_B\left(\sum_{x\in\mathcal D}\prod_{j\in B} c_u(x_j)^3
             \right)^{1/3}\le \|c_u\|_3^b .
$$
Combining (1) with the four groups and exterior choices bounds
the count by $O_b(2^{2u} R^{ub})$. The coefficient of $h$
in the base-two logarithm is at most
$$
 \frac{\log_2 R}{4-2\alpha/3}+O(1/b).
$$
The first term is strictly below $0.498914$ by the rational
logarithm bounds in the [check](evidence/_index.md).
Choose $b$ once to retain that strict inequality before
invoking separation. Bounded $h$ is covered by the trivial
floor count. This proves the estimate for every translate.
