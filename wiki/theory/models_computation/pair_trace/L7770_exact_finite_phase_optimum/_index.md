---
name: theory/models_computation/pair_trace/L7770_exact_finite_phase_optimum
desc: "The unrestricted finite paid-source optimum is the largest aligned coefficient excursion; a separating residue bank attains it exactly."
tags: []
sources: []
id: L7770
statement: |
  For positive shortcut Collatz fix an ordinary source m and an integer horizon H>=0.
  Put x_u=T^u(m), lambda_u=3^o_u/2^u, sigma=min{u>=1:lambda_u<1}
  with infinity if the set is empty,
  U={u:0<=u<=H, u=0 mod4, u<sigma}, L(x)=bit_length(oddpart(x+1)),
  and D_m=1+bit_length(m+1). Suppose the states x_u for u in U are distinct.
  Among all real functions G on the positive integers and finite A,gamma>=0
  with G(x)>=-A-gamma log L(x) everywhere and
  Delta_4 log(lambda_u)+Delta_4 G(x_u)<=(1-gamma)log((u+5)/(u+1))
  at every u=0,4,8,... with u+4<=H and u+4<sigma, the minimum of G(m)+A+gamma log D_m is
  Pi_m(H)=max_(u in U) log(lambda_u/(u+1)). It is attained with A=gamma=0
  by a finite linear combination of nonnegative residue indicators modulo
  any power of two separating these states. In that saturated bank the dual
  weights, with n=|U|-1, satisfy 1>=y_0>=...>=y_(n-1)>=0 and attain the same maximum.
  The all-source unrestricted assertion of costs with liminf P_m(H)/log H<1/39
  is equivalent to L529 under L6001 and L7766. No optimum or converse is
  asserted for the smaller structured bank of L7769.
status: proved
tier: 0
depends_on: ["L6001", "L7766"]
created: 2026-10-27T18:38:12Z
updated: 2026-12-04T02:12:50Z
---

# theory/models_computation/pair_trace/L7770_exact_finite_phase_optimum

[[theory/models_computation/pair_trace/_index|..]]

[[theory/models_computation/pair_trace/L7770_exact_finite_phase_optimum/_proof|_proof]]: Exact lower bound, nonnegative phase interpolation, and the complete finite dual.

***

The [proof](_proof.md) keeps both endpoints and exhibits a finite character
realization of the minimizing corrector. It settles finite feasibility and
the finite ordered dual; it supplies no asymptotic excursion bound.

The [[research/spine_potential/fixed_source_phase_discrepancy/finite_phase_optimum|norm and boundary tests]]
retain the fixed-source conductor counterexample, the original selected-cut
correction, and the limited reflection obstruction.

## Verification

Author-recorded, tier 0. The
[[research/spine_potential/fixed_source_phase_discrepancy/evidence/_index|shared evidence]]
checks eleven finite constructions by rational exponentiation, attaining dual
prefixes, selected cuts, and the stated control examples. Floating logarithms
are illustrative. No independent review or unbounded supplier is claimed.

## Roadmap

The finite theorem is closed. Bound Pi_m(H) for each fixed source, or
establish a different arithmetic supplier. The structured L7769 assertion
remains open; the unrestricted realization does not belong to that bank
without a separate representation theorem.
