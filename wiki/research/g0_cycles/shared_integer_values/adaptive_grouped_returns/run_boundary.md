---
name: research/g0_cycles/shared_integer_values/adaptive_grouped_returns/run_boundary
desc: "The fixed-chart long-padding boundary law, its finite-atlas scope, and the parameter-dependent charts outside that scope."
created: 2026-10-28T19:04:57Z
updated: 2026-10-28T19:04:57Z
---

# research/g0_cycles/shared_integer_values/adaptive_grouped_returns/run_boundary

For $T_e(x)=(3x+1)/2^e$ and $P_a=R_BL^a$, let $h,h'$ be increasing
affine charts and let P,S be fixed literal words. For a fixed integer t,

$$h'P_a=T_{P1^{a+t}S}h\quad(a\geq\max(0,-t))$$

holds exactly when

$$h(-1)=T_P^{-1}(-1),\qquad h'(1/128)=T_S(-1),$$

$$\frac{\lambda'}{\lambda}
=\frac{3^{|P|+|S|+t-4}}{2^{\sum P+\sum S+t-8}}.$$

Indeed $L^a(X)=-1+(3/2)^a(X+1)$ and $R_B(-1)=1/128$.
Writing both sides as an affine function of $(3/2)^a$ gives these three
equations by direct coefficient comparison.

## Why a fixed atlas eventually has this form

Fix a chart pair with positive rational slopes. The slope ratio forces
the target length and sum, when possible, to be $L=a+l$ and $L+R$
for fixed integers l,R with $R\geq0$. Let $S_j$ be the sum of the first
j target letters and $d_j=S_j-j$. The literal numerator is

$$C_w=3^L-2^{L+R}
+\sum_{j=1}^{L}(2^{d_j}-2^{d_{j-1}})3^{L-j}2^j.$$

There are at most R nonzero jumps, all with positive coefficients from
a fixed finite set. The fixed affine identity also requires
$C_w=A3^a+B2^a$ for fixed rational A,B.

If jumps could escape arbitrarily far from both ends, pass to an
infinite subsequence fixing their number and coefficients and making
each distance from each end constant or divergent. Divide by $3^a$.
The jumps at bounded left distance determine the coefficient of $3^a$
exactly; all other terms tend to zero after that division. Subtract
those exact left contributions. The remaining positive sum is a fixed
multiple of $2^a$. Any interior jump, divided by $2^a$, tends to infinity,
a contradiction. Thus every jump stays within a common bounded distance
of one end. Only finitely many end patterns remain. A pattern not
satisfying the three coefficient equations can occur at most once,
because $3^a/2^a$ is strictly increasing. Eventually every fold uses one
of the asserted prefix/ones/suffix patterns.

The same proof works for a fixed finite atlas and fixed source maps
before and after the varying run. It does not apply when the charts
depend on a or on the complete source word. In particular,
[[theory/g0_cycles/L8692_variable_padding_fold/_index|the explicit E_b identity]]
uses a chart and an exponent depending on b and lies outside its scope.

## Basin tracking and possible denominator factors

The set $\mathcal T=\{T_P^{-1}(-1)\}$ consists of odd rationals in
$\mathbb Z[1/3]$ whose normalized full-division orbit reaches $-1$.
A path between odd rationals with odd denominators must use full
divisions: an overdivision creates a persistent dyadic denominator;
an underdivision makes an even value, causing one at the next positive
division. A path ending at $-1$ therefore follows the normalized orbit.

If $h'\Phi=T_wh$, then

$$h(\Phi^{-1}(-1))=T_w^{-1}(h'(-1)).$$

Thus membership of $h'(-1)$ in $\mathcal T$ requires membership of the
left-hand value. When both endpoints are odd elements of $\mathbb Z[1/3]$,
the normalized-path argument also gives the converse. This excludes
entry-capable successors at a failed virtual preimage; it does not
exclude arbitrary successors or word-dependent grouping. Full virtual
signature rigidity and parity invariance of all tracking atlases remain open.

For example, the three charts of L8685 have virtual values

$$G(-1)=-937/729\to-347/243\to-133/81\to-53/27
\to-11/9\to-1/3\to0,$$

$$A(-1)=-2279/729\to-509/243\to-107/81\to-5/27\to1/9,$$

$$B(-1)=-2117/729\to-937/243\to-107/81\to-5/27\to1/9.$$

None reaches $-1$. Likewise, with
$\xi_b=P_b^{-1}(-1)=-1-258\,2^b/3^{b+4}$ and
$K=(1888X-197)/729$, the point $K(\xi_0)=-218663/19683$
enters the cycle $\{-5,-7\}$, while
$K(\xi_1)=-493621/59049$ reaches zero. The evidence recomputes these
normalized paths. Thus those K cuts cannot reach an entry-capable chart
after the specified zero or one. In a fixed finite atlas they cannot
precede arbitrarily long padding there. This does not forbid the
parameter-dependent E_b charts or the longer joined groups that actually
repair small-padding boundaries.

For a self-compatible chart and a fixed affine return R, the boundary
conditions give

$$\lambda=\frac{T_S(-1)-T_P^{-1}(-1)}{R(-1)+1}.$$

For the five previously folded returns, the offsets and their parts
prime to six are:

| Return (l,B,C) | R(-1)+1 | Possible denominator core |
|---|---|---|
| (3,7,25) | 63/64 | 7 |
| (4,8,83) | 129/128 | 43 |
| (6,12,923) | 2145/2048 | 715 |
| (6,13,1819) | 4641/4096 | 1547 |
| (6,16,3635) | 34221/32768 | 11407 |

These are possible factors, not necessary ones: the numerator can cancel
them. The chart $(11X+2)/9$ in L8679 cancels seven. The H43 chart retains
43, while K and the 59 chart do not. No exceptional-prime equality or
universal finite-state obstruction follows from this factor bound.
