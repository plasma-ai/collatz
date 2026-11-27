---
name: theory/g0_cycles/unit_support/L7866_squareclass_neighbor_budget/_proof
desc: |
  Author proof with exact hypotheses, witnesses and limitations.
tags: []
sources: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T00:00:00Z
---

# theory/g0_cycles/unit_support/L7866_squareclass_neighbor_budget/_proof

***

The ratio $(t+1)/t$ and the integer $t(t+1)$ have the same prime
square class. The ternary label of
[[theory/g0_cycles/unit_support/L7856_integer_neighbor_count/_index|L7856]]
records each prime as absent, odd exponent, or positive even exponent
in $4t(t+1)$. L7856 proves this label injective on integer neighbors.

Fix a nonzero class $c\subseteq S$. Every prime in $c$ must have label
$1$. Every other prime has label $0$ or $2$, except that when
$2\notin c$ its label is forced to $2$, since $2\mid t(t+1)$.
There are exactly

\[
 2^{s-|c|-\mathbf1_{\{2\notin c\}}}
\]

such labels, proving the bound by injection. The zero class cannot
occur: $t(t+1)$ lies strictly between $t^2$ and $(t+1)^2$ and is not
a square. Summing over the classes in a group's image proves the
last assertion.

For a multiplier-three cycle, its source classes also satisfy
$\sum_i[\rho_i]=A[2]-k[3]$. In the quotient by the classes of $2,3$
their sum is zero, so their span has dimension at most $k-1$.
This is a restriction on possible classes, not a lower bound on
accepted rows. The exact evidence tests the per-class bound on
complete small supports and retains all sign and multiplier cycles.

The only substantive premise is L7856's author-recorded injection.
No independent warrant for that premise or this corollary is inferred
from the finite calculations.
