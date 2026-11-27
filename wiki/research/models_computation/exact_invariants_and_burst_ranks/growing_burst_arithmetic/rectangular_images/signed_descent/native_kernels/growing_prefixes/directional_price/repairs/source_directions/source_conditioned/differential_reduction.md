---
name: research/models_computation/exact_invariants_and_burst_ranks/growing_burst_arithmetic/rectangular_images/signed_descent/native_kernels/growing_prefixes/directional_price/repairs/source_directions/source_conditioned/differential_reduction
desc: "Useful source values, exact finite degree compression and fully paid module remainders."
tags: []
sources: []
created: "2026-10-29T02:55:57Z"
updated: 2026-10-29T03:01:01Z
---

# research/models_computation/exact_invariants_and_burst_ranks/growing_burst_arithmetic/rectangular_images/signed_descent/native_kernels/growing_prefixes/directional_price/repairs/source_directions/source_conditioned/differential_reduction

***

The [[theory/models_computation/growing_burst_arithmetic/L11594_differential_source_escape/_index|differential escape]] leaves the source annihilator
through the exact determinant factor
\[
 W=A_1P_2-A_2P_1=X^M(pX-q)R,\qquad
 G(C,D)=-cp\beta^M R(\beta).
\]
A simple root at \(\beta=q/p\) makes this value nonzero. The resulting
degree is at most \(2N-1\); it is not automatically affordable. The
[[theory/models_computation/growing_burst_arithmetic/L11596_finite_differential_compression_obstruction/_index|complete constant-combination test]] at the three fixed
ceiling sources with \(N=48\), and \(9/8\) with \(N=80\), has minimum
useful degrees \(76,76,76,124\), all larger than \(N\).
This finite failure leaves polynomial-multiplier reduction available.

The [[theory/models_computation/growing_burst_arithmetic/L11595_full_source_zero_module/_index|complete source-zero module]] has basis
\[
 (c,cE_M-p y_MX^M),\qquad(0,(pX-q)X^M).
\]
It uses the original endpoint bank, not just a real relaxation.
Reduction preserves the useful source value. Clear the least denominator
\(D\) of both remainders, divide the full integer content \(g\), and
account for every common polynomial factor and its precision loss.
For final degree \(d\) and precision \(m\), the complete bill is
\[
 Z=p^d(p y_0A(\beta)+cP(\beta)),\quad q^m\mid Z,\qquad
 B=p^d(p y_0H_\beta(A)+|c|H_\beta(P)).
\]
Only when \(d<m\) may the bounded-digit convolution replace the full
numerator norm.

The initial differential outputs give the following witness costs.
Logarithms in both tables are approximate; they are not lower bounds on
all useful pairs.

| Input | Primitive degree / precision | \(\log_2(B/q^m)\) |
| --- | ---: | ---: |
| Ceiling \(9/8\), N=48 | 93 / 82 | 61.579944 |
| Ceiling \(243/128\), N=48 | 95 / 84 | 181.187764 |
| Ceiling \(2187/2048\), N=48 | 95 / 84 | 152.401046 |
| Delayed native \(9/8\), N=24 | 46 / 42 | 216.139197 |
| Delayed native \(243/128\), N=24 | 46 / 42 | 550.045946 |
| Delayed native \(2187/2048\), N=24 | 46 / 42 | 771.605798 |
| Native original 27, N=24 | 46 / 41 | 46.874134 |
| Native original 837799, N=80 | 159 / 140 | 181.508620 |

The first ceiling pair has common factor \(X^2\), and the native-27 pair
has common factor \(2X\). In the preferred tested order, reduce by the
module before peeling those factors. The complete reduced costs are:

| Input | Degree / precision | Bits of D / g | \(\log_2(B/q^m)\) |
| --- | ---: | ---: | ---: |
| Ceiling \(9/8\), N=48 | 42 / 84 | 195 / 5 | 84.548214 |
| Ceiling \(243/128\), N=48 | 42 / 84 | 470 / 3 | 234.041964 |
| Ceiling \(2187/2048\), N=48 | 42 / 84 | 611 / 5 | 169.261063 |
| Delayed native \(9/8\), N=24 | 21 / 42 | 143 / 3 | 297.220961 |
| Delayed native \(243/128\), N=24 | 21 / 42 | 367 / 3 | 743.793767 |
| Delayed native \(2187/2048\), N=24 | 21 / 42 | 494 / 3 | 1004.679168 |
| Native original 27, N=24 | 21 / 42 | 69 / 4 | 70.457890 |
| Native original 837799, N=80 | 70 / 140 | 631 / 1 | 668.209339 |

The retained exact integers, rather than the printed bit lengths, determine
the bills. Peeling \(X^2\) first in the first ceiling case gives precision
82 and logarithmic bill excess \(92.824187\). Peeling \(2X\) first at
native 27 gives precision 41 and excess \(70.785981\).
The reduction order is therefore not free; no universal best-order
assertion is made.

The native homogeneous price has a different scaling rule: all common
scalar denominators cancel in \(B_Y/(2^L|\Gamma|)\). Embedding the
degree-21 and degree-70 rows into their original windows by \(X^3\) and
\(X^{10}\) gives nonzero Gamma. The following approximate logarithms
compare their directions:

| Original, N | Module remainder | Optimum in the reduced two-dimensional space | Full original-window optimum |
| --- | ---: | ---: | ---: |
| 27, 24 | 14.496307 | 12.224734 | 10.028161 |
| 837799, 80 | 33.896466 | 31.114858 | 20.724821 |

The middle column is an exact rational optimization over the whole
specified smaller-degree Padé space at precision \(M-1\).
On \(\Gamma=1\), the weighted norm is a convex piecewise-linear function
of one parameter; every minimum is achieved at a coordinate-zero
breakpoint. All breakpoints, integer clearing and full original banks
are checked. The last column uses full-kernel primal and dual certificates.
Neither comparison gives a cofinal source-dependent upper bound.

The actual cycles through 5 and 17 for \(3x-1\), and through 1 and 13
for \(5x+1\), have zero Gamma throughout their tested reduced spaces at
\(N=24\). Their dimensions are respectively \(19,11,17,15\). No first
useful differential escape or common-root escape is found in the whole
tested degree-\(N\) pair spaces. Every affine constant is native to its
control. No finite five-map divergence is asserted.

A separate Boolean operation, \(z=y(y+1)\), gives
\[
 q^2z_{j+1}=p^2z_j+h_j,\quad
 h_j=p(2a_j-(p-q))y_j+a_j(a_j+q),\quad a_j=ce_j.
\]
In a binary chart this is
\(h_j=p(p-q)((2e_j-1)y_j+e_j)\). The full-digit ceiling has the same
one-stream closure, so binary idempotence by itself supplies no nonzero
signed source value. The [[research/models_computation/exact_invariants_and_burst_ranks/growing_burst_arithmetic/rectangular_images/signed_descent/native_kernels/growing_prefixes/directional_price/repairs/source_directions/source_conditioned/evidence/_index|retained first tests]]
check this identity too.

The remaining input is a binary-specific primitive normal-form height
theorem, or a paid positive-continuation alternative, on cofinal prefixes
of the unchanged original. The finite construction has restored degree
and exhibited nonzero directions. It has not bounded their price.
