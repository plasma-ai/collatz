---
name: theory/models_computation/L14487_uniform_bounds_for_three_class_transpositions/_proof
desc: |
  A nonidentity affine restriction whose domain meets its image
  forces infinite order. Label steps so that most prime valuations
  are monotone on each label. A word covering the remaining maxima
  must occur just once. A common fixed point gives a shorter test.
tags: []
sources: []
created: 2026-12-23T04:45:46Z
updated: 2026-12-23T04:48:36Z
---

# theory/models_computation/L14487_uniform_bounds_for_three_class_transpositions/_proof

***

This proves the [statement](_index.md) by elementary arithmetic.
The two-generator argument uses the routing observation of
[[research/models_computation/ct_finite_orbits/two_generators|the proof of L13481]],
recalled below.

## 1. A certificate of infinite order

Write a simple path as $x_0,\ldots,x_l$. A directed letter specifies
the swap and which class is the input. For a nonempty interval
$[i,j)$ impose exactly those directed letters. Their domain is
$x_i+A\mathbb Z$ and their image is $x_j+B\mathbb Z$, where
$$
 v_p(A)=H_p(i)+\max_{i\le t<j} L_p(t),\qquad
 v_p(B)=H_p(j)+\max_{i\le t<j} L_p(t).                         \tag{1}
$$
Indeed a change $u$ at $i$ propagates to a change of valuation
$v_p(u)+H_p(t)-H_p(i)$ at $t$ so long as previous tests hold.
Membership at $t$ requires this change to be divisible by the
input modulus. The strongest such test gives $A$. Applying the
affine map gives $B$, since its slope is the product of the
step slopes. Both exponents are nonnegative by the first input
and last output tests. Primes outside the moduli give zero.

Call this interval a witness if its domain meets its image,
equivalently if for every prime in the moduli
$$
 v_p(x_j-x_i)\ge\min(H_p(i),H_p(j))+\max_{i\le t<j}L_p(t).     \tag{2}
$$
This is the congruence test modulo $g=\gcd(A,B)$.

Write $A=gQ$, $B=gP$. For each $n\ge1$ the outputs after $n$
successive copies of the letters form a progression of modulus
$gP^n$ in the image. Indeed the assertion starts at $n=1$.
Intersect that progression with the domain. Their residues
agree modulo $g$ and $\gcd(gP^n,gQ)=g$, so the intersection is
a progression of modulus $gP^nQ$. The next copy multiplies that
modulus by $P/Q$. Thus every finite number of copies is realizable
on infinitely many inputs.

The affine restriction moves $x_i$ and has positive slope.
It is a nonzero translation or has at most one fixed point.
For any $n$ choose an input realizing $n$ copies off that fixed
point. Its successive values are strictly monotone. Hence the
group element given by the word has infinite order. When $Q=1$
the image lies in the domain, giving an infinite orbit directly
from $x_i$. When $P=1$ reverse the word. In general the input
can depend on $n$.

For the rest of the proof suppose a simple path contains no
witness. In particular no directed word can immediately repeat,
since the intervening vertex would be in its domain and image.

## 2. Two generators cannot occupy ten successive steps

Consider a path using only $a,b$. It alternates, since each
generator is an involution. Write $A_0,A_1$ for the two classes
of $a$, with residues $r_0,r_1$ and moduli $m_0,m_1$. Record
the pair of $A$ slots occupied by the endpoints of each $b$ edge
in its prescribed orientation when both slots exist.

At most two pairs occur. Modulo $g=\gcd(m_0,m_1)$ the endpoint
pairs of $b$ lie in a coset of a cyclic subgroup of
$(\mathbb Z/g\mathbb Z)^2$, since both coordinates depend
affinely on one index. Three corners of $\{r_0,r_1\}^2$ would
put both $(r_1-r_0,0)$ and $(0,r_1-r_0)$ in the subgroup.
Their direct product is noncyclic since $r_1-r_0$ has order
greater than one. The same argument applies with $a,b$ exchanged.

If either list fits in one row or column, relabel so the pairs
for $b$ are among $00,01$. Every internal $b$ edge has such a
pair. Between two internal $b$ edges the $a$ step flips the
slot. Thus after an edge traversed from slot $1$ to slot $0$
all later internal $b$ edges also go from $1$ to $0$. After
a $00$ edge the same conclusion holds. Hence there is at most
one $00$ edge, preceded only by forward crossings and followed
only by backward crossings. Two consecutive crossings in the
same direction, each preceded by its $a$ step, repeat a directed
two-letter word. There are at most three internal $b$ edges.
With at most two further $b$ edges at the ends and at most four
$a$ edges the length is at most nine.

Otherwise each list is $\{00,11\}$ or $\{01,10\}$. Discard
the first and last edges. Every remaining vertex is in both
supports. Each letter flips its own slot and either always
flips or always preserves the other slot. Four alternating edges
restore both slots. Eight internal edges would therefore repeat
a directed four-letter word. This again bounds the total by nine.

## 3. Counting windows

Suppose identical directed words of width $W$ start at $i<j$.
For $U_t=[t,t+W)$ put $M_p(t)=\max_{s\in U_t}L_p(s)$.
Applying (1) to their common domain gives
$$
 v_p(x_j-x_i)\ge H_p(i)+M_p(i)=H_p(j)+M_p(j)
 =\min(H_p(i),H_p(j))+\max(M_p(i),M_p(j)).                    \tag{3}
$$
Thus some step in $[i,j)$ must exceed both window maxima at
some prime, by (2). This step lies in the gap $[i+W,j)$.
In particular overlapping windows cannot agree.

Fix one piece from the statement. Induct on the number $k$
of labels used by a subinterval of the piece. The hypotheses
pass to all subintervals. At most two labels give the bound
$F_2=9$ by Section 2, since the label specifies the generator.
For $k\ge3$ put $W=W_k$. Every width $W$ window in that
subinterval contains all $k$ labels, since omission of a label
would bound its length by $F_{k-1}<W$.

Color each possible window start by its directed word. Every
nonempty interval of starts $[a,b]$ contains a color occurring
just once there. To see this, in $[a,b+W)$ choose a span of
at most $D+1$ steps containing a maximum for each exceptional
prime. Enclose the span in a width $W$ window with start in
$[a,b]$, possible since $W\ge D+1$. With no exceptional primes,
use any such window. If its word repeats in this interval of
starts, call the earlier and later starts $i,j$. No gap step
can exceed both maxima for any exceptional prime. At any other
prime compare the gap step with an occurrence of its label in
each window. Monotonicity on that label bounds its value by
one of the two window maxima. This contradicts (3) and (2).

With $C$ colors, a sequence having this uniqueness property
has length at most $2^C-1$. Split at a unique color and induct
on $C$ on both sides, starting with length zero for $C=0$.
Here $C\le 6\cdot4^{W-1}$ since the generator must change at
each step. Adding $W-1$ gives $F_k$, also sufficient when
there was no window. Summing over the pieces proves the
claimed path bound.

To see the two height examples on the card, note that
$L_p(t)=v_p(m_i)-H_p(a(t))$ for generator $i$, where
$a(t)=t$ on a forward step and $a(t)=t+1$ on a reverse
step. Indeed $H_p(t+1)-H_p(t)=-v_p(n_i/m_i)$ in reverse.
The indices $a(t)$ are nondecreasing. Thus monotone heights
give monotone scores on generator labels. For the bounded
case let $N_i(t)$ count forward steps of generator $i$ minus
reverse steps before $t$. Then
$$
 H_p(t)=\sum_i v_p(\lambda_i)N_i(t).
$$
Choose a basis from the rows $(v_p(\lambda_i))_i$ at the
nonexceptional primes. There are at most three basis rows.
Their heights at $a(t)$ determine every nonexceptional height
there. Include these values with the generator in the label.
There are at most $3N^3$ labels and each nonexceptional score
is constant on each label. A single exceptional prime always
satisfies the condition with $D=0$.

## 4. Classes specified by the swaps

For (a) let $E$ be the set of primes where some slope has
nonzero valuation. At all other primes $H_p$ is zero and
$L_p$ is constant on each generator. At $p\in E$ write $h(t)$
for the signed sum of the $k_i$ before step $t$, adding for
forward and subtracting for reverse steps. For generator
$i$ at $t$ the two orientations both give
$$
               L_p(t)=b_p+c_p(u_i-h(a(t))).
$$
Thus on each interval the same step maximizes every such score.
Use one piece, three generator labels, exceptional set $E$ and
$D=0$. All slopes are powers of the same integer
$\prod_{p\in E}p^{c_p}$, including the case of the empty product.
Every witness has $P=1$ or $Q=1$ in the notation of Section 1
for the reduced slope. Hence it gives an infinite orbit.

For (b), first suppose all slopes are one. Every ten-step
window contains every generator by Section 2, so covers all
maxima since each score depends only on the generator. By (3)
and (2) no two such windows agree. The number of windows
is at most $6\cdot4^9$, giving the stated bound.

Otherwise a forward affine map has a unique rational fixed
point $z$.
Commutation makes every other forward map fix $z$, and the
reverse maps do too. No nonempty simple path visits $z$.
For each prime $p$ put $V=v_p(x_0-z)$, so that
$v_p(x_t-z)=V+H_p(t)$. For a directed letter with input
$r+m\mathbb Z$ we have
$$
 (L_p(t)-V)_+=\big(v_p(m)-v_p(r-z)\big)_+,
$$
where the right side is zero if $r=z$. Indeed $x_t-r$ is
divisible by $m$, so either both distances have valuation at
least $v_p(m)$ or their valuations coincide. Thus any score
above $V$ recurs at every occurrence of the same directed
letter. It even recurs in the opposite orientation, since the
affine branch multiplies both the modulus and the displacement
from $z$ by its slope.

Every ten-step window contains all three generators by Section 2.
Two equal directed windows of that length would satisfy (2)
for the interval between their starts. At primes where the
interval maximum exceeds $V$ use its occurrence in the first
window and (3). At the remaining primes use
$v_p(x_j-x_i)\ge V+\min(H_p(i),H_p(j))$. This proves the
shorter bound by counting all possible ten-step windows.

For (c) consider consecutive occurrences of a generator $g$.
The gap uses only the other two generators, so it has at most
nine steps. If a change from forward to reverse is forbidden,
or the reverse change is forbidden, the directions of $g$ have
at most one change. If equal consecutive directions are
forbidden, the signed count of $g$ takes at most two values.
Use the former description whenever both apply. Split at the
changes of the first kind, giving at most four pieces. Label
a step by its generator and the signed counts of all generators
of the second kind at $a(t)$. This gives at most $3\cdot2^3$
labels. At any prime moved only by $g$ we have
$$
 L_p(t)=v_p(m_i)-v_p(n_g/m_g)\,N_g(a(t))
$$
where $i$ is the current generator and $N_g$ the signed count
of $g$. This follows by writing the input valuation in either
orientation as in (a). Thus the displayed scores are monotone
on each label within a piece. In the alternating case they are constant there.
All unmoved primes are constant on each generator, leaving at
most one exceptional prime, for which $D=0$ suffices.

## 5. From paths to groups

If every simple path has length at most $B$, a tree of shortest
paths from any site has at most three children at the root and
two elsewhere. Thus each orbit has at most $M=3\cdot2^B-2$
points. Label each orbit by distinct points of a common set of
size $M$ and extend each generator by the identity on unused
points. There are at most $(M!)^3$ possible ordered triples of
permutations. One representative of each type suffices to test
whether a word acts trivially everywhere. The faithful product
of these actions gives the order bound.

Conversely an infinite group admits a simple path with $B+1$
steps. The preceding arguments produce a witness within it.
To decide existence of the path, enumerate its directed words,
imposing each input congruence successively on the current
progression by the Chinese remainder theorem. Each step maps
the refined progression affinely to another progression. Drop
empty cases. Each pair of visited sites is given by two affine
functions of the initial integer. If they coincide identically,
discard the word. Otherwise each pair excludes at most one
integer so some start survives. This same finite test checks
the forbidden transitions in (c). It requires no enumeration
of all orbits.

For (b) compare compositions of three affine maps in pairs.
For (a) form the row of six valuations at each moving prime
and subtract its first entry from each coordinate. Each row
is nonzero since that prime moves some slope. Divide by the
positive greatest common divisor of its entries. The test is
equality of the resulting rows. Necessity follows by removing
the common scalar offset and positive scale. For sufficiency
take the first three coordinates of the common row for $u$
and the last three minus the first three for $k$. Restore
each removed divisor and offset as $c_p,b_p$. If there are
no moving primes the condition is vacuous.

## 6. Infinite groups with every orbit finite

Adapt the two-swap example in
[[research/models_computation/ct_finite_orbits/two_generators|the proof of L13481]]
by using guards divisible by four and putting the third swap on
the odd integers. Write $r(m)=r+m\mathbb Z$. Take
$$
 a\colon 0(8)\leftrightarrow 2(12),\qquad
 b\colon 0(20)\leftrightarrow 2(20),\qquad
 c\colon 1(4)\leftrightarrow 3(4).
$$
On the even integers a simple path alternates $a,b$. Each
forward step takes residue zero modulo four to residue two
and each reverse step does the opposite. Therefore successive
occurrences of $a$ always have equal directions. Only $a$
moves primes, giving (c). For $40\mid x$, applying $a$ then
$b$ gives $3x/2$, since $a(x)=3x/2+2$. The start $40\cdot2^n$
allows $n$ such iterations. The group is infinite.

An infinite even component of this graph of degree at most two
would contain an infinite simple ray. Discard at most one
step to start at a forward step. Each successive pair then
applies $a$ forward followed by $b$ in reverse, or always
$b$ forward followed by $a$ in reverse. The map on pairs
is $x\mapsto3x/2$ in the first case and its inverse in the
second. A nonzero integer cannot
support infinitely many such iterations since that would
require divisibility by all powers of two or all powers of
three, respectively. Zero cannot occur in a simple iteration
of either map. Odd components have just two vertices.
