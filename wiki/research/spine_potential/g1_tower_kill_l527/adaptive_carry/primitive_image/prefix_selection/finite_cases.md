---
name: research/spine_potential/g1_tower_kill_l527/adaptive_carry/primitive_image/prefix_selection/finite_cases
desc: Complete quotient polygons, exhaustive finite-prefix direction minima and original-integer root exceptions for twelve explicit inputs.
tags: []
sources: []
created: 2026-10-26T18:00:00Z
updated: 2026-10-26T18:00:00Z
---

# research/spine_potential/g1_tower_kill_l527/adaptive_carry/primitive_image/prefix_selection/finite_cases

***

The [evidence](evidence/_index.md) retains explicit parity prefixes, complete
support and lattice certificates, and twenty-five full integer lifts.
These prove finite optima, not an asymptotic bound or an integer H1 orbit.
All logarithms in the tables are approximate summaries; the inputs and
verdicts use exact rational numbers.

## Full polygons and finite selection

For a support functional $\ell$, minimize $D_n(P)$ subject to
$\ell(\pi_n(P))=1$. A primal optimizer of norm $\eta$ supplies a feasible
point with support $1/\eta$. A coordinate-bounded dual supplies the matching
upper bound on the entire kernel. The saved polygon's vertices are feasible
points, every edge has such a supporting certificate, and every turn is
strictly convex. Thus the inner hull equals the whole quotient unit polygon.

The checker reconstructs the full original coefficient constraints and
tests dual row-space membership. It uses neither the search's nullspace
basis nor its optimizer or convex-hull search. The subsequent selector
checks every transverse lattice line allowed by
[[theory/g1_tower/L3190_prefix_capped_primitive_selection/_index|L3190's exact finite bound]].
Lattice reduction is not accepted as proof of a shortest vector.

The binary-digit ramp has $d_0=4$,
$d_{i+1}=d_i+1+\operatorname{parity}(\operatorname{popcount}(i))$ and
word $\prod_i1^{d_i}0$. With $H=t_N+1$, let $S_{n,H}$ be the exact-bit
part and $2^H/m_{n,H}$ the unexcluded frontier value.

| $n$ | $N$ | $H$ | Approximate $\log_2 S_{n,H}$ | Maximizing exact valuation | Approximate frontier log gain |
| --- | --- | --- | --- | --- | --- |
| 40 | 76 | 85 | 23.507410 | 83 | 23.624063 |
| 60 | 114 | 125 | 34.659269 | 124 | 36.470297 |
| 80 | 152 | 165 | 44.598024 | 164 | 47.519450 |

The exact-bit maximizing $Y$-pairs are respectively

$$
(801476730109750775,205156551830761584),
$$

$$
(770035044163761583157711377,197108323314144755052333072),
$$

$$
(529401064053906592754346098672743411,
135512476850596382979715781415597104).
$$

Both coordinates are positive, so their original forms
$z_1M+(z_1+z_2)$ cannot vanish on positive integers. The frontier minima
also have no admissible positive integer root. Their displayed gain uses
only the guaranteed $H$ bits, not an inspected later odd bit.

For the prescribed burst word
$\prod_i1^{16+i}0(10)^{b_i}$, where
$b_i=\lfloor(3(17+i)-\lceil\sqrt{16+i}\rceil-2)/4\rfloor$,
the exact-bit optimum at each $n=44,45,46,47,48$ has logarithm approximately
$57.575693$, attained by $(335035089649,49139220480)$ with exact valuation
96. The horizons are respectively 121, 124, 125, 127 and 129.
The independent frontier direction at $n=44$ is

$$
(59401802202217190854321,8712632120249697501184),
$$

with guaranteed precision 121 and logarithmic gain approximately
$43.596768$. At $n=48$ the frontier gain is approximately $47.886404$.
Both are root-free; the old exact-bit direction still wins the capped
comparison. An independent new direction need not be the global winner.

For [[theory/g1_tower/L3185_slow_formal_h1/_index|L3185's slow balanced formal word]],
the $(n,H)$ values $(40,118),(44,129),(48,142)$ give exact-bit log gains
approximately $54.226105,59.630006,66.819079$. Their frontier log gains are
approximately $54.828913,63.641438,68.450386$. These formal-word gains use
the compatible two-adic residue, not an arbitrarily substituted real $Y$;
they do not contradict L3185's real-width statement.

## Actual root capture

For the actual seed $M=63728127$ at $n=68,N=129,H=196$, the unexcluded
frontier minimum is exactly $(1,-63728128)$. Its apparent log gain is
approximately $159.716598$, but it vanishes at the original seed.
It contributes nothing to a nonzero integer contradiction.

After excluding that line, the minimum is attained at

$$
(1575970154758129043080303502823156446416963891428205,
19581035523433534864560187276352270867109801156096).
$$

The root-excluded frontier and the exact-bit maximum both have log gains
approximately $24.748133$. They are not exactly equal: the exact-bit gain
is strictly larger, as the rational certificates check. Its maximizing pair
is

$$
(393992538689532260770075875705789111604240972857051,
4895258880858383716140046819088067716777466221056),
$$

with exact valuation 194. Both nonzero directions have positive coordinates.
The original root, its replacement and every reported maximizing image have
full integer polynomial lifts with their complete image gcds checked.

The twelve polygons have respectively 8, 8, 22, 54, 8 vertices for the
burst cases; 122, 232, 358 for the binary-digit ramp; 38, 138, 174 for
the balanced cases; and 298 for the actual seed. The complete evidence
checks 2920 rational support witnesses, 1586 exact-valuation coset minima,
26 formal frontier or root-excluded coset minima, and 25 integer lifts.
These counts describe coverage, not independent verification standing.
