---
name: theory/models_computation/L14514_two_generators_in_brin_2v/_proof
desc: |
  Two level signs detect the missing coset. Alternating
  swaps on finite paths give the full product order, with
  explicit binary witnesses for periods eight and ten.
  Eight leaves suffice to test the order of the factors
  in the partition argument.
tags: []
sources: []
created: 2026-12-24T01:20:24Z
updated: 2026-12-24T01:20:24Z
---

# theory/models_computation/L14514_two_generators_in_brin_2v/_proof

***

We prove the [statement](_index.md) using the
[[theory/models_computation/L14491_infinite_periodic_subgroup_of_brin_2v/_proof|construction in L14491, Sections 2 and 4 to 6]].
Products act from right to left through Section 3. Section 4
uses a separate pair of maps and specifies the order in
which they act.

## 1. The index

By Theorems 4B and 5 of L14491, $G=\langle a,b,c\rangle$
is an infinite periodic subgroup of $2V$. The generators
are involutions and $bc=cb=d$. Put $X=ab$, $Y=d$ and
$H=\langle X,Y\rangle$. Since
$$
 bXb=X^{-1},\qquad bYb=Y,\qquad a=Xb,\qquad c=bY,
$$
$b$ normalizes $H$ and $G=\langle H,b\rangle$. Thus $H$
is normal and its index is at most two.

Restrict to one doubled orbit avoiding the wall. Theorem
4B identifies its image with the tree group of Theorem 4A.
The identification preserves the letters. Indeed Section
5.2 of L14491 copies every tree word moving a vertex to a
word with the same letters moving a point on this orbit.
Thus a relation on the square is a tree relation. Conversely,
every tree relation fixes the entire uncut orbit. We may
therefore pull back the product of the permutation signs at
depths two and three to a character of $G$.
The following table counts the transpositions of each
letter at each depth.

| Depth | Counts of labels $0,1,2$ | $a$ | $b$ | $c$ | $d$ |
| --- | --- | --- | --- | --- | --- |
| 2 | $3,1,0$ | 4 | 1 | 3 | 4 |
| 3 | $9,3,1$ | 13 | 4 | 10 | 12 |

Indeed the level path at depth $n$ has $(3^n-1)/2$
$a$-edges alternating with as many labeled edges. The
$i$th labeled edge has label $v_3(i)\bmod3$, starting
at $i=1$. Labels $0,1,2$ designate $b,c,d$, respectively,
as the letter fixing both endpoints. The other two swap
them. This gives the table by counting up to 4 and 13.

Pulled back to $G$, the product of signs is a character
with values $-1,-1,-1,+1$ on $a,b,c,d$. It kills $X,Y$
and detects $b$. Hence $H$ has index exactly two and is
the kernel of this character. It is infinite by finite
index and periodic as a subgroup. In particular, for each
nonempty word in $H$ expand its letters into $a,b,c,d$.
If this has length $m$ and tree order $N$, Theorem 4B
gives one exponent
$$
 N\operatorname{lcm}(1,2,\ldots,2(mN+1))
$$
that works on all components of the square at once.

## 2. Orders on doubled orbits

Let $U$ denote the colored machine step $\widetilde U$
of L14491. It has no periodic points. Each point of the
square represents a configuration and a sheet by the code
in Section 6 there. On a doubled orbit number the point
$(U^i z,s)$ by $2i+s$, for $i\in\mathbb Z$ and $s=0,1$.
All these vertices are distinct. The map $a$ exchanges
the two sheets at each date. The edge from $2i+1$ to
$2i+2$ is missing at a wall at date $i$. Otherwise its
label specifies which of $b,c,d$ fixes both endpoints
as in Section 1. Each letter fixes any vertex at which
it has no swap.

Fix $e=b$ or $c$. Keep every $a$-edge and only the
edges crossed by $e$. A cut for $e$ is either a wall
or a label fixed by $e$. A run of $r$ consecutive
crossings bounded by cuts gives $m=r+1$ pairs of sheets,
including a single pair for $r=0$. Number the component
from $0$ to $2m-1$. The letter $e$ swaps
$2j-1,2j$ for $1\le j<m$ and fixes the endpoints.
Thus $ae$ visits $0$, then the odd vertices in increasing
order, then the positive even vertices in decreasing
order, and returns to $0$. Every vertex has period $2m$.

Section 4 of L14491 realizes the labels of **every**
finite segment with no wall by $v_3(u+i)\bmod3$ at
consecutive positive integers $u+i$. It also gives the
converse occurrence of every such block on each valid
orbit. These facts apply in different directions below.

For $b$ a crossed edge needs label 1 or 2, so the
corresponding integer is divisible by three. Two adjacent
crossings are impossible. The labels at $2,3,4$ are
$0,1,0$, giving one isolated crossing on a valid orbit.
Thus $X$ has order four. The involution $Y=d$ swaps
at label zero, so has order two.

Since $XY=ac$, a crossing for the product calculation
needs label 0 or 2. Among six consecutive integers exactly
two are divisible by three and at most one by nine.
At least one therefore has label 1. No run exceeds five
crossings, even on a tape failing color tests elsewhere.
All components are finite. The point periods of $ac$ are
in $\{2,4,6,8,10,12\}$ and its order divides 120.

The integers from 6 through 12 give
$$
 1,\ 0,\ 0,\ 2,\ 0,\ 0,\ 1 .
$$
This realizes period 12 on a valid orbit. In fact on such
an orbit the only point periods of $ac$ are 6 and 12.
Between consecutive label 1 edges the indices differ by
a multiple of three, at most six, by applying finite
realization to the whole intervening block with both
ends included. The difference is the number of sheet
pairs. Hence the order on a valid doubled orbit, and
therefore in the tree quotient, is exactly 12.

## 3. Two witnesses on the whole square

We give the two additional periods by hand. A wall cuts
the generator edge, but the underlying machine still
advances to define the next date.

Use the head types $A_0,A_1,A_2,B$ and the induced step
table of L14491, Section 2. For clarity, at position $p$
write $q,r$ for the values at $p-2,p-1$. In the following
table $P_0=B$, $P_1=A_1$, $P_2=A_2$, $u$ is nonzero,
and $*$ is arbitrary. A question mark denotes the value
at $p+1$. These are the rows used here. The three
writes are in the **old** cells $p-2,p-1,p$.

| Head | $q$ | $r$ | Writes | Move | Next head |
| --- | --- | --- | --- | --- | --- |
| $P_z$ | 0 | 0 | $12z$ | $-1$ | $A_2$ |
| $P_z$ | $u$ | 0 | $u2z$ | $-1$ | $B$ |
| $P_z$ | 0 | 1 | $10z$ | $-1$ | $A_0$ |
| $P_0$ | $*$ | 2 | $q02$ | $+1$ | $A_?$ |
| $P_1$ | $*$ | 2 | $q00$ | $+1$ | $A_?$ |
| $P_2$ | $*$ | 2 | $q02$ | 0 | $B$ |

For each triple start with the color at $p-3$ as seed.
Compute required colors from left to right. A zero value
strictly left of the head takes the preceding computed
color plus one modulo three. All other cells take zero.
A mismatch with the old actual triple gives a wall,
denoted $W$. Otherwise the tag is the color at $p-1$.
Compute the new required triple on the same three cells
with the same seed, the written values and the new head
position. Add new required minus old required to the
actual triple modulo three. Leave all other cells fixed.
In the traces the last column gives the new values and
**actual** colors before recentering.

**Period eight.** Begin at $p=0$ with head $B$.
The values and colors at $-2,\ldots,2$ are $22212$ and
$22000$. All other entries are zero.

| Date | $p$ | Head | Seed | Values | Colors | Required | Tag | Writes |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 0 | 0 | $B$ | 0 | 222 | 220 | 000 | $W$ | 202, 200 |
| 1 | 1 | $A_1$ | 2 | 021 | 000 | 000 | 0 | 000, 012 |
| 2 | 2 | $A_2$ | 0 | 002 | 120 | 120 | 2 | 122, 000 |
| 3 | 1 | $A_2$ | 2 | 012 | 000 | 000 | 0 | 102, 000 |
| 4 | 0 | $A_0$ | 0 | 210 | 200 | 000 | $W$ | |

For example the first step has new required colors $010$,
giving $220-000+010=200$ digitwise modulo three. Replacing
the actual colors by the required ones would change the
trace. The $c$-crossings at dates 1 through 3 give four
sheet pairs at dates 1 through 4.

**Period ten.** Begin at $p=0$ with head $A_2$.
Set the values at $-2,0$ to two and the colors at
$-3,-1,1$ to one. All other entries are zero.

| Date | $p$ | Head | Seed | Values | Colors | Required | Tag | Writes |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 0 | 0 | $A_2$ | 1 | 202 | 010 | 010 | 1 | 222, 000 |
| 1 | $-1$ | $B$ | 0 | 022 | 100 | 100 | 0 | 002, 120 |
| 2 | 0 | $A_2$ | 1 | 022 | 200 | 200 | 0 | 002, 200 |
| 3 | 0 | $B$ | 1 | 002 | 200 | 200 | 0 | 120, 000 |
| 4 | $-1$ | $A_2$ | 0 | 012 | 100 | 100 | 0 | 102, 000 |
| 5 | $-2$ | $A_0$ | 0 | 010 | 000 | 100 | $W$ | |

Here the label 1 at date zero cuts the left end for $c$.
The wall at date five cuts the right end, leaving five
sheet pairs at dates 1 through 5.

For a binary replay, take sheet zero at date one. Append
infinitely many zeros to each string in this table.

| Period | Left stream | Right stream |
| --- | --- | --- |
| 8 | $\mathtt{011001111}$ | $\mathtt{0010011}$ |
| 10 | $\mathtt{0111}$ | $\mathtt{01100111}$ |

Indeed encode trits $0,1,2$ as $0,10,11$, respectively.
On the left read cells from $p-1$ downwards, color before
value. On the right read the sheet, the head code
$00,01,10,11$ for $A_0,A_1,A_2,B$, respectively, and
the head color. Then read cells from $p+1$ upwards,
again color before value.

Consequently the full order is a multiple of
$\operatorname{lcm}(12,8,10)=120$. Section 2 gives the
matching upper bound. No single point has period 120.
In particular $(XY)^{12}$ lies in the kernel of restriction
to valid tapes and has order ten. Adding identity actions
on coordinates $3,\ldots,n$ preserves all subgroup and
order assertions.

## 4. A finite test of the partition argument

Here use the written order of
[Kojima and Sheng, version 3, page 9](https://arxiv.org/pdf/2603.18410v3#page=9),
so $gh$ applies $g$ first. This convention would leave
the preceding product order unchanged since $YX$ is
conjugate to $XY$.

Use one coordinate only. Number the cylinders of depth
two by $0,1,2,3$ in binary order. Let $P(A)$ split
exactly the cylinders indexed by $A$ into their two
children. Write $P(02)$ for $P(\{0,2\})$ and similarly
for other lists. The common refinement of $P(A),P(B)$
is $P(A\cup B)$. On a cylinder index $j$ and the next
bit $e$ define
$$
 g(j,e)=(\sigma(j),e),\qquad
 h(j,e)=(\tau(j),e+\mathbf 1_{\{j=0\}}\bmod2),
 \qquad \sigma=(0\,1\,2),\quad \tau=(1\,2\,3).
$$
Both maps preserve the remaining bits. The initial
invariant partitions are $P(\varnothing)$ for $g$ and
$P(0)$ for $h$. They allow prefix replacements on every
block. For $h$ one must split cylinder zero, since $h$
interchanges its children. The inverses use the same
partitions. Neither starting diagram has a removable
sibling pair. Under $g$ the pairs $\{0,1\},\{2,3\}$
both map to nonsiblings. Under $h$ the children of zero
reverse order and $\{2,3\}$ maps to $\{3,1\}$. The
orders are three and six, since $h^3$ swaps the children
of zero alone.

To form either product take the common refinement $P(0)$
between the factors. Pull it back by the first factor
and send it forward by the second. The two diagrams are

| Word | Coarse permutation | Input index with flipped bit | Source | Target |
| --- | --- | --- | --- | --- |
| $gh$ | $(0\,2)(1\,3)$ | 2 | $S_1=P(2)$ | $T_1=P(0)$ |
| $hg$ | $(0\,1)(2\,3)$ | 0 | $D_1=P(0)$ | $R_1=P(1)$ |

Each square fixes the coarse indices and flips the bit at
two indices, $0,2$ for the first and $0,1$ for the second.
Both products have order four.

Use the block-pair recursion preceding Remark 3.1 on page 9,
and its counterpart preceding Remark 3.2. Thus
$T_i=(gh)(T_{i-1}\wedge S_1)$ and
$R_i=(hg)(R_{i-1}\wedge D_1)$ for $i\ge2$, with $\wedge$
the common refinement. Keep these diagrams throughout,
without reducing a diagram of an identity map. For $gh$ and
$hg$ respectively this sends a target with split set $A$
to one with split set
$$
 (0\,2)(1\,3)(A\cup\{2\}),\qquad
 (0\,1)(2\,3)(A\cup\{0\}).
$$
The added split ensures the whole domain needed for the
bit flip. Thus for every $i\ge2$ the targets are
$T_i=P(02)$ and $R_i=P(01)$. In particular retain these
refinements at $i=4$, even though the fourth powers are
identity maps.

Both fourth-power targets refine both initial partitions.
Directly $g(T_4)=R_4$ and $h(R_4)=T_4$. Consequently
$g(h(R_4))=R_4$, which gives $h(R_4)=g^{-1}(R_4)$.
The equality $g(R_4)=h^{-1}(R_4)$ used in the proof of
[Lemma 3.8, page 12](https://arxiv.org/pdf/2603.18410v3#page=12)
would instead follow from $h(g(R_4))=R_4$. In fact
$$
 g(R_4)=P(12),\qquad h^{-1}(R_4)=P(03).
$$
Both images are admissible individually. Applying $h$
by prefix replacement to $g(R_4)$ would need a further
split at zero. Neither $T_4$ nor $R_4$ is invariant under
both maps.

The full eight-leaf partition is invariant. In fact the
group on these leaves has order 192. Its image on the
four coarse indices lies in $A_4$, acts transitively and
has a stabilizer of zero containing the 3-cycle $\tau$.
The image therefore has order 12. The kernel lies in the
four independent child swaps and contains them all by
conjugating $h^3$. This proves the order $12\cdot16$ and
separates this finite calculation from the infinite group
in Sections 1 to 3.
