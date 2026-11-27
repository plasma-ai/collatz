---
name: theory/models_computation/L13111_source_selected_informative_kernel
desc: "The unchanged source pays an informative kernel and its guard-exposure parameters at an explicit logarithmic scale, without a termination theorem."
tags: []
sources: []
id: L13111
statement: |
  Let G be a positive ordinary source with 3m binary-native
  digits, where m=ceil(log_4(G+1))+1, n=2m, and r=9/8.
  Put f_t=g_(t+1)-g_t, delta_t=e_(t+1)-e_t and
  Q_(i,j)=delta_(i+j) for 0<=i<m,0<=j<n. There is a nonzero
  integer q in ker Q with degree d<n, q(r)!=0, l1 norm at most
  8m^2, and exact bill sum_j |q_j|f_j<8^m. It satisfies
  q(E)f_t=0 for 0<=t<=m. Its nonzero integer characteristic
  coefficient A_q=8^d q(r) obeys |A_q|<=8m^2 9^(2m-1).
  Thus d+1+floor(v_2(A_q)/3)+1 is O(log(G+2)); this bounds
  the inherited wrong-native-branch exposure delay, not the
  lifetime of the genuine native path. In addition, if
  H=floor((3/2)^m/(2m))>=1 and rho=rank Q, the integer kernel
  vectors with weighted bill below 8^m span dimension at least
  n-rho-rho log(2n)/log(H+1), leaving at most O(log m)
  directions of ker Q unpaid at large m. Full kernel completion,
  shifted rank, and graph termination are not asserted.
status: proved
tier: 0
depends_on: [L11903, L11904]
created: 2026-10-30T11:04:53Z
updated: 2026-10-30T11:04:53Z
---

# theory/models_computation/L13111_source_selected_informative_kernel

[[theory/models_computation/_index|..]]

[[theory/models_computation/L13111_source_selected_informative_kernel/_proof|_proof]]: Full author proof retaining original sources, native guards and the stated scope.

***

**Standing.** Author-recorded proof, tier 0. No independent review or
Lean verification is claimed. The [proof](_proof.md) establishes the stated
finite and conditional bounds, not E9 or Collatz boundedness.

[[research/record_depth_duality/escaping_images/record_clocks/source_certificates/compiler_certificates/integer_sources/source_qualified_bounds/_index|The source-qualified research owner explains the remaining coverage and continuation gaps]].
[[research/record_depth_duality/escaping_images/record_clocks/source_certificates/compiler_certificates/integer_sources/source_qualified_bounds/evidence/_index|The exact evidence checks the native witnesses, parameter bounds and controls]].

## How to verify

Read the statement and proof, then run from the repository root:

```sh
uv run --no-sync python wiki/research/record_depth_duality/escaping_images/record_clocks/source_certificates/compiler_certificates/integer_sources/source_qualified_bounds/evidence/main.py
```

## Roadmap

The stated bounds are proved at author scope. Universal source coverage,
complete native termination and the separate DEPTH/FAST bridge remain open.

**Dependency roles.** [[theory/models_computation/L11903_cheap_informative_filter_reduction/_index|L11903 supplies qualified informative factor reduction]] and [[theory/models_computation/L11904_native_integer_state_certificates/_index|L11904 supplies the wrong-branch exposure bound, not native termination]].
