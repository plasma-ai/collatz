---
name: theory/g0_cycles/L2966_full_cycle_quotient_algebra
desc: >-
  The full cycle quotient algebra retains all components, exposes actual shortcut-label coefficients and pays the power-basis index; a single component can lose the denominator.
tags: []
sources: []
id: L2966
statement: >-
  For a positive exponent word of length K and weight A, let B_i be its prefix weights, P(Y)=sum_i 3^(K-1-i)Y^(B_i), D=2^A-3^K nonzero and m=cP(2)/D with integer c. In Q[Y]/(Y^A-3^K), nu=cP(Y)/(2-Y) has coefficient m at Y^(A-1); its membership in the integral power-basis lattice is equivalent to m being an integer, and its full-algebra trace is (A/2)*3^(K-1)*(3m+c). For unit forcing and reduced m=n/q, the trace is integral exactly when q divides A. Its coefficient C_r equals 3^(K-1-i) times the actual shortcut label (3x_i+c)/2^(r-B_i+1) for B_i<=r<B_(i+1). If gcd(A,K)=1 and alpha^A=3, the coefficients of alpha^(-v)*nu with v=A(K-1)+min_i(KB_i-Ai) permute these labels multiplied by nonnegative powers of three; the beta=alpha^K to alpha power-basis index is 3^((K-1)(A-1)/2). Restriction to one field component is not equivalent: for (1,3), the root is 5/7 but the beta=sqrt(3) component is 9+5sqrt(3), an algebraic integer.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T22:10:49Z
updated: 2026-10-27T22:15:54Z
---

# theory/g0_cycles/L2966_full_cycle_quotient_algebra

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2966_full_cycle_quotient_algebra/_proof|_proof]]: The full cycle quotient algebra retains all components, exposes actual shortcut-label coefficients and pays the power-basis index; a single component can lose the denominator.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) gives
the general deductions and identifies its finite inputs. The executable
checks are author checks, not independent verification or formalization.
No solution of L526 is asserted.

**Scope.** The full quotient algebra, not one unspecified field component, is the object of the statement. All basis indices are displayed. Root integrality, power-basis membership and maximal-order integrality are distinguished.

## How to verify

Read the proof and run the [[research/g0_cycles/cyclic_lag_minors/sparse_green_minors/evidence/_index|shared exact evidence]]
from the repository root:

```sh
uv run --no-sync python wiki/research/g0_cycles/cyclic_lag_minors/sparse_green_minors/evidence/main.py
```

The entry point reconstructs the retained words, symbolic identities,
ordinary controls and declared finite domains. General conclusions use
the written proof; saved output is never an input premise.

## Roadmap

The scoped statement is complete at author standing. The
[[research/g0_cycles/cyclic_lag_minors/sparse_green_minors/_index|simultaneous nonvanishing, context and source-height supplier]]
for every hypothetical positive ordinary unit cycle remains open.
