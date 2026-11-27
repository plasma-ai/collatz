---
name: theory/models_computation/tao_power_rate/L1174_exact_size_entropy
title: "L1174: exact-size entropy and joint mixing"
desc: "Exact conditional information identities and bounded ternary density ratios identify a positive entropy quantity equivalent to exponential joint Fourier mixing."
tags: []
sources: []
id: L1174
statement: "For the geometric Syracuse law in the notation page, put nu_n=law(X_n,A_n), P=P_(n-1,n) acting only on X_n, D_n^A=KL(nu_n||P nu_n), delta_n=log 3-H(top digit|lower digits), and V_n^A=E|E(exp(2 pi i top digit/3)|lower digits,A_n)|^2. For independent heads w_m, D_(k+m)^A=D_k^A-I(w_m;top digit|lower digits,A_(k+m)), and the same identity without sizes holds for delta. Positive exponential decay rates for D_n^A, V_n^A, ||nu_n-P nu_n||_1, the supremum over size twists of finest oscillation, and hypothesis (H) are equivalent as existence statements; their rates need not agree. The corresponding entropy, energy and oscillation quantities, as well as the supremum of the primitive twisted Fourier coefficients, are O_A(n^(-A)) for every A>0 by the size-twisted extension of Tao's white-point estimate; no positive exponential rate is asserted."
status: proved
tier: 0
depends_on: [L1150]
created: '2026-10-24T22:56:41Z'
updated: 2026-10-24T23:11:46Z
---

# L1174: exact-size entropy and joint mixing

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L1174_exact_size_entropy/_proof|_proof]]: Positive information identities, bounded ternary ratios and height Fourier inversion preserve the size variable in the mixing problem.

***

## Statement and scope

Use [[theory/models_computation/tao_power_rate/notation|the actual joint offset and size law]].
Let $P=P_{n-1,n}$ act separately at each exact total height, and put
$\nu_n=\mathcal L(X_n,A_n)$ and
$D_n^A=D_{\rm KL}(\nu_n\Vert P\nu_n)$.
With $D$ the top ternary digit and $L$ the lower digits,

$$D_n^A=\log3-H(D\mid L,A_n).$$

For every fixed head length $m$ and $k\geq1$,

$$D_{k+m}^A=D_k^A-I(w_m;D\mid L,A_{k+m}).$$

The same formula holds for the untwisted digit entropy
$\delta_n=\log3-H(D\mid L)$, without size in the conditioning.
The [proof](_proof.md) gives the bounded-ratio comparisons, the
Fourier inversion in exact height, the normalized variance identity,
and the equivalence of positive exponential rates in the statement.
It also gives the superpolynomial bounds, with the source input identified.

**Dependency roles.**
[[theory/models_computation/tao_power_rate/L1150_twisted_mixing_power_density/_index|L1150 supplies the exponential Fourier-to-twisted-oscillation implication]].
The proof uses only its first section for the equivalence.
Tao's polynomial white-point estimate is consumed through
[[../library/tao_2019_almost_all_orbits/proposition_7_3|the positive majorant in Proposition 7.3]],
with the explicit size-twist extension proved here.

## Standing and verification

**Proved, author-recorded (tier 0).** No independent review or Lean proof
is retained. The entropy identities and rate equivalence are analytic
arguments; finite computations are not premises. The source white-point
estimate is an external theorem input, not a reconstructed proof of
Tao's Section 7.

The quantity is positive and retains exact size. It avoids undefined
relative entropy for complex measures. The bounded density ratio is
within a ternary fiber, irrespective of the global density's second moment.

## Roadmap

There is no gap in the stated identities and equivalence. Exponential
decay itself is open. A fixed-block relative information gain on the
actual law is sufficient, but not proved necessary.
[[research/models_computation/tao_power_rate/conditional_entropy|The entropy research sketch]]
distinguishes that input from the false universal contraction and from the
stronger composition-window supplier.
