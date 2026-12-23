---
name: theory/models_computation/L14491_infinite_periodic_subgroup_of_brin_2v/_proof
desc: |
  A weighted reversible machine gives a ternary coordinate.
  Its finite color words transfer the relations of an infinite
  periodic tree group away from the cuts. Bounded endpoint sets
  give a common power on all remaining components.
tags: []
sources: []
created: 2026-12-23T06:28:49Z
updated: 2026-12-23T06:28:49Z
---

# theory/models_computation/L14491_infinite_periodic_subgroup_of_brin_2v/_proof

***

## 1. Construction

We prove the [statement](_index.md) by building an action on
two copies of a tape space. A reversible machine supplies a ternary
coordinate that increases by one. A color records a valuation
modulo three. Local checks can miss color errors far from the head.
At a failed check we cut the edge joining two successive dates.
Section 4 proves that every finite interval between cuts carries a
label word from the same language, including on malformed tapes.

On an uncut line the generators act as a periodic tree group with
arbitrarily large orbits on finite levels. For any given word,
a power fixes every point sufficiently far from the cuts. Only a
bounded number of points per component can remain, so one further
power works simultaneously on all components. Finally we exhibit
the generators as prefix substitutions on a square of binary streams.

## 2. A reversible machine with a ternary factor

Use a two-sided tape over $\{0,1,2\}$ with the product topology. In a
configuration the head is at relative cell $0$. During a calculation we
keep global cell numbers fixed, write before moving, and recenter only
when reading a configuration. Thus a move by $d$ makes old cell $d$
the new cell $0$. All unspecified cells keep their contents.

### The weighted step

Use the SMART transition rules of Cassaigne, Ollinger and Torres-Avilés
with the following durations. An entry $(s',b,w)$ means write $b$, enter
state $s'$, and move by $+1$ for $s'\in\{0,1\}$ or $-1$ otherwise,
after $w$ ticks in total.

| State $s$ | Read 0 | Read 1 | Read 2 |
| --- | --- | --- | --- |
| 0 | $(2,1,2)$ | $(3,1,1)$ | $(3,2,1)$ |
| 1 | $(0,2,1)$ | $(0,0,1)$ | $(3,0,2)$ |
| 2 | $(0,1,2)$ | $(1,1,1)$ | $(1,2,1)$ |
| 3 | $(2,2,1)$ | $(2,0,1)$ | $(1,0,2)$ |

The tick map $T$ on $X_{\mathrm{SMART\_W}}$ stores a counter
$0\le\mathrm{sub}<w$ at the current state and symbol. It increments
the counter until the last tick, when it executes the entry and resets
the counter to zero. There are 12 head triples $(s,\mathrm{sub},a)$
at counter zero and four at counter one. A positive counter is inverted
by decrementing. At zero the state gives the preceding move and the
symbol at the previous position gives $b$. The 12 pairs $(s',b)$
occur once each, so the input pair and its final counter $w-1$ are
determined. Both maps are continuous by these local rules.

Here is a phase $\psi_{12}$ modulo 12. At counter zero use the table,
then add the counter. Each string lists values at neighbor symbols
$0,1,2$ in that order. Read the left neighbor for state 0 and the
right neighbor for state 3. For states 2 and 1 respectively reflect
these rules left to right and add 6.

| State | Read 0 | Read 1 | Read 2 |
| --- | --- | --- | --- |
| 0 | $0,8,8$ | $0,4,8$ | $0,4,8$ |
| 3 | $1,1,1$ | $5,5,5$ | $5,9,9$ |

The phase increases by one at each tick. For a complete transition
from counter zero, evaluate the input list at the destination symbol.
This selects the stated neighbor whenever the list is nonconstant.
At arrival the new neighbor contains the written symbol. For state 0
the three arrival lists are $(2,10,10),(1,5,9),(1,5,9)$ and for
state 3 they are $(2,2,2),(6,6,6),(7,11,11)$. Each is the input list
plus its duration modulo 12. Reflection gives the other rows, and a
pause adds one by definition.

Write $C=C_{0,\bmod 4}$ for the section of phase zero modulo 4.
Its head types form $H_0=\{A_0,A_1,A_2,B\}$, where
$A_i=(0,0,i)$ and $B=(1,1,2)$. Put $U=T^4|_C$, a homeomorphism.
On $C$ the phase is zero modulo 12 exactly when the left neighbor
is zero. Hence this set $C_0$ and its first two $U$-translates
partition $C$, with $U^3 C_0=C_0$.

### The local rule and insertion

Let $q,r$ denote the symbols at $-2,-1$. Put $P_0=B$, $P_1=A_1$,
$P_2=A_2$. In the table $z$ ranges over $0,1,2$, $u$ over $1,2$,
and $*$ is unrestricted. Strings of three symbols are the resulting
contents at the **old** positions $-2,-1,0$. On a right move $A_?$
means $A_i$ for the untouched value $i$ at $+1$.

| Head | $q$ | $r$ | Contents | Move | New head |
| --- | --- | --- | --- | --- | --- |
| $A_0$ | $*$ | 0 | $q11$ | 0 | $A_1$ |
| $A_0$ | $*$ | $u$ | $qu0$ | $+1$ | $A_?$ |
| $P_z$ | 0 | 0 | $12z$ | $-1$ | $A_2$ |
| $P_z$ | $u$ | 0 | $u2z$ | $-1$ | $B$ |
| $P_z$ | 0 | 1 | $10z$ | $-1$ | $A_0$ |
| $P_z$ | $u$ | 1 | $u2z$ | 0 | $A_z$ |
| $P_0$ | $*$ | 2 | $q02$ | $+1$ | $A_?$ |
| $P_1$ | $*$ | 2 | $q00$ | $+1$ | $A_?$ |
| $P_2$ | $*$ | 2 | $q02$ | 0 | $B$ |

The rows cover all $4\cdot3^2=36$ inputs. Exactly $6+3+3=12$
give a right move.

To derive the table, $A_0$ spends two ticks writing 1 and reaching
state 2 at $-1$. A zero there takes two ticks to write 1 and return.
A nonzero takes one tick to return in state 1 and one to write 0
and move right. Each $P_z$ first writes $z$ and reaches state 3 at
$-1$ in one tick. For $r=0,1$ the next tick writes $2,0$ respectively
and reaches state 2 at $-2$. There $q=0$ takes both remaining ticks
to write 1 and move right. Otherwise the machine returns to $-1$
in state 1 and either pauses on 2 or writes 2 over 0 and moves right.
For $r=2$ two ticks write 0 and reach state 1 at cell 0. Its tick
on $z$ gives the last three rows.

The inverse needs only the head type and cells $-2,-1,+1$.
For an arriving $A_i$, the pair at $-2,-1$ in
$\{10,20,02,00\}$ identifies the four right moves, separating the two
values of $u$. Pair $q1$ at $A_1$ or $u2$ at $A_i$ identifies a
stationary step. The remaining $A_0,A_2$ arrivals have left neighbor 1
and came from a left move with $q=0$ and $r=1,0$ respectively.
For an arriving $B$, left neighbor 0 gives the last stationary row,
and a nonzero neighbor gives the left move with $q$ equal to that
neighbor. On all left moves cell $+1$ supplies $z$.

In either direction the head moves by at most one. No value strictly
left of $p-2$ changes from a head at $p$. A **change** at $p-2$
requires a left move and an initial zero there. Forward this follows
from the two $q=0$ left rows. Backward only undoing a right move can
change that cell, and only the pairs $02,00$ do so. A left move alone
does not imply a zero, as $P_1$ with $q=2,r=0$ shows.

Let $\iota$ insert a zero at $-1$, moving cells strictly left of the
head one place left. It maps $C$ homeomorphically onto $C_0$.
The next table verifies $U^3\iota=\iota U$ including displacement.
Start with $q,r$ as above, so after insertion cells $-3,\ldots,0$
are $qr0a$ with head symbol $a$. Each entry gives these same four
global cells, the head type and the global position. For the first
step $A_0$ gives $(qr11,A_1,0)$, while $P_z$ gives
$(q12z,A_2,-1)$ for $r=0$ and $(qr2z,B,-1)$ otherwise.

| Head | $q$ | $r$ | After two steps | After three steps |
| --- | --- | --- | --- | --- |
| $A_0$ | $*$ | 0 | $(q101,A_0,-1)$ | $(q101,A_1,0)$ |
| $A_0$ | $*$ | $u$ | $(qu21,A_1,0)$ | $(qu00,A_?,1)$ |
| $P_z$ | 0 | 0 | $(102z,A_0,-2)$ | $(102z,A_2,-1)$ |
| $P_z$ | $u$ | 0 | $(u22z,A_2,-1)$ | $(u02z,B,-1)$ |
| $P_z$ | 0 | 1 | $(100z,A_0,-2)$ | $(100z,A_0,-1)$ |
| $P_z$ | $u$ | 1 | $(u20z,A_0,-1)$ | $(u20z,A_z,0)$ |
| $P_0$ | $*$ | 2 | $(q020,A_0,0)$ | $(q020,A_?,1)$ |
| $P_1$ | $*$ | 2 | $(q021,A_1,0)$ | $(q000,A_?,1)$ |
| $P_2$ | $*$ | 2 | $(q022,A_2,0)$ | $(q002,B,0)$ |

Indeed the last column inserts 0 immediately before the new head in
the first table. At position $-2$ the third step uses $A_0$ with
left neighbor 1, leaving the more distant cell unchanged regardless
of its value. No other exterior cell changes, so the tails agree.
For $p_y(n)$ the displacement after $n$ iterates from position zero,
iteration and inversion give, for all $n\in\mathbb Z$,

$$
U^{3n}\iota(y)=\iota(U^n y),\qquad p_{\iota(y)}(3n)=p_y(n).
$$

We will use one further consequence. If one $U^\sigma$ step
($\sigma=\pm1$) moves left with cell $-2$ initially zero, the three
$U^\sigma$ steps after insertion visit positions $0,-1,-2,-1$
including the start. Forward these are the two $q=0$ left rows.
Backward reverse the forward right rows ending with pair $02$ or
$00$. Their inserted paths have positions $0,-1,0,1$, so reversing
and subtracting the final position gives the same assertion.

### The ternary coordinate

Put $D_k=\iota^k C$ for $k\ge1$. The sets $U^r D_k$,
$0\le r<3^k$, partition $C$ and $U^{3^k}D_k=D_k$.
For $k=1$ this is the phase partition since $D_1=C_0$.
Inserting into the partition at $k$ gives the pieces $U^{3r} D_{k+1}$
of $\iota C$. Translating by 0, 1 and 2 completes the next partition.
The return identity follows by iterating the insertion identity.
Since $D_{k+1}\subset D_k$, the unique indices $r$ agree on reduction
modulo the preceding power of 3. They define a continuous map
$\psi_U:C\to\mathbb Z_3$, where $\mathbb Z_3$ is the inverse limit
of these residue rings. Every compatible choice gives nested nonempty
clopen pieces with nonempty intersection by compactness. Thus $\psi_U$
is onto, and

$$
\psi_U(Uy)=\psi_U(y)+1,\qquad
v_3(\psi_U(y))=\min\{j\ge0:\tau_y[-1-j]\ne0\}.
$$

Here $\tau_y$ is the tape and $v_3$ counts powers of 3 dividing its
argument. Both $v_3(0)$ and the empty minimum are infinite. The residue
is zero modulo $3^k$ exactly when at least the first $k$ left cells
are zero. These zero residue sets and the increment law determine
every other residue set by translation, giving uniqueness
with this normalization. No positive period can be divisible by all
$3^k$, so $U$ has no periodic point.

## 3. First visits on the left

Suppose $k\ge2$ and the first $k$ left cells are zero. In either
direction $\sigma$ the head first reaches $1-k$ at a positive step
$t_\sigma$ bounded by $T_k=(3^{k-1}+1)/2$. Before either first visit,
the initial date is the only date with all cells strictly between
$-k-1$ and the head zero.

For $k=2$, every $P_z$ moves left immediately. Type $A_0$ becomes
$A_1$ with left pair $01$, then moves left. In reverse every $A_i$
with pair $00$ moves left immediately. Type $B$ with that pair
goes back to $A_2$ with pair $02$, then moves left.

For the step from $k$ to $k+1$ write $x=\iota(y)$ with the first
$k$ left cells zero in $y$. Before its first visit to $1-k$,
the head in $y$ stays at or above $2-k$. Cell $-k$ remains zero
up to the start of the visiting step. Changing it sooner would
require a left move from
$2-k$, already a visit. The visiting step therefore starts at
$2-k$ with relative cell $-2$ zero. In $x$ the corresponding
three steps reach $-k$ on their second step. No earlier triple
can reach $-k$, since its endpoints are at least $2-k$ and the
head moves at most one per step. Hence
$t_\sigma(x)=3t_\sigma(y)-1\le3T_k-1=T_{k+1}$. The two base
cases attaining 2 show sharpness for each sign by repeated insertion.

For uniqueness let $x$ have its first $k$ left cells zero and take
$-t_-(x)<n<t_+(x)$ with $n\ne0$. Write $k'=p_x(n)+k\ge2$.
If all cells in $(-k-1,p_x(n))$ are zero, restarting there gives
$k'$ left zeros and the same target $p_x(n)+1-k'=1-k$. Since no visit occurs
between the dates, the bound in the direction of the other date
at each start gives $0<|n|<\min(T_k,T_{k'})$. Yet the ternary
coordinates differ by $n$ and both are divisible by
$3^{\min(k,k')}$. This is impossible since $T_j<3^j$ for $j\ge2$.

## 4. Reversible colors and finite words

Give every tape cell an independent color in $\mathbb Z/3\mathbb Z$.
Write $\widetilde X$ for this extension of $C$, with values $\tau_i$
and colors $c_i$. At head position $p$ the required equations are

$$
c_i=0\quad(i\ge p),\qquad
c_i=\begin{cases}0&\tau_i\ne0,\\ c_{i-1}+1&\tau_i=0\end{cases}
\quad(i<p).
$$

Call the set satisfying every equation $K_{\mathrm{valid}}$.
For a step with displacement $d$ let $I=[p-2,p]\cap\mathbb Z$.
Starting with the actual color at $p-3$, compute the required colors
$c_{\mathrm{old}}$ on $I$ from left to right using the old values
and head $p$. Independently compute $c_{\mathrm{new}}$ on $I$
from the same seed using the new values and head $p+d$. Define
$\widetilde U$ by performing $U$ on values and head and replacing
the colors on $I$ by $c-c_{\mathrm{old}}+c_{\mathrm{new}}$.
All other colors stay fixed in global coordinates.

The inverse recovers the old value configuration and head by $U^{-1}$,
reads the unchanged seed and subtracts the same translation. These
finite rules give a homeomorphism. Projection to $U$ rules out periodic
points. On $I$ the old equations hold jointly exactly when the new
ones do, since the translation preserves the differences from the
computed triples. Outside $I$ the left equations involve only
untouched cells and the right equations require only the cell's own
zero color. Thus $K_{\mathrm{valid}}$ is invariant both ways. It is
closed and contains the point $x^*$ of type $A_0$ with values 1 on the
left and 0 elsewhere and all colors zero. It is a Cantor set since
arbitrarily distant right values are free and the ambient space is
compact, metrizable and zero-dimensional.

Let $U_{\mathrm{wall}}$ consist of configurations where any equation
on $I$ fails. The other configurations form three sets $U_j$ by the
emitted color $j=c_{p-1}$. These four sets are clopen. Every orbit
in $K_{\mathrm{valid}}$ avoids the wall, so $K_{\mathrm{valid}}$
lies in the set $K_0$ of points avoiding the wall at every integer date.

**Finite realization.** For every segment of $L\ge1$ consecutive
$\widetilde U$-iterates avoiding the wall, there is a positive integer $b$
such that the emitted colors are
$v_3(b+t)\bmod3$ for $0\le t<L$. No other validity equations
are assumed.

Write $p(t)$ for the head position and $m=\min_{0\le t<L}p(t)$.
At every date all left equations on $[m-2,p(t))$ hold. Indeed
the assertion holds at a date of minimum by the wall test. Across
each step from $p$ to $p+d$, all equations on $I$ hold before
and after the step by the test and translation. The portions of
the two indicated intervals strictly left of $I$ coincide and their
equations are unchanged. The rest lies in $I$ since $|d|\le1$.
This propagates the assertion in both directions, including when
the minimum is at the last date.

Let $\alpha$ be the initial ternary coordinate. Whenever
$[m-2,p(t))$ contains a nonzero value, its rightmost such value
has color zero. The zeros after it increment the color once each,
giving $v_3(\alpha+t)\bmod3$ at the emission. If this holds at every
date, take $b$ any positive representative of $\alpha$ modulo
$3^{1+\max_t v_3(\alpha+t)}$.

Otherwise take a date $t_0$ with the whole interval zero and put
$k=p(t_0)-m+2$. The first visits of Section 3 have target $m-1$, outside
the segment in both directions. The open interval in the uniqueness
assertion of Section 3 is now $(m-3,p(t))$, whose integer cells are exactly
$[m-2,p(t))$. Every other date $t$ thus has a nonzero value there. Also
$0<|t-t_0|<T_k<3^k$ and $3^k$ divides $\alpha+t_0$. Therefore
$v_3(\alpha+t)=v_3(t-t_0)$ there. Choose $K\ge k$ congruent
modulo 3 to the emitted color at $t_0$. Then $b=3^K-t_0>0$
has the required valuations at every date, including $t_0$.

In particular these words belong to the language of
$X_{v_3\bmod3}$, the bi-infinite words with parameter
$\beta\in\mathbb Z_3$ and symbols $v_3(\beta+t)\bmod3$ wherever
$\beta+t\ne0$, with a free symbol at a zero argument. On a valid
orbit the parameter is its own ternary coordinate, by applying
the left equations back to the nearest nonzero value whenever it
exists. Conversely every finite block in this language occurs on
each valid orbit. Translate its parameter to start the block at
zero. If one argument vanishes, add $3^K$ to the parameter with
$3^K$ larger than the block length and $K$ congruent to that
symbol. All other valuations are unchanged. For this adjusted
parameter $\beta'$ (or the original if no adjustment was needed),
take $R=1+\max_{0\le t<L}v_3(\beta'+t)$. On the valid orbit of
parameter $\alpha$, the block occurs at every date
$n\equiv\beta'-\alpha\pmod{3^R}$, since all these valuations are
determined modulo $3^R$.

## 5. A periodic action on paths

Products act from right to left, so $gh(x)=g(h(x))$. We first
construct a tree action whose relations can be tested on finite paths.
Section 5.3 states exactly which properties of the machine we need.

### 5.1. The ternary tree group

On the rooted tree $\{0,1,2\}^*$, write
$g=(g_0,g_1,g_2)\pi$ for the action $g(iu)=\pi(i)g_i(u)$.
Thus $(gh)_i=g_{\pi_h(i)}h_i$. Define
$$
 a=(1,1,a)(0\,1),\qquad b=(d,1,1),\qquad
 c=(b,1,1)(1\,2),\qquad d=(c,1,1)(1\,2).
$$
These rules fix the empty word and define compatible permutations at
every finite depth by induction. Put $G_3=\langle a,b,c\rangle$.

**Theorem 4A.** The group $G_3$ is infinite and periodic. Its
generators and $d=bc=cb$ are involutions. At level $n\ge1$ their
action is a path on the vertices numbered $0,\ldots,3^n-1$ in path
order. For $1\le j\le(3^n-1)/2$, the edge from $2j-2$ to $2j-1$
is an $a$-edge. The edge from $2j-1$ to $2j$ has label
$\ell_j=v_3(j)\bmod 3$. Labels $0,1,2$ designate $b,c,d$,
respectively, as the letter fixing both endpoints. The other two
letters among $b,c,d$ interchange the endpoints. Each letter fixes
a vertex if it has no edge there.

**Proof.** Simultaneous induction on depth gives
$a^2=b^2=c^2=d^2=1$ and $bc=d,\ db=c,\ cd=b$. Indeed each square
has trivial root permutation and only identity sections or squares at
the preceding depth. For the three products the sections at $0$ are
$db,cd,bc$, respectively. The other sections and the root
permutations agree with those of the claimed right sides. In particular
$cb=(bc)^{-1}=d$.

At depth one the path is $0,1,2$. Given the path at depth $n-1$,
replace the vertex $u$ at each even position, starting at zero, by
$0u,1u,2u$, and reverse this order at each odd position. Within a
triple the edges are $a$ between $0u,1u$ and label zero between
$1u,2u$. An old $a$-edge joins the new triples at their $2$
ends. An old labeled edge joins them at their $0$ ends, with label
increased by one modulo three since the sections of $b,c,d$ at
$0$ are $d,b,c$. The recursions give no other moves. The new
labeled edges in positions $3j-2,3j-1$ have label zero whenever
present, and position $3j$ has the old label at $j$ plus one
modulo three. This gives the formula including the last triple.
Each level is a single orbit, so the group has orbits of unbounded
size and is infinite.

For periodicity, combine consecutive letters in $\{b,c,d\}$ and
cancel $aa$. Cyclic permutations conjugate a word, so one can also
combine letters at the two ends. Words of length at most one have
finite order. It remains to treat cyclically alternating words
$$
 w=a x_1\cdots a x_k,\qquad x_j\in\{b,c,d\},\qquad L=2k\ge2.
$$
Induct lexicographically on $(L,\tau(w))$, where $\tau=0$ if
$b$ occurs, $\tau=1$ if $c$ occurs but $b$ does not, and
$\tau=2$ otherwise.

For a cycle $i_0,\ldots,i_{r-1}$ of $\pi_w$ in forward order,
the section of $w^r$ at $i_0$ is
$$
 P=w_{i_{r-1}}\cdots w_{i_1}w_{i_0}
$$
with one factor per cycle member. Changing the starting member
cyclically permutes these factors. A power fixing the tree must
traverse the cycle a whole number of times and act trivially on the
suffixes. Thus if every $P$ has finite order, the least common
multiple of $r\,\operatorname{ord}(P)$ over the cycles kills $w$.

Trace the three input symbols as the letters of $w$ act. A letter
contributes a nonidentity section on exactly one trace, $a$ at
symbol $2$ and each other letter at $0$. Each contributing letter
fixes that symbol, so the next letter cannot contribute on that trace.
The unreduced section lengths $e_i$ therefore sum to $L$ and
each is at most $L/2$. A symbol fixed by $\pi_w$ has $e_i>0$.
Otherwise repeating $w$ gives a trace with no contributions.
Starting just before an $a$, symbol $2$ contributes immediately,
and $1$ goes to $0$ where the next letter contributes. From $0$,
$a$ goes to $1$, then $c,d$ send it to $2$ for the next
$a$, or $b$ leaves it at $1$ for the preceding argument.

It follows that a fixed symbol gives a shorter product, and so does
a transposition since the third symbol contributes at least once.
For a 3-cycle the product has unreduced length $L$. At each letter
position the three passes visit all three symbols. If a $b$ occurs,
consider its pass at symbol $2$. The adjacent $a$'s both act at
$2$ and contribute $a$, while this $b$ contributes nothing.
The resulting $aa$ cancels cyclically, even across the join of the
passes. If there is no $b$, each $c$ contributes $b$ once and
each $d$ contributes $c$ once. Either cyclic reduction shortens
the product or the length stays $L$ and $\tau$ decreases. This
proves finite order in every case. $\square$

### 5.2. Transfer of finite walks

Call a finite word $W$ of length $l$ legal if for some
$\beta\in\mathbb Z_3$,
$$
 W[i]=v_3(\beta+i)\bmod3\qquad
 (0\le i<l,\ \beta+i\ne0).
$$
At a zero argument the label is free. These words form the language
$\mathcal L(X_{v_3\bmod3})$ of Section 4.

Every nonempty legal word occurs at arbitrarily large positive
positions in $(\ell_j)_{j\ge1}$ and in every sufficiently long legal
word. Indeed, if $\beta+i_0=0$, replace $\beta$ by
$\beta'=\beta+3^K$, where $3^K>l$ and $K\equiv W[i_0]\pmod3$.
All other valuations stay unchanged since
$0<|i-i_0|<3^K$. Otherwise put $\beta'=\beta$. Now set
$R=1+\max_i v_3(\beta'+i)$. Any starting argument congruent to
$\beta'$ modulo $3^R$ realizes $W$ with no zero arguments.
This gives arbitrarily large positive integer starts. In a legal word
with parameter $\alpha$, one of the first $3^R$ starting offsets
$j$ has $\alpha+j\equiv\beta'\pmod{3^R}$, which suffices when
the length is at least $3^R+l-1$.

Consider a path with $a$-edges between positions $2i,2i+1$ and
labeled edges between $2i+1,2i+2$, with the actions of Theorem 4A.
Suppose every finite consecutive block of its labels is legal. A walk
of $m$ letters starting at distance greater than $m$ from every
finite endpoint can be copied to a finite tree level. Take all the
labeled edges in the radius $m$ interval about the start. This
includes any edge tested by a letter that stays put. Choose an
occurrence of that block far enough along $(\ell_j)$, then a tree
level large enough to contain it with the required margins. Translate
the interval matching the parity of its positions. The walk has the
same displacement at that level, since at each step the same letter
either fixes the vertex or traverses the corresponding edge. In
particular every tree relation of length $m$ fixes the start.

Conversely, suppose a word of length $m$ moves a tree vertex at
depth $n$. All $3^{N-n}$ extensions of that vertex at depth
$N\ge n$ move, since the image prefix changes. Take $N$ with
$3^{N-n}>2(m+1)$. Some moved extension is farther than $m$ from
both ends of the level path. Its radius $m$ interval has a legal
block of labels, so it can be copied to any bi-infinite path of this
form by the occurrence argument. The word moves a vertex there too.
Thus on each such line the relations are exactly those of $G_3$.

### 5.3. Cutting paths at walls

**Theorem 4B.** Let $T$ be a homeomorphism of a Cantor space $Z$
with no periodic points. Let
$Z=U_{\mathrm{wall}}\sqcup U_0\sqcup U_1\sqcup U_2$ be a clopen
partition. Assume

1. Some full $T$-orbit avoids $U_{\mathrm{wall}}$.
2. Every finite consecutive segment avoiding $U_{\mathrm{wall}}$
   has a legal word of labels, with label $j$ at a point of $U_j$.

On $Y=Z\times\{0,1\}$ put $a(x,s)=(x,1-s)$. Let $\tau_j$
interchange $(x,1)$ and $(Tx,0)$ for $x\in U_j$ and fix the
complement of these pairs. Define
$$
 b=\tau_1\tau_2,\qquad c=\tau_0\tau_2,\qquad
 d=bc=\tau_0\tau_1,\qquad G=\langle a,b,c\rangle .
$$
Then the image of $G$ on each doubled orbit avoiding the wall is
isomorphic to $G_3$. For any word $w$ of length $m\ge1$ in
$a,b,c,d$, write $N=\operatorname{ord}_{G_3}(w)$. On all of
$Y$ its order divides
$$
 N\,\operatorname{lcm}\bigl(1,2,\ldots,2(mN+1)\bigr).
$$

**Proof.** The three swaps are homeomorphisms since their two sides
are clopen and the maps between them are given by $T,T^{-1}$.
The supports are disjoint by the partition, the two different sheets
and injectivity of $T$. This gives the formula for $d$ and makes
$a,b,c,d$ involutions.

Number $(T^i x,s)$ by $2i+s$ on a doubled orbit. All these points
are distinct. The $a$-edges pair $2i,2i+1$. At $T^i x\in U_j$
the edge $2i+1,2i+2$ has label $j$ with exactly the action in
Theorem 4A. A wall at $T^i x$ deletes just that edge. The incoming
edge to $2i$ is determined by $T^{i-1}x$. The components are
therefore lines, rays or finite paths, with all internal label blocks
legal. Section 5.2 proves the assertion about the image on each
uncut line. Such a line exists, so $G$ is infinite. This argument
uses only the image of the restriction map.

Fix $w$ and $N$ before choosing a component. Every vertex farther
than $mN$ from all finite endpoints is fixed by $w^N$ by the
transfer of walks in Section 5.2. The remaining vertices in each
component number at most $2(mN+1)$, including when the two end
intervals overlap. Since $w^N$ is a bijection of that component, it
permutes this remaining set. The displayed exponent thus works
simultaneously on all components. $\square$

## 6. Finite prefix substitutions in $2V$

**Theorem 5.** The maps $a,b,c$ of Theorem 4B for
$Z=\widetilde X,\ T=\widetilde U$ give, after a change of
coordinates, three involutions generating an infinite periodic
subgroup of Brin's $2V$. Consequently $nV$ contains such a
subgroup for every $n\ge2$.

**Proof.** Section 4 gives an aperiodic homeomorphism of a Cantor
space with a clopen partition and a nonempty invariant
$K_{\mathrm{valid}}$ disjoint from the wall. Its finite realization
argument gives a legal word on every segment avoiding the wall.
Theorem 4B therefore applies. In particular the image on
$K_{\mathrm{valid}}\times\{0,1\}$ is isomorphic to $G_3$, since
each doubled orbit there has exactly its relations.

For the coordinate change we use the following local data from
Sections 2 and 4. The head triple
$(s,\mathrm{sub},\mathrm{val}[0])$ ranges over
$$
 H_0=\{(0,0,0),(0,0,1),(0,0,2),(1,1,2)\}.
$$
Write $\mathrm{val}[i]=\tau_i$ and $\mathrm{col}[i]=c_i$.
All remaining values and all colors range independently over
$\{0,1,2\}$. The head triple, values at $-1,-2$ and colors at
$-3,-2,-1,0$ determine the partition member, new control
$(s',\mathrm{sub}')$, displacement $\mathrm{dp}\in\{-1,0,1\}$
and writes on $-2,-1,0$. This control omits the symbol under the new head.
All other cells are unchanged before
recentering. The new head triple belongs to $H_0$.

Write $\mathfrak C_2=\{0,1\}^{\mathbb N_0}$.
A rectangle $R(u,v)=u\mathfrak C_2\times v\mathfrak C_2$ is
specified by two finite binary prefixes, possibly empty. A table
in $2V$ pairs two finite partitions of the square into such
rectangles, sending
$(u\alpha,v\beta)$ to $(u'\alpha,v'\beta)$ on each pair.
Such partitions can be formed by successive binary cuts. Indeed in
a nontrivial partition a piece spanning the first coordinate and one
spanning the second would intersect. Hence one coordinate has a
nonempty prefix in every piece, and one can cut there and recurse
on the two smaller partitions.

Use the complete prefix code
$$
 \mathrm{code}_3(0)=\mathtt{0},\qquad
 \mathrm{code}_3(1)=\mathtt{10},\qquad
 \mathrm{code}_3(2)=\mathtt{11}.
$$
Encode the four head triples in the displayed order by
$\mathtt{00},\mathtt{01},\mathtt{10},\mathtt{11}$ using the map
$\mathrm{head}$. Write juxtaposition for concatenation and put
$$
 C(i)=\mathrm{code}_3(\mathrm{col}[i]),\quad
 E_i=C(i)\,\mathrm{code}_3(\mathrm{val}[i]),\quad
 H=\mathrm{head}(s,\mathrm{sub},\mathrm{val}[0])C(0).
$$
Thus $E_i=\mathrm{enc}(\mathrm{val}[i],\mathrm{col}[i])$ places
the color first. With $\sigma$ the sheet bit, define
$$
 \Phi(x,\sigma)=(E_{-1}E_{-2}E_{-3}\cdots,\ \sigma H E_1E_2\cdots).
$$
Each bit stream parses uniquely and completely. Finite prefixes of
the output use finitely many input cells and conversely. This makes
$\Phi$ a homeomorphism onto the whole square.

First omit the sheet bit to encode $\widetilde X$ alone. Use primes
for updated cells in the old coordinates and set
$H'_i=\mathrm{head}(s',\mathrm{sub}',\mathrm{val}'[i])C'(i)$
at the new head $i=\mathrm{dp}$. Put $u=E_{-1}E_{-2}C(-3)$.
The local data above are fixed by the prefixes $(u,H)$. In the
rightward case split the right prefix further by $E_1$ to specify
the new head cell. The table for $\widetilde U$ is
$$
\begin{array}{c|c|c}
 \mathrm{dp} & (u_{\mathrm{in}},v_{\mathrm{in}})
             & (u_{\mathrm{out}},v_{\mathrm{out}})\\ \hline
 -1 & (u,H) & (E'_{-2}C(-3), H'_{-1}E'_0)\\
  0 & (u,H) & (E'_{-1}E'_{-2}C(-3), H'_0)\\
  1 & (u,HE_1) & (E'_0E'_{-1}E'_{-2}C(-3), H'_1)
\end{array}
$$
In every row the untouched left suffix starts at the value code of
cell $-3$. The right suffix starts at cell $1$ in the first two
rows and cell $2$ in the last. This proves that each rule copies
both suffixes without change and maps its entire input rectangle
onto its output rectangle. The inputs partition the square by
decoding, and the outputs partition it by bijectivity of
$\widetilde U$.

Restore the sheet bit. The map $a$ flips the first bit of the
right coordinate and leaves all other bits unchanged. For each
row whose input belongs
to $U_j$, the map $\tau_j$ interchanges
$$
 R(u_{\mathrm{in}},\mathtt{1}v_{\mathrm{in}})
 \quad\longleftrightarrow\quad
 R(u_{\mathrm{out}},\mathtt{0}v_{\mathrm{out}})
$$
by the indicated prefix substitution and its inverse. The two
partitions and opposite sheet bits make all these rectangle pairs
disjoint. Fix the complement, using the remaining input rectangles
on sheet $1$ and remaining output rectangles on sheet $0$.
Thus all the conjugated generators lie in $2V$. Conjugation
preserves infinitude and the order of each element. Taking the
identity on coordinates $3,\ldots,n$ gives the claimed embedding
in $nV$. $\square$

## 7. The restriction has a kernel

One can check why the endpoint argument in Section 5.3 is needed.
The tree element $ad$ has order 36. Indeed $ab$ has root swap
$(0\,1)$ with sections $(d,1,a)$, so has order four. Both $ac$
and $ad$ have a root 3-cycle. Their respective products of sections
along it, up to cyclic permutation, are $ab$ and $ac$. This gives
orders 12 and 36 by the cycle formula.

At date zero put the head at $A_0$. Set every value and color to
zero except the value at $-1$ and the color at $2$, both one.
The checks from dates zero through four read wall, 1, 0, 0, wall,
as one can verify from the tables or the [finite check](evidence/_index.md).
The four sheet pairs at dates one through four are one component.
Numbering its vertices from zero, $ad$ has cycle
$(0\,1\,3\,5\,7\,6\,4\,2)$. Thus $(ad)^{36}$ moves vertex zero
to seven although it fixes every valid line.
