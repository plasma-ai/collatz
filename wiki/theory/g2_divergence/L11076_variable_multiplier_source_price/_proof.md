---
name: theory/g2_divergence/L11076_variable_multiplier_source_price/_proof
title: "Variable-multiplier contact and an ordinary-source finite price \u2014 proof"
desc: "Complete author argument with its hypotheses, contents and scope."
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T00:00:00Z
---

# Variable-multiplier contact and an ordinary-source finite price — proof

***

This establishes [[theory/g2_divergence/L11076_variable_multiplier_source_price/_index|L11076 the stated result]] (author standing).


## Division-free transport and every row content

Take integers $h,K\geq0$ and $\beta\in\mathbb Z^{h+1}$,
with the actual path guarded through every transition used below.
Put $t_i=h+1-i$ for $0\leq i\leq h$ and define

$$
S_j=\sum_i\beta_i w_{j,i}y_{t_i+j},\qquad
D_j=\sum_i\beta_i w_{j+1,i}\epsilon_{t_i+j},\qquad
w_{j+1,i}=\frac g{A_{t_i+j}}w_{j,i},\quad w_{0,i}=1.
$$

Every weight is an integer power of $g$. Substitution into the actual
state recurrence proves $2S_{j+1}=gS_j+D_j$. If
$D_0=\cdots=D_{K-1}=0$, then $2^KS_K=g^KS_0$.
The actual endpoint is integral and $g$ is odd, so
$2^K\mid S_0$ and $u=S_0/2^K=S_K/g^K\in\mathbb Z$.
If $S_0=0$, the next transition gives $D_K=2S_{K+1}$.
The extension theorem L11072 therefore applies to this contact lattice,
including redundant contacts, vanished source directions and zero images.

Writing $O(t)$ for the number of odd steps before $t$ gives
$w_{j,i}=g^{j-O(t_i+j)+O(t_i)}$. Nonzero row entries are signed
powers of $g$, so the complete row content is exactly the smallest
power present. For a zero row there is no division. Removing nonzero
content preserves the contact kernel; its oddness also preserves the
evenness of the source-zero next image.
After removing content, the exponent spread is the range of odd counts
in intervals of the same length with starting points separated by at most
$h$. Sliding an interval by one changes its count by at most one.
Thus each primitive row's exponent spread is at most $h$.
This statement supplies no cumulative cofactor-height bound.

## A paid endpoint consumer

Let $X_t=2^ty_t/g^{O(t)}$ and $v_i=2^ig^{O(t_i)}$.
The weight identity gives

$$
u=2^{-(h+K+1)}\sum_i\beta_i v_iX_{t_i+K}.
$$

For $m=(\max_iX_{t_i+K}+\min_iX_{t_i+K})/2$ and
$d=(\max_iX_{t_i+K}-\min_iX_{t_i+K})/2$, subtract the midpoint
and apply the triangle inequality. With $q=\sum\beta_i v_i$,

$$
|u|\leq P_{\rm var}(\beta)
=\frac{|mq|+d\sum_i|\beta_i|v_i}{2^{h+K+1}}.
$$

Every endpoint comes from the same original source. Equivalently,
$X_t=y_0+\sum_{j<t}\epsilon_j2^j/g^{O(j+1)}$.
No convergence or independence of these sums is assumed. Source,
column weights, interval width and coefficient content all remain paid.
The derivation works for the native signed and five controls, too;
it proves no exclusion without a same-source nonzero vector below price one.

The changing weights are essential. On the shortcut-three orbit of $3$,
the states start $3,5,8,4,2,1,2$ and the digits start $11000101$.
For $h=4,K=3$, the constant filter $(1,0,-1,1,-1)$ has initial source
zero and three zero unweighted digit contacts, but its next state pairing
is $-4$. Its weighted contacts are $(0,0,-6)$, exposing the omitted term.
