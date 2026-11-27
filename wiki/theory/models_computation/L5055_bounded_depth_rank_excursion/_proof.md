---
name: theory/models_computation/L5055_bounded_depth_rank_excursion/_proof
desc: Finite rank sublevels force a walk to zero, and each edge expands height plus one by at most four.
tags: []
sources: []
created: 2026-10-26T09:13:12Z
updated: 2026-10-26T09:13:12Z
---

# theory/models_computation/L5055_bounded_depth_rank_excursion/_proof

***

Starting at $n$, repeatedly choose a permitted strict rank decrease.
Every chosen endpoint $m$ satisfies $m\leq\Phi(m)\leq\Phi(n)$, so
there are only finitely many possible endpoints. Strict decrease forbids
repetition. The chain therefore ends, and its terminal endpoint must be
0, since the hypothesis supplies a next endpoint at every positive index.

Concatenate the guarded paths between endpoints. This gives a finite
walk from $n$ to 0. Each vertex in the component of the fixed point 0
has forward orbit reaching 0: propagate this fact along any finite
undirected path from 0, using the unique forward value at each vertex.
After removing the self-loop at 0, this component is a tree. Its unique
path from $n$ to 0 is the forward orbit of $n$, and every walk to 0
visits that path.

For any adjacent vertices $x,y$, in either direction,
$y+1\leq4(x+1)$. This follows directly for $S$ and its complete inverse
branches $4x+2$, $4x/3$, and $(2x-1)/3$ with their guards. Every point
of the concatenated walk is at distance at most $D$ from an endpoint
whose value is at most $\Phi(n)$. The excursion bound follows.
If the distance depends nondecreasingly on the rank, every segment has
length at most $D(\Phi(n))$, giving the general form.

To disprove the stated pointwise domination, prescribe the forward
branch word $oP o^L$, where $o$ denotes the odd branch and $P$ the
forward branch $(x-2)/4$. Every such word is realized by a positive
integer cylinder: the reverse maps $(2y-1)/3$ and $4y+2$ are defined
over the 2-adic integers, and fixing the resulting residue modulo
$2^{L+3}$ fixes all the indicated integer branch choices. Equivalently,
construct that residue with the inverse of 3 modulo $2^{L+3}$, then
take a positive representative. This only constructs a finite integer
prefix; it does not replace an orbit by a 2-adic integer.

For these starts, $v_2(n+1)=1$ and

$$\Psi(n)=\frac{3(n+1)}2,\qquad
S^{L+2}(n)+1=\left(\frac32\right)^L\frac{3n+5}{8}.$$

Their ratio exceeds $(3/2)^L/4$. Since $\Psi(n)\geq1$,
$4^D(G\Psi(n)+1)\leq4^D(G+1)\Psi(n)$. Choose $L$ so that
$(3/2)^L>4^{D+1}(G+1)$. The actual excursion contradicts the bound
required of any rank dominated by $G\Psi$.

The walk implication is not sign-specific and would hold for other
functional graphs with the same edge bound. It cannot prove convergence
for a control map without its universal strict-rank hypothesis. In a
nonzero cycle basin that hypothesis is false: a descending rank chain
cannot leave its component and reach 0.
