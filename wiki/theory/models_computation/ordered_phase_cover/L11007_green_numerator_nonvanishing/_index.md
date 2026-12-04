---
name: theory/models_computation/ordered_phase_cover/L11007_green_numerator_nonvanishing
desc: "A nonnegative complete cyclic Green numerator proves nonzero compression at every height in coprime arithmetic coordinates."
tags: []
sources: []
id: L11007
statement: |
  Let a be a complete positive-exponent 3x+1 word of length r>=1,
  A=sum a_j, gcd(r,A)=1 and D=2^A-3^r>0. Put B_j=sum_(i<j)a_i,
  q_j=Aj mod r, k_j=floor(jA/r)-B_j, P_(q_j)=2^(-k_j), and
  U_(q_j)=P_(q_j)C_j/D for the original cyclic numerators. In
  Q[Y]/(Y^r-1/2), define T_(Aj mod r)=3^(j-1)2^(A-floor(jA/r))
  for 1<=j<=r. Then TP=DU. For integer Q with TQ coefficientwise
  nonnegative and nonzero, H=PQ has nonzero positive compression N on
  every containing temporal arc [s,s+ell], 0<=ell<=r-1, with
  3^(r-1-ell)N=(T H)_(As mod r)>0. Original D|C_0 implies D|N
  after clearing only powers of two. No actual fixed-rank order is assumed.
status: proved
tier: 0
depends_on: ["L10999"]
created: 2026-10-29T01:37:55Z
updated: 2026-10-29T01:46:18Z
---

# theory/models_computation/ordered_phase_cover/L11007_green_numerator_nonvanishing

[[theory/models_computation/ordered_phase_cover/_index|..]]

[[theory/models_computation/ordered_phase_cover/L11007_green_numerator_nonvanishing/_proof|_proof]]: Proof with full original conductor, exact hypotheses and control scope.

***

Let a be a complete positive-exponent 3x+1 word of length r>=1,
A=sum a_j, gcd(r,A)=1 and D=2^A-3^r>0. Put B_j=sum_(i<j)a_i,
q_j=Aj mod r, k_j=floor(jA/r)-B_j, P_(q_j)=2^(-k_j), and
U_(q_j)=P_(q_j)C_j/D for the original cyclic numerators. In
Q[Y]/(Y^r-1/2), define T_(Aj mod r)=3^(j-1)2^(A-floor(jA/r))
for 1<=j<=r. Then TP=DU. For integer Q with TQ coefficientwise
nonnegative and nonzero, H=PQ has nonzero positive compression N on
every containing temporal arc [s,s+ell], 0<=ell<=r-1, with
3^(r-1-ell)N=(T H)_(As mod r)>0. Original D|C_0 implies D|N
after clearing only powers of two. No actual fixed-rank order is assumed.

**Standing:** proved, tier 0 (author-recorded). No independent examination
or kernel construction is claimed. Published-source qualifications in the
proof remain part of this warrant.

**Significance:** A nonnegative complete cyclic Green numerator proves nonzero compression at every height in coprime arithmetic coordinates.

**Dependency roles.** [[theory/models_computation/ordered_phase_cover/L10999_coupled_conductor_filters/_index|L10999]] supplies the full original-unit evaluation needed for divisibility; the Green polynomial and all-phase identity are derived directly below.

The [proof](_proof.md) gives the argument and its exact limits. The
[[research/models_computation/ordered_phase_cover/evidence/_index|shared exact replay]] retains the complete words,
all required integer vectors, the finite reductions and native controls.
Run from the repository root:

```sh
uv run --no-sync python wiki/research/models_computation/ordered_phase_cover/evidence/main.py
```

## Roadmap

The stated result is closed at author level. The
[[research/models_computation/ordered_phase_cover/sketch|complete cycle-exclusion sketch]] keeps the uniform
filter-existence, all-height and ordinary-unit descent obligations open.
