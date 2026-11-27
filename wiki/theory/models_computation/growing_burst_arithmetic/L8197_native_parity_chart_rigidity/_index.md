---
name: theory/models_computation/growing_burst_arithmetic/L8197_native_parity_chart_rigidity
title: "L8197: The native parity chart and its rigidity"
desc: "The native parity chart and its rigidity."
tags: []
sources: []
id: "L8197"
statement: "For a positive ordinary Collatz shortcut orbit n_(j+1)=(3 n_j+epsilon_j)/2 when epsilon_j=1 and n_(j+1)=n_j/2 when epsilon_j=0, with epsilon_j=n_j mod 2, put S_j=sum_(h<j)epsilon_h, E_j=j-S_j, g_j=3^E_j, Y_j=g_j n_j and d_j=epsilon_j g_j. Then 2Y_(j+1)=3Y_j+d_j and g_(j+1)=3g_j-2d_j. Conversely, these digit rules, E_0=0, Y_0 a positive integer, and positive ordinary integrality of all Y_j give the literal native orbit. Every integer kernel row a=(a_0,...,a_N) annihilating (d_(k-i))_(i=0)^N for N+1<=k<M has the original-bank lift and full positive bill specified in Conventions. If d_j eventually satisfies a nonzero fixed linear recurrence over Q, the native parity and the positive integer orbit are eventually periodic."
status: "proved"
tier: 0
depends_on: ["L8195"]
created: "2026-10-28T00:00:00Z"
updated: 2026-10-28T13:35:02Z
---

# L8197: The native parity chart and its rigidity

[[theory/models_computation/growing_burst_arithmetic/_index|..]]

[[theory/models_computation/growing_burst_arithmetic/L8197_native_parity_chart_rigidity/_proof|_proof]]: The native parity chart and its rigidity at its stated scope.

***

For a positive ordinary Collatz shortcut orbit n_(j+1)=(3 n_j+epsilon_j)/2 when epsilon_j=1 and n_(j+1)=n_j/2 when epsilon_j=0, with epsilon_j=n_j mod 2, put S_j=sum_(h<j)epsilon_h, E_j=j-S_j, g_j=3^E_j, Y_j=g_j n_j and d_j=epsilon_j g_j. Then 2Y_(j+1)=3Y_j+d_j and g_(j+1)=3g_j-2d_j. Conversely, these digit rules, E_0=0, Y_0 a positive integer, and positive ordinary integrality of all Y_j give the literal native orbit. Every integer kernel row a=(a_0,...,a_N) annihilating (d_(k-i))_(i=0)^N for N+1<=k<M has the original-bank lift and full positive bill specified in Conventions. If d_j eventually satisfies a nonzero fixed linear recurrence over Q, the native parity and the positive integer orbit are eventually periodic.

**Conventions.** The shortcut map is n/2 on even n and (3n+1)/2 on odd n. Put b=N+1, j=b-i and 2^j n_j=3^S_j n_0+B_j. The lift is v_j=a_(b-j)3^E_j 2^(b-j), with coefficients A=sum v_j 3^S_j, B=sum v_j B_j and W=sum |v_j|. It satisfies A n_0+B=2^b sum_i a_iY_(b-i), divisible by 2^M, and its complete positive bill is sum_j |v_j|(3^S_j n_0+B_j)=2^b sum_i |a_i|Y_(b-i). The kernel assertion assumes M>=N+2. No assertion makes these weights uniformly small.

This is author-recorded, tier 0. The complete [argument](_proof.md) is elementary; no independent verification or Lean warrant is asserted.

**Dependency roles.** [[theory/models_computation/growing_burst_arithmetic/L8195_finite_source_functional/_index|L8195 supplies divisibility of the original source evaluation]].

## How to verify

Read the exact hypotheses and argument. The [[research/models_computation/exact_invariants_and_burst_ranks/growing_burst_arithmetic/rectangular_images/signed_descent/native_kernels/growing_prefixes/evidence/_index|shared finite replay]] checks the retained witnesses and controls with integers and rational numbers; it does not establish any unbounded source estimate. Run its documented command from the repository root.

## Roadmap

The finite claim has no remaining proof obligation at author standing. Its unbounded application retains the gap in the [[research/models_computation/exact_invariants_and_burst_ranks/growing_burst_arithmetic/rectangular_images/signed_descent/native_kernels/growing_prefixes/_index|same-source growing-prefix sketch]].
