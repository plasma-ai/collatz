---
name: theory/g2_divergence/L13879_smaller_units_on_successive_rises/_proof
desc: |
  Carry a signed offset backwards through each earlier rise.
  Close a finite set of possible offsets and count reverse
  words compatible with the first three ternary digits.
tags: []
sources: []
created: 2026-12-15T06:00:42Z
updated: 2026-12-15T06:10:27Z
---

# theory/g2_divergence/L13879_smaller_units_on_successive_rises/_proof

[[theory/g2_divergence/L13879_smaller_units_on_successive_rises/_index|..]]

***

Use the [[theory/g2_divergence/L13879_smaller_units_on_successive_rises/_index|sample and notation of the statement]].

## First contacts and long approaches

Write $X=2^m$, $L=\lfloor4m/5\rfloor$, $U=2^{m+N+1}$. The sample
has size $2^{m-p}/27+O(1)$ by coprimality. Each nonfinal block
increases its own input since $3^{r_j}/2^{r_j+1}>1$. Thus every
target through date $N-1$ lies in $[x,U)$, using $T(v)\le2v$.
At a fixed date the prescribed parities make the target an
injective affine function of $x$.

At date $N$ the site is $(3^{N-k}x+C)/2^N$, where
$0\le C<3^{N-k}2^N<X$. Indeed the addition at position $i$ in
the word, counted from zero, contributes at most $2^i3^{N-k}$
to the numerator. The two powers in the theorem differ by at least
one, so their order determines the sign of $T^Nx-x$. A site below
$x$ is itself a smaller unit. A halving just after an odd step
ends at one modulo three, with only its even parent. If the output
is at least $x$, a competitor reaching it must have reached the
preceding site. This settles the last date once contacts through
$N-1$ are counted.

For a first contact through $N-1$, restart the competing path at its
last site $y<x$ before the visit. It then reaches the target in
$n\ge1$ steps with $T^t y\ge x$ for $1\le t\le n$.

Call $1\le u<U$ exceptional if $T^L u\ge X$. With $s$ odd steps,
the affine expansion gives $T^L u<3^s(U/2^L+1)$. Thus an exceptional
site has $s\log_2 3>L-N-2$, forcing $s>31L/50$ for large $m$ by
$3^{100}<2^{159}$ and $N/L\le1/80+o(1)$. Under independent bits
with probability $31/50$ of one, each such word has probability
above $2^{-24L/25}$ since $50^{50}<2^{48}31^{31}19^{19}$.
Each length-$L$ word occurs once per $2^L$ consecutive integers.
Indeed adding $2^t$ preserves the first $t$ parities and changes
the next input by a power of three, toggling its parity. There
are therefore $O(U2^{-L/25})$ exceptional sites.

If $n>L$, the restart $y$ is exceptional. Count exceptional targets
directly. For fixed $y$, its first qualifying nonexceptional target
forces a drop below $X$ within $L$ further steps. No date after
that drop can qualify from this restart for any candidate $x$.
Thus at most $L$ nonexceptional dates qualify. Each target value
allows at most $N$ choices of $x$. The fraction lost is
$O(N(L+1)2^{N+p-L/25})=o(1)$ uniformly.

## Moving a cut through earlier rises

Suppose $n\le L$. We will find a site
$$
 z=2^h(x+1)+c
$$
on the competing path at a date $b\ge1$ from the restart with
$b+h\le L$. For contact at $x$ use $(h,c)=(0,-1)$ and $b=n$.
Otherwise the pair will satisfy
$$
 h\ge1,\qquad c\text{ odd},\qquad -2^h<c,\qquad c+1<4\cdot2^h.
 \tag{1}
$$

A first contact after date zero follows an odd step. Say it is
$i\ge1$ odd steps from the start $v$ of that rise, at
$(3/2)^i(v+1)-1$. The competitor ends with an even step since an
odd parent would be the identical preceding site. It uses more
than $i$ odd steps because $y<x\le v$, an odd step multiplies
the site plus one by $3/2$, and an even step decreases it.

Cut the competing path immediately before the first of its last
$i$ odd steps. Let $h\ge1$ count the even steps in this suffix.
Subtract $2^h(v+1)$ from the cut site and call the result $c$.
Use the same parity formulas on signed integers. Since
$2^i\mid v+1$ by the rise formula, subtraction preserves all
$i+h$ parities and changes the endpoint to $-1$. Hence $c$ is
odd and $-2^h<c<0$. Indeed going backwards from $-1$ starts with
a doubling, and the first inverse odd step $w\mapsto(2w-1)/3$
strictly decreases the magnitude. Later inverse odd steps cannot
increase it. At this cut the date plus $h$ equals $n-i$.

Suppose the preceding rise starts at $u$ and has $a\ge2$ odd
steps followed by a halving. Given (1) at the cut for $v$, write
$$
 2^h(v+1)+c=2^{h-1}(3/2)^a(u+1)+D,\qquad D=2^{h-1}+c.
$$
Reverse the competing path up to and including the $a$th further
odd parent. After $j\le a$ odd and $f$ even parents its site is
$$
 M(3/2)^{a-j}(u+1)+D',\qquad M=2^{h-1+f}.
$$
The first term is integral by $2^a\mid u+1$ and divisible by three
whenever the next odd inverse is required. Thus $D'$ follows
the integral signed inverses from $D$. Initially and throughout,
$D'>-M$. Doubling doubles the bound and $(2D'-1)/3>-M$ for
$D'>-M$, $M\ge1$. The whole site stays strictly above $Mu\ge x$.
The reverse path cannot run out before this cut or end there,
since the restart is below $x$.

At $j=a$ set $h'=h-1+f$ and $c'=D'$, odd by the last inverse.
An odd inverse multiplies the residual plus one by $2/3$ and an
even inverse at most doubles it. Therefore
$$
 c'+1\le 2^f(2/3)^a(D+1)
        <2^f(4/9)\,9\cdot2^{h-1}=4\cdot2^{h'}.
$$
If $h'=0$, then $f=0$ and the bounds force $c'=1$. This would
give at least two consecutive signed odd steps from one, impossible.
Thus (1) persists. The date plus the level decreases by $a+1$.
Repeating gives the required cut for $x$. The positive site $z$
is a unit. The signed offset $c$ need not be one.

## Restricting the small offsets

Read the cuts in forward order. From $(h,c)$ a segment of $a\ge2$
odd and $f$ even steps gives the next pair
$$
 q=h+1-f,\qquad d=T^{a+f}c-2^{h-f}.
$$
This reverses the preceding calculation. Indeed $h=q-1+f$ and
the signed segment ends at $2^{q-1}+d$. At the contacted rise
the signed path instead reaches $-1$ with exactly $h$ even steps.

Call a pair admissible if it satisfies (1). Among admissible
pairs at levels one through seven, start with none retained.
In each round retain also every pair whose signed path reaches
the terminal condition or gives an admissible next pair at level
eight or in the previous retained set. Stop when the set is
unchanged. Every relevant starting pair in these levels survives
by induction up to the terminal condition or the first exit.

For each path stop when $f>h$ or after 40 steps. Indeed at a
transition the signed site $t=d+2^{h-f}$ satisfies
$2^f|t|<9\cdot2^h\le1152$, also true at a first hit of $-1$
with $f\le h$. Until that hit every odd step increases $|t|$ by
a factor at least $4/3$, while even steps preserve $2^f|t|$.
Since $4^{25}>1152\cdot3^{25}$, fewer than 25 odd steps and at
most seven even steps precede any such test before the fixed
tail. At $-1$ at most two further steps are needed to meet the
odd count condition.

## Counting reverse words from the cut

The first step from $y$ is odd and $y\ge(2x-1)/3\ge x/2$.
Since $z\ge2^h x$, with $s$ odd steps before the cut,
$$
 \frac{2^{b+h}}{3^s}
 =\frac{2^h y}{z}
  \prod_{\substack{0\le i<b\\T^iy\ {\rm odd}}}
     \left(1+\frac1{3T^iy}\right)<\exp(2L/(3X)).
$$
Hence $2^{b+h}<3^s$. Equality is impossible and a positive
difference would be less than $2^L(1-\exp(-2L/(3X)))=o(1)$.

Read the parent parities backwards from $z$. Stop at the first
length $a$ with $j$ ones such that $3^j>2^{a+h}$. A stop exists
by the last inequality. It has $j\ge3$. At level zero an initial
odd parent is impossible since $x\equiv1\pmod3$. The only
possible stop with two ones is then $011$, giving the nonunit
$(8x-5)/9$. At level one the finite calculation below retains only
$c=-1$, giving $2x+1$, divisible by three. At higher levels
$2^{j+h}\ge3^j$ for $j\le2$.

A fixed stopped word gives the site $(2^a z-C)/3^j$ with constant
$C$. Integrality fixes one residue of $x$ modulo $3^j$. Changing
$x$ by $3^j$ changes this site by $2^{a+h}$, so only two lifts
modulo $3^{j+1}$ can give units. Within $4\bmod27$ these two lifts
cover at most $2\cdot27/3^{j+1}=18/3^j$ times the sample size
plus $O(1)$ points by coprimality with $2^p$.
For each offset the stopped words are prefix free with lengths at
most $L-h$. Thus all rounding costs together are $O((L+1)2^L)$
points, negligible uniformly since there are $O(2^h)$ offsets
per level. The union over offsets and words covers every target
date at once.

Give independent reverse letters probability $3/4$ of one. A
stopped word has probability $P=3^j/4^a$ and
$$
                 18/3^j<18\cdot4^{-h}P.                    \tag{2}
$$
Through the third odd inverse each word determines exactly one
compatible initial residue of $z$ modulo 27. Indeed the numerator
congruence determines that residue, and reversing the congruence
one step at a time forces integral intermediate divisions. Before
the third odd inverse a multiple of three could only double and
could never supply the next odd inverse. Almost surely there are
at least three ones. Thus the probabilities of compatibility sum
to one over the 27 residues. The admissible offsets at level $h$
are consecutive odd integers, at most $5\cdot2^{h-1}$ in number.
Each initial residue occurs at most $5\cdot2^{h-1}/27+1$ times.
For each residue, disjoint stopped words have total probability
at most the probability of compatibility through the third one.
By (2) the cost above level seven is at most
$$
 18\sum_{h>7}4^{-h}(5\cdot2^{h-1}/27+1)
 =5/(3\cdot128)+6/4^7<13388/10^6.
$$

## Finite arithmetic

For each retained offset begin at $z\equiv5\cdot2^h+c\pmod{27}$.
Keep the current residue $u$ modulo $3^{\max(3-j,0)}$ after $j$
odd inverses. While $j<3$ reject nonunits and allow an odd inverse
only at two modulo three. From $j=3$ allow both branches. Charge
$18/3^j$ at a stop. At length 24 charge each unstopped prefix
$18\cdot3^j/4^{h+24}$ for all later stops by (2). This depth
only bounds a sum of probabilities. The competing time is still
unrestricted.

The table includes the separate level-zero pair $(0,-1)$.
Costs are rounded up in millionths after summing each level.

| Level | Retained offsets | Cost |
|---:|---:|---:|
| 0 | 1 | 35835 |
| 1 | 1 | 0 |
| 2 | 1 | 114109 |
| 3 | 1 | 8342 |
| 4 | 3 | 0 |
| 5 | 11 | 10067 |
| 6 | 30 | 4582 |
| 7 | 130 | 5266 |

The [[theory/g2_divergence/L13879_smaller_units_on_successive_rises/evidence/_index|exact calculation]]
reconstructs the retained pairs and accumulates the costs by
propagating the counts at each length. It uses integer and rational
arithmetic and rounds up only after each level is summed.

The finite costs sum to at most $178201/10^6$. Including the
higher levels, long approaches and rounding gives a fraction at
most $191589/10^6+o(1)$ with $B_3(x)<N$. This is less than $1/5$
for all sufficiently large $m$, as claimed.
