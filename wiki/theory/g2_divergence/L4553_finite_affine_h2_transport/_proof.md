---
name: theory/g2_divergence/L4553_finite_affine_h2_transport/_proof
title: "Finite positive affine companions preserve the H2 horn \u2014 proof"
desc: "Exact argument and limitations of L4553."
tags: []
sources: []
created: 2026-10-26T18:40:00Z
updated: 2026-10-26T18:40:00Z
---

# Finite positive affine companions preserve the H2 horn — proof

***

Discard the finite initial prefix. Let the actual branch bits be
$\epsilon,\tau\in\{0,1\}$. Coefficient comparison in an edge identity gives

$$a'=3^{\tau-\epsilon}a,\qquad
b'=\frac{3^\tau b+\tau-a'\epsilon}{2}.$$

Put $\delta=b+1-a$. During an output run of ones the rules become

$$\begin{array}{c|cc}
\epsilon&a'&\delta'\\\hline
1&a&3\delta/2\\
0&3a&3(\delta-a)/2
\end{array}$$

Let $a_{\min},a_{\max}>0$ be the extreme slopes in the finite list,
and choose an integer $K\ge0$ with $3^K\ge a_{\max}/a_{\min}$.
An output-one run contains at most $K$ input zeros: each multiplies
the slope by three, while every other edge keeps it unchanged.

If there are nonzero deltas, let $\delta_{\min}$ and $\delta_{\max}$
be their smallest and largest absolute values, and choose $R\ge0$ with
$(3/2)^R\delta_{\min}>\delta_{\max}$. Put $R=0$ if all deltas vanish.
A common-one segment beginning with nonzero delta has length less than
$R$, since its delta is multiplied by $3/2$ at each step.

At most one common-one segment can have zero delta. On leaving such a
segment at an input zero, the next delta is $-3a/2<0$. Both transition
rules preserve strict negativity throughout the rest of the output run.
Thus every position outside that possible zero-delta common-one segment
belongs either to one of at most $K$ zeros or to one of at most $K+1$
nonzero-delta segments. Their total number is at most
$B=K+(K+1)R$.

If $d_y(t)>2B$, the position $t+B$ lies in that common-one segment,
whose end is at least $t+d_y(t)-B$. Hence
$d_x(t+B)\ge d_y(t)-2B$. If $d_y(t)\le2B$ this inequality is
automatic. Therefore, for all sufficiently large $t$,

$$d_y(t)\le d_x(t+B)+2B,\qquad
D_y(t)\le D_x(t+B)+6B.$$

The inverse list $x=(y-b_s)/a_s$ is finite, has positive slopes, and
has the reversed affine identities. Its own constants give the reverse
envelope bound. L4506 now proves H2 equivalence. Independently, the finite
positive affine bounds
$a_{\min}x_t-\max|b_s|\le y_t\le a_{\max}x_t+\max|b_s|$
and their inverses prove divergence equivalence.

## Rational companion corollary and the use of one integer

[[theory/g2_divergence/L927_finite_rational_companion_rigidity/_index|L927]]
applies to a finite rational synchronous companion on one divergent
ordinary input. After discarding transitions used only finitely often,
each retained edge occurs at infinitely many distinct actual inputs.
The rational difference on that edge is consequently identically zero.
L927's cycle argument makes every recurrent nonconstant rational function
affine with nonzero slope. Since $x_t\to\infty$ and the actual outputs
are positive, every such slope is positive. This proves the corollary.
The constant-function alternative is explicitly excluded. It would not
give a divergent companion.

The elementary finite-affine calculation is a consumer, not a source
construction. It does not infer H2 from count balance alone; L4551
shows the failure of that formal inference. Its H2 application uses
ordinary ternary depths and the finite envelopes in L4506. These
premises are not a proof of the analogous quinary depth statement,
and the conclusion is no divergence exclusion for either cousin map.

## A formal example beyond bounded ordered zero displacement

Let $w=010000$, $v=000111$. Their lengths are six, their odd counts
are one and three, and their $z$-deposits are $63$ and $189$.
The relation $y+1=(x+1)/3$ changes under $w\mapsto v$ to
$y+1=3(x+1)$; under $v\mapsto w$ it returns to the first relation.
Both relations admit arbitrary common odd steps. Expanding the two
six-step identities gives twelve positive affine states, with valid
bounds $K=4,R=8,B=44$ in both directions.

Alternate the two word transitions, putting a common run of $r_j$ ones
before each. Use concatenated ramps $8,9,\ldots,8+M$ with unbounded
even ramp lengths, resetting to eight between ramps. Every block in
either tape expands: a valid lower bound at its end is
$(3/2)^8(3/64)=19683/16384>1$. Every prefix multiplier is at least
its block-start multiplier. Thus both multipliers tend to infinity.

Run lengths increase by at most one per block, apart from downward
resets. Every odd run has length at most the next block's $r_j+3$;
each block lasts at least fourteen positions. At a reset, the score
of a future odd run is maximized within a bounded number of nearby
blocks and is at most $39$. For example a run starting at the end of
block $j$ has length at most $8+j+4$ and starts no earlier than
$14j+8$, giving score at most $20-25j$; the current run has score
at most $3(8+3)=33$. These bounds also show every envelope is finite.
The elementary attained-envelope argument of L4506 then gives formal
H2 on both tapes. No infinite ordinary integer realization is asserted.

Inside the long common runs, prefix zero-count differences are zero
in the first phase and two in the second. Each phase has arbitrarily
long such runs, with zeros on both sides at bounded additional distance.
Any bounded matching of ordered zeros with one fixed ordinal offset
would force the same zero-count difference at the centers of all
sufficiently long common zero-free runs. The two differences contradict
this. Thus finite positive affine identities apply beyond that matching
criterion, while the source construction remains a separate problem.
