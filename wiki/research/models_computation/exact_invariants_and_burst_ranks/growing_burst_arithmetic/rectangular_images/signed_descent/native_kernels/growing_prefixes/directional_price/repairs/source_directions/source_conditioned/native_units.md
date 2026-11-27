---
name: research/models_computation/exact_invariants_and_burst_ranks/growing_burst_arithmetic/rectangular_images/signed_descent/native_kernels/growing_prefixes/directional_price/repairs/source_directions/source_conditioned/native_units
desc: "Exact native and constant-unit prices with the endpoint multiplier and tail qualifications."
tags: []
sources: []
created: "2026-10-29T02:55:57Z"
updated: 2026-10-29T03:01:01Z
---

# research/models_computation/exact_invariants_and_burst_ranks/growing_burst_arithmetic/rectangular_images/signed_descent/native_kernels/growing_prefixes/directional_price/repairs/source_directions/source_conditioned/native_units

***

The [[theory/models_computation/growing_burst_arithmetic/L11591_native_units_and_endpoint_normalization/_index|finite native-unit theorem]] uses the actual parities of
one positive integer source:
\[
 g_j=3^{j-S_j},\quad Y_j=g_jn_j,\quad d_j=\epsilon_jg_j,\quad
 2Y_{j+1}=3Y_j+d_j,\quad g_{j+1}=3g_j-2d_j.
\]
On the digit kernel with \(b=N+1\), \(L=\lfloor3N/4\rfloor\), the initial
functional is \(\Gamma=\sum_i a_i g_{b-i}\). Endpoint transport multiplies
it by \(3^L\). If \(P=p/2^L\) denotes the normalized primal price, the
endpoint-dual comparison is
\[
 \frac{D_{\rm act}}{D_{\rm twin}}
   =3^L\,\frac{P_{\rm twin}}{P_{\rm act}}.
\]
Omitting \(3^L\) is false. A proposed lower comparison
\(D_{\rm act}\geq G_N D_{\rm twin}\) could supply bounded native price only
with the quantitative strength \(G_N\geq3^LP_{\rm twin}/C(n_0)\).
The finite ratio by itself supplies no such theorem.

The retained rational primal and dual certificates give the following
approximate base-two logarithms. The replay uses the same initial seed and
parity word but constant units; its first noninteger state is listed.

| Original, N | Native price | Replay price | Endpoint-dual ratio | First noninteger replay state |
| --- | ---: | ---: | ---: | ---: |
| 27, 24 | 10.028161108 | 0.063544175 | 18.564708080 | 5 |
| 837799, 80 | 20.724820834 | -1.663501762 | 72.709427447 | 6 |
| \(2^{20}-1\), 24 | 27.889236984 | 14.272861101 | 14.912949130 | 28 |

All three replay functionals are nonzero, including the Mersenne case.
Singularity of one chosen active linear system is not evidence that the
functional vanishes on the whole kernel. The certificate allows all zero
primal coordinates to have free dual subgradients.

For \(C_j=(2/3)^jY_j\), replacing weights \(Y_j\) by \(C_b(3/2)^j\)
costs only the range of \(C_b/C_j\) on the window. The approximate logarithms
of the observed price multipliers are \(0.015368756\),
\(1.787596\cdot10^{-7}\) and \(2.005503\cdot10^{-7}\), respectively.
These are finite \(C_b\) replacements, not computations of \(C_\infty\)
on the eventually cycling ordinary orbits.

Conditionally on a distinct infinite orbit and L6000, \(C_j\) has a finite
positive limit \(C_\infty\). The exact ordinary-state coupling is then
\[
 n_j=C_\infty\frac{3^{S_j}}{2^j}-\theta_j,\qquad
 \theta_j=\sum_{\substack{t\geq0\\ \epsilon_{j+t}=1}}
       \frac{2^t}{3^{S_{j+t+1}-S_j}}.
\]
It follows by telescoping the positive increments of \(C_j\). In particular
\(\theta_j/n_j=C_\infty/C_j-1\to0\).
A uniform absolute bound on \(\theta_j\) does not follow. A zero run of
length \(h\) followed by an odd step gives \(\theta_j\geq2^h/3\).
For formal positive real trajectories, concatenating \(1^{k^2}0^k\)
gives divergence and a convergent normalized source series, while these
lower bounds on \(\theta\) grow without limit. Indeed the logarithm of the
homogeneous product grows cubically in the block number and the accumulated
zero-run losses only quadratically; the reciprocal-product series converges.
This is a real countermodel to the bounded-tail inference, not an ordinary
integer counterexample. An absolute bound on the hypothetical ordinary
class remains unknown and is not used here.

Actual \(3x-1\) cycles through 5 and 17 and the \(5x+1\) cycle through 13
have zero Gamma on the tested \(N=24\) full kernels. For the finite
\(5x+1\) prefix from 7, the approximate logarithms are native price
\(17.165109808\), replay price \(11.367165009\), and endpoint ratio
\(35.996760909\), with \(5^L\) in place of \(3^L\).
These controls use their actual carries and multipliers. No finite
five-map trace is asserted to diverge.

The [[research/models_computation/exact_invariants_and_burst_ranks/growing_burst_arithmetic/rectangular_images/signed_descent/native_kernels/growing_prefixes/directional_price/repairs/source_directions/source_conditioned/evidence/_index|exact certificates]] check the full original
affine lift, integer kernel membership, nonzero Gamma and every dual
constraint. The homogeneous native ratio has no extra denominator
premium after rational clearing; its directional upper bound remains open.
