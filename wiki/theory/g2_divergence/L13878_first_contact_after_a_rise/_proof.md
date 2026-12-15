---
name: theory/g2_divergence/L13878_first_contact_after_a_rise/_proof
desc: |
  Restart a smaller source at its last visit below the start.
  Bound long approaches by counting parity words. For short
  approaches, enumerate the offsets at a cut and bound the
  union of the necessary residue classes.
tags: []
sources: []
created: 2026-12-15T05:57:51Z
updated: 2026-12-15T05:57:51Z
---

# theory/g2_divergence/L13878_first_contact_after_a_rise/_proof

[[theory/g2_divergence/L13878_first_contact_after_a_rise/_index|..]]

***

Use the shortcut map and the sample in the [[theory/g2_divergence/L13878_first_contact_after_a_rise/_index|statement]]. All the estimates below are elementary.

## Long approaches

Put $X=2^m$, $L=\lfloor4m/5\rfloor$ and $U=2^{m+r+1}$. The sample
size is $2^{m-p}$. For $0\le i\le r$ the target
$$
q_i=T^i x=(3/2)^i(x+1)-1
$$
lies in $[X,U)$. Each target value determines at most $r+1$ possible
starts $x$. If a smaller start reaches $q_i$, restart at the last
site $y<x$ before that visit. Then $T^n y=q_i$ for some $n\ge1$
and $T^t y\ge x$ throughout $1\le t\le n$.

Call $1\le u<U$ exceptional if $T^L u\ge X$. There are
$O(U2^{-L/25})$ such integers. Indeed, with $s$ odd departures,
expanding the recurrence gives $T^L u<3^s(U/2^L+1)$ since the
additive terms total at most $3^s\sum_{t<L}2^{t-L}$. Hence
$s\log_2 3>L-r-2$, forcing $s>31L/50$ for large $m$ by
$3^{100}<2^{159}$ and $r/L\le1/80+o(1)$. Under independent bits
with probability $31/50$ of one, each such word has probability
above $2^{-24L/25}$ by $50^{50}<2^{48}31^{31}19^{19}$. Each
length-$L$ word occurs once per $2^L$ consecutive starts. Indeed
adding $2^t$ preserves the first $t$ parities and changes the next
input by a power of three, toggling its parity. This proves
the count.

If $n>L$, the restart $y$ is exceptional. Count exceptional targets
directly. For fixed $y$, its first qualifying nonexceptional target
forces a drop below $X$ within $L$ further steps. No date after
that drop can qualify from this restart for any $x$ in the sample.
Thus at most $L$ nonexceptional dates qualify. The total fraction
lost is $O((r+1)(L+1)2^{r+p-L/25})=o(1)$ uniformly.

## Short approaches

Suppose $n\le L$. There were more than $i$ odd departures because
an odd step multiplies the state plus one by $3/2$ and an even step
cannot increase it. Cut immediately before the first of the last $i$
odd departures, or at the endpoint for $i=0$. Let $z$ be the cut
site and $h$ the number of even departures after the cut. The site
$z$ is odd and its date $t=n-i-h$ is positive. With the odd positions
$k_1<\cdots<k_i$ in the suffix numbered from zero,
$$
2^{i+h}q_i=3^i z+C,\qquad
0\le C=\sum_{v=1}^i 2^{k_v}3^{i-v}\le 2^h(3^i-2^i),
$$
since $k_v\le h+v-1$. Thus
$z=2^h(x+1)-(2^{i+h}+C)/3^i=2^h x+b$ with $0\le b<2^h$.
Use $b=0$ for $h=0$ and odd $b$ otherwise.

As $Ty\ge x$, the first step is odd and $y\ge x/2$. With $s$ odd
departures to $z$, multiplying the step ratios gives
$$
\frac{2^{t+h}}{3^s}
=\frac{2^h y}{z}\prod_{\substack{0\le v<t\\ T^v y\ {\rm odd}}}
\left(1+\frac1{3T^v y}\right)<\exp(2L/(3X)).
$$
Hence $2^{t+h}<3^s$. Equality is impossible and a positive difference
would be below $2^L(1-\exp(-2L/(3X)))=o(1)$ since $t+h\le L$.

## Possible offsets

Put $c=2^h-b$. Subtract $2^h(x+1)$ at the cut. This preserves
the next $i+h$ parities because $2^i$ divides $x+1$. On signed
integers the resulting path starts at $-c$ and ends at
$q_i-3^i(x+1)/2^i=-1$. Therefore $c$ is odd and must reach
one under
$$
 D(v)=
 \begin{cases}
 v/2 & v\text{ even},\\
 (3v-1)/2 & v\text{ odd}
 \end{cases}
$$
with exactly $h$ even moves. Further moves at one are odd.
This necessary condition is independent of $i$.

Here are all offsets satisfying it through level eight.

| $h$ | $b$ |
|---|---|
| 0 | 0 |
| 1 | none |
| 2 | 1 |
| 3 | none |
| 4 | 5 |
| 5 | 17 |
| 6 | 21, 35 |
| 7 | 69, 89 |
| 8 | 85, 141, 177, 179, 203 |

For reproduction start $V_0=\{1\}$. At each $h\ge1$ double
every element of $V_{h-1}$ and close the resulting set under
$v\mapsto(2v+1)/3$ when $v\equiv1\bmod3$. This is $V_h$.
Take the odd elements $c$ and report $2^h-c$. The closure is
finite since the odd inverse strictly decreases above one.
One can also check the list forward by taking each odd $c\le2^h$
and stopping at one or the $(h+1)$st even move. A consecutive
odd run above one terminates since $v_2(v-1)$ drops at each step.

## Counting reverse words

Since $2^{t+h}<3^s$, a first crossing exists. Read inverse letters from $z$, with a one for an odd parent.
Stop at the first length $a$ with $j$ ones such that
$3^j>2^{d}$, where $d=a+h$. The ancestor is
$(2^a z-C)/3^j$. Start at $C=0$ and for a new letter $\eta$
replace $C$ by $2C+\eta3^j$ before incrementing $j$ by $\eta$.
Integrality fixes the single class
$$
                x\equiv(C-2^a b)2^{-d}\pmod{3^j}.
$$
Now its relative cost is $3^{-j}$ plus a bounded point error,
since the binary class has size $2^{m-p}$ and the moduli are
coprime. This counts every ternary class. The envelope
$3^j/4^d$ exceeds the cost $3^{-j}$ at a crossing and is additive
over the two children. Thus every offset at level $h$ costs at
most $4^{-h}$ before rounding. There are at most
$\sum_{h\le L}2^h2^{L-h}=(L+1)2^L$ bounded point errors by
prefix freeness and $t+h\le L$. This one union handles all $i$.

Use this envelope directly for levels five through eight, then
allow all $2^{h-1}$ odd offsets at each higher level. Their cost
is at most
$$
 4^{-5}+2\cdot4^{-6}+2\cdot4^{-7}+5\cdot4^{-8}
 +\sum_{h\ge9}2^{h-1}4^{-h}=\frac{237}{65536}.
$$

## Three short enumerations

For $(h,b)=(0,0),(2,1),(4,5)$ enumerate until the first crossing
or eight letters, testing the crossing first. Pool the stopped
classes over the three offsets and remove duplicates and refinements.
The retained pairs $(j,x\bmod3^j)$ are
$$
 (1,2),\quad(2,4),\quad(4,10),\quad(6,273),\quad(6,592).
$$
Their disjoint mass is $335/729$. Every unfinished class contained
in one of these can be dropped, since further inverse conditions
refine it. The remaining unfinished counts by $j$ are

| $h$ | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 0 | 1 | 4 | 8 | 13 | 8 | 2 | 0 | 0 | 0 |
| 2 | 1 | 8 | 22 | 43 | 48 | 32 | 9 | 0 | 0 |
| 4 | 1 | 4 | 16 | 34 | 46 | 40 | 20 | 5 | 0 |

For a direct reproduction, loop over the 256 eight-bit masks at
each offset, reading low bit first and updating $C$ as above.
At an early stop count the mask only if all unread bits are zero.
For each stopped or unfinished word take its displayed residue.
To discard a class at depth $j$, test equality modulo $3^k$ to
any retained class of depth $k\le j$, processing stops in order
of increasing depth before testing unfinished words. Depth zero
is unrestricted.

Write $N_{h,j}$ for the table. For $0\le j\le d\le32$ define
$$
 Q(d,j)=
 \begin{cases}
 3^{-j}&3^j>2^d,\\
 3^j/4^{32}&d=32,\ 3^j\le2^d,\\
 Q(d+1,j)+Q(d+1,j+1)&\text{otherwise}.
 \end{cases}
$$
This allows all later words and bounds their costs even beyond
the finite deadline. The exact unfinished charge is
$$
 \sum_{h,j}N_{h,j}Q(8+h,j)=
 \frac{46252355028494290805462891}{1339996239280201224570273792}.
$$
One can multiply the recurrence by $12^{32}$ to use integers.
For an alternative count write $x=R+3^j u$ and the ancestor as
$w+2^d u$, with $R=0,w=b$ initially.
An even parent doubles $w$. An odd parent selects the unique digit
$f\in\{0,1,2\}$ making $2(w+2^df)-1$ divisible by three, then
replaces $R$ by $R+3^j f$ and $w$ by $(2(w+2^df)-1)/3$.
Both enumerations give the same counts.

Adding $335/729$ and $237/65536$ to the unfinished charge gives
$$
 \frac{666871533775364099951171435}{1339996239280201224570273792}
 <\frac{497667}{10^6}<\frac{249}{500}.
$$

This bounds the fraction with $B(x)\le r$, up to the uniform
$o(1)$ from long approaches and point errors. It is strictly below
$249/500$ for large $m$.

## The next two dates

Since $r\ge2$, $q_r/2>x$. It is one modulo three, so its only
parent is $q_r$. No first contact can occur at $r+1$. With prefix
$1^r00$, write $A=(x+1)/2^r$. Then $3^r A\equiv1\pmod4$.
The smaller start $(x-1)/2$ reaches $3^{r-1}A-1\equiv2\pmod4$
after $r-1$ odd steps. One halving and one odd step take it to
$(3^r A-1)/4=q_r/4$ at its date $r+1$. This is date $r+2$ from
$x$, proving exact first contact for the stated fraction.

## Upper bound and the class one modulo three

The first three retained classes above come from $z=x$ and
the last two from $z=4x+1$. Every sufficiently large member of
each class realizes the inverse word. Final integrality forces
all intermediate integrality by reduction modulo the earlier
powers of three. Each odd inverse returns an odd parent and each
even inverse an even one. All values are positive for large $x$,
and the ancestor is smaller than $x$ since its linear coefficient
is $2^d/3^j<1$. Finally $T^3(4x+1)=Tx$. Thus each class forces
contact by date one and the upper bound follows. The five reverse words in the displayed order are
$1,011,010111,0111111,1011111$. Their classes have mass
$335/729+o(1)$, leaving at most $394/729+o(1)$.

For $x=2\bmod3$ the smaller positive integer $(2x-1)/3$
maps to $x$. Each residue modulo three has proportion $1/3+o(1)$
in the sample, uniformly. The lower bound above has a fixed
positive margin over $251/500$. Subtracting at most $1/3+o(1)$
for multiples of three and conditioning gives a proportion
greater than $3(251/500)-1=253/500$ in the remaining class.
