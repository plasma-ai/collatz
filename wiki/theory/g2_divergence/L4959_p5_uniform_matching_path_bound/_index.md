---
name: theory/g2_divergence/L4959_p5_uniform_matching_path_bound
title: "Uniform matching-path bound for full P5 histories"
desc: |
  L4959: Open existence of binary/ternary refinement paths with an absolute
  quadratic toll, retaining every original integer translation and guard.
tags: []
sources: []
id: L4959
statement: |
  Let mu_B(m) be the full ordinary P5 matching count defined in L4957.
  There is an absolute A>=0 such that for every integer B>=3 there
  is a finite path m_0=4, m_(j+1)=p_j m_j with p_j in {2,3},
  ending at m_T>=2^(B-1), for which every step satisfies
  mu_B(m_(j+1))<=rho_(p_j)mu_B(m_j)+A B^2,
  where rho_2=19/64 and rho_3=1/7. The complete original F_b,P_b
  sets, all affine guards and the original integer translations are fixed
  throughout the path.
status: open
depends_on: []
created: 2026-10-27T12:10:00Z
updated: 2026-10-27T12:24:51Z
---

# Uniform matching-path bound for full P5 histories

[[theory/g2_divergence/_index|..]]

***

**Standing.** Open. No uniform path estimate, P5 exclusion, or
unrestricted-H2 bridge is proved. The matching count is defined and its
finite identities proved in
[[theory/g2_divergence/L4957_p5_modular_matching_identities/_index|L4957's zero-preserving construction]].
[[theory/g2_divergence/L4958_p5_matching_path_consumer/_index|L4958 proves that this supplier would exclude infinite positive P5]].
No necessity, equivalence to P5 exclusion, or strict-weakness classification
against L528 is claimed.

The path changes only the modulus. It never discards a selected zero
triple or replaces original translations by a supremum. Repeated visits
and repeated word descriptions still count one ordinary integer.

## Finite results and exact failed variants

For every B=3,...,46, paths with A=1/4 pass the exact tests. In fact
the stronger local alternative at every tested m=2^k 3^ell, k>=2,
m<2^(B-1), passes with that allowance. There are 2229 nonempty cells.
The largest necessary local allowance is 132/625 at B=25,m=16.
This is finite evidence only.

The A=0 specialization is false. At B=25 the least possible path
allowance is 906/4375. With a smaller allowance the only reachable
moduli are 4,8,16, all still nonempty, and every exit costs at least
906/4375. A literal-triple certificate verifies this complete finite
obstruction. The path 4,8,24,72,144,432,1296 attains the threshold
and ends at zero count. The B=31 optimum is also positive, 261/30752.

The
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/cross_scale_counts/modular_matching/_index|research account states the local, binary and weighted variants precisely]]
and retains their counterexamples. These failures do not refute the
existence of some uniform A in the statement.

## Roadmap

Control the joint signed carry terms for the actual six histories along
a path, preserving both deposits, ordinary band cutoffs and the ternary
third-order term. Bounds allowing arbitrary phase signs fail the stated
binary first tests. A bound on the weighted positive defects of L4958
would also suffice without proving this stronger per-step assertion.

**How to verify the finite scope.** Run the
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/cross_scale_counts/modular_matching/evidence/_index|complete CRT and literal-triple evidence]].
Its author checks do not establish the uniform quantifier.
