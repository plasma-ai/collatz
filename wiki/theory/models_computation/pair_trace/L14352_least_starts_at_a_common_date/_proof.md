---
name: theory/models_computation/pair_trace/L14352_least_starts_at_a_common_date/_proof
desc: |
  Count endpoint and odd-count pairs in blocks of 2^t starts.
  Lowering the count removes repetitions in three blocks at a
  time. A parity moment controls the reciprocal mass in the
  first block, and partial summation handles the rest.
tags: []
sources: []
created: 2026-12-23T00:41:15Z
updated: 2026-12-23T00:45:06Z
---

# theory/models_computation/pair_trace/L14352_least_starts_at_a_common_date/_proof

***

For [[theory/models_computation/pair_trace/L14352_least_starts_at_a_common_date/_index|L14352]]
we use only the shortcut rule and elementary estimates. Keep the
notation of the statement. In particular $N=2^t$.

## 1. The image count

Write $x=r+qN$ with $1\le r\le N$ and $q\ge0$. Up to step $i\le t$
the two starts $r,x$ have the same first $i$ parities and
$$
 T^i x-T^i r=q2^{t-i}3^{J_i(r)}.
$$
Indeed the difference is even at $i<t$, so the next step divides
it by two on an even input and multiplies it by $3/2$ on an odd
input. Also, for $u\le2a$ with $u,a$ positive integers,
$Tu\le a$ on even inputs and $Tu\le3a$ on odd ones. Iterating
from $r\le2^t$ gives, with $j=J_t(x)=J_t(r)$,
$$
               T^t x=v+q3^j,\qquad 1\le v=T^t r\le3^j.        \tag{4}
$$
Thus $x\le bN$ exactly when $T^t x\le b3^j$.

Write $P_b$ for the set of distinct pairs $(T^t x,J_t(x))$ from
$1\le x\le bN$. By (4), different blocks at a given count have
disjoint endpoint ranges, so $\#P_b=bS_t$. Exactly $b$ pairs
have count zero, from the multiples of $N$.

From $P_{3b}$ delete the positive-count members of $P_b$. To
see why each endpoint survives, let $(w,j)$ be a deleted pair.
If the first odd departure is from $u$ after $i$ halvings, start
instead at $2^{i+1}Tu$. The first $i+1$ steps now halve to $Tu$
and the remaining steps agree. This realizes $(w,j-1)$, and
$w\le b3^j=3b3^{j-1}$ puts that pair in $P_{3b}$ by (4).
In particular the smallest count in $P_{3b}$ at any endpoint
cannot have been deleted.

If two counts $i<j$ at $w$ survived, then
$w\le3b3^i\le b3^j$, so the pair at count $j$ was deleted.
Hence each endpoint occurs once. Subtracting the deleted pairs
gives $3bS_t-(bS_t-b)=b(2S_t+1)$, proving (1).

## 2. The tail above the first block

For real $u\ge0$ let $A_t(u)=\#(E_t\cap[1,u])$. Each endpoint
attained through $u$ has its least start there, so $A_t(u)$ is
the image count. At multiples of $3N$ it equals $\delta_t u$
by (1). Between consecutive multiples monotonicity gives
$$
          |D_t(u)|\le3N\delta_t,\qquad D_t(u)=A_t(u)-\delta_t u.
$$
In particular $\delta_t$ is the natural density of $E_t$.
For $B\ge N$ and $t\ge1$, the omitted starts one and two both
lie at or below $N$. Partial summation on $(N,B]$ gives
$$
 M(t,B)-M(t,N)-\delta_t\ln(B/N)
   =\frac{D_t(B)}B-\frac{D_t(N)}N+
                        \int_N^B\frac{D_t(u)}{u^2}\,du.
$$
The absolute value is at most
$3N\delta_t(1/B+1/N+1/N-1/B)=6\delta_t$, proving (2).

## 3. Summable densities

Every word of $t$ parities occurs once through $2^t$. Induct
from the empty word by pairing $r$ with $r+2^t$ in the next
block of size $2^{t+1}$. By (4) the two endpoints differ by
$3^j$, so the next parities are opposite.

For integers $k\ge n\ge0$, take uniform starts through $8^k$.
The first $3n$ parities repeat on each block of size $8^n$.
Consequently
$$
 \mathbb E[(\sqrt3)^{J_{3n}}]=\left(\frac{1+\sqrt3}{2}\right)^{3n},
 \qquad \rho=\frac{(1+\sqrt3)^2}{8}=\frac{2+\sqrt3}{4}.
$$
Dividing the mean by $(1+\sqrt3)^n$ bounds the fraction with
$(\sqrt3)^{J_{3n}}>(1+\sqrt3)^n$ by $\rho^n$. For the other
inputs (4) bounds the endpoints by
$8^{k-n}(1+\sqrt3)^{2n}=8^k\rho^n$. These are positive integers,
so the two groups together give $A_{3n}(8^k)\le2\cdot8^k\rho^n$.
Send $k$ to infinity with $n$ fixed to obtain
$\delta_{3n}\le2\rho^n$.

Equality of endpoints persists, whence $E_{t+1}\subseteq E_t$.
Thus $\delta_t\le2\rho^{\lfloor t/3\rfloor}$, a summable bound.
In particular $t\delta_t\to0$.

## 4. The joint limit

Set $C=\min(B,2^t)$. A shell $(2^{k-1},2^k]$ with $k\ge1$
can contribute to $M(t,C)$ only for $k\le t$. In that case its
contribution, even if the shell is only partly included, is at most
$$
  2^{1-k} A_k(2^k)\le2^{1-k} A_k(3\cdot2^k)=6\delta_k.
$$
Here we used nesting and then (1) at date $k$. The same bound
holds for the permanent starts in the shell. It proves $L<\infty$.
On every fixed shell the cutoff eventually includes all starts
and their memberships stabilize to those in $E_\infty$. Summing
with the displayed majorant gives $M(t,C)\to L$.

If $B<N$, the subtracted term is at most $\delta_t\ln N$.
If $B\ge N$, (2) puts $M(t,B)-\delta_t\ln B$ within
$\delta_t(6+\ln N)$ of $M(t,C)$. Both errors tend to zero
by section 3, proving (3) without any restriction on the two
rates of growth.

It follows that $M(t,B)\to L$ exactly when $\delta_t\ln B\to0$.
If $t=o(\ln\ln B)$, then $\delta_t\ln B\ge(\ln B)/(3\cdot2^t)$
tends to infinity. For $t=3n$ and $B=8^{n+\lfloor(15/14)^n\rfloor}$,
the correction is at most $2\rho^n(n+(15/14)^n)\ln8$, which
tends to zero since $\sqrt3<26/15$ gives $\rho<14/15$.

Finally $1$ and $2$ interchange under $T$. Every $x>2$ reaching
one therefore meets one of those two starts at equal time. If
some start misses one, the least such start is above two and
cannot meet any smaller start at equal time, since all smaller
starts reach the cycle. Its reciprocal contributes to $L$.
This proves the equivalence.
