---
name: research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/orbit_filter_descent/spine_contours/height_scope
title: "Two-completion heights and the remaining arithmetic"
desc: "The held reciprocal floor supplies finite real height for every positive divergent orbit; height identities certify nonmerger but do not select an ordinary source."
tags: []
sources: []
created: 2026-10-28T01:25:09Z
updated: 2026-11-11T03:04:35Z
---

# Two-completion heights and the remaining arithmetic

***

Write $x_t=T^t n$, $e_t=x_t\bmod2$, $O_t=\sum_{s<t}e_s$ and
$P_t=3^{O_t}/2^t$. Direct multiplication and telescoping give

$$\frac{x_t}{P_t}
=n\prod_{s<t:e_s=1}\left(1+\frac1{3x_s}\right)
=n+\sum_{s<t:e_s=1}\frac1{3P_s}.$$

The same rational series has two completions. In the 2-adics,
$v_2(x_t/P_t)\geq t$, so its limit is $-n$. In the reals its terms are
positive and the renormalized orbit increases to $R(n)\in(0,\infty]$.
For $0\leq z\leq1/3$,
$5z/6\leq\log(1+z)\leq z$. Thus $R(n)<\infty$ exactly when the sum of
reciprocals of odd orbit values converges.

[[theory/spine_potential/L683_garcia_tal_floor/_index|L683 supplies that reciprocal convergence for every divergent positive shortcut orbit]].
This is a consumption of its held tier-0 statement, not a new verification or
promotion of the imported result.
[[theory/g2_divergence/div/L325_divclose_equivalence_package/_index|L325(c) supplies the corresponding product and height equivalences]]
at its recorded tier 1. The elementary identity above converts the odd-point
clock to the shortcut clock. In particular there is no additional
infinite-height branch among the target's divergent inputs on these held
premises.

Conversely any bounded positive orbit is eventually periodic. Its cycle
has multiplier less than one: the affine cycle relation has strictly
positive carry, hence $(1-P)x>0$. Along such a cycle $x_t/P_t$ tends to
infinity. Therefore finite $R$ implies divergence. For a finite-height
divergent orbit, $P_t=x_t/(x_t/P_t)$ tends to infinity. These conclusions do
not give a positive lower exponential growth rate. In particular
[[theory/g2_divergence/L4538_bounded_mean_transport_coasting/_index|L4538's coasting alternative]]
is not removed: its bounded mean concerns the output clock and does not
supply a bounded residual or a finite coefficient palette.

## Conditional transport and nonmerger

Let $y_s=T^s m$ have multiplier $Q_s$, let $s_t\to\infty$, and choose
$A_0>0$. Put $A_t=A_0P_t/Q_{s_t}$ and
$C_t=x_t+1-A_t(y_{s_t}+1)$. Then exactly

$$\frac{C_t}{P_t}
=\frac{x_t+1}{P_t}-A_0\frac{y_{s_t}+1}{Q_{s_t}}.$$

The centered height also has the identity
$H_x(t)=(n+1)+\sum_{s<t:e_s=0}1/P_s$. If $R(n)$ is finite, this tends to
$R(n)$. The corresponding $H_y$ is monotone, so boundedness below of
$C_t/P_t$ is equivalent to finite $R(m)$; if both heights are finite,
$C_t/P_t\to R(n)-A_0R(m)$. Subleading residual therefore gives a height
relation. It does not establish such a residual estimate at a chosen paid
integer.

Also $R(T^a n)=P_aR(n)$. If two finite-height positive orbits merge, their
height ratio belongs to $\langle2,3\rangle=\{2^i3^j:i,j\in\mathbb Z\}$.
For the restricted paired filter

$$F=-1-X^2+X^4+X^5+X^6+X^7-X^8,$$

its ratio on $r=243/128$ is

$$F(r)=\frac{804341908383071}{2^{56}}
=\frac{71\cdot11328759273001}{2^{56}}\notin\langle2,3\rangle.$$

On the proved literal paired domain, input and output have positive finite
heights with exactly this ratio. They cannot merge. This is a conditional
certificate, not a construction outside that domain. The native quinary
value $F(3125/128)$ is negative. The
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/orbit_filter_descent/filter_limits|filter-domain analysis]]
retains its literal binary-output and second-application restrictions.

## Surgery and ordering first tests

Changing adjacent input bits $10$ to $01$ at positions $t,t+1$ changes the
seed series by $2^t/3^{O_t+1}$ in either completion, with no other term
changed. A finite edit leaving identical infinite tails gives a merger:
their literal endpoints have the same entire parity tape, which determines
one 2-adic integer. For example 5 has prefix $1000$ and 4 has $0010$;
both reach 1 after four steps, with seed-series difference $1/3+2/3=1$.
This can supply an integer join but is not an original-order descent here.

Fixing an integer displacement $k$ fixes the parity tape of $n-k$ uniquely.
It does not prove that no arithmetic selection of $k$ by infinite surgery
can work. Such a selection still owes original payment, one ordinary output,
and its complete H2 future. Bounded count lag alone is not a complete
envelope estimate, as
[[theory/g2_divergence/L4545_bounded_lag_formal_depth_separation/_index|L4545's formal separation]]
shows; that formal example does not obey the literal half-source coupling.

There is no nontrivial order on positive height classes induced monotonically
by the real order. Powers of two already bracket every positive real by
representatives of the identity class, forcing every class to equal it in
any such ordered quotient. An arbitrary ordering of classes supplies no
relation to original $(u,d)$ payment. This rules out that proposed order,
not all possible arithmetic uses of the height.

## Consecutive chain partners

For odd $c$ with $3\nmid c$, let $a_e=2^ec-1>0$ and
$z_e=(3^ec-1)/2$. Then $T^{e+1}a_e=z_e$ and $z_{e+1}=3z_e+1$.
At the specific clocks

$$T^{e+2}a_e=T^{e+3}a_{e+1}$$

if and only if $z_e$ is odd, equivalently $3^{e+1}c\equiv1\pmod4$.
When $z_e$ is even the two values are $z_e/2$ and $(9z_e+4)/2$,
which differ for the positive source domain. Thus these local joins pair
consecutive depths; they do not classify every possible later join.
At a full minimum $n=2^{d_0}u_0-1$, the lower depth partner cannot join by
this rule. Hence $u_0\equiv1\pmod4$ forces $d_0$ odd, and
$u_0\equiv3\pmod4$ forces $d_0$ even. This is a local minimum restriction,
not a forcing theorem for a complete profile.

## Controls

The height and transport identities have native centered analogues; they
are not a proof excluding their dynamics. The positive signed cycle
$5\to7\to10\to5$ has multiplier $9/8$, hence real height zero, not infinity.
The positive-carry cycle argument above applies to $3x+1$ and $5x+1$, not
to that signed cycle. The bounded-counter theorem
[[theory/g2_divergence/L8773_bounded_counter_residual_merger/_index|L8773]]
states its actual-integer lattice and word-complete hypotheses explicitly.
