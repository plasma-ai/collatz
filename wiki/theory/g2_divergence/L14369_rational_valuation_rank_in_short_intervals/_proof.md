---
name: theory/g2_divergence/L14369_rational_valuation_rank_in_short_intervals/_proof
desc: |
  Recover power sums from equal products by reduction modulo
  a power of two or by a real logarithm. Interpolation at the
  next few dates separates multiplicities. Count products using
  a basis of prime valuation rows.
tags: []
sources: []
created: 2026-12-23T00:35:24Z
updated: 2026-12-23T00:36:49Z
---

# theory/g2_divergence/L14369_rational_valuation_rank_in_short_intervals/_proof

***

Use the notation of
[[theory/g2_divergence/L14369_rational_valuation_rank_in_short_intervals/_index|L14369]].
We prove both estimates directly. Each list gives integers that,
after multiplication by powers of two and three, differ from a
common integer by controlled offsets. We first show that products
of the scaled integers determine many independent choices of
multiplicity when their total degree is given.

## 1. Separating multiplicities by power sums

Let $a_0,\ldots,a_{m-1}$ be integers with $|a_i|\le A$, $A\ge1$.
Suppose there are strictly increasing nonnegative integers $s_i$
such that
$$
                   v_2(a_j-a_i)=s_i\qquad(i<j).                 \tag{3}
$$
In particular the offsets are distinct. Take positive integers
$L,U$ with $U<2^{L(L+1)/2}$. For two vectors $v,w$ in
$\{0,\ldots,U\}^m$ put $u=v-w$. Suppose
$$
                   \sum_i u_i a_i^k=0\qquad(0\le k\le L),       \tag{4}
$$
where $k=0$ means $\sum_i u_i=0$.

If $u\ne0$, take the first $i$ with $u_i\ne0$. Set
$t=\min(L,m-1-i)$ and
$$
                    P(z)=\prod_{j=i+1}^{i+t}(z-a_j).
$$
Equation (4) gives $\sum_j u_jP(a_j)=0$. If $t<L$, only
$u_iP(a_i)$ survives, which is impossible. If $t=L$, then
$v_2(P(a_i))=Ls_i$, whereas for $j>i+L$ we have
$$
              v_2(P(a_j))=\sum_{k=1}^L s_{i+k}
                       \ge Ls_i+L(L+1)/2.
$$
Thus $2^{L(L+1)/2}$ divides $u_i$, contradicting
$0<|u_i|\le U$. This proves $v=w$.

## 2. Two ways to recover the power sums

Compare products $\prod_i Z_i^{v_i}=\prod_i Z_i^{w_i}$ of nonzero
integers with a common total degree $d=\sum_i v_i=\sum_i w_i$.
This supplies (4) at degree zero. We give two conditions under
which it also supplies the remaining degrees.

**Reduction modulo an integer.** Let $Z_i=B-Qa_i$ with $B,Q$
integers, $Q>1$, $\gcd(B,Q)=1$ and
$$
                         2((d+1)A)^L<Q.                        \tag{5}
$$
No signs are prescribed. Let $c_k(v)$ be the coefficient of $z^k$
in $F_v(z)=\prod_i(1-a_i z)^{v_i}$, and similarly for $w$.
Product equality gives
$$
               \sum_{k=0}^d B^{d-k}Q^k(c_k(v)-c_k(w))=0.
$$
The constant coefficients agree. If all coefficients of smaller
index agree, divide by $Q^k$ and reduce modulo $Q$. Since $B$ is
a unit modulo $Q$, the difference at $k$ is divisible by $Q$.
For $1\le k\le\min(d,L)$ its magnitude is at most
$2\binom{d}{k}A^k\le 2((d+1)A)^L<Q$. Thus the coefficients
agree through $L$, with those above $d$ zero. In formal series
$$
               -z\frac{F'_v(z)}{F_v(z)}
               =\sum_{k\ge1}\left(\sum_i v_i a_i^k\right)z^k.
$$
The constant term of $F_v$ is one, so equality through $L$
passes to this series, giving (4).

**Real logarithms.** Let $Z_i=B+a_i$ with $B\ge2A$ and
$$
                         2LmU A^{L+1}<B.                       \tag{6}
$$
The factors are positive. Taking natural logarithms and using
equal degrees gives $\sum_i u_i\ln(1+a_i/B)=0$. Suppose $k\le L$
is the first positive degree at which (4) fails. For $|z|\le1/2$
the tail of the logarithm series after degree $k$ has absolute
value at most $2|z|^{k+1}$ by a geometric sum. The lower terms
cancel, so multiplying by $kB^k$ gives
$$
               1\le\left|\sum_i u_i a_i^k\right|
                 \le \frac{2kmU A^{k+1}}B<1.
$$
The first inequality uses integrality. This proves (4) also in
this case.

## 3. Counting by independent prime rows

For either $D=N$ or $D=H$ take
$$
 L=\lceil3\sqrt{\log D}\rceil,\qquad U=\lfloor D^2\rfloor,\qquad
 n=\left\lfloor\frac{D}{1000L}\right\rfloor .
$$
Then $U<2^{L(L+1)/2}$ and $n\asymp w(D)$ for large $D$.
We will find $m\gg D/L$ entries with $m\le n$. The offsets of
their scaled values $Z_i$ will satisfy (3). One of the two tests
above will apply for every $d\le mU$, with $\log |Z_i|\le CD$
for an absolute constant $C$.

Multiplying an entry by powers of two and three preserves its
valuation column at primes $p>3$. Choose $r$ prime rows forming
a rational basis of the row space on these $m$ entries. For each
multiplicity vector $v$, record the total degree, the sign of
$\prod_i Z_i^{v_i}$, its valuations at two and three, and its
valuations on the $r$ chosen rows. Each remaining prime row is
a rational combination of the chosen rows, so its dot product
with $v$ follows from the record. Unique factorization now gives
the signed product. Sections 1 and 2 recover $v$ from this
product and the degree.

Each recorded valuation is an integer from zero to $CmUD$, so
$$
              (U+1)^m\le 2(1+mU)(1+CmUD)^{r+2}.
$$
Here $\log(U+1)\ge2\log D$, $\log(1+mU)=O(\log D)$ and
$\log(1+CmUD)\le4\log D+O(1)$. It follows that
$$
                     r\ge(1/2-o(1))m-O(1)\gg w(D).
$$
Each deleted row lowers rank by at most one. After any $o(w(D))$
deletions the remaining rank $r'$ still satisfies $r'\gg w(D)$.
There are at least $r'$ distinct remaining primes. Their product
is at least $r'!$, whose last half of factors alone give
$\log R\gg r'\log r'\gg D\sqrt{\log D}$. Both lower bounds
pass to any larger list containing these entries.

## 4. One fixed odd start missing one

Use $D=N$. Since each $x_i\ge3$, iteration gives
$$
 2^{h_i}x_i=x\prod_{j<i}(3+1/x_j)\le x(10/3)^i,\qquad
 h_N\le\log x+N\log(10/3).
$$
At least $2N-h_N$ of the first $N$ gaps equal one, since every
other gap costs at least two. Now $(10/3)^4<2^7$, so removing
indices $i<N/8$ leaves at least $N/8-\log x-1$ such gaps.
For large $N$ depending on $x$ this is $\gg N$ and $h_N<2N$.
Partition $[0,h_N)$ into $O(L)$ intervals of at most $n$
consecutive shortcut dates. One interval contains $m\gg N/L$
dates $h_i$ with $N/8\le i<N$ and $g_i=1$.

Use the original indices of these dates in increasing order,
with first and last indices $a,b$. Every $E_i$ is odd. Put
$$
 Q=2^{h_a},\qquad B=3^{b-a}E_a,\qquad
 Z_i=3^{b-i}E_i=B-Qa_i.
$$
The recurrence
$$
             E_{j+1}=3E_j+(4-2^{g_j})2^{h_j}
$$
follows by substituting the odd return equation. Hence
$$
              a_i=\sum_{j=a}^{i-1}
                   3^{b-j-1}(2^{g_j}-4)2^{h_j-h_a}.
$$
This sum includes **all** intervening gaps. It is integral
and $|a_i|\le n3^n2^{n+1}\le 2^{4n}=A$ for large $n$, since
$b-a\le h_b-h_a<n$ and $h_{j+1}\le h_b$ in the sum.

For a selected $i$, $g_i=1$ gives $x_i\equiv3\bmod4$. Thus
$$
          Z_i+3^b x=3^{b-i}2^{h_i}(x_i-1)
$$
has valuation $h_i+1$ at two. At a later selected $j$ the
corresponding expression is divisible by $2^{h_i+2}$. Subtract
and divide by $Q$ to get (3) with $s_i=h_i+1-h_a$.

Here $B$ is odd and $h_a\ge a\ge N/8$. For $d\le mU$,
$$
 \log\big(2((d+1)A)^L\big)
 \le 1+4nL+O(L\log N)\le 1+4N/1000+o(N)<N/8.
$$
This verifies (5). Also $|Z_i|\le 2\cdot3^n x(10/3)^N$,
so the required absolute bit bound holds once $N\ge\log x$.
Section 3 proves (1) for the selected corrections.

## 5. Odd inputs before a large endpoint

Use $D=H=\log M$ and $W=\lfloor w(H)\rfloor$ as on the card.
Each ratio $T(y)/y$ lies in $[1/2,2]$, with value $1/2$
on even inputs. If $m_0$ inputs in the $W$ steps are odd,
$$
                         1\le M/y\le2^{2m_0-W}.
$$
Thus $m_0\ge W/2$. Partition the $W$ steps into
$\lceil W/n\rceil=O(1)$ consecutive blocks of at most $n$
steps. One contains $m\gg H/L$ odd inputs. Write $X$ for its
initial value. The remaining distance to $M$ is at most $W$
steps, so
$$
                         H-W\le\log X\le H+W.
$$
In particular the proof does not need $X\le M$.

Number the odd inputs of this block $y_0,\ldots,y_{m-1}$ at
local shortcut dates $0\le t_0<\cdots<t_{m-1}<n$, counting
initial halvings. Each odd departure at $t_j$ adds $2^{t_j}$
to the numerator after clearing the current power of two.
Each later odd departure multiplies that contribution by three.
Thus
$$
 Z_i=3^{m-i}2^{t_i}y_i=B+a_i,\qquad
 B=3^m X,\qquad a_i=\sum_{j<i}3^{m-j-1}2^{t_j}.
$$
For $i<j$ the first term of $a_j-a_i$ is the unique term of
least valuation at two, giving (3) with $s_i=t_i$. The offsets
lie in $[0,3^m2^n]$, so take $A=2^{3n}$. For large $H$,
$$
 \log\big(2LmU A^{L+1}\big)
 \le 3n(L+1)+O(\log H)
 \le 3H/1000+o(H)<H-W\le\log B .
$$
This gives (6) and $B\ge2A$. As $\log B\le H+W+m\log 3$,
each $Z_i$ has $O(H)$ bits. Section 3 applies, proving (1)
for the whole list of odd inputs.

At a cycle maximum take the preceding $W$ steps along the cycle,
using earlier laps if necessary. At a record $M$ reached after
$t$ steps from a fixed start $y_*$, we have $t\ge H-\log y_*$
by the factor-two bound. This exceeds $W$ at sufficiently high
records, and the start of the last $W$ steps is at most $M$.
