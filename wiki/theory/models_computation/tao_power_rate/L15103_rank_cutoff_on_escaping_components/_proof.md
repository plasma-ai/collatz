---
name: theory/models_computation/tao_power_rate/L15103_rank_cutoff_on_escaping_components/_proof
desc: |
  Count the large cut sites once across all depths or
  in short translated intervals at each depth. Balance the
  two estimates using the sum of the scores.
tags: []
sources: []
created: 2026-12-24T22:27:53Z
updated: 2026-12-25T05:17:57Z
---

# theory/models_computation/tao_power_rate/L15103_rank_cutoff_on_escaping_components/_proof

[[theory/models_computation/tao_power_rate/L15103_rank_cutoff_on_escaping_components/_index|..]]

***

Use the notation and hypotheses of the
[[theory/models_computation/tao_power_rate/L15103_rank_cutoff_on_escaping_components/_index|finite assertion]].
Constants may depend on $M$. Logs are binary. Let
$T(2v)=v$, $T(2v+1)=3v+2$ and let $J_b$ count the odd
departures in the first $b$ shortcut steps.

## 1. The image bound needed on translated intervals

For some $0<a<s$ and integer $K\ge1$, for every sufficiently
large integer $l$ and every interval $I$ of $2^l$ consecutive
integers,
$$
                         |T^{Kl} I|\le 2^{al}.                  \tag{1}
$$
This follows by projecting the joint counts of
[[theory/g2_divergence/L15072_translated_images_with_two_orders/_index|L15072]]
onto the endpoint. The estimate applies both on intervals
starting at one and on intervals of arbitrary origin. We use
its strict slack to absorb a small power of the interval length
and logarithmic factors in §3.

## 2. Scores at a single terminal

Use $y=S^n x$ and the construction in
[[theory/models_computation/tao_power_rate/L15102_localization_of_signed_odd_arrivals/_proof|L15102, §§1 to 3]].
For clarity, $\bar G_t$ consists of odd $z$ such that
$2^{b/16}T^b z\ge z$ up to and including the date of $S^t z$.
Write $G_t$ for its units, meaning the starts prime to three.
For $0\le j\le n$ put
$$
 \begin{aligned}
 F_j&=\sum_{z\in G_j,\ S^jz=y}1/z,\qquad
 \Delta_0=\sum_{Su=y}1/u,\qquad
 \Delta_j=B_j(y;\infty)\quad(j>0),\\
 P_j&=\sum_{i=0}^j w_i\Delta_{j-i},\qquad
 Q=\sum_{j=0}^n P_j,\qquad q=\min(1,Q).
 \end{aligned}
$$
Extend $P,F$ by zero outside $[0,n]$. We use
$P_j\asymp\sum_{i=0}^j w_i F_{j-i}$ and $P_j\gg1/v$ for every
unit $v$ with $S^j v=y$. In particular $Q\gg1/m$ since $x\le2m$.
The reciprocal series gives
$$
 \Delta_j=P_j-\sum_{i=1}^j c_i P_{j-i},\quad c_i\ge0,\qquad
 \sum_{i\ge1} c_i w_i^{-\epsilon}<1
$$
for fixed $0<\epsilon<1$. Also $w_0=1$, $0<w_i\le1$ and
$\log(1/w_i)=O(\log^2(2+i))$.

Use any nonempty $J\subseteq[0,n]\cap\mathbb Z$ satisfying
$$
 T_J=\sum_{j\in J}P_j,\qquad
 \sum_{j\in J}P_{j-r}\le w_r^{-\epsilon}T_J
                      \quad(r\ge0).                              \tag{2}
$$
In particular, the indices of the $h$ largest scores satisfy
(2) for each $1\le h\le n+1$. The same holds for the singleton
$j=n-d$ maximizing $w_d^\epsilon P_{n-d}$, since
$w_{d+r}\ge w_d w_r$. This singleton has $T_J\gg1/m$
and $d\le H(m)=m^{o(1)}$ by the uniform bound on the scores
and rapid decay of $w_d$.

## 3. A joint tail at selected depths

For each fixed integer $r\ge0$ write $h=|J|$. For $R\ge C_0 m$
and some $\xi>0$ we claim
$$
 \sum_{\substack{j\in J\\j\ge r}}
 \sum_{\substack{z>R,\ S^{j-r}z=y\\z\in\bar G_{j-r}}}1/z
 \ll_r R^{-\delta}\min(1,hq^s)+(Rq)^{-\xi} T_J.                \tag{3}
$$
Choose $C_0$ to ensure $Rq$ is large. We give two counts on
a shell $Z<z\le2Z$, $Z=2^l R$ for $l\ge0$.

First use width $V=Z$ across all depths together. For the
second count use $V=Zq$ at each fixed depth $t=j-r$.
Indeed, on any path with $S^t z=y$ and $t\le n$,
$$
 \sum_{i<t}\frac1{S^i z}\le\frac1m+C Q\ll Q .
$$
Every site after the first is a unit and its reciprocal
is charged to $P_{t-i}$ at a different remaining depth.
If $b$ is the shortcut duration then
$$
 \log z=\log y-t\log 3+b-
       \sum_{i<t}\log(1+1/(3S^i z)).
$$
For $Q<1$ the final sum belongs to $[0,O(Q)]$. Thus modulo one
the logarithms lie in an arc of length $O(Q)$ at this depth.
In the shell the starts lie in at most two intervals of
length $O(Zq)$, taking the whole shell if this arc covers the
circle or $Q\ge1$.

For either width take $l'=\lceil\log V\rceil$ and test
$Kl'$ shortcuts or stop at the scheduled date of $S^{j-r}z$
if earlier. Fix
$0<\eta<\min(s-a,1/2)$.

**No fall below $zV^{-\eta}$.** For duration $d$, odd
count $i$ and endpoint $u$ at the end of the test,
$$
        1\le\frac{2^d u}{3^i z}\le
                     \exp(dV^\eta/(3Z)).
$$
Hence at fixed $(d,i,u)$ there are $O(1+l' V^\eta)$ possible
starts. For the full duration use (1) on a bounded number
of intervals of length $2^{l'}$. At an earlier stop $u=y$.
Including all $O((l')^2)$ pairs of times and counts yields
$O(V^s)$ starts by the strict choice of $\eta$. At width $Z$
each start contributes at most $M$ times. At width $Zq$ we
pay separately at each of at most $h$ depths. The two bounds
for the reciprocal mass are $O(Z^{-\delta})$ and
$O(hq^s Z^{-\delta})$ respectively.

**A fall during the test.** In each count choose the earliest
minimum of $2^{d/16}T^d z$ from the first fall below the
threshold through the full terminal. At this minimum the site
$u=T^d z$ is odd, since an even site decreases in tilted value,
and is a unit since the path has made an odd departure.
With $i$ the odd count there,
$$
 u<zV^{-\eta},\qquad
 \eta\log V\le d\le Kl'+16\log(2Z/m)=O(l'),\qquad u\in G_{t-i}.
$$
Indeed $u\ge m$, $V\gg Z/m$ and the tilted value at the
first fall bounds the minimum. Every preceding site is at least
$u$ by the threshold before the fall and tilted minimality after it.
At fixed $(d,i,u)$ the product bound through $d$ with correction
at most $\exp(d/(3u))$ puts starts in an interval of length
$O(l' Z/u)$, using the whole shell if $u<d$.

Put $b'=\lfloor\eta\log V\rfloor$. Cover that interval by
full parity blocks of $2^{b'}$ consecutive integers. Their
total length is $O(l' Z/u)$ since $Z/u>V^\eta/2$.
The condition $z\in\bar G_t$ forces at least
$15b'/(16\log 3)-O(1)$ odd departures in this prefix by the
affine bound $T^{b'}z\le3^{J_{b'}}(2^{-b'}z+1)$.
The coefficient exceeds $1/2$. The parity bijection and
binomial tail therefore give $O(l' V^{-c}/u)$ reciprocal
mass at some fixed $c>0$. For fixed $(d,i)$ sum over $u$
and then over $j$, using
$$
 \sum_{j\in J} F_{j-r-i}\ll w_{r+i}^{-\epsilon} T_J
                          \le V^{o(1)}T_J .
$$
Absorb this loss and the polynomial in $l'$ for the choices
of $(d,i)$ in a smaller positive exponent $\xi$.
The two tests may classify a start differently. Each gives
a bound for the full shell with fall term $O_r((Zq)^{-\xi}T_J)$.
Take the smaller bound, then sum over shells to get (3).

Applying just the width $Z$ proof with $r=0$ and $J=[0,n]$
gives the bound $O(R^{-\delta}+R^{-\xi}Q)$ whenever $R$
is large, with no requirement on $Rq$. Since
$Q\ll\sum_{t=0}^n F_t$, taking $R=m/2$ for large $m$
absorbs the last term and yields $Q\ll m^{-\delta}$.
For bounded $m$ take a large fixed $R$ and bound the smaller
starts by $M\sum_{z\le R}1/z$.

## 4. Truncating at any rank

For all $R\ge C_0 m$, increasing $C_0$ if necessary, and
all sets satisfying (2), there are constants $c,C>0$ with
$$
 \sum_{\substack{j\in J\\j>0}}
     \left[\inf_{X\ge CR}B_j(y;X)\right]_+
 \ge c T_J-C R^{-\delta}\min(1,hq^s)
                 -\frac6y{\bf1}_{0\in J}.                       \tag{4}
$$
Indeed the reciprocal series bounds $\sum_{j\in J}\Delta_j$
below by $(1-\sum_{i\ge1}c_i w_i^{-\epsilon})T_J$. If necessary
remove $\Delta_0\le6/y$.

For $j>0$ cut each omitted signed sum at its first tilted minimum
as in L15102 §5. For strict prefixes of length $r>r_0$ in odd
departures, sum each strict column before taking absolute values.
The sum over $j\in J$ of the errors, with the supremum over
cutoffs inside the sum, is at most
$$
 \sum_{r>r_0} E_r\sum_{j\in J}F_{j-r}
              \ll T_J\sum_{r>r_0} E_r w_r^{-\epsilon}.
$$
Here $E_r$ is the uniform signed tail bound of L15102 §1.
For $r\le r_0$ and cut sites $z>R$ use (3) times a bounded
factor, allowing nonunits with $D(z)=-1/z$ at $r=0$.
For $z\le R$ use L15102 (5) for $X\ge CR$. Only positive
prefix lengths contribute, at total cost $O_{r_0}(C^{-1/2} T_J)$
by (2). Choose $r_0$ large by summability, then $C_0$ large
since $Rq\gg C_0$, then $C$ large. Absorb the terms proportional
to $T_J$ in the reciprocal series gain, proving (4).

## 5. The two cutoffs

Suppose $n>H(m)$. The maximizing singleton has $j>0$ and
$T_J\gg1/m$. Since $q\ll m^{-\delta}$, at $R=A m^\tau$ its
error is $O(A^{-\delta}/m)$ by $\delta(\tau+s)=1$.
Choose $A$ large. This gives the larger cutoff with lag
at most $H(m)$.

Write $\lambda=\delta\rho=1/(1+s)$ and take $R=A m^\rho$.
If $Q\le Lm^{-\lambda}$ for a large fixed $L$, the same
singleton works with error $O(A^{-\delta} L^s/m)$ since
$\lambda(1+s)=1$. If $Q>Lm^{-\lambda}$ use all $n+1$ depths
in (4). Then $T_J=Q$ and the loss is
$O(A^{-\delta}m^{-\lambda})+6/m$. Choose $L$ and then $A$
large so that in either case the left side is at least a
fixed positive multiple of $T_J$.

Consequently some $j>0$ satisfies
$$
 \inf_{X\ge X_0} B_j(y;X)\gg P_j>0,\qquad X_0=CA m^\rho.         \tag{5}
$$
Indeed we can select an index with positive score by the
weighted average, since $\Delta_j\le P_j$ and the infimum
includes infinity. Positivity at $X_0$ requires a start
$z\le X_0$ with $S^j z=y$ and $D(z)>0$. It is a unit,
as $D(z)=-1/z$ on odd multiples of three. Hence $P_j\gg1/z$
by the own-cut bound. This gives the stronger lower bound
$c'/z$ for the selected start and in particular the required
bound of order $m^{-\rho}$.

## 6. Fixing the start and the lag

In an escaping component take $x=Sm$ with $m$ the least
odd start. The finite assertion applies for all $n>H(m)$
with $M=1$. At the larger cutoff choose a lag occurring
infinitely often among the finitely many possible lags.
At the smaller cutoff a unit $z\le X_0$ in (5) recurs
infinitely often. It forces a single lag $d=n-j$: from any
two equalities $S^j z=S^n x$ advance to the larger exponent
on $z$ and use nonrepetition of the orbit of $x$.

At either fixed lag the functions
$X\mapsto B_{n-d}(S^n x;X)$ converge uniformly over cutoffs.
For a fixed finite initial interval, membership of each start
persists after the first equality. The rest tends uniformly
to zero as the interval grows by L15102 §7 at phase zero
in the supremum norm. Thus an inequality recurring infinitely
often holds at all sufficiently large dates with half the
constant. This proves both rows.

In fact for **every** real $U\ge m$ one can select a unit
$z$ in the component with $U\le z\le C U^\rho$ such that
$$
 B_t(S^t z;X)\ge c/z
 \quad\text{for all sufficiently large }t
 \quad\text{and all }X\ge C U^\rho.                            \tag{6}
$$
At $U=m$ use the recurring $z$ above and put $t=n-d$.
Otherwise label any odd $v$ in the component by level $k=b-a$
if $S^a v=S^b m$. Nonrepetition makes this well defined and
the level increases by one under $S$. Choose an odd start
$v<U$ of largest level among such starts in the component.
This finite set contains $m$. Put $x=Sv$, a unit at most
$2U$. Every odd start reaching $S^n x$ in at most $n$
returns is at a strictly higher level than $v$, hence at
least $U$. Apply the finite result with $U$ in place of $m$
and pass again to a recurring $z$ in (5). This proves (6).

Finally suppose $h$ different nonnegative levels relative
to $x=Sm$ have unit representatives at most $Y$. At late
dates they supply $h$ different depths with scores $\gg1/Y$.
The $h$ largest therefore have $T_J\gg h/Y$. With
$R=A\max(m,(Y/h)^{1/\delta})$ and $A$ large, (4) gives
a signal $\gg1/Y$ on some depth because $y\to\infty$.
Use a recurring start through $CR$ to fix the lag as above.
Thus $Y\ll m$ and $h\gg m^{1-\lambda}$ suffice for the
larger signal at the smaller cutoff.
