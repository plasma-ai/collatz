---
name: theory/g2_divergence/L9387_short_insertion_amplitude_transport/_proof
title: "Short insertions and amplitude — proof"
desc: "The first unmatched zero controls excess depth; polynomial input amplitude cannot dominate a periodic output's exponential amplitude cofinally."
tags: []
sources: []
created: 2026-10-28T06:45:00Z
updated: 2026-10-28T06:45:00Z
---

# Short insertions and amplitude — proof

***

For the positive ternary shortcut map, $d_x(t)=v_2(x_t+1)$ is exactly
the finite number of consecutive odd steps starting at $t$. Call a
branch pair $(e_t,\delta_t)=(0,1)$ an insertion.

## Full depth

Assume that at every insertion after some clock $t_0$ the output has
at most $H$ consecutive odd steps left. At any $t\ge t_0$ for which
$d_y(t)>d_x(t)$, the first source zero occurs at $u=t+d_x(t)$.
The output is still odd there, and

$$
d_y(u)=d_y(t)-d_x(t)\le H.
$$

If $d_y(t)\le d_x(t)$ the desired inequality is automatic. Conversely,
$d_y(t)\le d_x(t)+H$ at an insertion is just $d_y(t)\le H$, because
$d_x(t)=0$. This proves the eventual equivalence, including $H=0$.

Apply the inequality at every $t+s$, multiply by three, subtract $2s$,
and take the maximum over all $s\ge0$. The result is

$$
D_y(t)\le D_x(t)+3H.                                      \tag{1}
$$

The maxima are finite by
[[theory/g2_divergence/L4506_depth_envelope_h2_transfer/_index|L4506's positive-orbit envelope theorem]].
That theorem also identifies H2 with cofinally bounded envelopes, so
(1) transfers H2. Nothing here uses a truncated pd test.

## Ordinary divergence

The proof of
[[theory/g2_divergence/L9383_sublinear_odd_count_loss/_index|L9383 bounds the multiplicative correction on a divergent ordinary input]]:

$$
\frac{x_t}{P_x(t)}
=a\prod_{\substack{s<t\\x_s\text{ odd}}}
  \left(1+\frac1{3x_s}\right)
\le C_a(t+1)^{1/3}.                                       \tag{2}
$$

Indeed a divergent integer orbit has distinct positive values.
The reciprocal sum of any $t$ distinct positive integers is at most
the first $t$ harmonic terms. Taking logarithms of the product proves
(2). Since $x_t\ge1$,

$$
F_x(t)\le 2C_a(t+1)^{1/3}.                               \tag{3}
$$

If the positive integer orbit $y$ does not tend to infinity, it visits
a finite set infinitely often. Repetition makes it eventually periodic.
For its cycle of length $\ell$ with $p$ odd steps, the exact return
equation is

$$
y=\frac{3^p y+c}{2^\ell},\qquad c>0.
$$

There is an odd step in every positive cycle, so $c>0$ and
$3^p<2^\ell$. Consequently $P_y(t)$ decays exponentially while
$y_t+1\ge2$, and $F_y(t)$ grows at least exponentially. This contradicts
$F_y(t)\le K F_x(t)$ on an unbounded set of clocks by (3). Thus $y$
tends to infinity. Combining this conclusion with (1) proves the claim.

For a fixed finite set of positive outputs, a cofinal amplitude bound
supplied by some member at each chosen clock is supplied cofinally by
one fixed member. A depth condition must still hold for that same member.

## Clock shifts, integrality and controls

The argument applies to $x_t=T^{t+k}(n)$ for any fixed $k$. Then (1)
reads $D_y(t)\le D_n(t+k)+3H$; a fixed change in the normalization of
$P_x$ is absorbed in $K$.

Distinct ordinary integer values and the eventual-periodic alternative
are essential in (2) and the output argument. No formal 2-adic or
positive rational completion is substituted for either. Positive $+1$
gives the strict cycle inequality. The signed $3x-1$ cycle through
$5,7,10$ has the opposite multiplier inequality. For $5x+1$ a similar
divergence-only argument is valid, but the depth identity and the
ternary envelope bound used here do not transfer unchanged. These
consumers do not select a proper output for any of the maps.
