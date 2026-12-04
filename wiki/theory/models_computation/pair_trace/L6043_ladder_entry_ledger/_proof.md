---
name: theory/models_computation/pair_trace/L6043_ladder_entry_ledger/_proof
desc: "First meeting with the orbit classifies every positive ancestor; a reciprocal telescope gives the finite-completion consequence."
tags: []
sources: []
created: 2026-10-27T19:01:16Z
updated: 2026-10-27T19:01:16Z
---

# theory/models_computation/pair_trace/L6043_ladder_entry_ledger/_proof

## First entry

Every ancestor outside the initial tree and the orbit has a unique first
meeting with the orbit prefix, at some $x_{s+1}$, through the predecessor
other than $x_s$. Nonperiodicity of $x_t$ prevents both a second first
meeting and a repeated ancestor path.

If $x_s=y$ is odd, the other predecessor is $3y+1$. Its successive
even ancestors are exactly $2^m(3y+1)$. An odd predecessor of this
spine exists exactly when $m=2j-1$, $j\geq1$: its value is
$(4^j(3y+1)-1)/3=u_j(r)$. Distinct such trees cannot meet before the
spine, by determinism. Their clocks to $x_{r+1}$ are
$3/2^{2j+1}$, while the original clock there is $(3/2)A_r$.
This proves the up-rung formula and the spine formula.

If $x_s$ is even, the other predecessor exists exactly when
$x_s=4\pmod6$, and it is $(x_s-1)/3$. Because the source is odd,
this even state belongs to the zero run after a preceding odd state
$y=x_r$. In that run $x_{r+a}=(3y+1)/2^a$; the condition
$x_{r+a}=1\pmod3$ holds exactly at even offsets $a=2i$.
The other predecessor is then $d_i(r)$, a positive odd integer.
It enters at time $r+2i+1$, with clock $3/2$ against the original
$3A_r/2^{2i+1}$. This proves the down-rung formula. All remaining
ancestors lie in the initial tree or on the orbit. First entry proves
the asserted disjointness.

Taking suprema on each part gives the no-gain criterion. Under
$A_s\geq1$, every spine clock is already below one. No probabilistic
independence or estimate is inferred from disjointness.

The deepest down-rung has threshold $(2/3)A_{r+k_r+1}$ for even
$k_r$, and $(4/3)A_{r+k_r+1}$ for odd $k_r$. A down-rung with
threshold below one supplies a gain by its empty head. Other down-rungs
can also supply gains; their full incoming trees must be tested.

## Reciprocal telescope

Put $b_s=A_s^{-1}$. At an odd input,
$b_{s+1}-b_s=-b_s/3$ and $L_{s+1}-L_s=b_s/3$.
At an even input, $b_{s+1}-b_s=b_s$ and $L_{s+1}=L_s$.
Therefore

\[
 \sum_{s<H,\ x_s\text{ odd}}b_s=3(L_H-n),\qquad
 \sum_{s<H,\ x_s\text{ even}}b_s=L_H-n+b_H-1.
\]

Adding gives the identity. Passing to the stated limits uses only
monotone convergence of the positive partial sums. The identity also
holds for arbitrary affine words with their formal real coordinates;
that does not supply an integer realizer.

## Controls and integrality

The tree classification uses actual positive integer predecessors.
The factor $4x+1$ and its clocks use multiplier three. Reflection gives
$4x-1$ for the minus map, but its positive cycles fail the nonperiodicity
hypothesis. For a plus map with multiplier $a>2$, the reciprocal
identity becomes $\sum b_s=2(a-1)(L_H-n)+b_H-1$; thus the telescope
alone does not distinguish multiplier five or prove convergence.
The finite-completion premise for a hypothetical divergent three-map
orbit is a separate input. Rung disjointness does not rule out a
cumulative estimate coupling their residues.
