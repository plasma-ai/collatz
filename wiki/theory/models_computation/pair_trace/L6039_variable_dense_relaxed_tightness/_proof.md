---
name: theory/models_computation/pair_trace/L6039_variable_dense_relaxed_tightness/_proof
desc: "A backward-closed discrepancy certificate and a squared-clock flow prove a common all-word relaxed survivor set, with explicit finite-pool integer-coordinate examples."
tags: []
sources: []
created: 2026-10-27T17:50:00Z
updated: 2026-10-27T17:50:00Z
---

# theory/models_computation/pair_trace/L6039_variable_dense_relaxed_tightness/_proof

## Small discrepancy boundary

Use the discrepancy theorem in
[[theory/models_computation/pair_trace/L6038_dense_word_geodesics/_index|L6038]] and write a state as $(\delta,h,e)$,
where $e$ is the last original gap. Besides its bounds, $\delta=0$
forces $h=0$, and positive $\delta$ forces odd $h$. At a final
boundary $e=0$ we claim

\[
 \delta\in\{1,2\}\quad\Longrightarrow\quad h=1.       \tag{1}
\]

Every predecessor has, for some integer $0\leq f\leq\delta+e$,

\[
 \delta_{\rm old}=\delta+e-f,\qquad
 h_{\rm old}=\frac{3h-2^\delta+1}{2^{f+1}}.
\]

The old gap must be zero if $e=1$, and may be zero or one if
$e=0$. Impose all integer, parity and bound conditions of L6038.
The following complete predecessor table is closed and includes every
forbidden final state with $\delta=1,2$ and $h>1$:

| State | All admissible predecessors |
| --- | --- |
| $(1,3,0),(1,3,1),(1,7,0)$ | none |
| $(1,5,0)$ | $(1,7,0),(1,7,1)$ |
| $(1,7,1)$ | $(1,5,0)$ |
| $(1,9,1)$ | $(2,13,0)$ |
| $(2,3,0)$ | $(2,3,0),(2,3,1)$ |
| $(2,3,1)$ | $(3,3,0)$ |
| $(2,5,0)$ | $(1,3,0),(1,3,1)$ |
| $(2,7,0)$ | $(2,9,0),(2,9,1)$ |
| $(2,9,0),(2,17,0)$ | none |
| $(2,9,1)$ | $(1,3,0)$ |
| $(2,11,0)$ | $(2,15,0),(2,15,1)$ |
| $(2,13,0)$ | $(1,9,1)$ |
| $(2,15,0)$ | $(2,21,1)$ |
| $(2,15,1)$ | $(3,21,0)$ |
| $(2,21,1)$ | $(2,15,0)$ |
| $(3,1,0),(3,1,1)$ | none |
| $(3,3,0)$ | $(3,1,0),(3,1,1)$ |
| $(3,21,0)$ | $(1,7,0),(1,7,1)$ |

No state is initial. A finite forward path from the initial state
cannot first enter a set containing all predecessors of its members.
This proves (1) at every word length. The evidence checks the table
against the formula, not against a depth-limited forward search.

## Haar bound for every incoming head

For Haar ternary endpoint $z$, let $K(z)$ be the supremum of clocks
of all fully guarded incoming words, including the empty word.
For $D\geq1$,

\[
 \Pr(K(z)>D)\leq D^{-2}.                              \tag{2}
\]

Indeed retain inverse words at their first clock crossing of $D$.
A word with $P$ odd and $Q$ even operations has guard measure
$3^{-P}$ and clock $k=3^P/2^{P+Q}$. Its weighted measure is

\[
 k^2 3^{-P}=(3/4)^P(1/4)^Q.
\]

These are weights of a probability flow on the binary tree. First
crossings form a prefix-free set, so their weights sum to at most one.
At a crossing, $3^{-P}<D^{-2}k^2 3^{-P}$. A union bound proves
(2), with no independence assertion between overlapping guards.

Condition instead on $z=r\pmod3$. The first inverse odd follows
$i$ inverse evens and is legal precisely when $2^ir=2\pmod3$.
Its clock is $c=3/2^{i+1}$, and the remaining ternary coordinate
is Haar. For $D\geq2$, apply (2) at threshold $D/c\geq1$.
Summing $c^2$ over the permitted $i$ gives

\[
 \Pr(K(z)>D\mid z=r\pmod3)\leq c_rD^{-2},\qquad
 (c_0,c_1,c_2)=(0,3/5,12/5).                          \tag{3}
\]

At residue zero no inverse odd is ever legal.

## A union independent of the dense word

Put $n=3u$, $u$ Haar. At time zero only inverse even heads are
possible. For any dense word, L6038 excludes low-count gains. Expose
the first $O$ odd inverse operations of any higher-count candidate.
At $\delta=0$ this is the original suffix, and its remaining prefix
cannot gain at $n$. Otherwise the exposed boundary is

\[
 z=Dn+h,\qquad D=2^\delta,\quad
 h\text{ odd},\quad1\leq h\leq5D-3,
\]

and a gain requires $K(z)>D$. Each $z=3D u+h$ is Haar conditional
on residue $h$ modulo three. At $\delta=1,2$, (1) leaves only
$h=1$, of combined probability at most

\[
 \frac35\left(\frac14+\frac1{16}\right)=\frac3{16}.
\]

For $\delta\geq3$ allow the whole odd interval, including any
unreachable $h$. The residue coefficients repeat $3/5,0,12/5$.
Their sum through $5D-3$ is $(5/2)D-7/5$ for odd $\delta$,
and $(5/2)D-1$ for even $\delta$, hence is less than $(5/2)D$.
The total remaining probability is at most

\[
 \frac52\sum_{\delta\geq3}2^{-\delta}=\frac58.
\]

Thus gains have measure at most $13/16$, leaving at least $3/16$.
The same countable list of $(D,h)$ covers every dense word and every
time. There is no extra union over words or horizons and no discarded
incoming conductor.

## Fixed ternary integers

For a positive integer endpoint, a guarded head is an actual positive
integer path, by the parity argument in L6038. If $K(z)>D$, some
positive source satisfies $m<z/D$. At $n=3$ this gives $m<8$.
The complete trajectories of $1,\ldots,7$ have maximum 26.
Among these sources the maximum clock at the $D=2$ boundary seven
is one, and at the $D=4$ boundary thirteen it is $27/16$.
For $D=8$ the only possible odd boundary at most 26 is 25,
which none of these sources visits. At $D\geq16$ all boundaries
exceed the maximum. Also $K(3)=1$ by divisibility by three.
This proves all-word tightness of the fixed ternary coordinate three.

For $n=7$, any boundary gain has $m<12$. Sources $1,\ldots,11$
again have maximum 26 and none visits the $D=2$ boundary 15.
At $D\geq4$ all boundaries are at least 29. Initial $K(7)=1$:
any gain would start below seven, whose complete paths avoid seven.
This gives a unit ternary example greater than one.

The finite source computations reach the cycle $1,2$, whose clock
is $3/4$. Later repetitions only decrease clock, so first visits
cover every head length. The evidence recomputes those finite paths.
These examples are not infinite integer orbits with dense words:
the prescribed $1101$ from three gives $13/2$, and $111011$ from
seven gives $61/2$. Actual parity fails exactly at those letters.

## Real completion and controls

At a block entrance the odd run followed by an even step has slope
$a_d=3^d/2^{d+1}\geq9/8$ and offset $b_d=a_d-1/2$.
Since $b_d+5\leq5a_d$, backward normalized future carry is at
most five, first for a finite horizon at a block entrance, then by
monotone limits. The carry is nonnegative, so the infinite completion
exists with $n\leq L\leq n+5$.
Immediately before a block's zero the shadow is at most ten.
With $r\geq1$ odd steps left before that zero, it is at most
$1+(2/3)^r(2\cdot5-1)\leq7$. These cover every phase and
give $0\leq LA_t-F_w(n)\leq10$ for all variable dense words.

For multiplier five the squared-clock edge weights become $5/4$
and $1/4$, summing to $3/2$; (2) is not a probability-flow bound.
The reflected dense discrepancy theorem is compatible with the
$3x-1$ cycle $5,7,10$. The explicit positive-source arguments above
use the plus-map paths and cycle attenuation, not a convergence
assumption for either control. All statements here are author-recorded.
