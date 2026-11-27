---
name: research/spine_potential/g1_tower_kill_l527/proportional_gap/source_limits
desc: Why the inspected published independence windows do not settle the proportional-gap calibration.
tags: []
sources: []
created: 2026-10-26T23:01:58Z
updated: 2026-10-27T01:52:51Z
---

# research/spine_potential/g1_tower_kill_l527/proportional_gap/source_limits

***

The period-ten decomposition gives twenty coupled theta contributions
with height ratio $\lambda=10\log_2(3)/13>15/13$; the latter strict
inequality follows from $3^2>2^3$. The literal degree-one base is
$3^{100}/2^{130}$, and taking powers in the divisor re-encodings
does not change this height ratio.

[[../library/rochev_2011_q_series_linear_independence/theorem_1_1|Rochev's published 2011 Theorem 1.1 gives a conditional multipoint window, not an unconditional value theorem]].
It requires a number field and a place with $|q|_w>1$, a polynomial
$P(y)$ and $Q=1$, nonzero denominator products, nonzero points with
no distinct-point ratio in $q^{\mathbb Z}$, exclusion of
$P(0)q^{\mathbb Z_{>0}}$, positive derivative multiplicities,
and its strict height inequality (1.13). For $P=y^d$, all
multiplicities one and $m=s=20/d$, the four tested choices
$d=1,2,5,10$ have

$$
\alpha=\frac{2s+1/d}{6s^2},\quad
\beta=\frac{2s+3/d}{6(s+1/d)^2},\quad
\gamma=\beta+Z(m+2,s+1)+Z(m+2,s+2).
$$

Using the integral-tail bound
$Z(A,B)<(B^{-2}+(AB)^{-1})/9$, from $\pi^2>9$, gives a strict
upper bound below $15/13$ for each threshold
$(2d/3+\alpha)/(2d/3-\gamma)$. In particular the degree-one
bound is $262696203/249523600$, and the degree-ten bound is
$2171043/2053930$. Thus the strict height hypothesis fails even
before any remaining point checks could make a presentation usable.
This rules out these applications, not every encoding or value estimate.

[[../library/vaananen_wallisser_1989_tschakaloff_independence/satz|The published 1989 Väänänen–Wallisser SATZ supplies a different strict rational-base window]].
It requires rational nonzero points with distinct ratios modulo
$q^{\mathbb Z}$, a reduced rational base $q=r/s$ with $|r|>1$,
an ordinary or prime place, integer linear-form coefficients and
$\gamma<\Gamma(l,\sigma)$. In the present dyadic rational-base
case $\gamma=1-1/\lambda$. At twenty points and no derivatives
the inequality also fails. Its rational-base hypothesis does not
automatically cover a fractional-power gauge over an extension field.

The source digests record statement-level checks of the published
theorems and do not claim that their proofs have been re-derived here.
Neither theorem is a premise of L3650–L3653: they delimit inspected
applications only. The remaining task is a source-sensitive norm
estimate for the actual rectangular generator module.


## Reflection does not halve the displayed source rank

The periodic clock correction is

$$
P(i)=G_i-\frac{3i^2}{20}-\frac{18i}{5},\qquad
(P(0),\ldots,P(9))=(0,1/4,1/5,-3/20,1/5,1/4,0,9/20,3/5,9/20).
$$

It obeys $P(6-i)=P(i)$. With $w_i=2^{P(i)}$ and a primitive
tenth root $\zeta$, the Fourier coefficients satisfy
$c_{-r}=\zeta^{6r}c_r$. Every coefficient is nonzero:
in any dyadic extension containing these algebraic numbers,
the summand at $i=3$ has uniquely least valuation $-3/20$.
Thus reflection pairs coefficients without removing any of the
ten eigenvalues of the constant-coefficient shift annihilator.
There are two self-paired modes, zero and five.

A positive real quadratic-exponential gauge cannot make the twist
period five. If $w_i=AB^iC^{i^2}v_i$ with $v$ period five,
then $P(i+5)-P(i)$ is affine in $i$. Its periodicity would force
constancy, whereas its values at zero and one are $1/4$ and $-1/4$.
The fine-base point classes $3/4,9/20$ also do not close under
reflection to $-3/4,-9/20$. These tests rule out those specific
symmetry reductions, not a different partial-theta value theorem.

For the sufficient source-count comparison
$\lambda_*(p,v)=((p+1)^2+(p+1+1/v)/v)/
((p+1)^2-(p+1-1/v)/v)$, the cases $(p,v)=(10,2),(10,1),
(5,2),(5,1)$ give $507/463,133/111,157/133,43/31$.
In particular $\lambda>110/91>133/111$ from $3^7>2^{11}$,
so even the proposed fusion of the two source types at period ten
does not make that sufficient comparison favorable.
This arithmetic is not an upper bound on all auxiliary constructions.
