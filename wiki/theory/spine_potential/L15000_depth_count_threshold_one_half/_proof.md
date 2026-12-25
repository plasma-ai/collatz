---
name: theory/spine_potential/L15000_depth_count_threshold_one_half/_proof
desc: |
  The lists that a failing slope gives at high heads, a side branch that
  no small integer reaches, the predecessors of a root and the root moved
  down to a least term, the count with a general predecessor input, the
  input of L13795, and a double count that bounds every such input.
tags: []
sources: []
created: 2026-12-24T08:49:58Z
updated: 2026-12-24T08:49:58Z
---

# theory/spine_potential/L15000_depth_count_threshold_one_half/_proof

[[theory/spine_potential/L15000_depth_count_threshold_one_half/_index|..]]

***

This page proves
[[theory/spine_potential/L15000_depth_count_threshold_one_half/_index|L15000]].
Sections 1 to 5 prove clause (a). They follow sections 3 to 6 of the
proof of
[[theory/spine_potential/L13529_core_above_floor_slope/_proof|L13529]]
with a general predecessor input, and are written out in full, so
nothing is taken from that page as a premise. Section 6 proves clause
(b). It uses the first sentence of
[[theory/models_computation/tao_power_rate/L13795_explicit_first_visit_bound/_index|L13795]]
at $e=0$, and clause (a) of
[[theory/spine_potential/L13523_power_saving_run_slope_reduction/_index|L13523]].
Section 7 proves clause (c) and uses nothing else.

## Setting

The definitions are those of the statement. For odd $y$ put
$S(y)=(3y+1)/2^{v_2(3y+1)}$, so $y_i=S^i(y)$, and
$b(y)=\lfloor\log_2y\rfloor+1$. An integer $z$ has more than $\tau h$
bits exactly when $z\ge2^{\lfloor\tau h\rfloor}$, so a core at $y$ is
above the floor $\tau$ exactly when each of its terms has more than
$\tau\,b(y)$ bits.

The first $j$ odd terms of $y$ are *consumed before any repeat* when
the states $T^s(y)$, for $s$ from 0 through the time of $y_{j-1}$, are
distinct.

**Scores.** For $0\le i<j$ let
$g(i,j)=G_{j-1}-G_i=\#\{i\le k<j-1:e_k>1\}$ be the number of gaps
inside the list $y_i,\ldots,y_{j-1}$, and put $g(i,i)=0$. The first $j$
odd terms of $y$ *pass at the slope* $a>0$ when they are consumed
before any repeat and $j-i>a\,g(i,j)$ for every $0\le i<j$. Passing at
$a$ implies passing at every smaller positive slope. A core is a list
that passes at $9/4$.

**An integer form of the gap condition.** For $j\ge1$ and $g\ge0$,
$$
 4j-9g\ge\frac j{16}\iff 63j\ge144g\iff16g\le7j. \tag{1}
$$

**The constants.** Suppose $a>16/7$ is not admissible, and suppose
$P(\alpha,\beta)$ holds with the constant $D\ge2$. Fix
$$
 0<\tau<\eta<\eta'<\eta_1<1,\qquad
 \mu=4-\frac9a-\frac1{16}.
$$
Then $\mu>0$, since $9/a<63/16$. Also $a>16/7>9/4$, so a list that
passes at $a$ passes at $9/4$.

## 1. Lists with a large surplus

**Lemma 1.** Let $y$ be odd, $r\ge0$, let the first $r$ odd terms of
$y$ be consumed before any repeat, and put $f(j)=j-a\,g(0,j)$ for
$0\le j\le r$. Let $j^*$ be the least $j$ at which $f$ is largest. If
$j^*\ge1$, the first $j^*$ odd terms of $y$ pass at $a$.

*Proof.* For $i=0$, $j^*-a\,g(0,j^*)=f(j^*)>f(0)=0$. Let $0<i<j^*$.
Splitting the gaps at the term $y_{i-1}$,
$g(0,j^*)=g(0,i)+[e_{i-1}>1]+g(i,j^*)$. So
$(j^*-i)-a\,g(i,j^*)=f(j^*)-f(i)+a\,[e_{i-1}>1]\ge f(j^*)-f(i)>0$.
$\blacksquare$

**Blocks.** Let $n\ge1$ and let $t\le\rho(n)$ be finite with
$r=O_t(n)\ge1$. Let $z_0,\ldots,z_{r-1}$ be the odd terms among the
first $t$ terms of the orbit of $n$. They are successive odd terms of
one orbit, and $z_0\le n$. The term $z_0$ starts a run, and $z_{k+1}$
starts a run exactly when $v_2(3z_k+1)>1$. So $N_t(n)=1+g$, where $g$
is the number of $k<r-1$ with $v_2(3z_k+1)>1$.

Put $i_0=0$ and let $i_{k+1}$ be the least $i>i_k$ with
$b(z_i)\le\eta_1b(z_{i_k})$, while there is one. The block $k$ is the
list from $z_{i_k}$ to the term before $z_{i_{k+1}}$, or to $z_{r-1}$
for the last $k$. Let $v_k=z_{i_k}$ be its head, $r_k$ its number of
terms and $g_k$ its number of inner gaps. Each term of the block has
more than $\eta_1b(v_k)$ bits. The states before $t\le\rho(n)$ are
distinct, so the block is a list of the first $r_k$ odd terms of $v_k$
consumed before any repeat. Since $b(v_{k+1})\le\eta_1b(v_k)$ and
$\sum_kg_k\le g$,
$$
 \sum_kb(v_k)\le\frac{b(n)}{1-\eta_1},\qquad
 O_t(n)-a\,N_t(n)\le\sum_k(r_k-a\,g_k). \tag{2}
$$

**Step A.** *For every $K>0$ there are an odd $v$ and an integer
$j\ge K\,b(v)$ such that the first $j$ odd terms of $v$ pass at $a$ and
each has more than $\eta_1b(v)$ bits.*

The slope $a$ is not admissible with $\Lambda=B=K/(1-\eta_1)$. Since
$b(n)\le\log_2(n+1)+1$, some $n$ and finite $t\le\rho(n)$ have
$O_t(n)-aN_t(n)>K\,b(n)/(1-\eta_1)$. Then $O_t(n)\ge1$. By (2) some
block has $r_k-a\,g_k>K\,b(v_k)$. Apply Lemma 1 to its $r_k$ terms.
There $f(j^*)\ge f(r_k)>K\,b(v_k)>0$, so $j^*\ge1$ and
$j^*\ge f(j^*)>K\,b(v_k)$. The first $j^*$ odd terms of $v_k$ are as
stated.

## 2. High heads prime to 3

Call a pair $(v,j)$ as in Step A a *$K$-list* with head $v$. A $K$-list
is a $K'$-list for every $K'\le K$.

**Step B.** *For every $K$ and $V$ there is a $K$-list whose head has
at least $V$ bits.*

Suppose that every $K$-list has a head of fewer than $V$ bits. By Step
A there are $K_m$-lists with $K_m\to\infty$, and their heads are
among finitely many integers. So one odd $v$ is the head of
$K_m$-lists of lengths tending to infinity. Hence all states of the
orbit of $v$ are distinct, and its odd terms $y_0,y_1,\ldots$ tend to
infinity. Choose $m_0$ such that $b(y_i)\ge V$ for every $i\ge m_0$,
and $i_0\ge m_0$ such that $y_{i_0}$ is the least of the $y_i$ with
$i\ge m_0$. Take one of the lists at $v$, with length
$j\ge i_0+K\,b(y_{i_0})$. Its terms from $y_{i_0}$ on are the first
$j-i_0$ odd terms of $y_{i_0}$. They pass at $a$, because their
suffixes are suffixes of the list, and each is at least $y_{i_0}$. So
$(y_{i_0},j-i_0)$ is a $K$-list with a head of at least $V$ bits, a
contradiction.

**Step C.** *For every $K$ and $V$ there are an odd $y$ prime to 3 with
$b(y)\ge V$ and an integer $j\ge K\,b(y)$ such that the first $j$ odd
terms of $y$ pass at $a$ and each has more than $\eta'b(y)$ bits.*

It is enough to treat $K\ge1$. Take a $2K$-list $(v,j_0)$ with $b(v)$
large. If $3\nmid v$, put $y=v$ and $j=j_0$. If $3\mid v$, drop the
first term: $y=S(v)$ and $j=j_0-1$. Then $y$ is prime to 3, since
$2^{v_2(3v+1)}y=3v+1$. The remaining list passes at $a$. The bound
$S(v)\le(3v+1)/2\le2v$ gives $b(y)\le b(v)+1$. As a term of the list,
$y$ has more than $\eta_1b(v)$ bits, which exceeds $V$ for $b(v)$
large. Each term has more than
$\eta_1b(v)\ge\eta_1(b(y)-1)\ge\eta'b(y)$ bits once
$b(y)\ge\eta_1/(\eta_1-\eta')$. Finally
$j\ge2K\,b(v)-1\ge2K(b(y)-1)-1\ge K\,b(y)$ once $b(y)\ge3$.

For a list of Step C, $j>a\,g(0,j)$ gives
$$
 4j-9\,g(0,j)>\Bigl(4-\frac9a\Bigr)j=\Bigl(\frac1{16}+\mu\Bigr)j.
 \tag{3}
$$

## 3. A side branch that no small integer reaches

A *parent* of an odd $y$ is an odd $p$ with $S(p)=y$. For $y$ prime to
3 the parents are the integers $(2^ey-1)/3$ with $e\ge1$, and these
$e$ are those of one parity. For three successive such $e$ the parents
are $p$, $4p+1$ and $16p+5$, which are in three different classes
modulo 3. The interval $[2,7]$ holds three exponents of each parity. So
$y$ has exactly two parents prime to 3 with $2\le e\le7$. Each has
$p\ge(4y-1)/3\ge y$ and $p<2^7y/3<2^6y$, so $b(p)\le b(y)+6$.

Call an odd $u$ *periodic* when $S^k(u)=u$ for some $k\ge1$. If $u$ is
periodic, every term $S^i(u)$ is. So any $u$ whose orbit holds a
nonperiodic term is nonperiodic. Two parents of $y$ are not both
periodic: both would lie on the one cycle through $y$, and $S$ is
injective on a cycle. So at least one of the two parents of $y$ above
is nonperiodic.

**The branch.** Let $Y\ge1$ be an integer and
$r=\lceil\log_2(Y+1)\rceil$. Let $t_0$ be a nonperiodic parent of $y$,
prime to 3, with an exponent in $[2,7]$. From $t_0$ go up $r$ levels,
each time to both parents prime to 3 with exponents in $[2,7]$. This
gives $2^r$ integers $u$ with $S^r(u)=t_0$. They are distinct, since
$u$ determines its orbit and with it every choice.

No odd $x$ has two of them on its orbit. For let $S^i(x)=u$ and
$S^{i'}(x)=u'$ with $i\le i'$. Then
$S^{i+r}(x)=t_0=S^{i'+r}(x)$, and $t_0$ is nonperiodic, so $i=i'$ and
$u=u'$. There are at most $(Y+1)/2<2^r$ odd integers up to $Y$. So one
of the $2^r$ integers, call it $v_0$, is on the orbit of no odd
$x\le Y$. In particular $v_0>Y$. It is prime to 3 and nonperiodic,
$$
 b(v_0)\le b(y)+6(r+1), \tag{4}
$$
and the $r+1$ odd terms from $v_0$ to $t_0$ are at least $y$.

## 4. The root moved down

**Order of the choices.** The constants $a,\alpha,\beta,D$ and
$\tau,\eta,\eta',\eta_1$ are fixed. Put
$$
 C=\frac{2D}\tau+\frac{2D\eta}{\tau(1-\eta)}+1,\qquad
 K=\max\Bigl(\frac{(5+\frac1{16})C}\mu,\ \frac{32}\tau,\ 1\Bigr). \tag{5}
$$
Then let $Y$ be large, in terms of these constants, with
$$
 \Bigl(\frac\eta\tau-1\Bigr)\log_2Y\ge\log_2D+2 , \tag{6}
$$
and $r=\lceil\log_2(Y+1)\rceil$. Then let $V$ be large, in terms of
$Y$ too. Take $y$ and $j$ from Step C for $K$ and $V$, and $v_0$ from
section 3. The *end* is the term $y_{j-1}$ of the list.

**Roots.** A *root* is an odd $v$ prime to 3 such that $S^i(v)=v_0$ for
some $i\ge0$ and every odd term from $v$ to the end has more than
$\eta\,b(v)$ bits. The index $i$ is unique because $v_0$ is
nonperiodic. The odd terms from $v$ to the end are the $i$ terms before
$v_0$, the $r+1$ terms from $v_0$ to $t_0$, and the $j$ terms of the
list. A root is nonperiodic, and it is on the orbit of no odd
$x\le Y$, because both hold for $v_0$. In particular every root exceeds
$Y$.

The integer $v_0$ is a root when $b(y)$ is large. The terms from $v_0$
to $t_0$ have at least $b(y)$ bits and the terms of the list more than
$\eta'b(y)$. By (4),
$\eta\,b(v_0)\le\eta\,b(y)+6\eta(r+1)$, which is less than
$\eta'b(y)$ once $(\eta'-\eta)\,b(y)>6\eta(r+1)$.

**The family of a root.** For a root $v$ put
$H=\lfloor\eta\,b(v)/\tau\rfloor$, so
$$
 \tau H\le\eta\,b(v)<\tau(H+1). \tag{7}
$$
Since $b(v)\ge\log_2Y$ and $H>\eta\,b(v)/\tau-1$, (6) gives
$H-1-b(v)>(\eta/\tau-1)\,b(v)-2\ge\log_2D$. So $X=2^{H-1}$ has
$X\ge2^{b(v)}D>Dv$, and $P(\alpha,\beta)$ applies: at least
$X^\alpha/(Dv^\beta)$ odd $x<2^{H-1}$ reach $v$ in at most $DH$ odd
steps. For each take the odd terms from $x$ to $v$ as its *path*, which
its start determines because $v$ is nonperiodic. If
$3\mid x$, then $x\ne v$; replace $x$ by $S(x)$ and shorten the path by
its first term. After this every start is odd and prime to 3. It is
below $2^H$, since $S(x)\le(3x+1)/2<2^H$.

A start $u$ comes from at most $H$ of the $x$. These are $u$ itself and
the parents $x<2^{H-1}$ of $u$. For a parent,
$2^eu=3x+1<3\cdot2^{H-1}<2^{H+1}$, so $e\le H$, and the exponents have
one parity. That is at most $1+\lceil H/2\rceil\le H$ integers, for
$H\ge2$. Let $\mathcal P(v)$ be the set of the distinct starts, each
with its path. As $\beta\ge0$ and $v<2^{b(v)}$,
$$
 |\mathcal P(v)|\ge N:=\frac{2^{\alpha(H-1)-\beta b(v)}}{D\,H}. \tag{8}
$$
Every odd term on a path is prime to 3: the first by the shortening,
the others as values of $S$.

**One step down.** Suppose that some path of $\mathcal P(v)$ has an odd
term with at most $\eta\,b(v)$ bits. Let $v'$ be the least odd term of
that path. Then $v'$ is prime to 3, $b(v')\le\eta\,b(v)$, and $v$,
hence $v_0$, is on its orbit. The odd terms from $v'$ to $v$ are at
least $v'$, so they have at least $b(v')>\eta\,b(v')$ bits. The odd
terms from $v$ to the end have more than
$\eta\,b(v)\ge b(v')$ bits. So $v'$ is a root, and $v$ is reached from
it in at most $DH\le D\eta\,b(v)/\tau$ odd steps.

**The last root.** Start at $v_0$ and step down while a step is
possible. The bit lengths of the roots are positive integers that
decrease by a factor at most $\eta$, so the steps end. Let $v$ be the
last root. Every odd term of every path of $\mathcal P(v)$ has more
than $\eta\,b(v)$ bits. The number of odd steps from $v$ to $v_0$ is at
most
$$
 \sum_{k\ge0}\frac{D\eta}\tau\,\eta^k\,b(v_0)
 =\frac{D\eta}{\tau(1-\eta)}\,b(v_0). \tag{9}
$$

**The starts.** Let $x$ be a start in $\mathcal P(v)$ at the last root
$v$, with $H$ as in (7). Its orbit runs along its path to $v$, then to
$v_0$, to $t_0$, to $y$, and through the list. Let $p$ be the number of
odd terms before $y$ and $j'=j+p$. The path has at most $DH$ steps, (9)
bounds the steps from $v$ to $v_0$, and there are $r+1$ steps from
$v_0$ to $y$. Here $H\le b(v)/\tau\le b(v_0)/\tau$, and for $b(y)$ large
$b(v_0)\le2b(y)$ and $r+1\le b(y)$. So
$$
 p\le\frac{D}{\tau}b(v_0)+\frac{D\eta}{\tau(1-\eta)}b(v_0)+r+1
 \le C\,b(y),\qquad
 \mu j\ge\mu K\,b(y)\ge\Bigl(5+\frac1{16}\Bigr)p. \tag{10}
$$

The first $j'$ odd terms of $x$ form a core for which $x$ is counted by
$D_\tau(b(x))$, as follows.

*No repeat.* First, the $j'$ odd terms are distinct. Let two of them,
at the indices $i<i'$, be equal. If $i\le p-1$, then
$S^{p-1}(x)=t_0$ and
$S^{p-1+(i'-i)}(x)=S^{p-1-i}(S^{i'}(x))=S^{p-1-i}(S^i(x))=t_0$, so
$t_0$ is periodic, which it is not. If $i\ge p$, both are terms of
the list, which are distinct. Now let two states, at times $s<s'$ up
to the time of the end, be equal. The first odd states at or after
$s$ and $s'$ are then equal, and both come no later than the end. So
they are one and the same odd term $w$, and the two states are
$2^kw$ and $2^{k'}w$ with $k>k'\ge0$. These differ, a contradiction.

*Every suffix passes at $9/4$.* A suffix that starts in the list is a
suffix of the list, which passes at $a>9/4$. A suffix that starts at
an index $i<p$ holds the list and $q=p-i\le p$ further terms, and its
gaps are at most $g(0,j)+q$, one for each further term at most. By
(3) and (10),
$$
 4(j+q)-9\,(g(0,j)+q)>\Bigl(\frac1{16}+\mu\Bigr)j-5p>0 .
$$

*The gap count.* The same estimate at $i=0$, with (10), gives
$$
 4j'-9\,G_{j'-1}>\Bigl(\frac1{16}+\mu\Bigr)j-5p
 \ge\frac{j+p}{16}=\frac{j'}{16},
$$
where $G$ is counted from $x$. By (1), $16\,G_{j'-1}\le7j'$.

*The length.* $b(x)\le H\le b(v_0)/\tau\le2b(y)/\tau$ and
$j'\ge K\,b(y)\ge32\,b(y)/\tau$, so $j'\ge16\,b(x)$.

*The floor.* The odd terms from $x$ to $v$ have more than
$\eta\,b(v)$ bits because $v$ is the last root, and those from $v$ to
the end because $v$ is a root. By (7),
$\eta\,b(v)\ge\tau H\ge\tau\,b(x)$.

So $x$ is counted by $D_\tau(b(x))$. Moreover $b(x)\le H$, and $x>Y$
because $v_0$ is on the orbit of $x$.

## 5. The count

By (8) at least $N$ integers $x$ are obtained. Their bit lengths lie
between $\log_2Y$ and $H$. So there is an $h$ with
$\log_2Y\le h\le H$ and $D_\tau(h)\ge N/H$. By (7),
$b(v)<\tau(H+1)/\eta$, so
$$
 \log_2\frac NH\ge\Bigl(\alpha-\frac{\beta\tau}\eta\Bigr)H
 -\alpha-\frac{\beta\tau}\eta-\log_2D-2\log_2H . \tag{11}
$$
Suppose $\alpha-\beta\tau/\eta>0$. As $Y\to\infty$ also $H\to\infty$,
since $H>\eta\,b(v)/\tau-1\ge(\eta/\tau)\log_2Y-1$, while $D$ is fixed.
So for $Y$ large the right side of (11) is positive, and $h\le H$ gives
$$
 \frac{\log_2(1+D_\tau(h))}h\ge\frac{\log_2(N/H)}H
 \ge\alpha-\frac{\beta\tau}\eta-o(1),\qquad h\ge\log_2Y .
$$
Hence $d_\tau\ge\alpha-\beta\tau/\eta$. If
$\alpha-\beta\tau/\eta\le0$ this holds too, since $d_\tau\ge0$. The
number $\eta$ was any number in $(\tau,1)$. Letting $\eta\to1$ gives
$d_\tau\ge\alpha-\beta\tau$, which is clause (a). $\blacksquare$

## 6. The input of L13795

Put $H_0=3750000000$. The first sentence of L13795 at $e=0$ says: for a
positive odd $z$ prime to 3 and a real $X$ with
$\log_2(X/z)\ge H_0+2^{27}$, at least $X/(2^{H_0}z)$ odd integers $x$
in $(X/4,X)$ first reach $z$ within $\ln(x/z)/\ln(4/3)$ Syracuse steps.
At $e=0$ there is one residue class and the condition
$0\le e\le(\log_2(X/z)-H_0)/2048$ holds. A Syracuse step on odd
integers is the map $S$.

Put $D=2^{H_0+2^{27}}$. If $v$ is odd and prime to 3 and $X\ge Dv$,
then $\log_2(X/v)\ge H_0+2^{27}$, and L13795 gives at least
$X/(2^{H_0}v)\ge X/(Dv)$ odd $x<X$ with $S^p(x)=v$ for some
$$
 p\le\frac{\ln(x/v)}{\ln(4/3)}=\frac{\log_2(x/v)}{2-\log_23}
 \le3\log_2X\le D\log_2X .
$$
The middle inequality holds because $27<32$ gives
$2-\log_23>1/3$. This is $P(1,1)$.

Clause (a) with $\alpha=\beta=1$ gives $d_\tau\ge1-\tau$ for every
$0<\tau<1$ when some $a>16/7$ is not admissible. So if
$d_\tau<1-\tau$ for one $\tau$, every real $a>16/7$ is admissible. In
particular $7/3$ is, since $16/7<7/3$. Clause (a) of L13523 says that
an admissible slope at most $7/3$ gives L527. This is clause (b).
$\blacksquare$

**Other sources of the input.** These are not used above.
[[theory/models_computation/tao_power_rate/L13782_first_visits_in_ternary_classes/_index|L13782]]
at $e=0$ gives $P(1,1)$ as well, with $D=2^{2^{256}}$, by the same
lines. Its statement has $X\ge Dz$, the count $X/(Dz)$ and the same
bound on the steps. The two inputs of L13529(b) also have the form $P$:
[[theory/models_computation/moving_scale_hubs/L5432_boxed_floor_mod243/_index|L5432]]
gives $P(21/32,21/32)$ with $D=2^{46}$, and
[[theory/g2_divergence/L13522_counted_predecessor_paths_arc_bound/_index|L13522]]
gives $P(1,25/11)$ with $D=2^{2^{2^{163}}}$. So clause (a) contains both
terms of L13529(b).

## 7. No input of this form gives more

Let $P(\alpha,\beta)$ hold with the constant $D$, and fix
$0<\tau<1$. Let $X$ be so large that $X^{1-\tau}\ge D$ and
$V=X^\tau\ge6$. The odd integers $v\le V$ prime to 3 are those that are
1 or 5 modulo 6, and there are at least $V/3-1\ge V/6$ of them. Each
has $X\ge Dv$. So the number $A$ of pairs $(x,v)$ with $x<X$ odd, $v$ as
above, and $S^p(x)=v$ for some $0\le p\le D\log_2X$ satisfies, as
$\beta\ge0$,
$$
 A\ \ge\ \frac V6\cdot\frac{X^\alpha}{D\,V^\beta}
 =\frac{X^{\tau+\alpha-\beta\tau}}{6D} .
$$
On the other side, each $x$ is in at most $D\log_2X+1$ pairs, one for
each $p$ at most, and there are at most $X$ odd $x<X$. So
$A\le X\,(D\log_2X+1)$. Letting $X\to\infty$ gives
$\tau+\alpha-\beta\tau\le1$, which is clause (c). $\blacksquare$

## 8. What was checked by program

The [[theory/spine_potential/L15000_depth_count_threshold_one_half/evidence/_index|evidence]]
checks the constants, the bound (11) with explicit constants at explicit
sizes of the root, section 3 on small $y$, the multiplicity of the
shortened starts, section 4 on planted lists of 1080 to 2100 odd terms
with nearly as many further arcs as (10) allows, and the number of
targets in section 7. It cannot test clause (a) or (b). They start from
a slope that fails, and none is known.
