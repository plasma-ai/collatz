---
name: theory/models_computation/pair_trace/L7550_stopped_renewal_boundary
desc: "Exact stopped first-entry renewal and the nonzero source boundary of the harmonic inverse Green function."
tags: []
sources: []
id: L7550
statement: |
  For T(n)=n/2 at even n and (3n+1)/2 at odd n, let c(n)=1/2 or 3/2,
  respectively. At a positive noncyclic endpoint define G_H^q(u) as the sum
  of q^d c_d(y) a(y) over positive sources first hitting u at depth d<=H,
  where a is finite-valued and nonnegative, H is a nonnegative integer,
  and 0<=q<=1 (0^0=1). For x_j=T^j(n), j<=N, with
  x_N noncyclic, and A_j the forward clock from n, its inverse tree is the
  disjoint union of the backbone, proper ancestors of x_0, and the side
  predecessor trees at the N edges. Their exact depth-truncated renewal
  formula is (1) in the proof, including the root and horizon terms.
  For a(y)=1/y, the all-depth function G_q(x) is finite, <=x*zeta(2), and
  its source tail y>R is <=x/R. On any divergent positive orbit let
  L=lim x_N/A_N, D its eventual-merger class, Theta(y)=L/L(y), and
  C_D=sum_(y in D) Theta(y)/y. Then 0<C_D<=L*zeta(2),
  G_1(x_N)/A_N tends to C_D; for fixed q<1 it tends to zero; and for
  q_N=exp(-t/N), t>=0, it tends to exp(-t)*C_D. Finite completion in
  these conditional statements follows from L6000. No vanishing at q=1
  or no-divergence conclusion is asserted.
status: proved
tier: 0
depends_on: [L6000]
created: 2026-10-26T00:00:00Z
updated: 2026-10-26T13:26:07Z
---

# theory/models_computation/pair_trace/L7550_stopped_renewal_boundary

[[theory/models_computation/pair_trace/_index|..]]

[[theory/models_computation/pair_trace/L7550_stopped_renewal_boundary/_proof|_proof]]: Proof of L7550: Exact stopped first-entry renewal and the nonzero source boundary of the harmonic inverse Green function.

***

The [proof](_proof.md) establishes the statement at author standing.
No independent review or formal verification is claimed.

**Dependency role.** [[theory/models_computation/pair_trace/L6000_finite_prefix_reciprocal_bound/_index|L6000 bounds reciprocal carry and supplies finite completion in the conditional boundary limits]].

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
