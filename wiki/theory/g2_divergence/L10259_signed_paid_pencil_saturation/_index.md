---
name: theory/g2_divergence/L10259_signed_paid_pencil_saturation
title: Signed paid pencils realize every direction at their fixed precision
desc: |
  Signed paid pencils realize every direction at their fixed precision.
tags: []
sources: []
id: L10259
statement: |
  Let z be a positive integer. At a common actual anchor let two integer
  coefficient rows c1,c2 have odd coefficient sums, initial evaluated zero,
  and delay-one outputs lambda1*F/g1 and lambda2*Fplus/g2, respectively,
  where lambda1,lambda2 are positive odd integers, F=(A,E-zA),
  Fplus=(A+2*beta,E-z*(A+2*beta)), A,beta are odd, beta>0,
  E=2^nu*d>0 with d odd, and g1,g2 are the complete coefficient gcds
  of F,Fplus. For odd p and positive odd m with gcd(p,m)=1, put
  t=(d*p-m*A)/2, h1=beta*m-t, h2=t, and f=(p,2^nu*m-z*p).
  The same integer row c=h1*lambda2*g1*c1+h2*lambda1*g2*c2 has an
  initial genuine zero and first nonzero output lambda1*lambda2*beta*d*f.
  Its whole output content is lambda1*lambda2*beta*d. Its row gcd rho
  is odd and divides that scalar; dividing the whole row by rho preserves
  f, precision nu, and has exact price norm1(c)/rho. Before division its
  price is at most |h1|*lambda2*g1*norm1(c1)+|h2|*lambda1*g2*norm1(c2).
  Thus uncombined-conductor content bounds do not exhaust signed selectors.
status: proved
tier: 0
depends_on: [L4915, L10257]
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T20:50:19Z
---

# Signed paid pencils realize every direction at their fixed precision

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L10259_signed_paid_pencil_saturation/_proof|_proof]]: Explicit original coordinates, complete content and coefficient prices, with the precise applicability limits.

***

**Standing.** Author-recorded complete argument, tier 0. No independent
examination or formal verification is asserted. This is not an exclusion
of any infinite positive ordinary orbit.

Read [[theory/g2_divergence/L10259_signed_paid_pencil_saturation/_proof|the complete argument]] and run
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/fixed_seed_content/cross_level/source_clock_selection/paid_selection/evidence/_index|the exact fixed-source evidence]].

**Dependency roles.** L10257 supplies the actual synchronized outputs; L4915 supplies their paid rows in the binary instantiation.

**Role.** [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/fixed_seed_content/cross_level/source_clock_selection/paid_selection/_index|The whole source-selection sketch]] distinguishes
availability and full payment from the unresolved cofinal useful-price rate.

## Roadmap

The stated algebraic result is complete at author standing. The linked sketch
retains the source-conditioned rate and arbitrary bounded-depth coverage gaps.
