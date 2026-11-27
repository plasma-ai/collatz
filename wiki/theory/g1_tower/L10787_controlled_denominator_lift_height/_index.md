---
name: theory/g1_tower/L10787_controlled_denominator_lift_height
desc: |
  A positive square lift with controlled denominator has cubic height loss; full coprime cancellation is exactly primary-only preservation.
tags: []
sources: []
id: L10787
statement: |
  Let x=2^e>=64, s,epsilon,rho in {-1,1}, and c,c_prime,D,G be positive integers. Put F=c*x^2-s*x+s*epsilon and F_prime=c_prime*x^4-s*x^2+s*rho. If c*(x+epsilon)-s>0 has 2-valuation at most one, D<=x/64, and D*F_prime=G*F^2, then c_prime>=x^3/(1152*D^3). Any native L10785 admission at new exponent 2e and depth d_new>=max(256,2h_new) therefore has D^3>x/(1152*9721*(10e)^14), unless D>x/64. Fixed, polynomial-in-e, or 2^o(e) denominators cannot supply arbitrarily large such admissions. More generally, if q is prime, F=q^a*C with q not dividing C and F_prime>0, the least reduced denominator is J=F^2/gcd(F^2,F_prime); a q-free denominator exists exactly when v_q(F_prime)>=2a, in which case J divides C^2. Under the preceding admission hypotheses, either C^2>x/64 or C^6>x/(1152*9721*(10e)^14).
status: proved
tier: 0
depends_on: [L10786]
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T07:41:49Z
---

# theory/g1_tower/L10787_controlled_denominator_lift_height

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L10787_controlled_denominator_lift_height/_proof|_proof]]: A positive square lift with controlled denominator has cubic height loss; full coprime cancellation is exactly primary-only preservation.

***

A positive square lift with controlled denominator has cubic height loss; full coprime cancellation is exactly primary-only preservation.

**Dependency roles.** [[theory/g1_tower/L10786_extended_repunit_clock_selection/_index|L10786 supplies the native coefficient cap at the new exponent]]. The denominator and primary-part identities are proved directly.

**Standing.** Author-recorded tier 0. The complete argument is in
[_proof.md](_proof.md). No independent review or Lean verification is claimed.
Finite identity checks support the stated scopes and do not prove an infinite
statement by enumeration.

**How to verify.** Read the proof and run from the repository root:

~~~sh
uv run --no-sync python wiki/research/spine_potential/g1_tower_kill_l527/periodic_structure/evidence/main.py --lifts-only
~~~

The [[research/spine_potential/g1_tower_kill_l527/periodic_structure/evidence/_index|evidence page specifies the finite domains and controls]].

## Roadmap

The stated claim has no remaining mathematical gap at author standing.
The [[research/spine_potential/g1_tower_kill_l527/periodic_structure/primary_lifts|primary selection and distinct-factor construction]]
remain open at simultaneous arithmetic admission and the separate full return.
