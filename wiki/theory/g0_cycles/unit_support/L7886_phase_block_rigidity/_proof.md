---
name: theory/g0_cycles/unit_support/L7886_phase_block_rigidity/_proof
desc: |
  Exact argument, boundary hypotheses and literal controls.
tags: []
sources: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T00:00:00Z
---

# theory/g0_cycles/unit_support/L7886_phase_block_rigidity/_proof

***

## Boundary recurrence and convex weights

The full-period map beginning at state $n_p$ is affine with slope $Y/X$
and fixed point $n_p$. Its action on a boundary value is

\[
 z_{r+1}=\frac YX z_r+\frac{X-Y}{X}n_{p_r}.
\]

For a periodic concatenation of $t$ such blocks, solve the recurrence:

\[
 z_0=
 \frac{\sum_{r=0}^{t-1}Y^{t-1-r}X^r n_{p_r}}
      {\sum_{r=0}^{t-1}Y^{t-1-r}X^r}.
\]

The denominator is nonzero and all weights are positive, for either sign
of $X-Y$. The same formula after rotation bounds every boundary between
the original extreme states. This does not claim positivity or integrality
of every intermediate point without the ordinary-word hypothesis.

## Divisibility and the span

The boundary recurrence gives

\[
 X(z_{r+1}-n_{p_r})=Y(z_r-n_{p_r}).
\]

Since $X$ is a power of two and $Y$ is odd and coprime to $X$, odd
integer boundaries imply, for an integer $q$,

\[
 z_r-n_{p_r}=2Xq,\qquad z_{r+1}-n_{p_r}=2Yq.
\]

Both differences have absolute value at most $R$. The strict bound
$R<2\max(X,Y)$ forces $q=0$. Thus both boundaries equal $n_{p_r}$,
and neighboring blocks select the same state. This proves the statement
for all concatenation lengths under its stated span hypothesis.

The evidence checks all phase lists of lengths two through four on M5,
M17, F1, F13 and F17: respectively $28,2793,28,117,117$ lists, with
no nonconstant integral list. No universal span bound for an unknown
positive unit-3 source is assumed. General altered blocks are outside
this theorem and retain their separate residue and support obligations.
