---
name: theory/g2_divergence/L11335_exact_local_value_price
title: Exact local-value expression for original storage cost
desc: "The complete pullback gcd retains all local leading factors and every excess native factor of the evaluated value."
tags: []
sources: []
id: L11335
statement: |
  Fix p in {3,5}, a positive integer n and an ordinary shortcut prefix
  2^t X=p^s n+C. Let (a,b) be a primitive integer row with a>0 and
  Z=aX+b nonzero. Put P=max(a,abs(b)), alpha=v2(Z), beta=vp(Z),
  K=abs(Z)/(2^alpha*p^beta), and h=gcd(p^s*a,2^t*b+C*a).
  For (A,B)=(p^s*a,2^t*b+C*a)/h, E=A*n+B, Q=2^v2(E)/(A+abs(B))
  and v=E/A, one has h=2^min(v2(a),t)*p^min(beta,s) and
  P/Q=((1+abs(v-n))/abs(v))*P*K*p^max(beta-s,0) >= P*K/n.
status: proved
tier: 0
depends_on: []
created: 2026-10-29T11:58:38Z
updated: 2026-12-04T02:12:50Z
---

# Exact local-value expression for original storage cost

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L11335_exact_local_value_price/_proof|_proof]]: The complete pullback gcd retains all local leading factors and every excess native factor of the evaluated value.

***

The exact statement is the proposition in the frontmatter. The
[_proof.md](_proof.md) gives its author argument and limitations.

**Standing.** Author-recorded, tier 0. No independent verification or
whole-pillar result is claimed.

The [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/integer_orbit_operations/literal_joint_renewal/renewal_schedules/value_provenance/_index|smooth-value and literal-provenance construction]]
explains its use in the still-open paid-schedule supplier and gives the
portable finite replay, including native-five and signed-three controls.

## Roadmap

The stated elementary proposition is closed at author scope. Its use does
not supply a uniform source budget, new independent literal directions,
or a proof of L528. Those obligations remain with the linked construction.
