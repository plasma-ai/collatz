---
name: theory/spine_potential/L13528_starts_above_floor_counts/_proof
desc: |
  Proof of the claim: the setting, the product that encloses the starts
  of one target and one clock, the starts that attain the exponent, the
  blocks of parities that bound the starts above the floor for 16H odd
  terms, the meetings with one orbit, the constants, and what the
  argument uses.
tags: []
sources: []
created: 2026-12-01T14:53:05Z
updated: 2026-12-09T08:21:53Z
---

# theory/spine_potential/L13528_starts_above_floor_counts/_proof

[[theory/spine_potential/L13528_starts_above_floor_counts/_index|..]]

This page holds the argument for
[[theory/spine_potential/L13528_starts_above_floor_counts/_index|L13528]].
It is author-recorded. Section 2 uses section 1 of the proof page of
[[theory/spine_potential/L13523_power_saving_run_slope_reduction/_proof|L13523]],
cited as R1.

## Setting

$T(x)=x/2$ for even $x$ and $T(x)=(3x+1)/2$ for odd $x$, on the positive
integers. On odd $y$, $S(y)=(3y+1)/2^{v_2(3y+1)}$, the next odd term of
the orbit of $y$. $b(y)=\lfloor\log_2 y\rfloor+1$ is the bit length. For
an odd $x$ write

$$
y_i=S^i(x),\qquad e_i=v_2(3y_i+1),\qquad s_p=\sum_{i<p}e_i .
$$

An odd start of $H$ bits is an odd $x$ with $2^{H-1}\le x<2^H$. A floor
is an integer $M\ge1$. The start $x$ *reaches $w$ at the clock $p$ above
$M$* when $y_p=w$ and $y_i\ge M$ for every $i<p$; nothing is asked of
$w$. The orbit of $n$ is the set $\mathcal O(n)=\{T^k(n):k\ge0\}$.
$H_2(\lambda)=-\lambda\log_2\lambda-(1-\lambda)\log_2(1-\lambda)$ is the
binary entropy, and

$$
I=1-H_2(3/5)=0.0290494\ldots,\qquad c=1-\tfrac35\log_2 3=0.0490224\ldots
$$

**The theorem.**

- **(a)** Let $H\ge1$, $M\ge1$ and $0\le p\le M$ be integers and $w$ an
  odd integer. At most $2+2^{H-1}p/M$ odd starts of $H$ bits reach $w$ at
  the clock $p$ above $M$.
- **(b)** Let $W$ be a finite set of odd integers and $0\le P\le M$. At
  most $|W|\,(P+1)\,(2+2^{H-2}P/M)$ odd starts of $H$ bits reach a member
  of $W$ at some clock $p\le P$ above $M$. So for fixed $0<\tau<1$, with
  $M=2^{\lfloor\tau H\rfloor}$, $|W_H|\le2^{\sigma H+o(H)}$ and
  $P_H=2^{o(H)}$, their number is at most
  $2^{(\min(1,\,1-\tau+\sigma)+o(1))H}$.
- **(c)** The exponent of (b) is attained. For all real $0<\tau<1$,
  $0\le\sigma\le1$ and $\varepsilon>0$, and every large $H$, there is a
  set $W$ of at most $2^{\sigma H}$ odd integers such that at least
  $2^{(\min(1,\,1-\tau+\sigma)-\varepsilon)H}$ odd starts $x$ of $H$ bits
  have $y_p\in W$ for some $p\le3H$ with $b(y_i)>\tau H$ for every
  $i\le p$.
- **(d)** Let $0<\tau<1$ and let $H$ satisfy
  $\lfloor\tau H\rfloor\ge195$ and $16H\le2^{\lfloor\tau H\rfloor}$. The
  number of odd starts $x$ of $H$ bits with
  $y_i\ge2^{\lfloor\tau H\rfloor}$ for every $0\le i<16H$ is at most
  $6300\,H^2\,2^{(1-I\tau)H}$.
- **(e)** Let $\tau$ and $H$ be as in (d), $M=2^{\lfloor\tau H\rfloor}$,
  and $n\ge1$. The number of odd starts $x$ of $H$ bits that reach some
  member of $\mathcal O(n)$ at some clock above $M$ is at most
  $6700\,H^2\,2^{(1-\tau/40)H}$. For $R$ integers $n_1,\ldots,n_R$ the
  number that reach a member of some $\mathcal O(n_r)$ above $M$ is at
  most $6700\,R\,H^2\,2^{(1-\tau/40)H}$.

In (c) and (d) the condition $b(y)>\tau H$ is the same as
$y\ge2^{\lfloor\tau H\rfloor}$. The bounds of (a), (b) and (e) do not
depend on the size of the target, on what the orbit does after it, or
on whether the orbit repeats.

## 1. The product and the enclosure

**The product.** For odd $y$, $2^{e}S(y)=3y+1=3y\,(1+1/(3y))$ with
$e=v_2(3y+1)$. Multiplying along the first $p$ odd terms of $x$,

$$
2^{s_p}\,y_p=3^p\,x\prod_{i<p}\Bigl(1+\frac1{3y_i}\Bigr). \tag{1}
$$

Put $U=2^{s_p}y_p/3^p$. If $y_i\ge M$ for every $i<p$, then

$$
x\le U\le x\,\Bigl(1+\frac1{3M}\Bigr)^p\le x\,e^{p/(3M)} . \tag{2}
$$

**Clause (a).** Fix $w$ and $p\le M$, and let $x$ be an odd start of
$H$ bits that reaches $w$ at the clock $p$ above $M$. By (2), with
$e^{p/(3M)}\le e^{1/3}<3/2$,

$$
2^{H-1}\le U<\tfrac32\,2^{H} .
$$

Here $U=2^{s}w/3^p$ with $s=s_p$ an integer, and the values of $U$ for
successive $s$ differ by the factor 2. An interval $[X,4X)$ contains at
most two of them, so at most two values of $s$ occur. Fix one. By (2),
$x$ lies in the interval $[U e^{-p/(3M)},\,U]$, whose length is at most

$$
U\,\frac{p}{3M}<\tfrac32\,2^H\,\frac{p}{3M}=2^{H-1}\,\frac pM .
$$

A real interval of length $\ell$ contains at most $1+\ell/2$ odd
integers. So each value of $s$ gives at most $1+2^{H-2}p/M$ starts, and
the two values give at most $2+2^{H-1}p/M$. $\blacksquare$

**Clause (b).** Sum (a) over the members of $W$ and over
$0\le p\le P$:

$$
\sum_{p=0}^{P}\Bigl(2+2^{H-1}\frac pM\Bigr)
=(P+1)\Bigl(2+2^{H-2}\frac PM\Bigr).
$$

With $M=2^{\lfloor\tau H\rfloor}$, $|W_H|\le2^{\sigma H+o(H)}$ and
$P_H=2^{o(H)}$ this is $2^{(1-\tau+\sigma+o(1))H}$, and there are only
$2^{H-2}$ odd starts of $H$ bits. $\blacksquare$

The enclosure is the counting step of R1, where it bounds the starts
behind a first failed block; the identity (1) is also clause (b) of
[[theory/g2_divergence/b1/L10_parity_words_above_floor/_index|L10]].

## 2. The exponent is attained

R1 states the following, for any fixed $\eta\le1/50$ and every
$B\ge B_0(\eta)$. Outside a set of at most
$C_\eta 2^{(1-\delta_\eta)B}$ odd starts of $B$ bits, with
$\delta_\eta>0$, the odd orbit $y_0,y_1,\ldots$ of the start has an
index $p_0=\kappa B+O(\eta B)$, $\kappa=1/(2-\log_2 3)=2.40942\ldots$,
with $b(y_{p_0})\le2\eta B$, and the arcs before $p_0$ are covered by
blocks. A block enters at an odd term of some bit length $h\le B$ and
satisfies, at every length $l$ up to $\lfloor h/8\rfloor$ counted from
its entry, $|\sum_{i<l}e_i-2l|\le\eta h$; the arcs it contributes are
its first $l^*$ arcs, for some $l^*\le\lfloor h/8\rfloor$. Subtracting
the bound at two successive lengths gives, for every arc before $p_0$,

$$
e_i\le2+2\eta h\le2+2\eta B . \tag{3}
$$

This is a property of the proof of R1, not of its displayed statement.

**Proof of (c).** Fix $\tau,\sigma,\varepsilon$ and put
$\varepsilon'=\min(\varepsilon/2,(1-\tau)/2)$. Take
$\eta\le\min(1/50,\tau/3,\varepsilon'/4)$ so small that $p_0\le3B$ for
large $B$, which is possible since $\kappa<3$. Let $H$ be large and let
$x$ be an odd start of $H$ bits outside the exceptional set. Let $i^*$
be the least index with $b(y_{i^*})\le(\tau+\varepsilon')H$. It exists
and is at most $p_0$, because $b(y_{p_0})\le2\eta H<\tau H$; and
$i^*\ge1$, because $b(y_0)=H$. From $y_{i+1}>y_i/2^{e_i-1}$ and (3),

$$
b(y_{i^*})\ge b(y_{i^*-1})-e_{i^*-1}+1
>(\tau+\varepsilon')H-1-2\eta H\ge\tau H
$$

once $\varepsilon'H\ge2$. Every earlier odd term has more than
$(\tau+\varepsilon')H$ bits. So $x$ reaches $w(x)=y_{i^*}$ at a clock at
most $3H$, with every odd term through the arrival above $\tau H$ bits,
and $w(x)$ has at most $(\tau+\varepsilon')H$ bits.

For large $H$ at least $2^{H-3}$ odd starts of $H$ bits are outside the
exceptional set. Their targets $w(x)$ take at most
$N\le2^{(\tau+\varepsilon')H}$ values. Let $W$ be the
$K=\min(\lfloor2^{\sigma H}\rfloor,N)$ values that receive the most
starts. They receive at least $(K/N)\,2^{H-3}$ starts. If $K=N$ this is
$2^{H-3}$. Otherwise $K\ge2^{\sigma H-1}$ and it is at least
$2^{(1-\tau+\sigma-\varepsilon')H-4}$. Both exceed
$2^{(\min(1,1-\tau+\sigma)-\varepsilon)H}$ for large $H$.
$\blacksquare$

## 3. The starts that stay above the floor for 16H odd terms

Let $\tau$ and $H$ be as in clause (d), $m=\lfloor\tau H\rfloor$ and
$M=2^m$.

**The parities of one shell.** The first $N$ parities of the orbit of
an integer depend only on its residue modulo $2^N$, and the map from
residues to parity words is a bijection: clause (A) of
[[theory/g0_cycles/L118_joint_local_blindness/_index|L118]]. (This is the classical parity-vector residue bijection of [[../library/terras_1976_stopping_time_problem/theorem_1_2|Terras (1976), Theorem 1.2 with Corollary 1.3]], also [[../library/everett_1977_iteration/_index|Everett (1977), Theorem 1]]; attribution only.) The
integers of $h$ bits are $2^{h-1}$ consecutive integers, two complete
systems of residues modulo $2^{h-2}$. So every word of $h-2$ parities
is the word of exactly two integers of $h$ bits.

**Blocks.** A *head* is an odd $z\ge M$; put $h=b(z)$ and $q=h-2$, so
$q\ge194$. Let $a$ be the number of odd terms among
$T^0(z),\ldots,T^{q-1}(z)$; they are $u_0=z,u_1,\ldots,u_{a-1}$ with
$u_i=S^i(z)$, and $u_a=S^a(z)$ is the first odd term at or after time
$q$. The block of $z$ is *heavy* when $a>3q/5$ and *light* otherwise.
It *crosses* when some $u_i$ with $i\le a$ is below $M$.

**A light block that does not cross.** Here $u_a\le T^q(z)$, and by the
product (1) over the $a$ odd terms before time $q$, all at least $M$,

$$
\log_2\frac{T^q(z)}{z}\le a\log_2 3-q+\frac{a}{3M\ln2}
\le-c\,q+\frac{a}{3M\ln2},
$$

since $a\le3q/5$. The last term is below 1. Let $z'$ be the least of
$u_0,\ldots,u_a$, at the index $i'\le a$; it is the next head. Then
$\log_2 z'<\log_2 z-cq+1$, so

$$
b(z)-b(z')>c\,q-2>0 . \tag{4}
$$

The block uses $i'\le3q/5$ odd arcs, and $3q/5\le\tfrac{31}2(cq-2)$ for
$q\ge194$. So

$$
i'\le\tfrac{31}{2}\,\bigl(b(z)-b(z')\bigr). \tag{5}
$$

**The run of blocks.** Start with the head $z_0=x$ and pass from each
light block that does not cross to its next head. By (4) the bit
lengths of the heads decrease strictly, and the heads are at least $M$,
so the run stops: at a block that is heavy, or at a light block that
crosses. Each head is the least odd term of the orbit of $x$ so far,
because each is the least odd term read since the previous head and is
smaller than it. By (5) the head $z_k$ is reached after at most
$\tfrac{31}2(H-b(z_k))$ odd arcs.

**If every block is light.** Then the run stops at a light block that
crosses, at a head $z_k$ of $h$ bits, and the first odd term of $x$
below $M$ comes within $a\le3(h-2)/5$ arcs of $z_k$. Its index is at
most

$$
\tfrac{31}{2}(H-h)+\tfrac35 h\le\tfrac{31}{2}H\le16H-1 .
$$

So a start counted in clause (d) meets a heavy block: at a head $z$ of
$h$ bits, $m<h\le H$, which is $y_i$ for some $i\le\tfrac{31}2H$ with
$y_k\ge z\ge2^{h-1}$ for every $k<i$.

**Counting.** The words of $q$ letters with more than $3q/5$ ones number
at most $2^{qH_2(3/5)}$, the standard bound for the tail of the binomial
distribution. So the heavy heads of $h$ bits number at most
$2\cdot2^{(1-I)(h-2)}\le2^{(1-I)h}$. By clause (a) with the floor
$2^{h-1}$, which is at least $16H$, the starts of $H$ bits that reach a
given $z$ at the clock $i$ above $2^{h-1}$ number at most
$2+2^{H-h}i$. Summing over $0\le i\le\tfrac{31}2H$ gives at most
$32H+124H^2\,2^{H-h}$ starts per heavy head, for $H\ge2$. Hence the
number counted in (d) is at most

$$
\sum_{h=m+1}^{H}2^{(1-I)h}\bigl(32H+124H^2\,2^{H-h}\bigr)
\le66H\,2^{(1-I)H}+\frac{124H^2}{1-2^{-I}}\,2^{H-I(m+1)} .
$$

Since $m+1>\tau H$ and $66H\le33H^2$, this is at most
$(33+124/(1-2^{-I}))\,H^2\,2^{(1-I\tau)H}<6300\,H^2\,2^{(1-I\tau)H}$.
$\blacksquare$

**The same argument at another threshold.** With "more than $\lambda q$
odd parities" in place of $3q/5$, for $1/2<\lambda<1/\log_2 3$, the
drop per block is about $(1-\lambda\log_2 3)\,q$, the horizon $16H$
becomes $KH$ for any $K>\lambda/(1-\lambda\log_2 3)$, and the saving is
$1-H_2(\lambda)$. As $\lambda\to1/\log_2 3$ the horizon grows without
bound and the saving tends to $1-H_2(1/\log_2 3)=0.05004\ldots$ This
remark is not part of the claim and its constants are not worked out.

## 4. All meetings with one orbit

Let $\tau$, $H$, $m$, $M$ be as in section 3, and $n\ge1$.

**The orbit below a bound.** Let $x_0,\ldots,x_L$ be pairwise distinct
with $x_{i+1}=T(x_i)$. By
[[theory/models_computation/pair_trace/L6000_finite_prefix_reciprocal_bound/_index|L6000]],
at most $4\cdot2^{39k/40}$ of them are at most $2^k$. If the orbit of
$n$ never repeats, this holds for each of its finite prefixes; if it
repeats, $\mathcal O(n)$ is the list of its terms before the first
repeat. In both cases

$$
\#\{v\in\mathcal O(n):v\le2^k\}\le4\cdot2^{39k/40}\qquad(k\ge0). \tag{6}
$$

**Proof of (e).** Let $x$ be an odd start of $H$ bits that reaches
$y_p\in\mathcal O(n)$ above $M$. Either some odd term among the first
$16H$ of $x$ is below $M$, or none is.

*First case.* Let $z=y_q$ be the first odd term below $M$, $q\le16H-1$.
Then $p\le q$, since $y_i\ge M$ for $i<p$. So $z$ is a term of the
orbit of $y_p$, hence $z\in\mathcal O(n)$, and $z<2^m$. By (6) there
are at most $4\cdot2^{39m/40}$ such $z$. The start $x$ reaches $z$ at
the clock $q$ above $M$, and $q\le M$. By clause (a), the starts for one
$z$ number at most

$$
\sum_{q=1}^{16H-1}\Bigl(2+2^{H-1}\frac qM\Bigr)\le32H+64H^2\,2^{H-m} .
$$

So the first case has at most
$128H\,2^{39m/40}+256H^2\,2^{H-m/40}$ starts. With
$\tau H-1<m\le\tau H$ this is at most
$(64+256\cdot2^{1/40})\,H^2\,2^{(1-\tau/40)H}<325\,H^2\,2^{(1-\tau/40)H}$.

*Second case.* The start is counted in clause (d): at most
$6300\,H^2\,2^{(1-I\tau)H}$ starts, and $I>1/40$.

The two cases give $6625<6700$. For $R$ orbits the first case is
multiplied by $R$ and the second is not. $\blacksquare$

A finite stretch $x_0,\ldots,x_L$ of an orbit is a subset of
$\mathcal O(x_0)$, so (e) bounds the starts that meet the stretch, at
any of its odd terms and at any clock.

## 5. What was checked by program

The [[theory/spine_potential/L13528_starts_above_floor_counts/evidence/_index|evidence]]
computes the constants of this page in ball arithmetic and in integers;
checks the entropy bound of section 3 in integers for word lengths up
to 1000, and the count of heavy heads on whole shells; checks clause
(a) and the two sides of (2) on every odd start of 10 to 16 bits at
three floors; computes on the whole shells of 18, 20, 21 and 22 bits
the largest number of starts for one target and for one orbit; and runs
the blocks of section 3 on large pseudo-random starts, with the
inequalities (4) and (5) and the bound on the first odd term below the
floor. Clauses (b) to (e) are asymptotic, and no program tests them.

## 6. What the argument uses, and what it does not give

**Uses.** The product (1), which is elementary. The parity bijection,
clause (A) of L118, in section 3. The census of one orbit, L6000, by
its statement, in section 4. Section 1 of the proof of L13523, through
its proof, for clause (c) only: the starts that reach a small odd value
on a path of blocks whose single exponents are bounded by (3).

**Does not give.**

- **Nothing about what follows the target.** The bounds count arrivals.
  They hold for every continuation, and they do not see whether a
  continuation has a surplus of odd terms.
- **No sharpness for (d) and (e).** The exponents $1-I\tau$ and
  $1-\tau/40$ are what this argument gives at the threshold $3/5$ and
  with L6000. The remark at the end of section 3, and the stronger
  censuses of one orbit that the corpus has, would change both; none of
  that is claimed here.
- **Clause (c) is for clocks up to $3H$.** For unbounded clocks, clause
  (d) shows only that the starts that stay above the floor for $16H$
  odd terms are few.
- **No start is excluded.** Each clause bounds a number of starts. A
  single start with a long stretch above the floor is compatible with
  all of them.
