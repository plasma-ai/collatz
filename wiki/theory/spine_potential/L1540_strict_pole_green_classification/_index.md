---
name: theory/spine_potential/L1540_strict_pole_green_classification
desc: |
  An explicit strict pole potential has finite physical mass exactly when Collatz holds and its value at one is finite.
tags: []
sources: []
id: L1540
statement: |
  Let T(n)=n/2 for even n and (3n+1)/2 for odd n, on positive integers.
  Set a=9/25, b=63/100, c=59/20, s=3/2 and K(n)=c^{v_3(n+1)}.
  For each finite binary word omega, including the empty word, let
  rho_omega be its forward image of -1 under F0(x)=x/2 and
  F1(x)=(3x+1)/2, and A_omega=a^{#0}b^{#1}. Define
  H(n)=sum_omega A_omega*c^{v_3(n-rho_omega)} in extended nonnegative
  values. For Lf(n)=a*f(2n)+bc*1_{n=2 mod 3}*f((2n-1)/3) and
  G(n)=K(n)+63*1_{n!=2 mod 3}, one has H=sum_{j>=0}L^jG.
  The following are equivalent: sum_{n>=1}n^{-s}H(n)<infinity;
  sup_{n>=1}n^{-s}H(n)<infinity; every positive T-orbit reaches 1
  and H(1)<infinity. Moreover, H(1)<infinity implies
  tau_1(m)<=75+[s log m+log H(1)-75 log a]/log(201/200) for every
  m in the actual basin of 1, where tau_1 is its first hitting time
  and log is natural. No finiteness condition, nor its implication
  from qualitative convergence alone, is asserted.
status: proved
tier: 0
depends_on: []
created: 2026-10-26T06:20:00Z
updated: 2026-10-26T06:31:38Z
---

# theory/spine_potential/L1540_strict_pole_green_classification

[[theory/spine_potential/_index|..]]

[[theory/spine_potential/L1540_strict_pole_green_classification/_proof|_proof]]: The word partition and forward occupation sum identify the exact strength of the strict pole supplier.

***

This classifies a proposed sufficient condition; it does not prove that
condition. Finiteness at 1 alone imposes a uniform logarithmic hitting-time
bound on the actual basin of 1.

**Standing.** Author-recorded at tier 0; no independent examination or
Lean verification. The complete argument is in [_proof.md](_proof.md).

**Significance.** The
[[research/spine_potential/integer_flux/_index|integer-flux attempt]]
uses this result to expose its unresolved mass theorem. The comparison
with [[theory/g0_cycles/L902_positive_inverse_green_potential/_index|L902's
critical potential]] explains why pointwise finiteness of another
construction is insufficient. L902 is context, not a premise here.

**How to verify.** Read the nonnegative word partition, actual-integer
path sum, and finite-set comparisons in the proof. From the repository
root, run the exact finite checks with:

```sh
uv run --no-sync python wiki/research/spine_potential/integer_flux/evidence/main.py
```

These checks support the identities and verified small set. They do not
establish the infinite equivalence by enumeration.

## Roadmap

The classification is proved at author standing. Establishing its
finiteness conditions remains open and would prove the full conjecture
with the stated quantitative conclusion. No weaker keystone is established.
