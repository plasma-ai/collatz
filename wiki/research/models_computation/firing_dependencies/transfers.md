---
name: research/models_computation/firing_dependencies/transfers
desc: Exact cut, parity, common-order, reverse, recurrent-source, and native-successor transfers, with their scopes and counterexamples.
tags: []
sources: []
created: 2026-10-27T09:29:21Z
updated: 2026-10-27T09:29:21Z
---
# research/models_computation/firing_dependencies/transfers

***

Use the notation and target of
[[research/models_computation/firing_dependencies/_index|the firing-network
sketch]]. Every general proof below is author-recorded. No failed transfer
is a refutation of the Collatz target.

## Additive cuts and latest-parent ancestry

Choose a cut \(s\), set \(W_{s+1}=m^r\), and propagate
\(W_{i+1}=Q_iW_i/m\) along every other edge. The weights are positive
integers, \(W_s=m\prod_{i\ne s}Q_i\). Every firing except \(s\)
preserves \(N_s(c)=\sum W_ic_i\); firing \(s\) changes it by \(-mD\).
Hence a complete stabilization satisfies

\[
 N_s(e)+kN_s(\mathbf1)=mD\,u_s.
\]

This is exactly weighted balance. Its proposed additional dyadic/ternary
imbalance vanishes at every actual return, including the positive controls.

For unit input, event 1 consumes the original \(Q_i-1\) chips and the
new input chip. The latest parent of event \(n\ge2\) is
\(\lceil Q_i(n-1)/m\rceil\) at its predecessor. Thus latest-parent
layers are the integer ceiling recursion
\(z_{n+1}=\lceil(mz_n+1)/Q_i\rceil\) around the cycle.
At an integer return, the remaining gaps satisfy

\[
 g_{n+1}=\lfloor m g_n/Q_i\rfloor.
\]

A gap can increase at a single step: on the production-five cycle at 13
the initial gap changes from 13 to 32. Over a full lap it contracts by
at most \(\alpha=m^r/\prod Q_i<1\), so a nonnegative integer gap
eventually vanishes. The same law holds for the positive controls.
No additional exclusion follows from that contraction.

## The legality correction and failed counting repairs

By [[theory/models_computation/cyclic_firings/L5770_cyclic_legal_prefixes/_index|L5770]],
the legal region is

\[
 \Lambda(k)=\{v\in\mathbb Z^r:0\le v\le u(k),\ Lv\le Q+(k-1)\mathbf1\}.
\]

The omitted raw points form
\(u(k)+\mathbf1+\{h\ge0:Lh\le(m-1)\mathbf1-e(k)\}\).
If \(d\) is the first return input, concatenating that return gives
\(f(k+d)=f(k)\) and \(u(k+d)=u(k)+dx\). Thus the omitted-pocket count
is \(d\)-periodic. The full region count need not have that simple period.

| Fixture | Input \(k\) | Legal prefixes | Raw nonnegative-state scripts |
| --- | ---: | ---: | ---: |
| Terminal \((2)\) | 1 | 2 | 5 |
| \(19/5\) | 1 | 42 | 55 |
| \(19/5\) | 5 | 462 | 481 |
| \(5/7\) | 1 | 5 | 7 |
| \(5/7\) | 7 | 31 | 34 |
| Production five at 13 | 1 | 256 | 563 |
| Production five at 17 | 1 | 144 | 314 |

Reflection \(v\mapsto u-v\) is not generally a symmetry of the forward
region, even at a unit return. For the two positive controls it misses
200 and 72 reflected prefixes respectively. It maps to the reverse
region instead.

The two-site production-five profile \(a=(1,4)\) has \(d=1\), but its
first six legal-prefix counts are \(6,11,17,23,30,37\), with nonzero
third differences. Thus the claim that return period 1 makes this count
a single quadratic is false. Exact counts through input 600 also show
that step \(d=7\) does not make the third differences vanish for the
production-three profile \((1,3)\). Finite quadratic patterns with
periods 16 and 56, respectively, are observations only, not proofs of
eventual quasipolynomiality or minimal periods.

Signed reciprocity needs an additional bridge: for the \(3x-1\) control
through 5, \(Q=(4,2)\) and \(L(5,7)=(-1,-1)\). The raw count region
contains the unbounded ray \(n(5,7)\), so a bounded-polytope reciprocity
formula cannot be read directly as that legal-prefix count. Even for
\(Q=(4),m=3\), continuing the positive-input count \(k+1\) to \(k=-1\)
gives zero, whereas the stable source \(b-\mathbf1\) has the empty
prefix. These are failed transfers, not a prohibition on every possible
reciprocity theorem.

## Last-layer peeling and the central common-order circuit

From \(Q\), firing every site once is legal and leaves \(m\mathbf1\).
Under a unit return \(u=x\) is odd, so the remaining quota \(u-\mathbf1\)
is even. At production three, it is also a legal prefix from \(Q\):
its resulting state is \(2Q-4\mathbf1\ge0\), and L5770 supplies legality.
A complete execution can therefore end with one firing per site.
At a threshold-two site the corresponding production-five state would
be \(2Q-6\mathbf1=-2\), so this peeling step explicitly uses three.

The inference that the warm-up odometer from \(3\mathbf1\) cannot be
positive and even is false. For

\[
 a=(1,2,2),\quad Q=(4,2,4),\quad
 u(1)=(7,11,9),\quad e(1)=(0,0,2),
\]

the odometer from \(3\mathbf1\) is \((6,10,8)\).

The next repair tries to glue the two legal realizations of
\(w=u-\mathbf1\), from \(Q\) and from \(3\mathbf1\), into one order
legal from \(c=\min(Q,3\mathbf1)\). Legality from that minimum follows
for a *fixed common word*, but existence of the common word is false.
In the displayed fixture, both original sources admit \(w=(6,10,8)\).
From \(c=(3,2,3)\), the actual odometer is only \((3,5,4)\), ending
at \((3,1,2)\); the larger prescribed \(w\) would end at \((3,0,1)\)
but is not legal. The merged dependency order contains

\[
 (0,4)\longrightarrow(1,6)\longrightarrow(2,5)
       \longrightarrow(0,4).
\]

The latest-parent formulas give exactly those three requirements.

Keeping zero residual at larger input does not repair the transfer:
for \(Q=(8,2,2),k=5\), the actual return is \(u=(19,31,49)\).
Both the original source and the post-warm-up source admit
\(w=(18,30,48)\). Their minimum \((7,6,6)\) has actual odometer
\((15,25,40)\). All five added chips per site are retained here.

Even conditional on a hypothetical nonterminal unit return, the same
gluing is impossible. Its proposed endpoint from \(c=\min(Q,3)\) is
\(c+Q-4\), stable. A positive even complete odometer from \(c\le Q\)
contradicts
[[theory/models_computation/cyclic_firings/L5771_primitive_firing_odometer/_index|L5771]].
More explicitly set \(n_i=(u_i+1)/2\). These indices lie within \(w\)
and their latest-parent requirements satisfy

\[
 p_i(n_i)=n_{i-1}+\left\lceil\frac{Q_i-2c_i-2}{6}\right\rceil
         \ge n_{i-1}.
\]

For dyadic \(Q_i=2,4,8\) the added term is zero, and for larger dyadic
thresholds it is nonnegative. Site-order edges therefore close a central
circuit. It does not disappear when the residual is zero. A new matching
would need a different operation, not this union of orders.

## Reverse ancestry is defined and dual

Reverse an actual complete word from \(s\) to \(f\), retaining its actual
quota \(u\). A reverse firing of type \(i\) consumes \(m\) at \(i+1\)
and emits \(Q_i\) at \(i\). The reversed word is legal from the literal
final state \(f\), which equals \(b\) only at a return.

Reversal gives a bijection between complete legal words with these
quotas. Fixed FIFO graphs, including site-order edges, have exactly those
words as their linear extensions. Their partial orders are therefore
dual under event relabeling \(n\mapsto u_i+1-n\). In particular reverse
prefixes are exactly \(\{u-v:v\in\Lambda(k)\}\). This is a canonical
construction, but agreement of its two order heights supplies no
independent arithmetic condition. The heights on the displayed fixtures
are \(1\), \(19\) and \(53\) for \(19/5\) at inputs 1 and 5,
\(2\) and \(11\) for \(5/7\) at inputs 1 and 7, and \(93,63\) for
the two production-five unit returns.

## Recurrent-source deletion

Let \(R\) be the periodic stable states of unit addition. L5772 proves
one per lattice class, with periods \(d\); \(R\) is also an up-set.
Indeed a returning word from \(c+k\mathbf1\) to \(c\) is still legal
with extra chips \(c'-c\ge0\), and ends at stable \(c'\).

Under a unit return every recurrent state returns after one addition
with odometer \(x\). The proposed source \(b-\mathbf1\) is never such
a state, since adding one gives the already stable \(b\).

For a high site \(Q_j\ge4\), a sharper proposed recurrent source is
\(c=b-\mathbf1+e_j\). If it were recurrent under a nonterminal
production-three unit return, start at \(c+\mathbf1=b+e_j\).
Fire \(j\), then once around the cycle. The resulting state is
\(2\mathbf1+e_j\le Q\). Its remaining positive even odometer
\(x-\mathbf1\) would contradict L5771. This conditional argument
uses production three: production five leaves \(4\mathbf1+e_j\),
which exceeds threshold two.

Its unconditional recurrence supplier is false. For \(Q=(8,2,2)\)
every single-boundary candidate is transient; the high-site
\(c=(7,0,0)\) has unit odometer \((2,3,5)\) and final state \((7,1,0)\).
The two high candidates in \(Q=(4,2,4)\) are also transient.
A supplier restricted to a hypothetical dyadic unit return remains
unproved; no such recurrence theorem is available here.

## The native successor and canonical unit chunks

Use the maps \(\Phi,G,F,H=GF\) of
[[theory/models_computation/cyclic_firings/L5772_native_cube_successor/_index|L5772]].
Every successor has \(H(c)=c-Lw\), where \(w\ge\mathbf1\).
Its coordinate gcd is one: a common divisor \(h\ge2\) would make
\(c-L(w/h)\) an integer stable point strictly between the two adjacent
fiber states, a contradiction.

At production-three unit return, \(b=L\mathbf1+2\mathbf1\) belongs to
the zero class. Its successor chain starts at \(b\) and ends at 0.
The complement \(F\) reverses its order. Its central two consecutive
states are \(b-\mathbf1\) and \(\mathbf1\), since
\(H(b-\mathbf1)=G(\mathbf1)=\mathbf1\). Write its first half as

\[
 b=c_0,c_1,\ldots,c_t=b-\mathbf1,\qquad
 c_j=b-Lz_j,\quad 0=z_0<z_1<\cdots<z_t=x.
\]

From the original source \(Q\), the state after \(z_j\) is \(c_j+\mathbf1\).
L5770 makes each \(z_j\) a legal prefix. Their event sets are nested
FIFO ideals, so one complete legal order visits all these endpoints.
Thus the differences \(z_{j+1}-z_j\) are canonical legal chunks
without deleting or replacing any input chip.

If \(t=1\), then \(H(b)=\operatorname{stab}(2\mathbf1)=b-\mathbf1\)
with auxiliary odometer \(x-\mathbf1\). For a nonterminal return this
contradicts L5771. Therefore such a return requires at least two chunks.
The missing theorem is a dyadic production-three constraint excluding
those multiple chunks; the construction does not supply it.

Coordinate descent fails: for \(a=(1,3)\),
\(H(5,0)=(0,1)\). Unweighted chip-count descent fails at
\(a=(1,1,1,1,4)\), where

\[
 H(10,1,1,1,0)=(15,0,1,0,1)
\]

increases the total from 13 to 17. The valid linear potential
\(\mathbf1^tL^{-1}c\) decreases, but also decreases on the positive
production-five controls. Their native centers are \((17,0,1)\)
and \((2,0,7)\), and both b-fibers have 42 states.

## An even-threshold control with production three

Take

\[
 Q=(10,2,2,2,2,4,4,2,4),\qquad
 x=(31,47,71,107,161,121,91,137,103).
\]

Directly \(Lx=\mathbf1\), \(\prod Q_i=20480\), \(3^9=19683\),
and \(D=797>0\). Literal stabilization from \(Q\) returns \(b\)
with this odometer. The corresponding outgoing divisors are
\((2,2,2,2,4,4,2,4,10)\), so this is not a Collatz cycle.
Its b-fiber has 28 states, with 13 first-half chunks; the first is
\((x+\mathbf1)/2\).

This control satisfies production three, even thresholds, positive
conductor, literal unit return, native center \(\mathbf1\), and the
canonical legal chunk construction. Any exclusion using only those
facts proves too much. An invariant using full dyadic thresholds is
not refuted by this control.

## Counting scope and possible interfaces

The recurrence count \(D\) is coprime to 6 at production three with
dyadic thresholds. It rules out a free action of order 2 or 3 on \(R\),
but not every Burnside or fixed-point trace argument. The number of
fixed points of unit addition is exactly \(0\) if \(d>1\), and \(D\)
if \(d=1\). The finite transition maps compute those values on every
fixture. An independent trace formula using the literal input and
coefficient three is a possible interface to equivariant or topological
methods; no such formula is constructed here. Merely recomputing \(d\)
would repeat the denominator test.

The other tested refinements are
[[research/models_computation/firing_dependencies/binary_packets|binary
phase splitting and full packet expansion]]. Their exact phase credit
and conjugacy explain why those particular transfers do not add an
exclusion. They do not prove a barrier to every ancestry operation.
