---
name: theory/g0_cycles/nonlinear_supported_generation/L9122_padded_triadic_packet_descent/_proof
desc: "A positive three-phase anchor gives strict cycle descent on arbitrary concatenations of one-run-padded packets."
tags: []
sources: []
created: 2026-10-29T00:19:34Z
updated: 2026-10-29T00:19:34Z
---

# theory/g0_cycles/nonlinear_supported_generation/L9122_padded_triadic_packet_descent/_proof

***

For U and V the common clock is $(10,16)$, with
$D=6487,\ C_U=92105,\ C_V=186589$. Direct calculation gives
$$
24C_V=47C_U+23D,\qquad T_VH=HT_U.
$$
At a source prefix 111,
$$
H(x)=\frac{x_0+x_1+x_3}{3}=\frac{47x+23}{24}.
$$
All three weights are positive. Each tile $1^rU$ starts with 111 and
the next tile does too, so this representation uses actual source phases
at every tile boundary. Further, $H(x)+1=(47/24)(x+1)$, whence
$T_1H=HT_1$ and $T_{1^rV}H=HT_{1^rU}$.

For input $x\ge1$ at the start of U, the complete target peak after H
is phase 5, $(3807x+4799)/1024$. It lies below source phase 4,
$(81x+65)/16$, with strict difference
$$
\frac{1377x-639}{1024}>0.
$$
Every other target prefix, including both endpoints, is below that
target peak: subtract its affine coefficients, obtaining nonnegative
slope and nonnegative value at 1. The evidence checks the entire finite
list by exact arithmetic.

The preceding $r$ target exponent-1 steps increase on positive inputs.
Their maximum is the endpoint H(y), where y is the input to the following
U. This endpoint is included in that U target certificate. Thus all
inserted phases, as well as every V phase, lie below a source phase.
Equivalently their H-boundaries remain the displayed positive means,
since the following U supplies the necessary initial 1s.

The tile identities close on the actual source. Boundary denominators
belong to $\mathbb Z[1/6]$, so
[[theory/g0_cycles/nonlinear_supported_generation/L9120_single_anchor_packet_integrality/_index|L9120's integrality consumer]]
makes the target ordinary with exact valuations. A positive source
boundary is at least 17. The complete guards prove strict maximum descent,
contradicting least maximum. This proof neither forces a tiling on an
arbitrary source nor pays its target primes from source support.
