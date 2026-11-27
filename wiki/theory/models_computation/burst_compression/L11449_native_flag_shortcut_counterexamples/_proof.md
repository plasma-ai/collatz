---
name: theory/models_computation/burst_compression/L11449_native_flag_shortcut_counterexamples/_proof
title: "Proof of L11449"
desc: "Exact argument and limits for native counterexamples to inexpensive flag estimates."
tags: []
sources: []
created: 2026-10-29T15:45:00Z
updated: 2026-10-29T15:45:00Z
---

# Proof of L11449

***

Use [[theory/models_computation/burst_compression/L11448_native_coordinate_index/_index|L11448's coordinate index and quotient factor]].
A local word lists bits in increasing relative position, from $t=1-2n$
through $t=n-3$. The definition is

$$U(t)=\binom t2+
\begin{cases}\sum_{j=0}^{t-1}\epsilon_j,&t\ge0,\\
-\sum_{j=t}^{-1}\epsilon_j,&t<0.
\end{cases}$$

Here $\epsilon_j$ denotes the original bit at $M+j$. Every listed word
satisfies $\epsilon_{-1}\ge\epsilon_{-2}$ and can be extended to a binary
word. For the coordinate index, remove column $2n$.

| Assertion | Exact counterexample |
| --- | --- |
| The index is a power of three | At $n=2$, word `001`, $h=12393=3^6\cdot17$ |
| The real factor is at most two | At $n=2$, word `011`, its square is $203562821049201/22876792454961>4$ |
| The coordinate core divides the short product | At $n=4$, word `010010100`, the core is $13$, while $13\nmid\prod_{d=1}^8(9^d-8^d)$ |
| Alternating-column minors are positive | At $n=3$, word `001000`, columns $2,4,6$, the determinant is $-118773965127680/16677181699666569$ |
| Every maximal subminor is nonzero | At $n=2$, word `100`, columns $3,4$, the determinant is zero |

The third row is a statement about an $n$ by $(2n-2)$ truncated matrix's
coordinate index. It does not refute L11447's proposal for the full native
rectangle. The order of $8/9$ modulo thirteen is twelve. The negative
minor refutes total positivity despite the convex exponent array; it does
not contradict the exact separated-column valuations.

There is also a nonzero truncated-minor cancellation witness: at $n=3$,
word `000010`, columns $2,3,5$, the three-adic valuation exceeds its
reversed-assignment prediction by four. At the same strict order,
word `000001`, columns $2,3,4$, the determinant is
$-183808/43046721$.

For tight balance, take the constant-zero word, $n=12$, $M=216$, retain
all twelve native rows and the first twenty columns, and let $\Lambda_0$
be its integral kernel of rank eight. The
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/native_lattice_flags/evidence/_index|exact evidence]] constructs a saturated kernel
basis $K$, verifies its original equations and saturation through the
maximal-minor gcd, and selects a nonzero row $v$ satisfying

$$\det(KK^t)>2^{192}\|v\|_2^{16}.$$

It follows that
$\log_2\operatorname{covol}(\Lambda_0)/8-\log_2\lambda_1(\Lambda_0)>12$.
Descriptive values are $\log_2\operatorname{covol}=1958.543334$ and
$\log_2\|v\|_2=161.614466$. The decision uses the exact integer inequality,
not these rounded logarithms. This finite example does not disprove an
$O(n)$ balance defect with an unspecified constant, and the explicit
constant-window construction in L11450 still supplies paid full spans.
