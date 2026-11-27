---
name: theory/models_computation/moving_scale_hubs/L5419_branched_distance_floor/_proof
title: "Three inverse branches force entrance-pair distance: argument"
desc: "Exact argument, quantifiers, and limitations for the claim."
created: "2026-10-26T20:59:22Z"
updated: 2026-10-26T21:08:04Z
---

# Three inverse branches force entrance-pair distance: argument

***


## 1. Three explicit fertile roots

The powers of two modulo nine run through every invertible residue, so
there is exactly one \(e_0\in\{1,\ldots,6\}\) with
\(2^{e_0}w\equiv7\pmod9\). The three integers

\[
r_i=\frac{2^{e_0+6i}w-1}{3},\qquad i=0,1,2,
\]

are distinct, odd, and \(2\pmod3\). The shortcut orbit of \(r_i\)
has exactly the one odd-to-odd segment \(r_i\to w\); every intervening
vertex is even. Put \(R_0=r_2\). Then
\(R_0<2^{17}w\), and every such segment has peak at most
\((3R_0+1)/2\le2^{17}w\).
The box condition \(X=(A/2-1)/2^{40}\ge64R_0\) places all these
fixed segments strictly below \(A/2\).

## 2. Separate cones and a common height

Apply
[[theory/models_computation/moving_scale_hubs/L5416_unit_entrance_cap/_index|the supported-entrance construction]]
to each \(r_i\), using
[[theory/models_computation/moving_scale_hubs/L5400_boxed_predecessor_exit_floor/_index|the boxed floor]].
For each root, the sets at heights \(A\) and \(2A\) have total
cardinality at least

\[
L=\frac{c(X/R_0)^\theta}{B_0(2+\lfloor\log_2X\rfloor)}.
\]

Each endpoint follows a path to its assigned \(r_i\), then to \(w\),
below the relevant lower boundary. Since \(w\) reaches \(4A\), all
the assigned endpoints survive at both upper heights.

Two different assigned cones cannot intersect at an odd vertex before
\(w\). If they did, deterministic forward motion would put two distinct
\(r_i\)'s on the same path. After the first \(r_i\), the next odd
vertex is \(w\); reaching the other \(r_j\) and then \(w\) would
close a cycle below the relevant upper boundary. This contradicts the
finite reaching condition. Thus the first common odd vertex of endpoints
from different cones is \(w\), and each unshared arm includes its own
fixed \(r_i\).

For each of the three roots, choose a height carrying at least \(L/2\)
endpoints. Two roots choose the same height. Every cross pair between
those two sets has distance at least
\(\omega(r_i)+\omega(r_j)\ge2\delta_0\), using
[[theory/models_computation/moving_scale_hubs/L5418_exit_pair_distance/_index|the complete distance]].
Both orientations give at least
\(2(L/2)^2(2\delta_0)=\delta_0L^2\) in that height's \(Z\).
This proves the displayed lower bound. No merged paths have been counted
as distinct endpoints.

## 3. The boundedness consumer

On a hypothetical unbounded positive integer orbit, take a post-odd point,
then halve to its odd part \(w\). It is fertile because a post-odd point
is \(2\pmod3\). This is one fixed ordinary integer. All sufficiently
large \(A\) satisfy the box and reaching conditions. The constants
\(R_0,\delta_0\) then stay fixed, so

\[
Z(A)+Z(2A)\ge c_w A^{41/32}/(\log A)^2.
\]

An eventual power upper bound of exponent less than \(41/32\), or
a cofinal adjacent-pair little-o estimate at this normalization, contradicts
this inequality. This is a conditional implication, not the missing upper
estimate.

The separation from the comparison maps is explicit: the fertile inverse
roots, selected-source injection and boxed exponent are literal \(3x+1\)
inputs. The general distance identity alone permits bounded \(3x-1\)
cycles and supplies no assertion about divergent \(5x+1\) orbits.

## 4. Deleting the upper-exit mask is false

Define \(\widetilde Z(A)\) on those actual supported endpoints that
reach \(1\) below \(2A\): stop their paths at the first \(1\), and sum
the same unshared-arm distance over ordered pairs, with this common terminal
label replacing the upper label. No repeated cycle visits are included.

Take \(w=1\). The three roots are explicitly
\(5,341,21845\), with inverse exponents \(4,10,16\).
They lie outside the known cycle, reach \(1\), and have distinct odd arms.
They cannot occur successively on a path: the future of \(1\) stays in
\(\{1,2\}\). Thus the cone disjointness argument applies without a
hypothetical unbounded orbit. At every sufficiently large adjacent pair,
the construction and pigeonhole give

\[
\widetilde Z(A)+\widetilde Z(2A)
   \ge c_1 A^{41/32}/(\log A)^2,\qquad c_1>0.
\]

Every constructed endpoint reaches \(1\) before leaving the box and then
stays in its cycle, so it is correctly killed by the original \(Z\).
Consequently the eventual assertion
\(\widetilde Z(A)=O(A^\beta)\), for any \(\beta<41/32\), is
refuted by this known bounded basin. The same refutation applies to any
nonnegative extension that includes these terms. It does not refute the
masked estimate. The exact control uses ordinary integer paths and the
retained boxed floor, not a random model or a conjectural divergence claim.
