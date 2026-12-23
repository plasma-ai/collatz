---
name: theory/g0_cycles/L14358_crossings_and_long_odd_gaps/_proof
desc: |
  A simultaneous search through two predecessor lists stops within
  44 gaps. Charges to a common long gap share a binary residue, five
  ternary digits and an interval for relative sizes.
tags: []
sources: []
created: 2026-12-23T00:45:42Z
updated: 2026-12-23T00:45:42Z
---

# theory/g0_cycles/L14358_crossings_and_long_odd_gaps/_proof

***

For [[theory/g0_cycles/L14358_crossings_and_long_odd_gaps/_index|L14358]]
use [[theory/g0_cycles/L13774_mantissa_rank_structure_of_a_cycle/_index|L13774(A) for the lower count and the rank permutation]].
The [finite checks](evidence/main.py) use integers and rational numbers.

## 1. Crossings

On the least lap let $p$ be the shortcut period and $q$ the number of
odd sites. Each gap $e$ from an odd site $x$ to the next odd site $y$
satisfies $2^e y=3x+1$. In particular every odd site is prime to three.
Write $m,M$ for the least and greatest odd sites, with $81M\le4096m$.
Count ordered pairs $(X,Y)$ of odd sites satisfying
$$
 X=2^hY+k,\qquad h\ge1,\quad k>0\text{ odd},\qquad 3k+1<2^h.
 \tag{1}
$$
Denote this count by $N$. Each pair fixes $h$ since
$2^h<X/Y<2^{h+1}$.

When $q=1$ the equation $(2^p-3)m=1$ gives $m=1,p=2$.
There are no crossings. Otherwise the odd sites are a single cycle
of length $q$ with all sites greater than one. In L13774(A) the
parameters $K,A$ are $q,p$. Each nest gives a distinct pair in (1),
with the larger site written first, so
$$
 \gcd(p,q)-1\le N.
$$
If $N=0$ the nest counts at every rank vanish. The same formula
for the lifted permutation then gives translation by $p$, hence
translation by $p$ modulo $q$ in increasing order of
$x2^{-\lfloor\log_2 x\rfloor}$.

## 2. Looking back 44 odd gaps

Only $3\le h\le5$ can occur by (1) and the spread. Call gaps one
and two short. Suppose both sites have only short gaps among the
preceding $44$, starting with the incoming gap. At depth $j$ list all
sites seen on both paths as $(aY+b)/D$, with $D=3^j$. Retain the two
current numerators last. At depth zero their coefficient pairs are
$(2^h,k),(1,0)$. Each node has four possible extensions.

1. Choose the two incoming gaps independently in $\{1,2\}$. For gap
   $g$ take the new pair $(2^g a,2^g b-D)$ from the current pair
   $(a,b)$. Multiply the old pairs by three and replace $D$ by $3D$.
2. For the two new pairs $(a,b),(c,d)$ require $D\mid ad-bc$ with
   the new denominator. Both numerators must vanish modulo $D$ at
   the same $Y$.
3. Discard a node if any two pairs $(a,b),(c,d)$ in that order satisfy
   $81a\ge4096c$ and $81b-4096d\ge D$. Their values would give
   $81M-4096m\ge1$ since $Y>0$. An old pair of labels need not be
   retested.

Counting the root and all surviving nodes through depth 44 gives
the following table.

| $(h,k)$ | Nodes | Last open depth |
| --- | ---: | ---: |
| $(3,1)$ | 154 | 43 |
| $(4,1)$ | 154 | 43 |
| $(4,3)$ | 14 | 6 |
| $(5,1)$ | 3 | 2 |
| $(5,3)$ | 5 | 4 |
| $(5,5)$ | 2 | 1 |
| $(5,7)$ | 12 | 9 |
| $(5,9)$ | 3 | 2 |

No row reaches 44. At least one of the two incoming paths therefore
meets a long gap, of length at least three, within those 44 gaps.
The search does not use the outgoing gap at $X$, even in the
$(5,5)$ row. It allows the paths to overlap or wrap across the lap.

## 3. Assigning crossings to gaps

Use the following forward facts at $X$, obtained by removing powers
of two in $3X+1$ and repeating at the indicated successors. Here
$Y$ is odd.

| $(h,k)$ | Odd successors starting just after $X$ | Gap information |
| --- | --- | --- |
| $(3,1)$ | $6Y+1,9Y+2$ | first gaps $2,1$ |
| $(4,1)$ | $12Y+1$ | gap out of this successor at least 3 |
| $(4,3)$ | $24Y+5$ | gap out of this successor 3 |
| $(5,1)$ | $24Y+1,18Y+1,27Y+2$ | first gaps $2,2,1$ |
| $(5,3)$ | $48Y+5$ | gap out of this successor at least 5 |
| $(5,5)$ | $6Y+1$ | gap out of $X$ is 4 |
| $(5,7)$ | $48Y+11,72Y+17$ | exceeds the spread |
| $(5,9)$ | $24Y+7,36Y+11,54Y+17$ | exceeds the spread |

Assign $(4,1),(4,3),(5,3)$ to the gap out of the first successor.
For any fixed gap the preceding odd site $X$ is unique and the three
rows require respectively $X\equiv17,19,3\bmod32$. Thus only one of
these assignments is possible and it fixes $Y$. Assign $(5,5)$ to
the gap out of $X$ itself. It can add at most one more, only at
length four. Call these assignments direct.

For $(3,1),(5,1)$ go backwards until the first long gap on either
arm, choosing the $X$ arm on ties. Assign the pair to that gap. If
$j$ short gaps on each arm have been traversed, the arrival $U$ of
the assigned gap is one of the current sites at depth $j$. Write
$V$ for the opposite one. Order the two current labels so that
$$
 U=(aY+b)/D,\qquad V=(cY+d)/D,\qquad
 t=(ad-bc)/D,\qquad aV=cU+t.
 \tag{2}
$$
Here $t$ is an integer and $a,c$ are powers of two. For length $e$,
$U\equiv(-1)^e\bmod3$. Require $c(-1)^e+t\not\equiv0\bmod3$ since
$V$ is a unit modulo three.

Take each node of the two trees and each choice of arm passing this
test. Record the arm, $h$ and the string $w$ of the $j$ short gaps
on that arm **in forward order** from $U$. Keep the labels for use
below. For pairs assigned to the same gap, all strings are prefixes
of a longest one $W$. Try each record's string as $W$. Retain
prefixes $w$ of $W$. For the $X$ arm also require the part of $W$
after $w$ to agree on the common length with $(2,1)$ for $h=3$
or $(2,2,1)$ for $h=5$.

For each $W$ count distinct $(h,j)$ remaining. This bounds the number
of actual assignments since $U$ and $j$ fix the site. That site
cannot play both roles, as $X>8m$ and $Y<M/8<8m$. The role and $h$
fix the partner by (1) with $k=1$.

| $e$ | Records before testing $W$ | Largest count | Direct allowance |
| --- | ---: | ---: | ---: |
| even | 174 | 6 | 2 |
| odd | 174 | 7 | 1 |

This proves $N\le8r$ for $r$ long gaps, without a lower estimate
on $m$.

## 4. A common residue and a common scale

For the sharper count assume a nontrivial cycle. For each odd start
from 3 through 999999 the first shortcut iterate strictly below the
start occurs by step 176. The program checks each start by iteration.
The cycle minimum is odd since an even site decreases immediately.
Thus $m>10^6$. Every gap now satisfies $2^e\le3M/m+1/m<256$, so
$e\le7$.

Fix a long gap of length $e$ arriving at $U$. For each possible
assignment from (2) use
$$
 U\equiv(a+b)D^{-1}\pmod{2a},\qquad
 V\equiv(cU+t)a^{-1}\pmod{243}.
 \tag{3}
$$
The first follows from odd $Y$, the second from (2). A residue of
$U$ modulo $243=3^5$ thus fixes the opposite residue for every
assignment. On each arm go back four more gaps, allowing lengths
1 through 7. On the $U$ arm the first is the specified $e$. On
the $V$ arm the first must be short if $U$ is on the $Y$ side,
by the tie rule. A residue $v$ at a site permits a preceding gap
$f$ only when $(2^f v-1)/3$ is integral and prime to three.
Use this quotient for the next residue, losing one ternary digit
at each step. Five digits suffice for all four steps including
the final unit test.

Estimate sizes relative to $U$ by omitting the additive constants.
For (2) the recorded labels with slopes $s$ have nominal sizes
$s/a$. In addition the first successors on the $X$ arm in Section 3
have nominal sizes
$$
 (6,9)D/a\quad(h=3),\qquad (24,18,27)D/a\quad(h=5).
$$
Start the two further reverse paths at sizes $1,c/a$ and multiply
by $2^f/3$ at each reverse step. For the direct assignments also
include $Y$. In the three successor cases its nominal size is at
most $2^e/36$, since the departing site is $12Y+1,24Y+5$ or
$48Y+5$. In the length-four case it is $1/6$.

To compare all these lists at once put $B=1+1/3000000$. Every
forward step multiplies the nominal factor by a number in $[1,B]$,
every reverse step by a number in $[1/B,1]$. Crossing between
$X$ and $Y$ costs at most one such factor in either direction by
$k<2^h/3$. For a recorded site, travel from $U$ to the root of its
arm in at most 43 forward steps, cross if needed and use at most
47 reverse steps or at most three further forward steps. The direct
cases also fit these counts by following the gaps back from $U$
through $X$ and crossing to $Y$. Hence each actual size divided
by the nominal one lies in $[B^{-48},B^{47}]$. This includes the
direct cases with their own nominal factors before taking the
upper bounds. The ratio of largest to smallest nominal size is
therefore at most
$$
 (4096/81)B^{95}<50.57=C.
$$

Let $z$ be the smallest nominal size in the combined lists, including
$U$. Every nominal size $s$ requires $s/C\le z\le s$. The direct
assignments need only be tested against their upper bounds on $z$.

## 5. Joint enumeration

The following steps count a superset of all possibilities at the
fixed gap.

1. Try the 81 residues of $U$ modulo 243 reducing to $(-1)^e$
   modulo three. Try each allowed four-step reverse path from $U$
   once for all assignments at the gap. Intersect its size intervals
   to obtain a common closed interval, including $1/C\le z\le1$.
2. For each record of Section 3 before the prefix test, use (3) and
   try every allowed four-step path from $V$. For each path keep
   the intersection of the intervals for its sizes, the recorded
   labels and the stated successors of $X$. Empty intervals never
   contribute. Different records may choose their opposite paths
   independently.
3. Try each surviving binary class of $U$ in (3) as the class of
   greatest modulus in use. Retain only classes to which it reduces.
   This covers every nonempty collection of simultaneous backward
   assignments because the moduli are powers of two.
4. In the common interval from step 1 test its left endpoint and
   every left endpoint from step 2 that lies in it. For each test
   count distinct triples $(h,j,\text{arm})$ with some retained
   interval containing that point. Each triple fixes a pair by
   following $j$ steps from $U$. Add one if $36z\le2^e$ and another
   if $e=4$ and $6z\le1$. If there are only direct assignments the
   bound is already $1+\mathbf 1_{e=4}$.

These trials cover the greatest lower endpoint of every feasible
intersection. Moving to that endpoint preserves both direct upper
bounds. The maxima of the relaxed count are

| $e$ | 3 | 4 | 5 | 6 | 7 |
| --- | ---: | ---: | ---: | ---: | ---: |
| Maximum | 5 | 4 | 5 | 5 | 6 |

Summing over all long gaps proves
$$
 N\le5r_3+4r_4+5r_5+5r_6+6r_7\le6r.
$$
No simultaneous realization of the maximizing records is required.
