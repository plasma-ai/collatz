---
name: theory/models_computation/growing_burst_arithmetic/L8172_real_completion_product_floor/_proof
desc: "The positive completion gap blocks a two-form product; complete author proof and scope."
tags: []
sources: []
created: "2026-10-27T00:00:00Z"
updated: 2026-10-27T16:31:59Z
---

# theory/models_computation/growing_burst_arithmetic/L8172_real_completion_product_floor/_proof


Put y_t=n_t+1. At an odd step y_{t+1}=3y_t/2 and
 theta_{t+1}=3theta_t/2; at an even step y_{t+1}=y_t/2+1/2 and
 theta_{t+1}=theta_t/2. Therefore

\[
\frac{y_{t+1}}{\theta_{t+1}}-\frac{y_t}{\theta_t}
 =\begin{cases}0&n_t\text{ odd},\\
 (2\theta_{t+1})^{-1}&n_t\text{ even}.
 \end{cases}
\]

Telescoping to the assumed finite limit gives

\[
\lambda_t=L\theta_t-n_t
 =1+\frac{\theta_t}{2}
 \sum_{j\ge t,\ n_j\text{ even}}\theta_{j+1}^{-1}. \tag{1}
\]

There is a future even step from every positive integer: if all its next
m steps were odd, integrality of 3^m(n_t+1)/2^m would require
2^m to divide the fixed positive n_t+1. Hence the sum in (1) is nonempty
and lambda_t>1. This uses an actual positive integer, not merely a
2-adic itinerary. In particular floor(Ltheta_t) is never n_t.

The infinity product at z_t=(2^t n_t,3^{O_t}) is
2^t lambda_t 3^{O_t}. Multiplication by its two finite-place coordinate
products leaves lambda_t |n_t|_2 |n_t|_3. After the first odd step the
state is a three-unit, since 3n+1 is one modulo three and later divisions
by two preserve this. Let h=v_2(n_t); the next odd state is at t+h.
Both theta and n halve during these h steps, so

\[
\lambda_t|n_t|_2|n_t|_3
 =\lambda_t2^{-h}=\lambda_{t+h}>1. \tag{2}
\]

No algebraicity assumption was needed for (1)--(2). Granting it does not
repair the failed smallness premise. The implication from a hypothetical
divergent source to the hypotheses uses the separate bounded-carry argument
in the research sketch and is not asserted here without that premise.

For the native map (qn+c)/2 use beta=c/(q-2) and y=n+beta. The even
carry is beta/2; a finite completion then has lambda>beta when c>0.
The native constants are beta=1 for 3x+1 and beta=1/3 for 5x+1.
For 3x-1 the carry is negative. This proof does not apply the divergent
hypothesis to any of their positive cycles, and it proves no divergence
claim for a finite 5x+1 trace.
