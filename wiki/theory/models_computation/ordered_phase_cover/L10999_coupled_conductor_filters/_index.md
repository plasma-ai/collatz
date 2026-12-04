---
name: theory/models_computation/ordered_phase_cover/L10999_coupled_conductor_filters
desc: Two correlated Abel filters preserve the entire conductor gcd even when length and exponent sum are not coprime.
tags: []
sources: []
id: L10999
statement: |
  For any positive integer exponent word of length r and sum A, write
  r=gp, A=gq, gcd(p,q)=1, and choose sp+vq=1. Work modulo
  |D|=|2^A-3^r|>1, with U=3^p2^{-q}, Y=(2^s3^v)^{-1}.
  For P_j=sum_{i<j}a_i write qj-pP_j=rho_j+p n_j, 0<=rho_j<p,
  and let B_rho=sum_{j:rho_j=rho}2^{-n_j}U^{-sj-v(P_j+n_j)}.
  Put S=sum B_rho Y^rho, F_0=(Y-1)S, F_1=(YU-1)S.
  Then C_0=3^{r-1}S modulo D and gcd(D,F_0,F_1)=gcd(D,C_0).
  In general neither single filter is guaranteed to preserve that gcd.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T23:00:00Z
updated: 2026-10-28T23:17:48Z
---

# theory/models_computation/ordered_phase_cover/L10999_coupled_conductor_filters

[[theory/models_computation/ordered_phase_cover/_index|..]]

[[theory/models_computation/ordered_phase_cover/L10999_coupled_conductor_filters/_proof|_proof]]: Proof with exact scope, original-unit arithmetic, and control checks.

***

For any positive integer exponent word of length r and sum A, write
r=gp, A=gq, gcd(p,q)=1, and choose sp+vq=1. Work modulo
|D|=|2^A-3^r|>1, with U=3^p2^{-q}, Y=(2^s3^v)^{-1}.
For P_j=sum_{i<j}a_i write qj-pP_j=rho_j+p n_j, 0<=rho_j<p,
and let B_rho=sum_{j:rho_j=rho}2^{-n_j}U^{-sj-v(P_j+n_j)}.
Put S=sum B_rho Y^rho, F_0=(Y-1)S, F_1=(YU-1)S.
Then C_0=3^{r-1}S modulo D and gcd(D,F_0,F_1)=gcd(D,C_0).
In general neither single filter is guaranteed to preserve that gcd.

**Standing:** proved, tier 0 (author-recorded). No independent examination
or kernel construction is claimed. Any published-source qualification in the
proof remains part of this warrant.

**Significance:** Two correlated Abel filters preserve the entire conductor gcd even when length and exponent sum are not coprime.

The [proof](_proof.md) states the hypotheses and limitations. Reproduce the
finite checks from the repository root with
`uv run --no-sync python wiki/research/models_computation/ordered_phase_cover/evidence/main.py`.
The [[research/models_computation/ordered_phase_cover/evidence/_index|shared evidence]] specifies its full and quick scopes.

## Roadmap

The stated result is closed at author level. The
[[research/models_computation/ordered_phase_cover/sketch|complete cycle-exclusion sketch]] distinguishes this result from
its missing all-source arithmetic consumer.
