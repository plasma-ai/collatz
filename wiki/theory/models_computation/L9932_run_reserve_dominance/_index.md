---
name: theory/models_computation/L9932_run_reserve_dominance
title: "Native dominance obstructions for positive run reserves"
desc: "Complete mixed-radix run moments and a specified ordered repair have natural floors and exact native nonpayment witnesses."
tags: []
sources: []
id: "L9932"
statement: "Let B_d(z) sum binom(ell+d-1,d) over maximal binary one-run lengths ell, and A_(d,p)(n)=sum_j (h(n)-j)^p B_d(floor(n/3^j)) over positive rows, for d>=1,p>=0. These are natural and nonincreasing under halving. For all d,p, A_(d,p)(38)-A_(d,p)(44)=-5^p binom(d+1,2); thus no finite nonnegative combination with a nondecreasing height floor pays the raw even-unit path 38->19->29->44 of cost3. Adding ordered binary subsequence counts for patterns 01,10,001,010,011,100,101,110 in the same rows with weights 1 or h-j does not rescue the specified positive cone with d=1..4,p=0..2: all 28 columns are nonpositive on 206->103->155->233->350 of cost4, while height increases. The latter also obstructs the normalized readout F(m)=R(2m) on 103->175, not an unspecified readout evaluated directly at m. Signed, guarded and unlisted complete-profile reserves are not excluded."
status: proved
tier: 0
depends_on: []
created: "2026-10-29T00:00:00Z"
updated: 2026-10-29T05:00:56Z
---

# Native dominance obstructions for positive run reserves

[[theory/models_computation/_index|..]]

[[theory/models_computation/L9932_run_reserve_dominance/_proof|_proof]]: Complete mixed-radix run moments and a specified ordered repair have natural floors and exact native nonpayment witnesses.

***

**Statement.** Let B_d(z) sum binom(ell+d-1,d) over maximal binary one-run lengths ell, and A_(d,p)(n)=sum_j (h(n)-j)^p B_d(floor(n/3^j)) over positive rows, for d>=1,p>=0. These are natural and nonincreasing under halving. For all d,p, A_(d,p)(38)-A_(d,p)(44)=-5^p binom(d+1,2); thus no finite nonnegative combination with a nondecreasing height floor pays the raw even-unit path 38->19->29->44 of cost3. Adding ordered binary subsequence counts for patterns 01,10,001,010,011,100,101,110 in the same rows with weights 1 or h-j does not rescue the specified positive cone with d=1..4,p=0..2: all 28 columns are nonpositive on 206->103->155->233->350 of cost4, while height increases. The latter also obstructs the normalized readout F(m)=R(2m) on 103->175, not an unspecified readout evaluated directly at m. Signed, guarded and unlisted complete-profile reserves are not excluded.

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) and
finite checks have no independent examination or Lean verification.
This statement does not prove the Collatz conjecture.

**How to verify.** Read the proof, including its dependency scope,
and run from the repository root:

```sh
uv run --no-sync python wiki/research/models_computation/nonlinear_divisibility_reserves/compatible_continuations/evidence/main.py
```

The checks use exact integers and rational arithmetic and remain active
under `python -O`. Infinite conclusions use the written proofs, not
finite testing. The published theorem used by L9931 is an explicit
external premise, not verified by this evidence.

## Roadmap

The stated result is closed at author standing. The
[[research/models_computation/nonlinear_divisibility_reserves/compatible_continuations/_index|research sketch retains the all-input payment gap and separate block obligations]].
