---
name: theory/models_computation/pair_trace/L7554_synchronous_moment_consumer
desc: "An inherited synchronous pair yields a whole-win moment consumer; qualitative source-weighted moments are equivalent to no divergence, while a quantitative version implies degree-80 height control."
tags: []
sources: []
id: L7554
statement: |
  For the positive shortcut map write c_M(y)=3^O_M(y)/2^M,
  S_M(x)=sum_(T^M(y)=x)c_M(y), D_M(x)=sum c_M(y)^2, R_M=S_M^2-D_M,
  W_M(x)=sum_(T^M(y)=x)c_M(y)/y, V_M(x)=sum (c_M(y)/y)^2,
  and U_M=W_M^2-V_M. Put I_X={ceil(X/2),...,X}. Using L6000,
  no positive orbit diverges iff sup_(M>=0) X^(-2) sum_(x in I_X)D_M(x)
  tends to zero as integer X tends to infinity, iff the analogous limit
  with U_M and M>=1 is zero. Either supremum can instead be restricted
  to M+1<=8X^(39/40). These vanishing assertions are open.
  The uniform source tails for those two normalized sums are <=1/Y and
  <=2*zeta(2)/Y when at least one retained source exceeds Y.
  If there is C>=1 such that sum_(x in I_X)R_M(x)<=C X(M+1) for all
  X>=2 and 1<=M with M+1<=8X^(39/40), then every orbit from n has
  maximum height <=(12*C*B^2)^40*n^80, where
  B=exp(K/3), K=8/(1-2^(-1/40)); in particular no orbit diverges.
  On a hypothetical divergent orbit from an odd n, the phase-zero source
  limits (5) in the proof exist and their off-diagonal boundary is at least
  2/(3n(3n+1)). No quantitative moment bound or vanishing limit is proved.
status: proved
tier: 0
depends_on: [L6000]
created: 2026-10-26T00:00:00Z
updated: 2026-10-26T13:26:07Z
---

# theory/models_computation/pair_trace/L7554_synchronous_moment_consumer

[[theory/models_computation/pair_trace/_index|..]]

[[theory/models_computation/pair_trace/L7554_synchronous_moment_consumer/_proof|_proof]]: Proof of L7554: An inherited synchronous pair yields a whole-win moment consumer; qualitative source-weighted moments are equivalent to no divergence, while a quantitative version implies degree-80 height control.

***

The [proof](_proof.md) establishes the statement at author standing.
No independent review or formal verification is claimed.

**Dependency role.** [[theory/models_computation/pair_trace/L6000_finite_prefix_reciprocal_bound/_index|L6000 supplies finite completion, uniform finite-prefix carry, and the record-time window]].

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
