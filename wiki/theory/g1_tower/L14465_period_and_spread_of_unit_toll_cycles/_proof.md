---
name: theory/g1_tower/L14465_period_and_spread_of_unit_toll_cycles/_proof
desc: |
  Shorten the last exponent at the binary length of the
  starting bank. Count these words by their partial sums
  and use the spacing of run starts for five depth bounds.
tags: []
sources: []
created: 2026-12-23T04:42:44Z
updated: 2026-12-23T04:42:44Z
---

# theory/g1_tower/L14465_period_and_spread_of_unit_toll_cycles/_proof

***

The [statement](_index.md) uses L328 for the separation of
the total clock and L10772 for the upper bound on the period
in terms of the drop count. The word count is elementary.

## 1. A different cut for each bank

Write $Q=3^d$, $D=\log_2 Q$, $A=2^h$, $M=\min_i m_i$,
$X=\max_i m_i$ and $R=X/M$. The displayed relation on the
card forces every bank to be odd by reduction modulo two,
and prime to three by reduction modulo three. The successor
is unique since $K_i=v_2(Qm_i+1)$. Thus on a least period
$t$ the banks are distinct. We extend the sequence periodically.

Start at a bank $m_i$ and write $N_j$ for the sum of the next
$j$ exponents, with $N_0=0$. At the first $r$ with $N_r\ge b$,
keep the first $r-1$ exponents and replace the last by
$b-N_{r-1}$. The resulting positive tuple determines the
congruence
$$
 Q^r m_i+\sum_{j=0}^{r-1}Q^{r-1-j}2^{N_j}
 = 2^{N_r}m_{i+r}\equiv0\pmod{2^b}.
 \tag{1}
$$
Here $N_r$ on the right is the original clock. All partial
sums on the left survive the shortening. Since $Q$ is odd
this gives one residue for the start.

Choose $b=\lfloor\log_2 m_i\rfloor+1$. The tuple now gives
both $b$ and the exact start since $0<m_i<2^b$. Its length
is bounded by the maximum bank alone. Indeed for $j\ge1$,
$$
 2^{N_j}m_{i+j}>Q^j m_i.
$$
If $j=r-1\ge1$, then $2^{N_j}\le2^{b-1}\le m_i$, so
$Q^j<X$. With $B=\lfloor\log_2 X\rfloor+1$ and
$n=\lceil B/D\rceil$, this gives $r\le n$ even when $r=1$.

For fixed $r$, each of the first $r-1$ entries is at least
$h$ and the last is at least one. Subtracting $h-1$ from
each of the first $r-1$ leaves positive tuples of sum at most
$B-(h-1)(r-1)$. Their partial sums form an $r$-element subset
of the integers from one to that bound. Consequently
$$
 t\le\sum_{r=1}^{n}\binom{B-(h-1)(r-1)}r
 \le\sum_{r=1}^{n}\binom Br
 <D^n(1+1/D)^B\le(eD)^n .
 \tag{2}
$$
We count impossible terms as zero. The strict inequality
weights each term by $D^{n-r}\ge1$ and adds the constant
term in the binomial expansion. The last step uses $B\le nD$.

There is also a fixed cut for $t>1$. Put $L$ equal to the
binary length of $X-M$ and take $b=L$ for all banks. The
diameter is less than $2^L$, so (1) is still injective. Now
$j=r-1$ satisfies $jD<L+\log_2 R$ by the product bound.
The last entry is fixed by the preceding $j$ entries. Thus
$$
 t\le\sum_{j=0}^{\lfloor (L+\log_2 R)/D\rfloor}
       \binom{L-1-(h-1)j}{j}.
$$
Some tuple has $j\ge1$ since otherwise all coincide. For
that start, $Q/R<2^{K_i}\le 2^{L-1}\le X-M$. In (2) the
variable cut removes the extra $\log_2 R$ from the length
estimate. Conversely, writing $\sigma=(L+\log_2 R)/D$,
the fixed cut yields
$$
 t\le\sum_{j=0}^{\lfloor\sigma\rfloor}\binom{L-1}j
 \le D^\sigma(1+1/D)^{L-1}<(eD)^\sigma.
$$

## 2. Period and spread

Let $\alpha=133/10$, $C=360/\ln2$ and $N=\sum_{i<t}K_i$.
The product around the cycle and L328 at $p=N$, $q=dt$ give
$$
 \frac{\ln2}{360(dt)^\alpha}
 <(N-dt\log_2 3)\ln2
 =\sum_{i<t}\ln(1+1/(Qm_i))
 <\frac1Q\sum_{i<t}\frac1{m_i}.
 \tag{3}
$$
Bounding this sum by $t/M$ gives the estimate of L10767,
$$
 \log_2 M<\alpha\log_2 d+(\alpha+1)\log_2 t-D+\log_2 C.
$$
From (2) and $n<B/D+1$,
$$
 \log_2 X>\frac{D}{\log_2(eD)}\log_2 t-D-1.
$$
Subtracting yields
$$
 \log_2 R>
 \left(\frac{D}{\log_2(eD)}-\alpha-1\right)\log_2 t
 -\alpha\log_2 d-\log_2 C-1 .
 \tag{4}
$$
Call the right side $J$. For $t>1$, the fixed cut gives
$D\log_2 t/\log_2(eD)<L+\log_2 R$ and
$L\le1+\log_2 M+\log_2 R$. Using the same bound for
$\log_2 M$ gives $2\log_2 R>J+D$.

The period coefficient is positive for $d\ge76$. Indeed
$x/\log_2(ex)$ increases for $x>1$ and $3^{380}>2^{602}$,
so it suffices to test $x=602/5$. We have $e<11/4$ by the
exponential series (bound the tail starting at $1/4!$ by a
geometric series of ratio $1/5$),
$((11/4)x)^5<2^{42}$ and $x>(143/10)(42/5)$.

All banks are $-Q^{-1}$ modulo $A$, and in each three
successive terms of this progression one is divisible by
three. Thus any subset, in increasing order starting at index
zero, has $m_{(k)}\ge M+A\lfloor3k/2\rfloor$. For $t\ge2$
this gives
$$
 \sum_{i<t}\frac1{m_i}
 \le\frac1M+\frac1{M+A}
 +\frac{2}{3A}\ln\left(1+\frac{3A(t-2)}{2(M+A)}\right).
$$
For $k\ge2$ use $\lfloor3k/2\rfloor\ge1+3(k-1)/2$ and
integrate $1/(M+A+3Au/2)$ from zero to $t-2$.

In particular the sum is $O(1+\ln t)$, also for $t=1$.
Taking logs in (3) gives
$$
 \ln t\ge d\ln3/\alpha-O(\ln d)
$$
as $d$ grows. If $\ln t>d$ this is immediate, and otherwise
$\ln(1+\ln t)=O(\ln d)$. Substitution in (4) therefore gives
$$
 \ln R\ge\frac{(\ln3)^2}{\alpha}\frac{d^2}{\ln(eD)}-O(d).
$$
The constants are independent of $h$ and the cycle.

## 3. The five depth bounds

Set $h=1$ and let $u$ bound the number of drops $K_i>1$.
Passing to the least period cannot increase the count.
Put $P_u(d)=\sum_{j=0}^{u-1}D^j$ and
$H_u=\sum_{k=0}^{u-1}(1+2\lfloor3k/2\rfloor)^{-1}$.
Then
$$
 t<P_u(d)\log_2(1+Cu(dt)^\alpha),\qquad
 3^d-2<CH_u(dt)^\alpha.
 \tag{5}
$$
The first inequality is L10772 with the drop count increased
to $u$. For the second, split the word after each drop.
There is at least one drop since repeated floor steps strictly
increase. Within each run the bank grows by at least $Q/2$
until the final departure. Thus the sum of reciprocals in
(3) is at most $Q/(Q-2)$ times the sum over run starts.
These starts are distinct, so the latter sum is at most
$H_u$. We use this improvement only in the second inequality.

Use the rational bounds $\ell=693/1000<\ln2$ and
$\theta_+=317/200>\log_2 3$. For the first take the
terms $j=1,3,5$ in $\sum_{j\ge1,\ j\text{ odd}}2/(j3^j)$.
For the second use $3^{200}<2^{317}$. For each row set
$$
 G=\sum_{j=0}^{u-1}(d_0\theta_+)^j,\qquad
 T_0=\lfloor GY\rfloor+1,\qquad \beta=\alpha(u+1).
$$

| $u$ | $d_0$ | $Y$ |
| --- | --- | --- |
| 2 | 212 | 337 |
| 3 | 299 | 475 |
| 5 | 483 | 768 |
| 10 | 980 | 1555 |
| 32 | 3438 | 5453 |

The [integer checks](evidence/_index.md) verify
$$
 (2^Y-1)^{10}>(360u/\ell)^{10}(d_0T_0)^{133},\qquad
 (3^{d_0}-2)^{10}>(360H_u/\ell)^{10}(d_0T_0)^{133},
 \qquad Y\ell>\beta,\quad d_0>\beta.
 \tag{6}
$$

For $d\ge d_0$ take $v=d/d_0$ and $T=T_0v^u$.
At $t=T$ the right side of the first inequality of (5)
is less than
$$
 Gv^{u-1}(Y+\beta\log_2 v)\le GYv^u<T.
$$
Indeed $(Y+\beta\log_2 v)/v$ decreases by (6).
Also $f(t)=\log_2(1+Cu(dt)^\alpha)$ satisfies
$tf'(t)<\alpha/\ln2<f(t)$ for $t\ge1$ here since $d\ge4$.
Hence $f(t)/t$ decreases, forcing $t<T$.

At $t=T$ the right side of the second inequality of (5)
grows by $(1+1/d)^\beta<e<3$ at each integer increment
of $d$. The left side grows by a factor greater than three.
By (6) the inequality fails already at $d_0$ with $t=T_0$.
It therefore fails at every later depth for all $t<T$.
