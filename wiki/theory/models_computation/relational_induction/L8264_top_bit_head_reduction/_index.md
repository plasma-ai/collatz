---
name: theory/models_computation/relational_induction/L8264_top_bit_head_reduction
desc: "Deleting the true top bit gives an exact shared prefix, transfers head descent, and restricts the remaining original-head certificates."
id: L8264
statement: "Let T be the shortcut 3x+1 map, n>1 odd, b=floor(log2 n), h=n-2^b, and H the odd n with T^i(n)>=n for 1<=i<=b. For i<=b the paths from h-2^b,h,n form an arithmetic progression of difference 3^k_i 2^(b-i), where k_i is their common odd count. At i=b, 0<T^b(h)<3^k_b. A descent of h>1 by clock b forces a descent of n by that clock. Hence n in H and h>1 imply h in H and sigma(h)>b; if h first reaches {1,2} at finite clock t, then b<sigma(h)<=t and n<2^t. The h=1 calls close explicitly. Universal entry of Orb(n) into [1,n) union Orb(h), for these actual heads, is equivalent to convergence of all positive integers."
status: proved
tier: 0
depends_on: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T02:41:11Z
---

# theory/models_computation/relational_induction/L8264_top_bit_head_reduction

[[theory/models_computation/relational_induction/_index|..]]

[[theory/models_computation/relational_induction/L8264_top_bit_head_reduction/_proof|_proof]]: A shared native arithmetic progression and nonnegative carry give the exact top-bit reduction.

[[theory/models_computation/relational_induction/L8264_top_bit_head_reduction/evidence/_index|evidence/]]: Literal shared-prefix checks, independent stopping comparisons, Mersenne mergers, exact failed calibrations and native controls.

***

Here sigma(x) is the first positive clock at which T^i(x)<x, when it
exists. An undefined stopping time is never substituted into a finite
congruence. All three starting values are ordinary integers; the two
positive ones have the stated original price n.

## Roadmap

The [proof](_proof.md) transports an arithmetic progression through the
common native letters, uses the negative member to bound the positive
head at the split, and transfers a head descent using the nonnegative
3x+1 carry. Strong induction proves the final equivalence. These are
reductions, not an unconditional convergence proof.

[[research/models_computation/relational_induction/top_bit_trace/_index|The top-bit trace sketch uses these reductions to isolate its post-prefix terminal bound]].
[[theory/models_computation/relational_induction/L8266_original_head_two_run_bound/_index|The open two-run bound supplies the still-missing original-certificate boundary]].

## Evidence and standing

The [evidence specification](evidence/_index.md) gives finite literal
cross-checks of the identities and controls. The proof is algebraic;
finite checks do not prove the universal quantifiers. Standing is
author-recorded, tier 0, without independent review or Lean verification.
