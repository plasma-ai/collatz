---
name: theory/g2_divergence/L4957_p5_modular_matching_identities
title: "Modular matching identities for full P5 histories"
desc: |
  L4957: Removing shared-coordinate triples before modular refinement retains
  every zero hit and gives exact binary and ternary signed recurrences.
tags: []
sources: []
id: L4957
statement: |
  Use the complete ordinary band sets F_b,P_b of L4250, b=3,...,B,
  with B>=3. An edge is (b,a,p), a in F_b, p in P_b, with
  tau=(a-p)/4. For every integer m>=1 let mu_B(m) count ordered
  triples of edges with pairwise distinct future coordinates, pairwise
  distinct past coordinates, and equal tau modulo m. If S_B counts
  zero edges and C3_B=sum_t (R_B(t))_3 counts ordered distinct-edge
  triples at equal integer translation, then (S_B)_3<=mu_B(m),
  mu_B(pm)<=mu_B(m) for integers p>=1, and mu_B(m)=C3_B for
  m>=2^(B-1). For a matching triple put q_i=floor(tau_i/m), and sum
  over those triples to define W2=sum (-1)^(q_1-q_2),
  P3=sum (3[ q_1=q_2 mod 3 ]-1), and
  Q3=sum (3[ q_1+q_2+q_3=0 mod 3 ]-1). Then
  4 mu_B(2m)=mu_B(m)+3W2 and
  9 mu_B(3m)=mu_B(m)+3P3+Q3.
  In each residue fibre, sum over its disjoint rectangles K_(f,p)
  the quantities n=fp, kappa2=-fp(f+p-1), and
  kappa3=2fp(f^2+p^2+3fp-3f-3p+2), obtaining N,K2,K3.
  The fibre's ordered matching count is N^3+3N K2+K3.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T12:10:00Z
updated: 2026-10-27T12:24:51Z
---

# Modular matching identities for full P5 histories

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4957_p5_modular_matching_identities/_proof|_proof]]: L4957: Rectangle polynomials, exact digit refinements, zero retention,
and a signed quadratic form with the actual subtraction borrow.

***

**Standing.** Author-recorded proof by Plasma AI, tier 0. No independent
review or uniform arithmetic estimate is claimed. The identities prove
neither P5 exclusion nor L528.

**Conventions.** The full future and past predicates are those of
[[theory/g2_divergence/L4250_p5_translation_energy_criterion/_index|L4250's ordinary integer band model]].
That claim supplies notation, not an inequality used in this proof.
The two coordinate roles are distinct: a value may be both a future and a
past vertex. Repeated vertices within either role are excluded. All original
bands, affine deposits, positive oldest endpoints and terminal depths remain.

The [proof](_proof.md) also derives an exact quadratic representation of W2
in the actual past bit imbalances, including the subtraction borrow.
The
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/cross_scale_counts/modular_matching/_index|research account identifies the remaining signed carry estimate]]
and the failed relaxations of that estimate.

## Roadmap

The finite identities and zero retention are complete at author standing.
The open task is a uniform arithmetic bound for the actual guarded sets;
[[theory/g2_divergence/L4958_p5_matching_path_consumer/_index|L4958 gives its conditional consumer]].

**How to verify.** Read the proof and run the
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/cross_scale_counts/modular_matching/evidence/_index|exact finite evidence with literal-triple controls]].
Those checks do not establish an all-scale estimate.
