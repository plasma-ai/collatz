---
name: theory/models_computation/pair_trace/L7552_normalized_source_trace
desc: "The normalized inverse-square trace has an exact positive-carry loss and a boundary equal to the sum of divergent-source completion weights."
tags: []
sources: []
id: L7552
statement: |
  For the positive shortcut 3x+1 map let c_M(y)=3^O_M(y)/2^M,
  D_M(x)=sum_(T^M(y)=x)c_M(y)^2, mu_M(x)=D_M(x)/x^2,
  and H_M=sum_x mu_M(x). Then H_M<=zeta(2), uniformly in M the total
  contribution of sources y>Y is <=1/Y, and
  mu_(M+1)(x)=mu_M(2x)+1_(x=2 mod3)*((2x-1)/(2x))^2*mu_M((2x-1)/3).
  Its exact loss is H_M-H_(M+1)=sum_(u odd)mu_M(u)*(6u+1)/(3u+1)^2.
  Using finite completion L(y)=lim T^M(y)/c_M(y) for divergent sources,
  as supplied by L6000, lim H_M=sum_(y divergent)1/L(y)^2.
  For every finite endpoint set F, mu_M(F) tends to zero. Consequently
  H_M tends to zero iff all positive orbits are bounded, iff {mu_M}
  is uniformly tight on the positive integers. These are equivalences;
  tightness and vanishing themselves remain unproved. The induced positive
  operator K has l1 norm ||K^M||=1 for every M, which does not decide decay
  from the fixed initial measure mu_0(y)=1/y^2.
status: proved
tier: 0
depends_on: [L6000]
created: 2026-10-26T00:00:00Z
updated: 2026-10-26T13:26:07Z
---

# theory/models_computation/pair_trace/L7552_normalized_source_trace

[[theory/models_computation/pair_trace/_index|..]]

[[theory/models_computation/pair_trace/L7552_normalized_source_trace/_proof|_proof]]: Proof of L7552: The normalized inverse-square trace has an exact positive-carry loss and a boundary equal to the sum of divergent-source completion weights.

***

The [proof](_proof.md) establishes the statement at author standing.
No independent review or formal verification is claimed.

**Dependency role.** [[theory/models_computation/pair_trace/L6000_finite_prefix_reciprocal_bound/_index|L6000 makes the completion of every hypothetical divergent positive source finite]].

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
