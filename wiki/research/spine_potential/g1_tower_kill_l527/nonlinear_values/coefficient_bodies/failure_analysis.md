---
name: research/spine_potential/g1_tower_kill_l527/nonlinear_values/coefficient_bodies/failure_analysis
title: Exact failures and their surviving repairs
desc: |
  Free-space lifts, local horizons, real tails and monotone norm potentials fail at explicit witnesses; cumulative actual-lift constructions remain open.
tags: []
sources: []
created: 2026-10-26T00:00:00Z
updated: 2026-10-26T00:00:00Z
---

# Exact failures and their surviving repairs

This account supports the [[research/spine_potential/g1_tower_kill_l527/nonlinear_values/coefficient_bodies/_index|whole-target sketch]]. A counterexample rules out its stated assertion, not every certificate construction in the same frame.

## Free-space gauge does not price a prescribed lift

The free linear unit body is the endpoint parallelogram, with gauge
$\bigl(|aF_L-b|+|b-aF_0|\bigr)/(F_L-F_0)$. It obeys $\gamma_{\rm free}(a,b)\le\max(2,F_0+F_L)(|a|+|b|)/(F_L-F_0)$. Its binomial lift clears rational denominators exactly. However, [[theory/g1_tower/L3490_free_gauge_not_prescribed/_index|the seed-193 prefix costs $25/16$ in the full quadratic kernel where the free cost is $1$]]. Scaling cannot repair a nonzero residual. Full primitive gain is invariant under integral scaling only when the actual or certified valuation is increased by the same dyadic factor; a fixed external order budget is not invariant. The exact forward quadratic-to-linear map cannot be run backward without new equations and costs.

At a fixed full-rank rational kernel there is some finite norm-equivalence constant, but no uniform growing-kernel bound follows. The full quotient body replaces the unjustified identification by an actual finite optimization; two actual lifts and their support bounds provide an effective representation.

## A value-envelope equivalence is not a construction barrier

The [[theory/g1_tower/L3487_integer_root_free_envelope/_index|integer-root-free envelope]] is unbounded off the positive integers, using a finite-order congruence convention. Composing it with any fixed full-rank quotient norm gives the same qualitative equivalence. This is a comparator, not a theorem prohibiting word-dependent constructions.

The zero-value convention matters. At $\alpha=4/3$, the allowed pair $(3,-4)$ has exact zero value and supplies every finite order. If zero values were forbidden for all noninteger $\alpha$, all remaining pairs would instead obey

$$
2^{v_2(a\alpha+b)}\operatorname{odd}(\gcd(a,b))
\le |4a+3b|\le4(|a|+|b|).
$$

Under a hypothetical positive integer realizer the root-free condition does imply nonzero value. No ambiguity remains there. For fixed degree $D$, an integer polynomial $R$ with no positive integer root satisfies $2^\nu\le|R(N)|\le N^D\sum_i|R_i|$ at $N\ge1$, after primitive normalization and with certified order $\nu$. Off the positive integers the linear envelope already gives unbounded finite-order gain. This abstract higher-degree comparator does not give full evaluated image rank or affordable lifts into a prescribed nonlinear family. Only the special affine quadratic section has the stated two-dimensional map.

## A local horizon cannot exclude small mantissas

At modulus $2^6$, $\alpha=33$ has short forbidden vector $(2,-2)$, root-free $\ell^1$ minimum $32$, and envelope value $2$. Yet it is not any $1\le N\le8$ modulo $64$. A full-modulus integer-trap alternative is false.

The correct pigeonhole argument takes $H=\lfloor\sqrt{2^\nu}\rfloor$. Among the $(H+1)^2$ points of $\{0,\ldots,H\}^2$, two have the same residue of $a\alpha+b$. Their difference has sup norm at most $H$. It is either allowed, giving gain at least $2^\nu/(2H)$, or after removing odd content it is

$$
(2^k,-2^kN),\quad 2^kN\le H,\quad
\alpha\equiv N\pmod {2^{\nu-k}}.
$$

The lost $k$ bits are real; the example has $k=1,N=1$.

Every seed $x_0=2^d-1$, $d\ge1$, is globally pd at time zero, with mantissa one. Indeed $y_t=x_t+1\le(3/2)^t2^d$, so

$$
3v_2(y_t)-2t\le3d+(3\log_2(3/2)-2)t<3d\quad(t>0),
$$

because $27<32$. This refutes a local deep-checkpoint exclusion of small mantissas. It does not supply an H1 integer orbit. A future-horizon repair would need an inequality coupling successive actual checkpoints; none is supplied by this local argument.

For the raw carry pair, writing $x_{t_j}+1=2^{d_j}m_j$ gives exactly

$$
\frac{2^{t_j+d_j}}{3^j+3^jF_j}
=\frac{N+F_j}{(1+F_j)m_j}.
$$

The factor $1+F_j$ cannot be omitted: seed $6$, $j=0$, has $N=7,F_0=1,m_0=1$ and raw gain $4$. Removing odd pair content multiplies that gain by $\gcd(3^j,3^jF_j)$, which divides $m_j$; the primitive gain still does not exceed $N$.

## Finite normalization avoids the real-tail premise

[[theory/g1_tower/L3495_h1_divergent_real_series/_index|The all-zero-filler H1 word has real terms tending to infinity]]. Thus H1 alone does not define a finite real tail. A reciprocal bound conditional on one integer realizer is a different premise. Normalization by finite $(1+F_L)^2$ gives the fixed $4N^2$ ceiling without consuming either infinite-tail premise.

## Retained precision does not make the norm potential monotone

[[theory/g1_tower/L3494_body_potential_not_monotone/_index|The seed-15663 prefix loses norm-area potential when one equation is added]], despite increasing actual common order and passing both root barriers. Rank availability and nonnegative lattice transport credit do not prevent this loss.

The repair is cumulative: track actual corrected lifts and add new directions when useful. The tested uniform operator-product estimate costs more than 135 bits and is insufficient. The actual frozen lift product gains more than 28 bits, and renewal gains more than 33. Neither outcome is a universal estimate. Keeping selected image-hull preimages does not retain all possibly useful future coefficient lifts.

A fixed narrow window can also fail badly. On the all-zero-filler H1 word, $(63,186)$ has rank one and optimal normalized gain less than $2^{-1169}$, as bounded using the full norm comparison. Relaxing to $M=185,184$ does not repair it. At $(64,186)$ rank two and a gain lower bound above $2^{101}$ return, with the root barrier passing. This tests adaptive degree release, not a theorem that one degree always suffices.

## Remaining mathematical obligation

For every H1 word relevant to the original-integer contradiction, construct cofinally useful rank-one certificates or two actual lifts with growing normalized determinant/order potential and a valid root barrier. The exact correction maps give a concrete product to estimate. A bound on cumulative loss using the actual power-of-two coefficient rule and tending pd geometry would move this link; more endpoint tables alone would not.

The strict signed theta value remains a separate calibration gap. Neither the checked finite-system hypotheses of the Adamczewski--Faverjon source nor the stated q-series hypotheses of the Rochev source have been supplied for that signed combination. No value theorem is used to bridge the missing estimate. The existing [[research/spine_potential/g1_tower_kill_l527/nonlinear_values/phase_auxiliaries|phase failure scopes]] remain unchanged: finite linear and low-degree failures do not prohibit growing nonlinear auxiliaries.
