---
name: theory/models_computation/tao_power_rate/L13883_synchronized_meetings_on_one_progression/_proof
desc: |
  Represent every odd unit after three odd returns. Strip these
  returns from a successful pair and iterate the resulting gain
  at equal odd depth against the uniform meeting bound.
tags: []
sources: []
created: 2026-12-15T06:14:39Z
updated: 2026-12-15T06:14:39Z
---

# theory/models_computation/tao_power_rate/L13883_synchronized_meetings_on_one_progression/_proof

[[theory/models_computation/tao_power_rate/L13883_synchronized_meetings_on_one_progression/_index|..]]

***

Use the notation of the [[theory/models_computation/tao_power_rate/L13883_synchronized_meetings_on_one_progression/_index|statement]].

## Odd returns and a uniform bound

For every positive odd $x$, including multiples of three, put
$$
 g(x)=v_2(3x+1),\qquad Sx=(3x+1)/2^{g(x)},\qquad
 H_d(x)=\sum_{i=0}^{d-1}g(S^i x).
$$
Then $S^d x$ is the odd site after $H_d(x)$ shortcuts and $d$ odd
departures. Call $d$ the odd depth. Each image of $S$ is an odd unit,
meaning a positive odd integer prime to three. Multiplication gives
$$
 P_d(x)=\prod_{i=0}^{d-1}\left(1+\frac1{3S^i x}\right)
       =\frac{2^{H_d(x)}S^d x}{3^d x}.
 \tag{2}
$$
At depth zero the sum is zero and the product is one.

We use the [[theory/models_computation/tao_power_rate/L13876_uniform_odd_meetings/_index|uniform odd meeting theorem]]
only at lag zero. Fix a positive odd $v$. There is a depth $D=D(v)$
such that for every positive odd $w$ and $d\ge0$,
$$
 S^d w=S^d v,\quad P_d(w)/P_d(v)\ge1
 \quad\Longrightarrow\quad S^D w=S^D v.
$$
Indeed the theorem permits cutoff one since
$\lim_i 1/P_i(v)\le1/P_1(v)<1$. At two common depths the ratios are
equal because the factors after the earlier meeting cancel. This
applies whether $D$ is smaller or larger than $d$. Hence
$$
 \frac{P_d(w)}{P_d(v)}=\frac{P_D(w)}{P_D(v)}
 \le (4/3)^D.
 \tag{3}
$$
The bound includes repeated paths and depends only on the fixed $v$.

## The first seven shortcuts

Write $u_k=11+18k$ and $p_k=3u_k+1=34+54k$. Direct multiplication gives
$$
 3z_k+1=8(29+48k),\qquad 3(29+48k)+1=8u_k.
$$
The first two gaps are both three. At time seven from $z_k$ and
time one from $p_k$ the common state is $p_k/2$. The respective odd
counts are three and zero. Thus for every $t\ge1$,
$$
 T^{t+6}z_k=T^t p_k,\qquad J_{t+6}(z_k)=J_t(p_k)+3.
 \tag{4}
$$
The partner $p_k$ satisfies $z_k-2p_k=9+20k>0$.

In fact $p_k$ meets $z_k$ synchronously at time $t$ exactly when
$T^t z_k\in\{1,2\}$. Both conditions fail at time zero. At positive
times (4) says that the state $T^t z_k$ must return to itself in six
steps with three odd departures. The two states $1,2$ do so. If the
six steps avoid one, every odd departure is at least three. Multiplying
the six shortcuts would give
$$
 1\le \frac{3^3}{2^6}(10/9)^3<1,
$$
which is impossible. A returning path that visits one lies on the
cycle of one. This proves the assertion and gives $1\Rightarrow2$.
Clearly $2\Rightarrow3$, and $3\Rightarrow4$ since $f(k)>k$.

## Transport and coverage

The identities
$$
 p_{f(k)}=2^{18}p_k,\qquad 27z_k=64p_k-97
$$
give $z_{f(k)}>2^{18}z_k$. Given (1), continue both paths to any
common time $t'\ge\max(t,7)$. At time seven the new start
$z_{f(k)}$ has state $2^{18}(p_k/2)$ and odd count three. Eighteen
halvings restore the old state at time seven with no change of count.
The new partner $2^{18}m$ first takes eighteen halvings to $m$.
Thus the new pair meets synchronously at $t'+18$ and satisfies the
size bound. This proves transport.

Also $S^3 z_k$ is the odd part of $p_k$, so
$S^3 z_{f^j(k)}=S^3 z_k$ for every $j\ge0$. Every odd unit $q$ occurs
in this way. Indeed two has order eighteen modulo $27$ since
$2^9\equiv-1$ and $2^6\not\equiv1\pmod{27}$. Choose $1\le h\le18$
with $2^h q\equiv7\pmod{27}$. This positive even integer is
$34\bmod54$, hence equals $p_k$ for some $k\ge0$. Under statement 4
we can therefore choose a successful $k$ with $S^3 z_k=q$ for each
odd unit $q$.

## A strict gain at equal odd depth

Suppose statement 4 holds and some positive integer misses one.
Removing initial halvings and taking one odd return gives an odd unit
missing one. Fix any such unit $q$ and choose a successful $k$ with
$S^3 z_k=q$. Write $z=z_k$ and $m=2^a y$ in (1), with $y$ odd.
The paths from $z$ and $m$ both miss one. Indeed they meet and
$\{1,2\}$ is closed, while a visit to one from $z$ would also force
a visit from $q$.

Continue the synchronized pair until it is at a common odd site
with a common odd count $d\ge3$. This is possible because any
positive state has an odd site at a finite later time. At that time
the initial $a$ halvings of $m$ have finished. Thus
$$
 S^d y=S^d z,\qquad a+H_d(y)=H_d(z).
$$
Equation (2) now gives
$$
 \frac{P_d(y)}{P_d(z)}=\frac{z}{2^a y}=\frac{z}{m}>2.
$$
Set $q'=S^3 y$ and $n=d-3$. Then $q'$ is again an odd unit missing
one, even when $3\mid y$. The first three odd departures from $y$
are all at least three. Consequently
$$
 S^n q'=S^n q,\qquad
 \frac{P_n(q')}{P_n(q)}
 =\frac{P_d(y)}{P_d(z)}\frac{P_3(z)}{P_3(y)}>2(9/10)^3
 =\frac{729}{500}.
 \tag{5}
$$
In particular $n$ cannot be zero. Only equality of odd depth is
needed after this step. The two remaining shortcut times may differ.

## Combining different depths

Start with one fixed missed odd unit $q_0$. For any $r\ge1$ apply
(5) successively to obtain $q_1,\ldots,q_r$ with comparison depths
$n_1,\ldots,n_r$. Put $N=\max_{1\le i\le r} n_i$. Each adjacent
pair agrees at depth $N$, and each ratio is unchanged by extension
from $n_i$ to $N$. Thus $S^N q_r=S^N q_0$ and
$$
 \frac{P_N(q_r)}{P_N(q_0)}
 =\prod_{i=1}^{r}\frac{P_N(q_i)}{P_N(q_{i-1})}>(729/500)^r.
$$
But (3) bounds the left side by $(4/3)^{D(q_0)}$ independently of
$r$ and $N$. Taking $r$ large gives a contradiction. This proves
$4\Rightarrow1$.

## A residue class consequence

For any fixed $b\ge0$ and any one fixed residue modulo $3^b$, it
also suffices that every sufficiently large index in that residue
be successful. Indeed
$$
 17+27f^j(k)=2^{18j}(17+27k).
$$
We have $v_3(2^{18}-1)=3$. For $x>1$ congruent to one modulo three,
$v_3(x^2+x+1)=1$, so cubing $x$ increases $v_3(x-1)$ by one.
Thus $2^{18}$ has order $3^b$ modulo $3^{b+3}$. Its powers exhaust
the residues congruent to one modulo $27$.
Multiplication by $17+27k$ therefore gives all residues congruent
to $17$ modulo $27$ at this modulus. Each forward sequence visits
each index class modulo $3^b$ infinitely often, giving statement 4.
