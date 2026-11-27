---
name: theory/models_computation/pair_trace/L7551_coupled_square_transport
desc: "Exact square transport on ternary periods and moving positive integer lattices, with a depth-four overlap refuting disjoint real-ternary tiling."
tags: []
sources: []
id: L7551
statement: |
  For the positive shortcut 3x+1 map let c_M(y)=3^O_M(y)/2^M,
  where O_M counts odd inputs in the first M steps, and define
  S_M(x)=sum_(T^M(y)=x)c_M(y),
  D_M(x)=sum_(T^M(y)=x)c_M(y)^2, and extend their finite word formulas
  periodically with period 3^M. Ternary-period averages satisfy <S_M>=
  <D_M>=1 and E_(M+1)=E_M+C_M(3,1)/2, where E_M=<S_M^2> and
  C_M(a,b)=<S_M(u)S_M(au+b)>. The exact affine-pair substitutions are
  (3)-(4) in the proof. For positive integers a,c and integers b,d, with av+b,cv+d positive
  on an integer interval J, their sum of products F_M satisfies the exact
  moving-lattice recursion (5), retaining every successful odd congruence
  and its integer interval. No fractional count is assigned to a singleton.
  The length-M word rectangles [B/2^M,(B+3^p)/2^M) times the ternary
  class {u:2^M*u=B mod3^p} each have product measure 2^(-M) and their
  sum projects to S_M. They are not disjoint: at depth four words 1100
  and 0001 overlap in measure 1/48, realized at the noncyclic endpoint
  11 by actual sources 19 and 56. No positive-interval moment bound is
  asserted by these identities.
status: proved
tier: 0
depends_on: []
created: 2026-10-26T00:00:00Z
updated: 2026-10-26T13:26:07Z
---

# theory/models_computation/pair_trace/L7551_coupled_square_transport

[[theory/models_computation/pair_trace/_index|..]]

[[theory/models_computation/pair_trace/L7551_coupled_square_transport/_proof|_proof]]: Proof of L7551: Exact square transport on ternary periods and moving positive integer lattices, with a depth-four overlap refuting disjoint real-ternary tiling.

***

The [proof](_proof.md) establishes the statement at author standing.
No independent review or formal verification is claimed.



## Verification

Read the proof, including its hypotheses and boundary qualifications. The
[[research/spine_potential/adjacent_pair_trace/arithmetic_correction/first_entry_renewal/evidence/_index|shared evidence checks the finite identities and counterexamples]];
it does not prove an asymptotic vanishing assertion. From the repository root:

```sh
uv run --no-sync python -O wiki/research/spine_potential/adjacent_pair_trace/arithmetic_correction/first_entry_renewal/evidence/main.py
```

## Roadmap

The stated result is proved at tier 0. The
[[research/spine_potential/adjacent_pair_trace/arithmetic_correction/first_entry_renewal/_index|first-entry renewal sketch explains the remaining no-divergence input]];
that input is open and is not included in this claim.
