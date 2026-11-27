---
name: theory/g2_divergence/L4672_nonunit_slope_common_future/_proof
title: Proof of common-future residual separation
desc: Fixed-window slopes form a finite set disjoint from the prescribed slope class.
tags: []
sources: []
created: '2026-10-27T18:00:00Z'
updated: '2026-10-27T18:00:00Z'
---

# Proof of common-future residual separation

***

For the positive shortcut map $T$, write $x_t=T^t(n)$,
$y_t=T^t(y_0)$, $z_x(t)=x_t+1$ and $z_y(t)=y_t+1$. Let $O_x(t)$ and
$O_y(t)$ count odd steps before clock $t$, and put $\Delta_t=O_y(t)-O_x(t)$.
For any fixed $a_0>0$ define the actual coordinates

$$
a_t=a_0 3^{\Delta_t},\qquad z_y(t)=a_tz_x(t)+b_t.
$$

These coordinates always refer to the same two ordinary positive integers.
With their actual parities $\epsilon_t,\eta_t$, substitution into
$z'=3^\epsilon z/2+(1-\epsilon)/2$ gives

$$
a_{t+1}=a_t3^{\eta_t-\epsilon_t},\qquad
b_{t+1}=\frac{3^{\eta_t}b_t+1-\eta_t-a_{t+1}(1-\epsilon_t)}2.
$$

Set $d(x)=v_2(x+1)$, $J(x)=2^{d(x)}\operatorname{oddpart}(x+1)^9$, and
$D(x)=\sup_{s\ge0}(3d(T^s(x))-2s)$. The last supremum is finite:
$z(T^sx)\le(3/2)^sz(x)$ and $27<32$. H2 means cofinal pd clocks of
bounded depth; a clock at $x$ is pd when $D(x)=3d(x)$.

This is an additional scope theorem, not an exclusion of common-future
suppliers in general.

Suppose two divergent ordinary positive orbits share a forward state. After
discarding finite prefixes, `y_t=x_(t+k)` for one fixed integer k. For k>=0,
the actual length-k word gives

    z_y(t)=c_t z_x(t)+e_t,   c_t=3^q/2^k, 0<=q<=k,

with e_t in a finite set. For k<0 invert the corresponding finite branch;
again its slopes and offsets belong to finite sets, with slopes in
`<2,3>={2^r3^s:r,s integers}`. The actual odd-count difference Delta_t is
also bounded, because only one fixed window separates the orbits.

If a0 is not in <2,3>, no `a0*3^Delta_t` equals one of these slopes.
Their finite sets have a strictly positive separation epsilon. Therefore

    |b_t|=|(c_t-a_t)z_x(t)+e_t| >= epsilon*z_x(t)-max|e_t| -> infinity.

In particular, for a0=43/64 even **cofinal** returns to a finite state set
are impossible for a divergent common future. The fixed paid output cut
only multiplies a0 by a 2,3-unit and preserves this obstruction.

Thus the bounded-state 43 mechanism must construct a different divergent
component. A common future remains a valid original-bank supplier, but must
use an unbounded residual in these coordinates or a different initial slope
class. The theorem requires divergence: convergent ordinary pairs can share
a future and have bounded states with this slope. It does not turn
[[theory/g2_divergence/L4912_bounded_edit_common_future/_index|L4912's bounded-edit scope]]
into a prohibition on all filters; no result of L4912 is used in this proof.
