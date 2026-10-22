---
name: theory/g1_tower/L821_primitive_matrix_seed_transcendence
desc: |
  Seed transcendence for every positive-run, positive-gap
  schedule from a primitive nonnegative integer matrix with positive
  Perron projections. L823 applies to the geometric growth of its
  run starts, including singular matrices and bounded positive gaps.
tags: []
sources: []
id: L821
statement: |
  Let S be a primitive
  nonnegative integer n by n matrix with Perron root rho>1, q_0 a
  nonzero nonnegative integer column, v a positive right Perron
  eigenvector, and a,b integer columns with a^t v>0 and b^t v>0.
  Set q_j=S^j q_0, N_j=a^t q_j, W_j=b^t q_j,
  d_j=W_{j+1}-W_j and g_j=N_{j+1}-N_j-d_j. Suppose d_j,g_j>=1
  for every j>=0. For w=1^{d_0}0^{g_0}1^{d_1}0^{g_1}... and
  O_t=sum_{s<t} w_s, the 2-adic number
  nu(w)=-sum_{t>=0} w_t 2^t/3^{O_{t+1}} is transcendental over Q.
  For every finite binary word u, nu(uw) is also transcendental.
  In particular the conclusion holds when the matrix description
  applies only after a finite block prefix. Singular S, reducible
  characteristic polynomials and bounded positive gaps are allowed.
status: proved
tier: 1
depends_on: [L823]
created: 2026-10-20T00:00:00Z
updated: 2026-10-20T09:30:47Z
---

# theory/g1_tower/L821_primitive_matrix_seed_transcendence

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L821_primitive_matrix_seed_transcendence/_proof|_proof]]: Perron growth of literal block starts verifies L823's lacunarity
hypothesis and gives seed transcendence for the whole stated
primitive-matrix class, with finite prefixes restored exactly.

***

**Area frame.** [[theory/g1_tower/_index|The tower-horn chapter studies
which infinite words can have a nonnegative integer seed]]. This claim
excludes a specified matrix stratum.

## Significance

The theorem covers the entire stated primitive-matrix class without
invertibility, an irreducible characteristic polynomial, or independence
of the two individual carrier values. Its conclusion gives infinitely
many nonzero seed bits, hence TIF* for every DIV*/H1 member of this class.
It does not classify all such members or exclude the full tower horn.
The wider equivalence in L601 is not a proof premise.

The [[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_matrix_transcendence|signed-carrier
account]] retains an alternative conditional coset argument and explicit
controls. Its 7B/11B example has DIV*/TENDING H1 outside every tail of
[[theory/g1_tower/L765_perron_schedule_seed_transcendence/_index|L765's
finite cone]]. L765's stronger individual-value independence is a
different assertion and is not a premise here.

**Dependency roles.** [[theory/g1_tower/L823_lacunary_run_seed_transcendence/_index|L823
supplies seed transcendence from multiplicative growth of run starts]].
Its arithmetic input is Corvaja–Zannier (2002), Theorem 4, through the
exact-unit specialization recorded with that claim. The Perron theorem
checks L823's growth hypothesis. The
[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/source_audit|unresolved
analytic coset-cover source issue]] belongs to the alternative argument;
neither that consequence nor the 2005 paper is a premise here.

## How to verify

Read [_proof.md](_proof.md) and L823's proof. Check the Perron
asymptotic for the literal block starts and finite-prefix normalization.
The alternate coset proof has its own unresolved premise and is not
needed for this deduction.

From the repository root run:

```sh
uv run --no-sync python wiki/research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/evidence/main.py
```

The [[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/evidence/_index|finite
controls]] compare literal sums, carries and carriers at 16384 bits,
including prefixes and scope-boundary mutations. They verify neither
the infinite transcendence statement nor the published arithmetic input.

## Current standing

Proved, tier 1. The whole-conclusion independent review and its separate
grade, both examined on 2026-10-20 by distinct gpt-6-astra surveyors in fresh
contexts, gave **refutation-failed** for the stated matrix class and
every supplied consequence. The
[[theory/g1_tower/L823_lacunary_run_seed_transcendence/evidence/verify/_index|complete
shared verification record]] retains the exact subject and all qualifications.
Project mathematics is credited to Plasma AI.

The grade required whole-L823 acceptance before this deduction. L823 was
accepted first under its exact outside-statement correction condition,
with both statements and the L821 mathematical proof unchanged. This records that
dependency order without replacing the original qualified verdict.
The alternative coset-cover argument and L765's stronger individual-value
claim remain separate; neither supplies this warrant. No Lean proof or
full tower-horn exclusion is asserted.

## Roadmap

- [x] Prove the value conclusion using a fixed-dimensional exact-unit
  theorem, without assuming the analytic coset-cover consequence.
- [x] Independently examine L823 and this application, accepting L823 first
  under its filed grade condition.
- [ ] For schedules outside this primitive-matrix class, check L823's
  more general criterion or supply another arithmetic estimate; the
  [[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/_index|Perron
  route states the remaining boundary]].
