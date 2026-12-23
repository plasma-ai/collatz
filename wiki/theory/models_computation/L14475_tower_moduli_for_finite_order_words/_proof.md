---
name: theory/models_computation/L14475_tower_moduli_for_finite_order_words/_proof
desc: |
  A reversible test for one residue becomes a test for a power of
  the other prime by dividing until the residue returns. Reversing
  the accepting path expands every proposed block at zero.
tags: []
sources: []
created: 2026-12-23T04:45:57Z
updated: 2026-12-23T04:47:04Z
---

# theory/models_computation/L14475_tower_moduli_for_finite_order_words/_proof

***

We prove the [claim](_index.md) by constructing graphs with finitely
many states. Their vertices are pairs of a state and a signed integer.
An edge rule between states carries a whole class $r+mu$
onto $s+nu$ for all $u\in\mathbb Z$, with $0\le r<m$,
$0\le s<n$ and $m,n$ dividing $24$. All graphs have at most
one successor and at most one predecessor per vertex.
Reversal swaps each rule's domain and image.

## 1. A test with two exits

At level $d$ write $P=P_d$ and choose $0<C=C_d<P$ coprime to
six. There are distinct input, yes and no states. All input
coordinates are active, as are all yes coordinates. Active no
coordinates form a union of classes modulo $24$. We maintain
the following properties.

* Every component is a path from an input to an active exit,
  a cycle, or an isolated vertex. Each input and each active
  exit belongs to such a path. Inactive no coordinates are
  isolated. There is a uniform length bound depending on $d$.
* The class $C+P\mathbb Z$ reaches yes by $x\mapsto(x-C)/P$.
  All other inputs reach no.
* On **each** class modulo $P$ the entire path uses one fixed
  sequence of individual rules, including on rejection. Rejected
  inputs from a single class end in one class modulo $24$ at
  no, or in one piece of the indicated no set when that set is
  given at a coarser modulus. We use the latter modulus for
  the connecting identity rules.

At level zero take $P=8,C=1$. A single rule sends $1+8u$ to
$u$ at yes. The other seven classes go unchanged to no. Use
modulus eight for these seven pieces.

## 2. Alternating the primes

Let $P=p^a$ and $q$ be the other prime in $\{2,3\}$. The
multiplicative order $L$ of $q$ modulo $P$ is
$$
 L=P/4\quad(p=2),\qquad L=2P/3\quad(p=3).
$$
Indeed, $3^2-1$ has 2-adic valuation three. Each further
squaring raises it by one since the intervening power is one
modulo eight. The order is a power of two and the formula
holds for $a\ge3$. For $p=3$ start with $2^2-1$ of valuation
one. Cubing a number congruent to one modulo three increases
the valuation of its difference from one by one, by expansion.
The order is even and divides $2\cdot3^{a-1}$. In both cases
$v_p(q^L-1)=a$. Set
$$
 P'=q^L,\qquad C'=C(q^L-1)/P .
$$
Then $0<C'<P'$ and $C'$ is integral and coprime to six. The
first values of $P$ are $8,9,64,3^{16}$, and thereafter
$P'\ge 2^{P/4}>P$, so the valuations just used suffice.

Let $U$ be the integers in the coset $C\langle q\rangle$
modulo $P$. For $p=3$ these are all units modulo three. For
$p=2$ these are precisely the residues $C,3C$ modulo eight.
In both cases inclusion and the order count give equality.
In particular $q$ takes the residue set to itself, and division
by $q$ maps $qU$ bijectively onto $U$.

Take two disjoint copies of the level $d$ graph, one reversed
and one forward, and three new states for input and exits.
Use unchanged coordinates on the following connections.

* Connect the new input to reversed yes and forward yes to
  the new yes.
* Connect forward no to reversed no only on the active pieces
  of the old no set, using one rule per piece.

Call the reversed input state the junction, with coordinate
$Z$. Finish the connections as follows.

* If $Z\notin U$, pass $Z$ unchanged to forward input.
* If $Z\in U$ and $q\mid Z$, pass $Z/q$ to forward input.
* If $Z\in U$ and $q\nmid Z$, pass $Z$ unchanged to the new
  no state. Its active set consists of these coordinates.

For the junction use the common modulus $6$ if $p=3$ and $24$
if $p=2$, also for the new no pieces. For division a canonical
residue and its modulus both divide by $q$ exactly. The first
two cases together feed forward input bijectively. Every
connection uses a free side of a path endpoint.

## 3. Paths and boundedness for all coordinates

Input $x$ first reaches $Z_0=Px+C$ at the junction by reversing
the old accepting path. After a successful division, forward
acceptance exits at the new yes. On rejection the connection
between the no states retraces the old path, so the junction
receives exactly the divided coordinate. While divisions
continue the junction values are $Z_j=(Px+C)/q^j$. The first
positive $j$ returning to $C\bmod P$ is $L$, provided that
many divisions are possible. Equivalently
$$
 q^L\mid Px+C\quad\Longleftrightarrow\quad x\equiv C'\pmod{P'}.
$$
Here $PC'+C=Cq^L$ and $P$ is a unit modulo $q^L$. The yes
output is $(Z_L-C)/P=(x-C')/P'$. A failed division exits at
the new no state.

This describes every new path that meets $U$ at the junction.
Indeed, trace back from any $Z\in U$. If it is $C\bmod P$
its predecessor path begins at new input. Otherwise reversing
the passage through both no states leads back to $qZ$, since
$Z$ is rejected and has a unique incoming division at forward
input. Multiplication reaches $C\bmod P$ in fewer than $L$
such rounds. A junction value outside $U$, including zero,
always produces rejection in the forward copy and returns
unchanged to that junction in a cycle. Inherited cycles and
isolated vertices stay separate. Every old input to exit path
in either copy is incident to the junction or a connection
to it, since all old inputs are used. This proves the required
component description and uniform bound by the old bound and
the finite number of rounds.

To check the individual rules, fix $x=b+q^L k$. The initial
reversed path is common to all $k$ by the old yes formula and
the old itinerary property. Whenever reached,
$$
 Z_j=(Pb+C)/q^j+Pq^{L-j}k.
$$
For $j<L$ this fixes the junction residue modulo the common
modulus used there. Each divided value, even the last, has
a fixed residue modulo $P$. Thus the entire forward path is
common by induction. A rejection specifies one active no
piece and hence one connecting rule, then retraces the same
path. Failure to divide selects one piece of the new no set.
This proves all three properties in §1 at the next level.

Write $K_d$ for the common number of edges on the accepting
path. The construction gives $K_0=1$ and $K_{d+1}\ge L\ge P_d/4$
in both cases, since $2P_d/3\ge P_d/4$.
The number of states is $6\cdot2^d-3$, starting at three and
doubling with three new states. The number of rules is
$O(2^d)$ since each level adds a bounded number to twice the
previous count.

## 4. A word of finite order

Add a terminal state and one unchanged edge from yes to this
terminal on all integers. Let $M=M_d$ be the least power of
three at least $36\cdot2^d$. Assign two distinct labels $+,-$
to each state, using different residues below $M/3$ for all
labels. There is room since $2(6\cdot2^d-2)<M/3$. Use $0,1$
for terminal plus and minus respectively. Label $i$ with
coordinate $x$ represents $i+Mx$.

For every edge from a state with plus label $i$ to a state
with minus label $j$, swap the two progressions
$$
 i+Mr+Mmu\quad\longleftrightarrow\quad j+Ms+Mnu.
$$
These are disjoint canonical class transpositions, since
the two copies separate sources and targets, and the graph
has at most one edge in either direction at any vertex.
Also swap the spare residues $2M/3,2M/3+1$ modulo $M$.
After this group of swaps, interchange each state's two
labels modulo $M$, preserving its coordinate. The resulting
word $g$ has $O(2^d)$ letters and all moduli divide $24M$.

A plus point follows a forward edge if present and otherwise
changes copy. A minus point does the same backwards. Thus
finite paths are traversed in both directions, cycles stay in
their own copy and isolated vertices have period two. Spare
labels have period at most two. The uniform length bound gives
a common multiple of all periods, so $g$ has finite order.

A nontrivial finite witness follows. Choose a uniform modulus
greater than one fine enough that all powers through the order
map every class affinely onto a class. Such a modulus exists
by refining along the finitely many sequences of letters,
splitting each current image into classes on which the next
letter is affine and pulling them back. The common refinement
of the images of this partition under all powers is invariant.
Nonempty intersections are single classes by the Chinese
remainder theorem, and the original partition occurs among
the images.

## 5. Necessary size of every witness

Write $r(m)=r+m\mathbb Z$. Suppose $0(m)$ is the block at zero. If $M\nmid m$, then
$\gcd(m,M)$ divides $M/3$. The block meets the fixed class
$(M/3)(M)$, so is invariant. It also meets $(2M/3)(M)$,
where $g$ adds one, forcing it to contain consecutive integers.
Thus $M\mid m$ in every nontrivial witness.

From $0(M)$ one step changes to terminal minus and the next
reverses the added edge into yes minus. The following $K_d$
steps reverse the accepting path to input minus, with coordinate
$x\mapsto P_dx+C_d$. In particular the image of $0(m)$ at
this time is a whole class of modulus $mP_d\ge MP_d$.

The $K_d+1$ images of $0(m)$ from yes minus through input minus are
pairwise disjoint. At reverse step $j$ every represented graph
vertex has forward distance exactly $j$ to yes. A path can
meet yes only once. Both terminal classes are also separate
from these images and each other. Thus even an infinite
witness has at least $K_d+3$ distinct blocks. Independently
of any witness, the integer zero visits these same two terminal
labels and the $K_d+1$ distinct vertices along the reversed path.
Its orbit gives the same lower bound for the order of $g$.

Finally $P_{d+1}\ge2^{P_d/4}$, so for $T_0=2$,
$T_{i+1}=2^{T_i}$ we have $P_{i+2}\ge8T_i$ for all $i$.
Indeed the base is $64$, the next case uses $3^{16}$ and
$2^{2T_i}\ge8T_{i+1}$ for $i\ge1$. Also $K_{d+1}\ge P_d/4$.
Both lower bounds therefore exceed every fixed height
exponential tower in the binary input length, which is
$O((d+1)2^d)$. This proves the claimed size obstruction.
$\square$
