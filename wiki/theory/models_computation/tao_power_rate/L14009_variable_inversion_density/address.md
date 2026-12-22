---
name: theory/models_computation/tao_power_rate/L14009_variable_inversion_density/address
title: "Growing the set that reaches a fixed address"
desc: |
  A sumset estimate on thirteen-mark words gives lower bounds on
  reaching the 41-trit address before adjoining the next 559 trits.
tags: []
sources: []
created: 2026-12-20T17:00:48Z
updated: 2026-12-20T17:00:48Z
---

# Growing the set that reaches a fixed address

[[theory/models_computation/tao_power_rate/L14009_variable_inversion_density/_index|..]]

***

The fixed address is $a=23967703934892055739\bmod 3^{41}$. For a
given number $R$ of odd inversions let $p$ be a lower bound, on each
input digit separately, for the fraction of units modulo $3^{41+R}$
which reach $a$ in a specified number of inverse shortcuts. The
[initial bound](https://github.com/anotb/collatz-density-local/blob/13d5a77337e26bec24e11c0b70c441deddf3a15c/Level/Count/Header/HeaderBandSeed.lean) at $R=114$ and time 846 is
$$
 p\ge 2086940214426410879076929400667441140213802487494862683991484086987190612
      /3^{154}.
$$
Indeed use [good_count](https://github.com/anotb/collatz-density-local/blob/13d5a77337e26bec24e11c0b70c441deddf3a15c/Level/Count/Header/HeaderCount.lean) with the singleton at precision 41.

The point of doing this before imposing the rest of the receiver
conditions is that the working group has only 154 free trits at first.
[The quantile calculation](quantiles.md) uses these bounds after
rounding times up to multiples of 31.

## A step adding 13 odd inversions

Write $M=3^{40+R}$, $L=3^{14}$, $m=13+\lfloor\log_2 M\rfloor$,
$B=2^m$. Thus $B>4096M$. Add $m+123$ shortcuts. The input modulo
$3^{41+R+13}$ is $x+LX$ with $x$ a fixed unit in $[0,L)$ and $X$
uniform modulo $M$. Fixing $x$ accounts for the incoming digit and 13
more trits. We prove the lower bound on every such slice.

By [correction13](https://github.com/anotb/collatz-density-local/blob/13d5a77337e26bec24e11c0b70c441deddf3a15c/Level/Count/Header/HeaderDict.lean#L82) choose $91\le e\le123$ and an outgoing
digit $y\in\{1,2\}$ at time $D=m+e$. Put $b$ equal to the least residue
of $2^D x-3^{13}y$ modulo $L$. This is a unit. Let $S$ contain
$(N-b)/L$ for every length-$D$ word with 13 marks and numerator
$N\equiv b\bmod L$. For the pair of words from the cited statement
append $m-64$ doublings to each, multiplying the numerators by
$2^{m-64}$. Take $y\equiv2^{m-64+64}\zeta\bmod 3$, where $\zeta$
is its chosen digit. This gives an integer $c$ such that
$$
                 c+Bt\in S+S\qquad(0\le t\le31200).          \tag{1}
$$
We use integer sums here and their images modulo $M$ below.

Each word takes $x+LX$ to a unit with free coordinate
$$
        2^D X+(2^D x-3^{13}y-b)/L-s,\qquad s\in S .
$$
The numerator congruence realizes an actual inverse path by the
[inverse word identity](https://github.com/anotb/collatz-density-local/blob/13d5a77337e26bec24e11c0b70c441deddf3a15c/Level/Count/Lift/LiftReceiver.lean). Spend $123-e$ more doublings after that
word. On digit $y$ these act by an affine permutation to another unit
digit. Thus the set $Y$ of free coordinates before padding from which
the previous stage succeeds has density at least $p$. The set of
successful inputs, in the displayed affine coordinate, contains $Y+S$.
For the failing set $Z$ in that coordinate one has $Z-S\subseteq Y^c$.

## Correcting a sum of binary moves

[small.cpp](evidence/util/small.cpp) proves that for every unit class modulo $L$ and
each $9\le j\le13$ there is a $j$-mark numerator on 35 bits at most
$21558404576$ in that class. With $j'$ marks still to place, retain the
least partial numerator per class modulo $3^{14-j'}$. Appending the
next largest mark at position $i$ maps $v$ to $3v+2^i$. The reduced
modulus suffices for the next update. The empty choice starts at zero
and values above the target can be discarded since they can never
decrease. The computed maxima in increasing order of $j$ are

~~~
21558404576  8799976694  2200563230  2160567464  2271055919
~~~

For $1\le k\le6$ take any at most $4k$ low marks in the first $m$
positions, in increasing order. Partition them in consecutive groups
of four, allowing a final incomplete group and filling to $k$ groups
with empty ones. Each group is completed to 13 marks by such a
header in the next 35 positions. Indeed its low contribution is a
multiple of 3, so the header is required to realize a unit class.
All positions fit since $e\ge91$. Write $W$ for the sum of the low
contributions. This is an ordered mark sum with coefficients
$3^{12},3^{11},3^{10},3^9$ repeating. The resulting $k$ elements
of $S$ have a sum $A$ satisfying
$$
 LA\equiv W-kb\pmod B,\qquad 0\le A\le 4509kB.
$$
For the upper bound, each low contribution is at most $3^{13}B$,
and $21558404576+3^{13}<4509L$.

For $\sigma=\pm1$ and $0\le u,v<B$ require
$W\equiv \sigma L(v-u)+kb\bmod B$. Whenever such marks exist,
$A-\sigma(v-u)=B\ell$ with $0\le\ell\le4509k$. In (1) take
$t=4509k-\ell\le31200$. Then
$$
          v-u+\sigma(c+4509kB)\in (k+2)(\sigma S),           \tag{2}
$$
where multiplication of a set by a nonnegative integer denotes
repeated sum. The translation on the left is independent of $u,v$.

## Passing to one word

Let $F$ be the [normalized binomial profile](headers.md)
at width $m$ and radius $4k$. For a set $E$ of density $s$ in
$\mathbb Z/M\mathbb Z$, (2) gives
$$
 \mu(E+(k+2)(\sigma S))\ge (4095/4096)F(s).                 \tag{3}
$$
To see this, fix any translate $z+[0,B)$ and mark the indices $u$
landing in $E$. Their density is at least $(1-M/B)s$ by counting
complete periods. Apply [covers_curve](https://github.com/anotb/collatz-density-local/blob/13d5a77337e26bec24e11c0b70c441deddf3a15c/Level/Five/HarperCube.lean#L150) with multiplier
$\sigma L$, offset $kb$ and the repeating odd coefficients above.
All covered indices $v$ land in the sumset after the common translation
in (2). Use concavity of $F$ and average over uniform $z$.

For completeness take $E'\subseteq E$ nonempty minimizing
$K=|E'+\sigma S|/|E'|$, assuming $s>0$. Then
$|E'+C+\sigma S|\le K|E'+C|$ for any nonempty finite $C$.
Indeed order the translates $E'+c$ and write $D_c\subseteq E'$ for
the part already covered, translated back. Adding $\sigma S$ contributes
at most $|E'+\sigma S|-|D_c+\sigma S|\le K(|E'|-|D_c|)$ new points.
Sum over the translates. Iterating and using (3) on $E'$ gives
$K^{k+2}\ge (4095/4096)F(s)/s$ because $F(s)/s$ is nonincreasing.
This is the Plünnecke–Petridis argument. Therefore
$$
 \mu(E+\sigma S)\ge
 B_k(s):=\big((4095/4096)s^{k+1}F(s)\big)^{1/(k+2)}.
$$
The right side increases strictly for $s>0$. A new success bound
$p'$ holds if $B_k(p)\ge p'$ by taking $E=Y$, or if
$B_k(1-p')\ge1-p$ by taking $E=Z$ and arguing by contradiction.
Only one word is used in the actual step. The other words were used
to estimate the size of a sumset.

[receivers.py](evidence/util/receivers.py) rounds $p$ down to the grid of denominator
$10^{10}$ and searches for $p'$ using these comparisons for $1\le k\le6$.
It interpolates the binomial counts at neighboring knots and raises
to $k+2$ before comparing integers. Any unused clock time can be
spent on initial doublings, since both input digits have the bound.

## The 559 remaining trits

For each of the [nested sets](nested.md)
$G_j$ of 600-trit residues on the fixed address, let $p_j$ be its
fraction within that address. Choose one path to $a$ using just the
first $41+R$ digits whenever possible. As the other 559 input digits
vary, the 559 digits after $a$ at the output vary by multiplication by
a power of two and translation, a permutation. Thus at precision
$600+R$ the success fraction for $G_j$ is at least $p p_j$.
Use this bound as an initial value in the [four variance tests](growth.md).
