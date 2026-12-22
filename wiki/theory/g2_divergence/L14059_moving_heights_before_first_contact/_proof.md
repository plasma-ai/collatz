---
name: theory/g2_divergence/L14059_moving_heights_before_first_contact/_proof
desc: |
  Count target residues by a second moment. Separate their
  least sources by a later drop.
tags: []
sources: []
created: 2026-12-17T14:50:45Z
updated: 2026-12-17T14:50:45Z
---

# theory/g2_divergence/L14059_moving_heights_before_first_contact/_proof

[[theory/g2_divergence/L14059_moving_heights_before_first_contact/_index|..]]

***

## Two binary clocks

Write $\theta=\log_2 3$. The following strict margins will suffice:
$$
 1.5849<\theta<1.5850,\quad .63092<\alpha<.63094,\quad
 .05<\eta<.051,\quad (1-\theta/2)/2>.102 .
$$
For the entropy bounds use monotonicity of $1-H_2$ above $1/2$
at the two displayed endpoints for $\alpha$. These comparisons
follow, for example, by taking twenty terms for $\ln u$ with
$t=(u-1)/(u+1)$ in $2\sum_{j\ge0}t^{2j+1}/(2j+1)$ and error at
most $2|t|^{41}/(41(1-t^2))$.

On a parity word put $J_i$ equal to the number of ones before date
$i$ and $G_i=3^{J_i}2^{-i}$. For the corresponding start $n$,
$$
 0\le T^i n-G_i n\le(3/2)^i-1 .
$$
This follows by induction. Length-$i$ words occur once per
binary period $2^i$, since adding $2^i$ preserves the first $i$
bits and changes the next site by the odd number $3^{J_i}$.
Hence a set of words of fair probability $p$ gives at most
$(X+2^i)p$ starts through $X$.

## Surviving a whole prefix

Set $Z_i=J_i-\alpha i$. Under independent bits with one-probability
$\alpha$, this is a centered walk of variance $\alpha(1-\alpha)$
per step. Under that law either $Z$ or its negative stays above
or at $-h$ through $m$ steps with probability $O((1+h)/\sqrt m)$
for $h\ge0$, for each choice of sign. Indeed stop the chosen walk
below $-h$ or at or above $\sqrt m$, capped at $m$. For the
stopped value $V$ and date $D$,
$$
 \mathbb E V=0,\qquad
 \alpha(1-\alpha)\mathbb E D=\mathbb E V^2
 \le(h+1)(\sqrt m+1).
$$
The last inequality uses $(V+h+1)(\sqrt m+1-V)\ge0$.
Survival requires $D=m$ or $V\ge\sqrt m$. Apply Markov's
inequality to $D$ and $V+h+1$.

For $\min_{i\le m}Z_i\ge-1$ and $Z_m\in[r-1,r)$, integer $r\ge0$,
the first $\lfloor m/3\rfloor$ steps stay at or above $-1$.
The last $\lfloor m/3\rfloor$ increments, read in reverse, have
partial sums at most $r+1$. These constraints on disjoint blocks
cost $O((r+2)/m)$ together. Given the outer blocks, the middle
sum must lie in an interval of length one. Its probability is
$O(m^{-1/2})$ by the binomial point bound. The ratio of fair
to centered word probabilities is
$$
 2^{-\eta m}\left(\frac{1-\alpha}{\alpha}\right)^{Z_m}.
$$
Summing the geometric factor against $r+2$ gives
$$
 \Pr_{\rm fair}\left(\min_{i\le m}Z_i\ge-1\right)
 \ll 2^{-\eta m}m^{-3/2}.                                  \tag{3}
$$

## Upper count and terminal descent

We may take $B(X)\ge2$. Choose integers $d\to\infty$ with
$d=o(I)$ and $2^{\eta d}B(X)=o(X^\eta I^{3/2})$. For example take
the integer part of the smaller of $\sqrt I$ and
$\log_2(X^\eta I^{3/2}/B(X))/(2\eta)$. Set $l=I-d$.
Discard $n\le X^{.6}$ at cost $o(X/R)$. For all other starts the
relative additive error through $I$ is at most
$\delta_X=X^{\theta-1-.6}=o(1)$.

If $P(n)\ge R$ and the first crossing is later than $l$, the
path has no descent through $l$, since any lower state supplies
a smaller visitor. Hence $G_i\ge1/2$ and $Z_i\ge-1$ throughout
that prefix. By (3) this costs $O(X2^{-\eta l}l^{-3/2})=o(X/R)$.
Every earlier crossing, including date $l$, requires
$G_i\ge R-\delta_X$ by date $l$. Under fair bits $G_i$ is a
nonnegative martingale starting at one. Stopping at this level
or at $l$ bounds the count by $(X+2^l)/(R-\delta_X)$.
As $2^l=o(X)$, this proves the upper bound in (1).

Among the starts counted on the right of (1), only $o(X/R)$
can fail descent at $I$. Indeed, it remains to treat crossings by
$l$ with $Z_I\ge-1$. On this event the ratio of fair to centered
probability is $O(2^{-\eta I})$. For $R\le X^{\eta/2}$ this alone
suffices. For larger $R$ the earlier crossing also requires
$\max_{i\le I}Z_i\ge\log_3(R-\delta_X)\gg I$. Under the centered
law this costs $O(Ie^{-c'I})$ for an absolute $c'>0$, by bounded
independent concentration at each date. Completing the final
period of length $2^I$ gives the claimed error uniformly.

## Targets with a small source

Under independent bits with probability $3/4$ of one,
$\log_2 G_i$ has drift $(3/4)\theta-1>1/6$. By the strong law
there is a fixed $b\in(0,1)$ such that the event
$G_i\ge b2^{i/6}$ for all $i\ge0$ has probability at least $1/2$.
Stop at the first $G_s\ge R$. Retain words obeying this lower
barrier through $s$. Their biased mass is at least $1/2$.
For each such word $w$ with $j$ ones write $G(w)=G_s$. Then
$$
 s\le6\log_2 R+O(1),\qquad R\le G(w)<3R/2,\qquad 3^j=O(R^7).
$$
Given a target $y$ the only possible source with this word is
$$
 \frac y{G(w)}-S(w),\qquad
 S(w)=\sum_{0\le i<s:\ w_i=1}\frac1{3G_i}
 \le C_0=\frac1{3b(1-2^{-1/6})}.
$$
Indeed dividing each affine step by its new multiplier and
summing gives the formula. Integrality specifies one residue of
$y$ modulo $3^j$ since $3^j S(w)$ is integral. It also suffices
whenever the source is positive. One realizing source exists by
binary coding, and changing the target by $3^j$ changes the
source by a whole period $2^s$.

Put $Y=RX$. For $Y/2<y\le Y$ every such source exceeds
$X/3-C_0$ and is strictly below $y/R\le X$, since $S(w)>0$.

## A second moment in the target

Let $M$ be the largest $j$ among the retained words. On a uniform
residue modulo $3^M$ let $N$ count the words admitted by integrality.
Their biased probabilities are $G(w)^2 3^{-j}$, so
$\mathbb E N=\sum_w 3^{-j}\ge2/(9R^2)$.

Condition on admitting one word of odd count $j$. Another compatible
word with $j+h$ ones, $h\ge0$, has conditional probability $3^{-h}$.
Its length is fixed by $h$ since the multipliers with that count
are spaced by a factor two and lie in $[R,3R/2)$.
Cut this word immediately after its first $h$ ones, with the
empty prefix if $h=0$. For a fixed prefix $z$ of length $a$, the
suffixes $u$ have the same length and $j$ ones. The source
of the suffix is integral, so $S(u)$ has a fixed fractional part:
$y$ is fixed modulo $3^j$ and $G(u)$ is fixed. These offsets
are distinct, since equal offsets give the same suffix source
at the same sufficiently large target in that residue, forcing
identical parities. The barrier in the whole word gives
$$
 0\le S(u)\le C_0G(z)2^{-a/6},\qquad G(z)2^{-a/6}\ge b .
$$
Thus the number is at most $(b^{-1}+C_0)G(z)2^{-a/6}$.
Multiplication by $3^{-h}$ leaves a bound $O(2^{-a}2^{-a/6})$.
Across all $h$ there are at most $2^a$ such prefixes at length
$a$, since the prefix fixes $h$. Sum over $a$ and allow both
orders of the pair to obtain $\mathbb E N^2\ll\mathbb E N$.
By Cauchy-Schwarz the admitted fraction is at least $c_0/R^2$
for some absolute $0<c_0<1$.

## Removing duplicates

Independently impose binary conditions on the target $y$ through
$t=\lfloor I/2\rfloor$. Require two initial halvings, and from
the second site require the subsequent multiplier to stay below
$3/2$ through date $t$. The fair probability is at least $1/12$
by the same martingale inequality. Also require
$G_t<c_0/(200R^2)$ on the target path. This extra condition
loses $o(1)$ in fair probability. The mean of $\log_2 G_t$ is
$-(1-\theta/2)(\log_2 X)/2+O(1)$ and its variance is $O(I)$,
whereas the threshold is at least $-.102\log_2 X+O(1)$ since
$R\le X^{.051}$ eventually.

Thus at least $1/24$ of binary residues qualify. Complete periods
of $2^t3^M=O(X^{.5}R^7)=o(Y)$ inside $(Y/2,Y]$ give at least
$(1-o(1))c_0Y/(48R^2)$ targets by coprimality.
Their first $t$ successors are at most $Y/2$, since after the
two halvings their multipliers are below $3/8$ and the additive
error is $o(Y)$. At date $t$ each is at most $c_0Y/(100R^2)$,
since $(3/2)^t=o(X/R)$.

Group the targets by the least positive source reaching them
at any date. On that source's orbit every site through the first
target arrival has the same least source by continuation. This
applies through the last first arrival in the group. Mark the
site $t$ steps after every first arrival except the last one.
It comes strictly before the next first arrival. Two equal marks
in the same group would make the last first arrival impossible
by periodicity. Equal marks in different groups would have the
same least source. Thus at most $c_0Y/(100R^2)$ targets are
lost by keeping one per source.

Each remaining least source $n$ is at most the admitted source,
hence $n<y/R\le X$. No smaller start meets its orbit through
arrival at $y$, so $P(n)>R$. Removing the $o(X/R)$ qualifying
starts failing descent at $I$ proves the lower bound.

## The crossing word

For either population discard the same $o(X/R)$ exceptional
starts as in the upper bound. At the first actual crossing date
$s\le l$ we have
$$
 R-\delta_X\le G_s\le 3R/2+1/(2n),\qquad s\gg\log R .
$$
There is no need for this date to be the first multiplier crossing.
Under independent bits of one-probability $3/4$, a fixed positive
deviation from the expected frequency of a fixed block in $s$ bits
has probability $O(e^{-c's})$ for some $c'>0$. Split occurrence
positions by their residue modulo the block length to apply the
independent bounded-variable estimate in each class. This covers
both signs of the deviation and the missing final positions.

For each possible $s$ the fair mass of each such word is its
biased mass divided by $G_s$. Completing the last period, the
exceptional count at this date is $O((X/R)e^{-c's})$. Summing
over $s\gg\log R$ gives $o(X/R)$, proving the block law by (1).
For the single bit one this implies $J_s/s\to3/4$ in probability.
Use $\log_2 G_s=J_s\theta-s=\log_2 R+O(1)$ to obtain (2).

## Extension using long survival

Assume the finite-place rational Subspace Theorem as in
[[theory/models_computation/tao_power_rate/L13842_high_binary_digits_and_survival/_index|L13842]].
Take $d=\lfloor\sqrt I\rfloor$, $l=I-d$, $N=I+1$ and
$H=\lfloor(1+\eta/8)N\rfloor$. It suffices to treat $R>X^{\eta/2}$.
Suppose for now $R\le X^{.051}$. Retain only $n>X^{.6}$.

The count with a first crossing by $l$ but no descent at date
$I$ is $O(X^{1-\eta-\epsilon_1})$ for an absolute $\epsilon_1>0$
by the centered excursion estimate above. If the first crossing
is after $l$ but by $H$, use $T(x)\le2x$ to get
$$
 G_l\ge R 2^{-(H-l)}-\delta_X\ge2^{\eta I/4}
$$
eventually. Thus $Z_l\ge\alpha\eta I/4$. The fair to centered
probability ratio alone bounds this count by
$$
 (X+2^l)2^{-\eta l}
 \left(\frac{1-\alpha}{\alpha}\right)^{\alpha\eta I/4}
 =O(X^{1-\eta-\epsilon_2})
$$
for some absolute $\epsilon_2>0$.

Any qualifying later first crossing requires no descent through
$H$. Since $n\le X<2^N$, the long-survival estimate of L13842
bounds the count by $2^{(1-\eta-\epsilon_3)N}$ for some absolute
$\epsilon_3>0$. If the cited horizon is rounded up, use the
smaller fixed extension $\eta/16$, which ends by $H$ for large $N$.

Choose $0<\epsilon<\min(.051-\eta,\epsilon_1,\epsilon_2,\epsilon_3)$.
All three errors are $o(X/R)$ uniformly up to $X^{\eta+\epsilon}$.
The maximal inequality through $l$, the target construction through
$X^{.051}$ and the crossing-word proof are unchanged.
