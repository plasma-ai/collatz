---
name: theory/models_computation/pair_trace/L7553_sublinear_profile_obstructions
desc: "Positive finite ternary profiles and one valuation-corrected sublinear profile fail inverse edge domination on explicit noncyclic integer families."
tags: []
sources: []
id: L7553
statement: |
  For T(n)=n/2 at even positive n and (3n+1)/2 at odd positive n,
  let c(n)=1/2 or 3/2, respectively. Fix k>=1, theta<1, and a positive function phi on Z/(3^k). There is
  no finite positive Phi on the noncyclic positive integers satisfying
  Phi(x)/(x^theta*phi(x mod3^k))->1 as x tends to infinity in that domain
  and Phi(T(y))>=c(y)*Phi(y) on all sufficiently large noncyclic edges.
  Also Phi(x)=(x+1)^theta*(3/2)^((1-theta)*v_3(x+1)) fails this eventual
  edge domination. The first obstruction uses y=(2^(h+1)-1)/3 -> 2^h
  with h=3^k(2r+1); the second uses 24r-5 -> 27r-5 in the actual
  three-step word 110, with 27r-5=2^h and h=14 modulo18. These
  obstructions apply to the stated profiles, not to arbitrary nonlocal
  potentials or source-specific Green functions.
status: proved
tier: 0
depends_on: []
created: 2026-10-26T00:00:00Z
updated: 2026-10-26T13:26:07Z
---

# theory/models_computation/pair_trace/L7553_sublinear_profile_obstructions

[[theory/models_computation/pair_trace/_index|..]]

[[theory/models_computation/pair_trace/L7553_sublinear_profile_obstructions/_proof|_proof]]: Proof of L7553: Positive finite ternary profiles and one valuation-corrected sublinear profile fail inverse edge domination on explicit noncyclic integer families.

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
