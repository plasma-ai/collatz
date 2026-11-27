---
name: theory/g0_cycles/unit_support/L7897_equal_budget_block_graph/_proof
desc: |
  Convex boundary weights, exact odd endpoint congruences and the seeded interval bound.
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T00:00:00Z
---

# theory/g0_cycles/unit_support/L7897_equal_budget_block_graph/_proof

***

For a word $u=(a_0,\ldots,a_{L-1})$, put $E_i=\sum_{j<i}a_j$ and

\[
 C_u=\sum_{i=0}^{L-1}m^{L-1-i}2^{E_i},\qquad
 F_u(x)=\frac{Yx+qC_u}{X},\qquad z_u=\frac{qC_u}{D}.
\]

All $C_u$ are positive and odd. The assumptions make all $z_u$ positive.
For a periodic list of blocks $u_0,\ldots,u_{h-1}$, solving its boundary
recurrence gives

\[
 n_0=
 \frac{\sum_{j=0}^{h-1}Y^{h-1-j}X^j z_{u_j}}
      {\sum_{j=0}^{h-1}Y^{h-1-j}X^j}.
\]

All weights are positive, for either sign of $D$. Rotating this formula
places every boundary in $I=[\min z_u,\max z_u]$.

## Exact ordinary inputs

An odd integer $x$ has an odd integer endpoint under block $u$ exactly when

\[
 Yx+qC_u\equiv X\pmod{2X}.
\]

Since $Y$ is odd, this is the single odd residue class in the statement.
It also forces every intermediate point to be an odd integer. To see
integrality, write the suffix relation after a prefix with sum $E_i$;
its remaining multiplier is odd. An integer final endpoint implies that
the power-of-two denominator of the prefix has canceled. Reducing the
same suffix numerator modulo two shows that the intermediate point is
odd. Consequently each specified $a_i$ is the exact dyadic valuation.

Positivity follows directly forward when $q>0$. When $q<0$, solve each
step backward from the positive endpoint as $(2^a y-q)/m$; all the
intermediate points are then positive. Thus the congruence and positive
endpoints characterize the literal ordinary block, not just an affine
identity over rationals.

Enumerate the indicated progression in $I$ for each block and retain
edges whose endpoint is in $I$. There are finitely many candidates. Every
ordinary periodic concatenation is a graph cycle, by the interval result.
Conversely every graph cycle is a concatenation of literal ordinary
blocks, hence an ordinary periodic orbit. Two distinct exponent words
cannot describe the next $L$ ordinary steps from the same integer. This
proves outdegree at most one and the stated bound on a primitive boundary
cycle. Boundary periods count blocks, not necessarily primitive periods
of the underlying odd orbit.

## Numerator and seeded interval bounds

Because every exponent is positive, $E_i\le E-(L-i)$ and

\[
 C_u\le X\sum_{j=1}^{L}\frac{m^{j-1}}{2^j}
     =X\frac{(m/2)^L-1}{m-2}<XY.
\]

For $m=3$, the sharper inequality $C_u<XY/2^L$ follows from the same
display. In the seeded unit case of the statement,

\[
 \frac YX=
 \left(\frac{3^k}{2^A}\right)^t\left(\frac34\right)^B<\frac34,
 \qquad D>\frac X4.
\]

Writing $R=\max C_u-\min C_u$ gives

\[
 |I|=\frac RD<\frac{4Y}{2^L}<\frac{3X}{2^L}<2X,
\]

where $L\ge2$. A residue class modulo $2X$ has at most one representative
in $I$. Reusing a block therefore reuses its input vertex; a primitive
boundary cycle cannot do so before it closes.

## Scope and controls

The proof is elementary and uses ordinary integers at the endpoint
congruence. It does not infer an integer cycle from a rational word.
For blocks $(1,2,2)$ and $(2,2,1)$, the unit graph is empty. At offset
$59$ it contains the two-boundary cycle $347,361$, although both
individual fixed points are nonintegral. Negative-unit and multiplier-five
controls are checked with their actual equations. None is excluded merely
by applying the positive-unit seeded budget outside its hypotheses.

**Verification record.** Author derivation and exact finite evidence only.
The graph is complete for each specified finite block family; it does not
select such a family from an unknown nontrivial unit cycle.
