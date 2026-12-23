---
name: theory/g2_divergence/div/L14343_odd_pairs_with_large_rational_heights/_proof
desc: |
  Keep the signed changes in binary height between small rational
  representatives. Bound the total endpoint heights on the
  intervening intervals and count the odd pairs lost at each end.
tags: []
sources: []
created: 2026-12-23T00:45:54Z
updated: 2026-12-23T00:45:54Z
---

# theory/g2_divergence/div/L14343_odd_pairs_with_large_rational_heights/_proof

***

Use the notation and hypotheses of [[theory/g2_divergence/div/L14343_odd_pairs_with_large_rational_heights/_index|L14343]].
The only Diophantine input is the finite-place rational Subspace
Theorem. Write $\log=\log_2$.

## 1. Changes in height

Let $s(i,j)$ count odd departures on $[i,j)$ and put
$$
 S(i,j)=Ls(i,j)-(j-i),\qquad
 B(i,j)=\max_{i\le r\le j} S(r,j).
$$
The empty suffix gives $B(i,j)\ge0$. The exact product gives
$$
 m_j-m_i=S(i,j)+R(i,j)+O(1),\qquad
 R(i,j)=\sum_{\substack{i\le a<j\\ x_a\ {\rm odd}}}
                 \log(1+1/(3x_a)).
$$
For fixed $A$, the terms at $x_a\le A$ total $o(N)$ by (1)
of the card, and the others sum to at most $N\log(1+1/(3A))$.
Sending $A$ to infinity gives $R(0,N)=o(N)$. Also
$$
 x_j\ge 2^{i-j}x_i,\qquad x_j+1\le(3/2)^{j-i}(x_i+1),
$$
so $-(j-i)\le m_j-m_i\le b(j-i)+1$ and a single step
changes $m_i$ by at most one.

Let $P$ count starts of $11$ in the $N$ departure bits,
with both bits inside. Summing the two bits minus one over
adjacent positions gives
$$
 P\ge 2s(0,N)-N-O(1)\ge pN+2m_N/L-o(N).                \tag{1}
$$
On any interval with $a$ ones, $e$ zeros and $c$ internal
starts of $11$, the number of runs of ones is $a-c\le e+1$.
Hence $ba-e\le bc+b$. Applying this to a maximizing suffix
bounds $B(i,j)$ by $b$ times the number of internal pair starts
in $[i,j)$ plus $b$.

## 2. A comparison between small representatives

Retain the dates $i<N$ with $H_i\le2^{m_i/4}$ and $m_i\ge m_*$
for a fixed sufficiently large integer $m_*$. At each one
choose a minimizing pair $(a_i,q_i)$. Put
$$
 e_i=q_ix_i-a_i,\quad w_i=v_2(e_i),\quad
 z_i=\log(e_i/q_i),\quad h_i=L v_3(e_i/q_i),\qquad
 G_i=i+(z_i+w_i-h_i)/2.
$$
Here $e_i>0$, $z_i=m_i+O(1)$ and $m_i\le w_i\le5m_i/4+O(1)$.
The integer $e_i/2^{w_i}$ is at most $2^{m_i/4+O(1)}$.
Bounding the ternary valuation of this integer from above
and that of $q_i$ separately gives
$-m_i/4\le h_i\le m_i/4+O(1)$. Thus
$$
 i+7m_i/8-O(1)\le G_i\le i+5m_i/4+O(1).               \tag{2}
$$

For consecutive retained dates $i<j$ write
$d=j-i$, $s=s(i,j)$, $u=m_j-m_i$, $M=m_i+m_j$ and $B=B(i,j)$.
Iteration gives
$$
 2^d x_j=3^s x_i+A,\qquad
 A=\sum_{\substack{i\le a<j\\x_a\ {\rm odd}}}
       2^{a-i}3^{s(a+1,j)}.
$$
Define
$$
 U=3^s q_j e_i,\qquad V=2^d q_i e_j,\qquad
 D=U-V=2^d q_i a_j-q_j(3^s a_i+Aq_i).
$$
If $D=0$ then $e_j/q_j=3^s2^{-d}e_i/q_i$. The changes
in $z,w,h$ are $Ls-d,-d,Ls$ since the denominators are odd.
In particular $G_j=G_i$.

Suppose $D\ne0$. Both $U$ and $V$ are divisible by $2^{m_i}$
since $d+m_j\ge m_i$. Each summand in $A$ equals
$2^{d-1+S(a+1,j)}$, and $3^s\le2^{d+B}$. Therefore
$$
 m_i\le\log|D|\le d+B+M/4+O(\log(d+1)),
 \qquad M\le4d+4B+2u+O(\log(d+1)).                    \tag{3}
$$
As $B\le bd$ and $u\le bd+1$, both endpoint heights are
$O(d)$ and $U,V\le2^{O(d)}$.

Take the forms $U,U-V$ at infinity and $U,V$ at two and
three. The [[../library/corvaja_zannier_2005_continued_fractions_power_sums/subspace_theorem|finite-place rational Subspace Theorem]]
gives, with $|p|_p=p^{-1}$,
$$
 \Pi=U|D|\,|UV|_2\,|UV|_3,\qquad
 -\log\Pi\le\epsilon d+O_\epsilon(1)                  \tag{4}
$$
for every $\epsilon>0$, uniformly in these gaps. Indeed
$\Pi\le2^{-\epsilon d}$ implies a negative power bound in
$\max(U,V)$ by (3). The forms are independent at each place,
so such vectors lie on finitely many rational lines. On any
line used here the primitive generator has positive product.
Scaling it by an integer $a\ne0$ multiplies that product by
$(|a|\,|a|_2\,|a|_3)^2\ge1$.

The identities $v_2(UV)=w_i+d+w_j$ and
$v_3(UV)=s+v_3(q_iq_je_ie_j)$ give
$$
 2^{2(G_j-G_i)}
 =\frac{|D|V}{2^{2w_i}\Pi}\,3^{-2(v_3(q_i)+v_3(e_j))}.
$$
Use (3), (4) and $\log V\le d+m_j+M/4+O(1)$.
The two $M/4$ terms together with $m_j-2m_i$ give $3u/2$.
Keeping this sign yields
$$
 2(G_j-G_i)\le 2d+B+3u/2+\epsilon d+O_\epsilon(1),     \tag{5}
$$
after absorbing the logarithmic error with a smaller initial
tolerance.

## 3. Sum over the gaps

Let $\mathcal I$ consist of the gaps with $D\ne0$. For each
fixed $d_0$, those of length at most $d_0$ begin at bounded
states by (3). They number $o(N)$ by hypothesis, even if a
gap recurs. There are at most $N/d_0$ longer gaps. Thus
$|\mathcal I|=o(N)$, and the summed errors in (3) and (5)
are $o(N)$ by first fixing $\epsilon$ and then sending it to
zero.

Suppose the first and last retained dates are $f,t$, possibly
equal. Let $Z,O$ be the total length and odd count on the gaps
with $D=0$. These gaps form at most $|\mathcal I|+1$ maximal
strings. On each string telescope the floor changes before
using Section 1. The resulting error is bounded per string
apart from the real corrections, which sum to $o(N)$. Hence
$$
 \sum_{\mathcal I}u=m_t-m_f+Z-LO+o(N).
$$
The potential is constant on the omitted gaps. By (2) and (5),
$$
 2(t-f)+7m_t/4-5m_f/2
 \le 2(t-f-Z)+\sum_{\mathcal I}B
      +3(m_t-m_f+Z-LO)/2+o(N).
$$
The initial term left on the right is exactly $m_f$, giving
$$
 Z/2+3LO/2+m_t/4\le\sum_{\mathcal I}B+m_f+o(N).
$$

Adjoin the nonempty outer intervals $[0,f)$ and $[t,N)$ to
$\mathcal I$ to form $\mathcal D$. Let $K$ count starts among
the $P$ whose first date lies in $\mathcal D$, including left
endpoints. Since $m_f\le B(0,f)+o(N)$ and
$m_N\le m_t+B(t,N)+o(N)$, the run count of Section 1 gives
$$
 Z+3LO+m_N/2\le2bK+o(N),\qquad Z,O\ge P-K.             \tag{6}
$$
Indeed each omitted pair starts with one of the $O$ odd
departures. Using (1) in (6) yields
$$
 K\ge gN+g' m_N-o(N),\qquad
 g'=\frac{2(1+3L)/L+1/2}{5L-1}>1.                    \tag{7}
$$

For each interval in $\mathcal D$ use $M,u$ as in Section 2.
Sum (3) on $\mathcal I$, of total length $t-f-Z$, and add
at most $m_0+m_f+m_t+m_N$ for the outer intervals. This gives
$$
 \begin{aligned}
 \sum_{\mathcal D}M
 &\le 4(t-f)+4bK+3m_t-m_f+m_0+m_N-2Z-2LO+o(N)\\
 &\le 4N+4bK+4m_N-2Z-2LO+o(N),\\
 \sum_{\mathcal D}u&=m_N+Z-LO+o(N).
 \end{aligned}                                        \tag{8}
$$
Here $m_t\le m_N+N-t$ and $m_0=o(N)$. If there are no
retained dates take $\mathcal D=\{[0,N)\}$, $K=P$, $Z=O=0$.
Then $m_N\le bK+o(N)$ by Section 1, so (6) through (8)
still hold.

## 4. Losses at the two ends

From the $K$ pairs discard any whose neighborhood touches
or crosses an endpoint of its interval. Also discard those
whose neighborhood contains a date $a$ with $m_a<m_*$. For
every radius under consideration $r(m)\le m/20+C$ for some
fixed $C$. If $a$ affects a center $k$, then
$$
 |k-a|\le m_k/20+C\le(m_*+|k-a|)/20+C.
$$
Thus each low date costs only a bounded number of centers,
in total $o(N)$. The survivors have no retained date in their
neighborhood, so they qualify.

For $r(m)=o(m)$ write $r(m)\le\epsilon m+C_\epsilon$ with
$0<\epsilon<1/2$. A center at distance $v$ from an endpoint
of height $m$ can be lost there only if
$v\le\epsilon(m+v)+C_\epsilon$. Both ends cost at most
$\epsilon M/(1-\epsilon)+O_\epsilon(1)$ per interval.
By (8) we have $\sum M=O(N)$, and $|\mathcal D|=o(N)$.
Letting $\epsilon$ tend to zero gives (2) of the card by (7).

Now take $r(m)=\lfloor\delta m\rfloor$. For a left loss
in $[i,j)$ the distance $v=k-i$ satisfies
$v\le\delta m_k\le\delta(m_i+bv+1)$. There are at most
$\delta m_i/(1-b\delta)+O(1)$ such starts. For the earliest
right loss $k$, if any, set $v=j-k$, $a=s(k,j)$. We have
$$
 a\le v\le\delta m_k\le\delta(m_j+v-La+1).
$$
Therefore $(1+b\delta)a\le(1-\delta)v+\delta La
\le\delta(m_j+1)$. Each lost right pair uses a distinct odd
departure in $[k,j)$, including when its second bit is at $j$.

Put $\eta=\delta/(1-b^2\delta^2)$ and
$B_\delta=2+2L-b^2\delta$. The two ends together cost at most
$\eta(M-b\delta u)+O(1)$. By (8) this gives
$$
 \begin{aligned}
 K-J_r
 &\le\eta\big(4N+4bK+(4-b\delta)m_N
          -(2+b\delta)Z-(2-b\delta)LO\big)+o(N)\\
 &\le\eta\big(4N+4bK+(4-b\delta)m_N
          -B_\delta(P-K)\big)+o(N).
 \end{aligned}
$$
In the lower bound for $J_r$ the coefficient of $K$ is
$1-(4b+B_\delta)\eta>0.62$. After (7) and (1) the coefficient
of $m_N$ is at least $0.62g'-4\eta>0$. This proves (3) of
the card.

## 5. Constants

For $u=1/5,1/3$, bound $\ln((1+u)/(1-u))$ by
$2\sum_{a=0}^{11}u^{2a+1}/(2a+1)$ with a positive remainder
at most $2u^{25}/(25(1-u^2))$. Taking one plus the ratio
gives $1.5849625007<L<1.5849625008$. Substitution gives
$p>0.26185950$, $0.21761917<g<0.21761918$ and $g'>1$.
Throughout the range $4b+B_\delta<7.51$ and $\eta<0.05005$.
At $\delta=1/40$ use $\eta<0.02500535$, $B_\delta>5.16137$.
At $\delta=1/20$ use $\eta<0.05004281$, $B_\delta>5.15281$.
Inserting these bounds in (3) of the card gives the two strict
decimal inequalities.
