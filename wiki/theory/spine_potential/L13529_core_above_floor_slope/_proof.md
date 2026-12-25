---
name: theory/spine_potential/L13529_core_above_floor_slope/_proof
desc: |
  Proof of the claim: the setting, the earliest maximum of a score, the
  blocks cut at a fraction of the bits of their head and the slope 16/7,
  the long lists that a failing slope gives at high heads, a side branch
  with no small ancestor, the predecessors with a clock, the root moved
  down to a least term and the count, and what the argument uses.
tags: []
sources: []
created: 2026-12-01T15:01:01Z
updated: 2026-12-24T10:51:36Z
---

# theory/spine_potential/L13529_core_above_floor_slope/_proof

[[theory/spine_potential/L13529_core_above_floor_slope/_index|..]]

This page holds the argument for
[[theory/spine_potential/L13529_core_above_floor_slope/_index|L13529]].
It is author-recorded.

## Setting

$T$, $S$, $b$, $O_t(n)$, $N_t(n)$, $\rho(n)$ and the admissible slopes
are those of the Setting of
[[theory/spine_potential/L13523_power_saving_run_slope_reduction/_proof|L13523]]:
a real $a\ge0$ is admissible when there are constants $\Lambda,B_0$ with

$$
O_t(n)\le a\,N_t(n)+\Lambda\log_2(n+1)+B_0
\qquad(n\ge1,\ 0\le t\le\rho(n),\ t\text{ finite}), \tag{1}
$$

and every slope above an admissible one is admissible. For odd $y$,
$y_i=S^i(y)$, $e_i=v_2(3y_i+1)$ and $G_i=\#\{k<i:e_k>1\}$.

**Lists and scores.** For $0\le i<j$, the list $y_i,\ldots,y_{j-1}$ has
$j-i$ terms and $g(i,j)=G_{j-1}-G_i=\#\{i\le k<j-1:e_k>1\}$ internal
gaps; put $g(i,i)=0$. Its score at a slope $a$ is $(j-i)-a\,g(i,j)$.
The first $j$ odd terms of $y$ *pass at the slope $a$* when they are
consumed before any state of the orbit of $y$ repeats and every suffix
$y_i,\ldots,y_{j-1}$, $0\le i<j$, has a positive score at $a$. Passing
at $a$ implies passing at every smaller slope. A *core* of length $j$ at
$y$ is a list of the first $j$ odd terms that passes at $9/4$, as in
[[theory/spine_potential/L13527_exceptional_starts_logarithmic_density/_index|L13527]].

**The count.** For $0<\tau<1$, a core at $y$ is *above the floor
$\tau$* when each of its terms has more than $\tau\,b(y)$ bits, that
is, is at least $2^{\lfloor\tau b(y)\rfloor}$.
$\mathcal D_\tau(h)$ is the set of odd $y$ of $h$ bits that have a core
above the floor $\tau$ of some length $j\ge16h$ with $16\,G_{j-1}\le7j$;
$D_\tau(h)$ is its number of members, and

$$
d_\tau=\limsup_{h\to\infty}\frac{\log_2(1+D_\tau(h))}{h} .
$$

The condition $16\,G_{j-1}\le7j$ says $4j-9G_{j-1}\ge j/16$.

**The theorem.**

- **(a)** If $D_{1/2}(h)=0$ for every $h\ge1$, then
  $O_t(n)\le\tfrac{16}{7}N_t(n)+32\,b(n)$ for every $n\ge1$ and every
  finite $t\le\rho(n)$. So $16/7$ is admissible, and
  [[theory/spine_potential/L527_g1_tower_kill/_index|L527]] holds by
  clause (a) of L13523.
- **(b)** If some real $a>16/7$ is not admissible, then for every
  $0<\tau<1$

$$
d_\tau\ge\max\Bigl\{\tfrac{21}{32}(1-\tau),\ 1-\tfrac{25}{11}\tau\Bigr\}. \tag{2}
$$

- **(c)** If $\lfloor\tau h\rfloor\ge195$ and
  $16h\le2^{\lfloor\tau h\rfloor}$, then
  $D_\tau(h)\le6300\,h^2\,2^{(1-I\tau)h}$, with
  $I=1-H_2(3/5)=0.0290494\ldots$ So $d_\tau\le1-I\tau$.

By (b), if $d_\tau$ is below the right side of (2) for one $\tau$, then
every $a>16/7$ is admissible and L527 holds. At $\tau=1/2$ the right
side is $21/64$, and (c) gives $d_{1/2}\le0.98547\ldots$;
[[theory/spine_potential/L13531_two_parity_windows_half_floor/_index|L13531]]
gives $d_{1/2}\le0.9739$.

Clause (c) is clause (d) of
[[theory/spine_potential/L13528_starts_above_floor_counts/_index|L13528]]:
a member of $\mathcal D_\tau(h)$ has its first $16h$ odd terms at least
$2^{\lfloor\tau h\rfloor}$. Sections 1 and 2 prove (a). Sections 3 to 6
prove (b).

## 1. The earliest maximum of a score

**Lemma 1.** Let $a>0$, $y$ odd, $r\ge0$, and $f(j)=j-a\,g(0,j)$ for
$0\le j\le r$, so $f(0)=0$. Let $j^*$ be the least $j$ at which $f$ is
largest. If $j^*\ge1$, every suffix $y_i,\ldots,y_{j^*-1}$ has a
positive score at $a$; in particular $j^*>a\,g(0,j^*)$ and

$$
4j^*-9\,g(0,j^*)>\Bigl(4-\frac9a\Bigr)j^* . \tag{3}
$$

*Proof.* For $i=0$ the score is $f(j^*)>f(0)=0$. For $0<i<j^*$,
splitting the gaps of the first $j^*$ terms at the arc $i-1$,
$g(0,j^*)=g(0,i)+[e_{i-1}>1]+g(i,j^*)$, so the score of the suffix is
$f(j^*)-f(i)+a\,[e_{i-1}>1]\ge f(j^*)-f(i)>0$. $\blacksquare$

For $a>16/7$ the coefficient in (3) exceeds $1/16$; at $a=16/7$ it is
$1/16$.

## 2. Blocks, and the slope 16/7

Let $n\ge1$ and $t\le\rho(n)$ finite, with $r=O_t(n)\ge1$. The odd
terms among $x_0,\ldots,x_{t-1}$ are $z_0,\ldots,z_{r-1}$, successive
odd terms of one orbit, and $b(z_0)\le b(n)$. The term $z_0$ starts a
run, and $z_{k+1}$ starts a run exactly when $v_2(3z_k+1)>1$. So
$N_t(n)=1+g$, with $g$ the number of gaps between successive $z_k$.

**Blocks.** Fix $0<\eta_1<1$. Put $i_0=0$, and let $i_{k+1}$ be the
least index $i>i_k$ with $b(z_i)\le\eta_1\,b(z_{i_k})$, while there is
one. The block $k$ is $z_{i_k},\ldots,z_{i_{k+1}-1}$, or runs to
$z_{r-1}$ for the last $k$. Its head is $v_k=z_{i_k}$, it has $r_k$
terms and $g_k$ internal gaps, and each of its terms has more than
$\eta_1\,b(v_k)$ bits. Since $b(v_{k+1})\le\eta_1\,b(v_k)$,

$$
\sum_k b(v_k)\le\frac{b(n)}{1-\eta_1} . \tag{4}
$$

The block $k$ is the list of the first $r_k$ odd terms of $v_k$, and
they are consumed before any state of the orbit of $v_k$ repeats: the
states of the orbit of $n$ before $t$ are distinct, and the orbit of
$v_k$ through the last term of the block is a stretch of them. The
gaps between blocks are not charged, so $\sum_kg_k\le g$, and for
$a\ge0$

$$
O_t(n)-a\,N_t(n)\le\sum_k\bigl(r_k-a\,g_k\bigr)-a . \tag{5}
$$

**Proof of (a).** Take $\eta_1=1/2$ and $a=16/7$, and let $j^*$ be the
earliest maximum of Lemma 1 for the block $k$, on $0\le j\le r_k$. If
$j^*\ge1$, the first $j^*$ odd terms of $v_k$ pass at $16/7$, hence
form a core; $16\,g(0,j^*)<7j^*$; and each term has more than
$b(v_k)/2$ bits. If also $j^*\ge16\,b(v_k)$, then $v_k$ belongs to
$\mathcal D_{1/2}(b(v_k))$, against the hypothesis. So
$j^*<16\,b(v_k)$, and

$$
r_k-\tfrac{16}{7}g_k\le j^*-\tfrac{16}{7}g(0,j^*)\le j^*<16\,b(v_k) .
$$

By (5) and (4), $O_t-\tfrac{16}7N_t<16\sum_kb(v_k)\le32\,b(n)$. Since
$b(n)\le\log_2(n+1)+1$, (1) holds at $16/7$ with $\Lambda=B_0=32$.
$\blacksquare$

## 3. A failing slope gives long lists at high heads

Suppose $a>16/7$ is not admissible. Fix $0<\tau<\eta<\eta'<\eta_1<1$
and put $\mu=4-9/a-1/16>0$.

**Step A.** *For every $K$ there are an odd $v$ and $j\ge K\,b(v)$
such that the first $j$ odd terms of $v$ pass at $a$ and each has more
than $\eta_1\,b(v)$ bits.* Since (1) fails with
$\Lambda=B_0=K/(1-\eta_1)$, some $n,t$ have
$O_t-aN_t>\frac{K}{1-\eta_1}b(n)$. By (5) and (4) some block has
$r_k-a\,g_k>K\,b(v_k)$. Its earliest maximum $j^*$ has
$j^*\ge f(j^*)\ge r_k-a\,g_k>K\,b(v_k)$, and Lemma 1 applies.

**Step B.** *The heads of Step A can be taken with as many bits as one
wants.* If not, then for some $K_0$ all the heads of Step A with
$K\ge K_0$ are below a bound, so one odd $v$ is the head for
unboundedly long lists. Its orbit never repeats, so it is injective and
its terms tend to infinity. Given $V$, choose an index $i_0$ such that
$y_{i_0}$ is the least of the odd terms $y_i$, $i\ge i_0$, and has at
least $V$ bits. For a list of Step A at $v$ of length
$j\ge i_0+K\,b(y_{i_0})$, the suffix from $i_0$ has
$j-i_0\ge K\,b(y_{i_0})$ terms, passes at $a$, and has every term at
least $y_{i_0}$. It is a list of Step A at a head of at least $V$ bits.

**Step C.** *For every $K$ and $V$ there are an odd $y$ prime to 3 with
$b(y)\ge V$ and $j\ge K\,b(y)$ such that the first $j$ odd terms of $y$
pass at $a$ and each has more than $\eta'\,b(y)$ bits.* Take $v,j$ from
Steps A and B. If $3\mid v$, drop the first term: $y=S(v)$ is prime to
3, $b(y)\le b(v)+1$ since $S(v)\le(3v+1)/2$, and $b(y)>\eta_1b(v)$. The
remaining $j-1$ terms pass at $a$ and have more than
$\eta_1(b(y)-1)\ge\eta'\,b(y)$ bits once $b(y)$ is large. The length is
at least $K\,b(v)-1\ge(K/2)\,b(y)$; replace $K$ by $2K$.

By (3), a list of Step C has

$$
4j-9\,g(0,j)>\bigl(\tfrac1{16}+\mu\bigr)\,j . \tag{6}
$$

## 4. A side branch with no small ancestor

Let $y$ be odd and prime to 3. The odd $p$ with $S(p)=y$ are the
integers $p=(2^ey-1)/3$, for the exponents $e\ge1$ of one parity. For
three successive such exponents the parents are $p$, $4p+1$ and
$16p+5$, one in each class modulo 3. The interval $[2,7]$ contains
three exponents of either parity. So $y$ has at least two parents
prime to 3 with $2\le e\le7$, and each has $p\ge y$ and
$b(p)\le b(y)+6$.

An odd $u$ is *periodic* when $S^k(u)=u$ for some $k\ge1$. Two parents
of $y$ cannot both be periodic: both cycles would contain $y$, and a
cycle contains one parent of each of its terms. Every ancestor of a
nonperiodic integer is nonperiodic.

**The branch.** Given an integer $Y\ge1$, put
$r=\lceil\log_2(Y+1)\rceil$. Let $t_0$ be a nonperiodic parent of $y$
as above, and from $t_0$ take two parents as above at each of $r$
levels. This gives $2^r$ integers $u$ with $S^r(u)=t_0$, pairwise
distinct since the orbit of $u$ determines the choices. No odd $x$ has
two of them on its orbit: from $S^i(x)=u$ and $S^{i'}(x)=u'$ follows
$S^{i+r}(x)=t_0=S^{i'+r}(x)$, and $t_0$ is not periodic, so $i=i'$.
There are fewer than $2^r$ odd integers up to $Y$. So one of the $2^r$,
call it $v_0$, has no odd $x\le Y$ with $v_0$ on its orbit; this
includes $v_0>Y$. It is prime to 3 and nonperiodic,
$b(v_0)\le b(y)+6(r+1)$, and the $r+1$ odd terms from $v_0$ to $t_0$
are at least $y$.

## 5. Predecessors with a clock

Two statements of the corpus are used as stated.

- **P1.**
  [[theory/models_computation/moving_scale_hubs/L5432_boxed_floor_mod243/_index|L5432]]:
  for an odd $v$ prime to 3 and $X\ge64v$, at least
  $2^{-46}(X/v)^{21/32}$ distinct odd integers prime to 3 reach $v$
  with every value of the path at most $X$ and at most
  $1+\lceil32\log_2X\rceil$ odd steps.
- **P2.**
  [[theory/g2_divergence/L13522_counted_predecessor_paths_arc_bound/_index|L13522]]:
  with $D=2^{2^{2^{163}}}$, for an odd $v$ prime to 3 and $X\ge Dv$, at
  least $X/(Dv^{25/11})$ distinct odd $x\in[X/32,X)$ reach $v$, each in
  at most $\tfrac{202}{3}\log_2x$ odd steps.

For an integer $H$ with $2^{H-1}\ge Dv$, let $\mathcal P(v,H)$ be the
family of the paths of P1 and P2 at $X=2^{H-1}$, where a path of P2
whose start is divisible by 3 is shortened by its first arc. If only
$2^{H-1}\ge64v$ holds, $\mathcal P(v,H)$ is the family of P1 alone.
Every start is odd, prime to 3 and below $2^H$: the start of a
shortened path is $S(x)\le(3x+1)/2<2^H$. Every path has at most $68H$
odd steps. An odd integer $u$ is the start of at most $H$ paths of P2
after the shortening, for $H\ge4$: its own, and those of its parents
below $2^{H-1}$, whose exponents have one parity and are at most $H$.
So the family has at least

$$
N_1=2^{-46}\,2^{\frac{21}{32}(H-1-b(v))}
\quad\text{and, when P2 applies,}\quad
N_2=\frac{2^{H-1-\frac{25}{11}b(v)}}{H\,D} \tag{7}
$$

distinct starts.

## 6. The root moved down, and the count

Let $Y$ be large, $r=\lceil\log_2(Y+1)\rceil$, and take $K$ and then
$V$ large; $K$ depends on $\tau,\eta,\mu$ only, and $V$ also on $Y$.
Let $y,j$ be as in Step C and $v_0$ as in section 4. The *end* is the
term $y_{j-1}$ of the list.

**Roots.** A *root* is an odd $v$ prime to 3, with $v_0$ on its orbit,
such that every odd term of its orbit from $v$ to the end has more than
$\eta\,b(v)$ bits. A root is nonperiodic and no odd $x\le Y$ has it on
its orbit, because $v_0$ is so. The integer $v_0$ is a root for large
$V$: the terms from $v_0$ to $t_0$ are at least $y$ and
$b(y)>\eta\,(b(y)+6(r+1))$; the terms of the list have more than
$\eta'\,b(y)\ge\eta\,b(v_0)$ bits.

For a root $v$ put $H=\lfloor\eta\,b(v)/\tau\rfloor$, so
$\tau H\le\eta\,b(v)$. Every root exceeds $Y$, and $\eta/\tau>1$, so
for $Y$ large $2^{H-1}\ge64v$, and $2^{H-1}\ge Dv$ once
$(\eta/\tau-1)\log_2Y\ge\log_2D+2$.

**One step down.** Suppose some path of $\mathcal P(v,H)$ has an odd
term with at most $\eta\,b(v)$ bits. Let $v'$ be the least odd term of
that path. Then $b(v')\le\eta\,b(v)$; $v'$ is prime to 3 and has $v$,
hence $v_0$, on its orbit; the odd terms from $v'$ to $v$ are at least
$v'$; and the odd terms from $v$ to the end have more than
$\eta\,b(v)\ge b(v')$ bits. So $v'$ is a root, and the stretch from
$v'$ to $v$ has at most $68H\le68\,\eta\,b(v)/\tau$ odd steps.

**The last root.** Start at $v_0$ and step down while a step is
possible. The bit lengths of the roots fall by the factor $\eta$ and
the roots exceed $Y$, so the steps end, at a root $v$ for which every
odd term of every path of $\mathcal P(v,H)$ has more than
$\eta\,b(v)\ge\tau H$ bits. The stretch from $v$ to $v_0$ has at most
$\frac{68\eta}{\tau(1-\eta)}\,b(v_0)$ odd steps.

**The heads.** Let $x$ be the start of a path of $\mathcal P(v,H)$ at
the last root. Its orbit runs along the path to $v$, then to $v_0$, to
$t_0$, to $y$, and through the list. Let $p$ be the number of odd
terms before $y$, and $j'=j+p$. Then

$$
p\le68H+\frac{68\eta}{\tau(1-\eta)}\,b(v_0)+r+1\le C\,b(y),
$$

with $C$ depending on $\tau,\eta$ only, since $H\le b(v_0)/\tau$ and
$b(v_0)\le b(y)+6(r+1)\le2\,b(y)$ for large $V$. The first $j'$ odd
terms of $x$ have these properties.

- *No repeat.* Suppose two states of the orbit of $x$, at times
  $s<s'$ up to the time of the end, are equal. If $s$ is at most the
  time of $t_0$, then $t_0$ is periodic. If $s$ is at least the time of
  $y$, the list was not consumed before a repeat. Otherwise the state
  is $2^iy$ with $i\ge1$, an even term between $t_0$ and $y$; the
  state at time $s'$ is followed $i$ steps later by $y$, which either
  repeats $y$ inside the list or makes the end, an odd term, one of the
  even terms $2^{i'}y$.
- *Every suffix has a positive score at $9/4$.* A suffix that starts in
  the list is a suffix of the list. A suffix that starts before $y$
  contains the whole list and at most $p$ further arcs, each of which
  lowers $4(\text{terms})-9(\text{gaps})$ by at most 5. By (6) it has
  $4(\text{terms})-9(\text{gaps})>(\tfrac1{16}+\mu)j-5p$, which is
  positive once $K\ge5C/\mu$.
- *The gap count.* In the same way
  $4j'-9G_{j'-1}>(\tfrac1{16}+\mu)j-5p\ge j'/16$ once
  $K\ge(5+\tfrac1{16})C/\mu$.
- *The length.* $j'\ge K\,b(y)$ and $b(x)\le H\le2\,b(y)/\tau$, so
  $j'\ge16\,b(x)$ once $K\ge32/\tau$.
- *The floor.* Every one of the $j'$ terms has more than
  $\tau H\ge\tau\,b(x)$ bits.

So $x\in\mathcal D_\tau(b(x))$, with $b(x)\le H$ and $x>Y$.

**The count.** By (7) there are at least $\max(N_1,N_2)$ such $x$, or
$N_1$ when only P1 applies. Their bit lengths are at most $H$, so some
$h\le H$ has $D_\tau(h)\ge\max(N_1,N_2)/H$, and $h\ge\log_2Y$. With
$b(v)\le\tau(H+1)/\eta$,

$$
\frac{\log_2(1+D_\tau(h))}{h}\ \ge\
\frac{\log_2(N_1/H)}{H}\ \ge\ \tfrac{21}{32}\Bigl(1-\frac\tau\eta\Bigr)-o(1),
$$

and the same with $N_2$ gives $1-\tfrac{25}{11}\tfrac\tau\eta-o(1)$,
when these are positive; here $h\le H$ was used, and $o(1)$ tends to 0
as $H\to\infty$. Letting $Y\to\infty$ gives
$d_\tau\ge\max\{\tfrac{21}{32}(1-\tau/\eta),\,1-\tfrac{25}{11}\tau/\eta\}$,
and then $\eta\to1$ gives (2). $\blacksquare$

## 7. What was checked by program

The [[theory/spine_potential/L13529_core_above_floor_slope/evidence/_index|evidence]]
checks Lemma 1 on every word of 14 gap indicators at two slopes; the
parents of section 4 for every odd $y<30000$ prime to 3; the bound of
clause (a) at every time on the orbit of every $n<2^{14}$, with the
blocks of section 2; the longest core above the half floor on the whole
shells of 18, 20, 21 and 22 bits; and, in the retained census of every
odd start below $2^{40}$, that no start has 16 odd terms per bit before
its first 1. Clause (b) cannot be tested: with $D=2^{2^{2^{163}}}$ its
second term speaks of sizes beyond any computation, and its first of
heads that no computation has found.

## 8. What the argument uses, and what it does not give

**Uses.** Clause (a) of L13523, for the passage from a slope at most
$7/3$ to L527, and its Setting. Clause (d) of L13528, for clause (c).
The statements of L5432 and L13522, in section 5: the first for the
term $\tfrac{21}{32}(1-\tau)$ of (2), the second for the term
$1-\tfrac{25}{11}\tau$. If L13522 were withdrawn, clause (a), clause
(c) and the first term of (2) would remain; at $\tau=1/2$ nothing would
change, since the second term is negative there.

**Does not give.**

- **No bound for $D_\tau$ near the threshold.** Between the exponent
  proved at the half floor, $0.96446$ by L13537, and the $21/64$ that
  clause (b) asks for, nothing is proved.
  [[theory/spine_potential/L15000_depth_count_threshold_one_half/_index|L15000 (tier 0) asks only for an exponent below $1/2$]],
  with another predecessor count.
- **No converse.** A slope above $16/7$ being admissible gives no bound
  for $D_\tau$, and one member of $\mathcal D_{1/2}(h)$ would not make
  a slope fail: it would only void the hypothesis of clause (a).
- **Nothing at the slope $16/7$ itself in clause (b).** The margin
  $\mu$ is positive only for $a>16/7$.
- **The horizon 16 and the test $16\,G\le7j$ are tied to $16/7$.** A
  slope $a_0$ in place of $16/7$ changes both.
