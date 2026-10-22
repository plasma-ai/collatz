---
name: theory/g2_divergence/L876_linear_floor_bases_bounded_shadow/_proof
desc: |
  The tail minimum of W(t)-ct rises only at linear-floor times, by at
  most log_2(3/2)-c plus a vanishing error; summing the geometric floor
  bounds the future reciprocal sum and the shadow error; the odd
  proportion under a depth ceiling bounds the growth rate.
tags: []
sources: []
created: 2026-10-21T01:24:01Z
updated: 2026-10-21T01:24:01Z
---

# theory/g2_divergence/L876_linear_floor_bases_bounded_shadow/_proof

This proves the statement of
[[theory/g2_divergence/L876_linear_floor_bases_bounded_shadow/_index|L876]].
Time counts every step of the shortcut map. The argument is
author-recorded by Plasma AI, tier 0.

## Increments

For odd `z_t`, `z_(t+1)/z_t=(3/2)(1+1/(3z_t))`; for even `z_t` the ratio
is `1/2`. Put `eta_t=log_2(1+1/(3z_t))`, so `0<eta_t<=log_2(4/3)` and
`eta_t` tends to zero because `z_t` tends to infinity. Thus

\[
 W(t+1)-W(t)=\log_2(3/2)+\eta_t\quad(z_t\ \text{odd}),\qquad
 W(t+1)-W(t)=-1\quad(z_t\ \text{even}).
\]

Every increment is at most `log_2(3/2)+eta_t`, so
`limsup W(t)/t<=log_2(3/2)` by averaging, and `g<=log_2(3/2)`. Also
`g>=0`, since `W(t)>=0`.

## Clause (a)

Let `c>0`. If `u` belongs to `U_c` then
`W(u+s)-c(u+s)>=W(u)-cu` for every `s>=0`, so `W(s)-cs` is bounded
below on `s>=u`. If `c>g`, choose `c'` with `g<c'<c`; there are
arbitrarily large `s` with `W(s)<c's`, and then
`W(s)-cs<(c'-c)s` is unbounded below. Hence `U_c` is empty.

Now let `0<c<g`. If `z_u` were even, `z_(u+1)=z_u/2<2^c z_u`, so
`u` would not belong to `U_c`; every member is an odd time.

Put `F(t)=W(t)-ct`. For every `g'` with `c<g'<g` there is `S` with
`W(s)>=g's` for all `s>=S`, so `F(s)>=(g'-c)s` there. Consequently `F`
tends to infinity, and `M(t)=min{F(s):s>=t}` exists for every `t`.
It is nondecreasing, and `M(t)>=(g'-c)t` for `t>=S`.

Exactly one of two cases holds at each `t`. If `F(t)>M(t+1)` then
`M(t)=M(t+1)` and `t` is not in `U_c`. Otherwise `M(t)=F(t)`, every
later value of `F` is at least `F(t)`, and `t` belongs to `U_c`; then
`t` is odd and

\[
 M(t+1)-M(t)\le F(t+1)-F(t)=\log_2(3/2)-c+\eta_t .
\]

Fix `T_0` and put `h=sup{eta_t:t>=T_0}`. Summing over `T_0<=t<T`,

\[
 M(T)-M(T_0)\le\bigl(\log_2(3/2)-c+h\bigr)\,
 \#\bigl(U_c\cap[T_0,T)\bigr).
\]

The factor is positive, since `c<g<=log_2(3/2)`. Divide by `T`, let
`T` tend to infinity with `M(T)>=(g'-c)T`, then let `T_0` tend to
infinity, so that `h` tends to zero, and finally let `g'` increase to
`g`. This gives the lower-density bound
`(g-c)/(log_2(3/2)-c)`.

## Clause (b)

Let `u` be in `U_c`. Then `1/z_(u+s)<=2^(-cs)/z_u`, and summing the
geometric series gives `sum_(s>=0) 1/z_(u+s)<=2^c/((2^c-1)z_u)`.
Every product `P_t`, `t>=u`, has positive terms whose logarithms are at
most `1/(3z_s)`, so it converges, and

\[
 0<\log P_u\le\frac13\sum_{s\ge0}\frac1{z_{u+s}}\le\frac{K_c}{z_u},
 \qquad K_c=\frac{2^c}{3(2^c-1)} .
\]

Since `exp(y)-1<=y exp(y)` for `y>=0`, `r_u=z_u(P_u-1)` satisfies
`0<r_u<=K_c exp(K_c/z_u)`.

Put `S_t=z_tP_t=z_t+r_t` for `t>=u`. If `z_t` is odd, then
`P_t=(1+1/(3z_t))P_(t+1)` and `z_(t+1)=(3z_t/2)(1+1/(3z_t))`, so
`S_(t+1)=(3/2)S_t`. If `z_t` is even, `P_t=P_(t+1)` and
`S_(t+1)=S_t/2`. Induction on `N` gives
`z_(u+N)+r_(u+N)=(z_u+r_u)3^(O_u(N))/2^N`.

Let `e_0<e_1<...` be the odd offsets from `u` and write `O=O_u(N)`.
Induction on `N` from the shortcut map gives the exact formula

\[
 2^N z_{u+N}=3^{O}z_u+c_N,\qquad
 c_N=\sum_{j<O}3^{O-1-j}2^{e_j}.
\]

Subtracting it from the previous identity gives
`2^N r_(u+N)=3^O r_u-c_N`, that is,

\[
 r_u=\sum_{j<O}\frac{2^{e_j}}{3^{j+1}}
     +\frac{2^N}{3^{O}}\,r_{u+N}.
\]

The remainder is positive, so the partial sums are at most `r_u`.
It equals `(2^N z_(u+N)/3^O)(P_(u+N)-1)=(z_u+c_N/3^O)(P_(u+N)-1)`,
which is at most `(z_u+r_u)(P_(u+N)-1)` and tends to zero because
`P_(u+N)` is a tail of a convergent product. Hence the series converges
to `r_u`. This step used only convergence of `P_u`, not membership in
`U_c`.

## Clause (c)

Under the depth ceiling, a maximal run of consecutive odd times begins at
an odd value `x`, has length exactly `v_2(x+1)`, and ends at an even
value; so every run has length at most `B`, and every `B+1`
consecutive times contain an even one. The number `O(N)` of odd
`z_t` with `t<N` is therefore at most `B(N+1)/(B+1)`. The exact formula
from time zero gives

\[
 W(N)=\log_2 n+O(N)\log_2 3-N+\sum_{t<N,\ z_t\ \text{odd}}\eta_t .
\]

The last sum is `o(N)` because `eta_t` tends to zero. Dividing by `N`,
`limsup W(N)/N<=(B/(B+1))log_2 3-1`, and so is `g`. If `g=0` then
`U_c` is empty for every `c>0` by (a). If `g>0` then (a) and (b) apply
for every `c` with `0<c<g`.

For `B=1` the same bound is `(1/2)log_2 3-1<0`, contradicting `g>=0`;
this recovers the known absence of divergent orbits with depth at most
one, which is why the statement takes `B>=2`.
