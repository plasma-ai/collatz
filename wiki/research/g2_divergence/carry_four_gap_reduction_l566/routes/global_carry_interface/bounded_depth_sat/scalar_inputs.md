---
name: research/g2_divergence/carry_four_gap_reduction_l566/routes/global_carry_interface/bounded_depth_sat/scalar_inputs
desc: |
  Re-derivation of the scalar inputs of the bounded-depth sketch by
  L785's elementary argument: survivor occupancy, total reciprocal mass,
  the Kummer Cesaro bound and NT, with an explicit growth constant, the
  moving-base telescope F3 and the exact meaning of the carry-column
  defect.
tags: []
sources: []
created: 2026-10-20T23:14:52Z
updated: 2026-10-20T23:14:52Z
---

# research/g2_divergence/carry_four_gap_reduction_l566/routes/global_carry_interface/bounded_depth_sat/scalar_inputs

This page re-derives, for the
[[research/g2_divergence/carry_four_gap_reduction_l566/routes/global_carry_interface/bounded_depth_sat/_index|bounded-depth
sketch]], the fragments it consumes from
[[theory/g2_divergence/L785_bounded_depth_survivor_bounds/_index|L785]],
following L785's own elementary argument. It is author work by Plasma AI
at tier 0 and is not an independent verification of L785. It adds an
explicit growth constant, the moving-base form F3 of the carry telescope,
and the positional meaning of the carry-column defect.

Conventions: `T(x)=(3x+1)/2` for odd `x` and `x/2` for even `x`;
`z_t=T^t(n)`; `x_0,x_1,...` are the successive odd points; `t_i`,
`s_i`, `L_i` are the depth `v_2(x_i+1)`, the binary digit sum and the
bit length of `x_i`; `c_i` counts the columns of the binary addition
`2x_i+(x_i+1)` that produce a carry. `S_B` is the set of odd `m>0` all
of whose future odd points have depth at most `B`, and `F_B(j)` counts
binary words of length `j` without `1^(B+1)`.

## Occupancy and reciprocal mass

**Parity cylinders.** Two integers have the same first `j` parities if
and only if they are congruent modulo `2^j`. For `j=1` this is parity.
If `x=y (mod 2^j)` with `j>=1`, they share the first parity `b`, and
`T(x)-T(y)=3^b(x-y)/2` is divisible by `2^(j-1)`, so the induction
hypothesis gives the remaining `j-1` parities. Conversely, equal first
parity `b` and equal next `j-1` parities give `2^(j-1)` dividing
`3^b(x-y)/2`, and `3^b` is odd. Hence every block of `2^j` consecutive
integers realizes each word of length `j` exactly once.

**Depth is the odd run.** For odd `x` with `x+1=2^t u`, `u` odd,
`T(x)+1=3(x+1)/2=3*2^(t-1)u`. If `t>=2`, `T(x)` is odd of depth `t-1`;
if `t=1`, `T(x)` is even. So the run of consecutive odd steps from `x`
has length exactly `v_2(x+1)`, and every parity word from a member of
`S_B` avoids `1^(B+1)`.

**Occupancy.** Map `S_B` intersected with `[2^j,2^(j+1))` to parity
prefixes of length `j`. The block has `2^j` consecutive integers, so the
map is injective, and its image avoids `1^(B+1)`. Hence the block holds
at most `F_B(j)` survivors, for every `j>=0`.

**Mass.** A word without `1^(B+1)` factors uniquely into blocks `1^r 0`
with `0<=r<=B`, followed by at most `B` ones, so

\[
 G_B(z)=\sum_{j\ge0}F_B(j)z^j=\frac{1+z+\cdots+z^B}{1-z-\cdots-z^{B+1}} .
\]

At `z=1/2` the denominator equals `2^(-(B+1))>0`, and the denominator
sum increases with `z`, so the series converges there. The numerator is
`2-2^(-B)`, hence `G_B(1/2)=2^(B+2)-2`. Weighting each block count by
`2^(-j)` gives

\[
 \sum_{m\in\mathcal S_B}\frac1m\le\sum_{j\ge0}\frac{F_B(j)}{2^j}=2^{B+2}-2 .
\]

## Kummer Cesaro bound and growth

Counting carries by column gives `c_i=s_2(2x_i)+s_2(x_i+1)-s_2(3x_i+1)`.
Since `s_2(x_i+1)=s_i+1-t_i` and dividing by a power of two keeps the
digit sum,

\[
 s_{i+1}=2s_i+1-t_i-c_i,\qquad
 \sum_{i<N}(s_i-c_i)=s_N-s_0+\sum_{i<N}(t_i-1).
\]

From `x_(i+1)+1<=(3x_i+1)/2+1=(3/2)(x_i+1)`, `s_N<=L_N` and
`t_i<=B`, the Cesaro limsup of `s_i-c_i` is at most
`B-1+log_2(3/2)=B-log_2(4/3)`, below `B-83/200` since `2^317>3^200`.
This is an upper bound only. It forces no positional event.

**Explicit growth constant.** Suppose `d_t<=B` at every time, `B>=2`.
Every `B+1` consecutive parities contain a zero, so the number `O(N)` of
odd steps among the first `N` satisfies `O(N)<=B(N+1)/(B+1)`. The odd
`z_t` with `t<N` are distinct members of `S_B` when the orbit diverges.
The exact formula
`z_N=n 3^(O(N)) 2^(-N) prod(1+1/(3z_t))`, over odd `z_t` with `t<N`,
and `log(1+y)<=y` then give

\[
 \log_2 z_N\le\log_2 n+\gamma_BN+C_B,\qquad
 \gamma_B=\tfrac{B}{B+1}\log_2 3-1,\quad
 C_B=\tfrac{B}{B+1}\log_2 3+\frac{2^{B+2}-2}{3\ln 2}.
\]

So `z_N<2^m` whenever `log_2 n+gamma_B N+C_B<m`. With distinctness and
the parity-cylinder bijection, these times carry pairwise distinct
factors of length `m`, which is the escape-time floor with an explicit
constant.

**NT on divergent survivors.** For a fixed tail base `r`,
`z_(r+N)/z_r=(3^(O_r(N))/2^N) prod(1+1/(3z_t))` over odd `z_t` with
`r<=t<r+N`. The product lies between one and `exp((2^(B+2)-2)/3)`.
Since `z_(r+N)` tends to infinity, so does `3^(O_r(N))/2^N`, and only
finitely many `N` satisfy `3^(O_r(N))<=2^(N+W)`, for every real `W`.

## F3: the telescope at moving bases

Solving the ledger for `s_i` and iterating `h` times gives, for every
`i` and `h>=0`,

\[
 s_i=\sum_{j<h}2^{-j-1}\bigl(t_{i+j}+c_{i+j}-1\bigr)+2^{-h}s_{i+h}.
\]

From `x_i+1<=2^(L_i)` and the growth step, `x_(i+1)+1<2^(L_i+1)`, so
`L_(i+1)<=L_i+1` and `s_(i+h)<=L_i+h`. Choose
`h(i)=ceil(2 log_2(L_i+2))`. Then `2^(-h(i))<=(L_i+2)^(-2)` and the
boundary term satisfies

\[
 0\le 2^{-h(i)}s_{i+h(i)}\le\frac{L_i+h(i)}{(L_i+2)^2},
\]

which tends to zero as `L_i` grows, uniformly over moving bases. A fixed
horizon has no such uniform bound on a divergent orbit.

## The carry-column defect

In `2x+(x+1)` for odd `x` of depth `t` and bit length `L`, the columns
below `t` produce no carry: there `2x` has bits `0,1,...,1` and `x+1`
has zeros. Column `t` always carries, since both summands have a one
there. Column `L+1` receives at most one unit and produces no carry. So
the carries lie in the `L-t+1` columns `t,...,L`, and

\[
 c=L-t+1-E,\qquad E=\#\{k\in(t,L]:\ \text{column }k\text{ produces no carry}\}.
\]

For `k>t`, column `k` adds bit `k-1` and bit `k` of `x`. A running carry
stops exactly at a column where both bits are zero, and restarts at a
column where both are one. Hence `E=0` if and only if the bits of `x` in
positions `t,...,L-1`, the word above the trailing ones, contain no two
adjacent zeros. This is the 00-free stratum of L541(c),(e). With
`Z_i=L_i-s_i` and `l_i=L_(i+1)-L_i<=1`, the ledger becomes

\[
 s_{i+1}=2s_i-L_i+E_i,\qquad Z_{i+1}=2Z_i+l_i-E_i,
\]

and F3 has the zero-count form
`Z_i=sum_(j<h)2^(-j-1)(E_(i+j)-l_(i+j))+2^(-h)Z_(i+h)`, with the same
boundary estimate. These identities hold on every orbit. They express
present digit counts through discounted future carries; they do not force
any orbit into the 00-free stratum.
