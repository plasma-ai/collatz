---
name: theory/g0_cycles/unit_support/L7850_integral_completion
desc: |
  An exact divisibility test completes two positive integer neighbors without new primes and yields a cubic mixed-unit identity.
tags: []
sources: []
id: L7850
statement: |
  For integers 0<a<b, Phi(a,b)=a(b+1)/(b-a) is integral if and only if b-a divides a(a+1).
  If t=Phi(a,b) is integral, t and t+1 are positive integers and every prime dividing t(t+1)
  divides a(a+1)b(b+1). With positive cube roots alpha_1^3=a+1, beta_1^3=a,
  alpha_2^3=b+1, beta_2^3=b, and a primitive cube root zeta of unity, define
  u_j=alpha_1-zeta^j beta_1, v_j=alpha_2-zeta^j beta_2,
  w_j=alpha_1 beta_2-zeta^j beta_1 alpha_2 (j=0,1,2).
  Then u_1 v_1 w_0+zeta u_0 v_2 w_1+zeta^2 u_2 v_0 w_2=0.
  When t is integral, x=-zeta(u_0/u_1)(v_2/v_1)(w_1/w_0) and
  y=-zeta^2(u_2/u_1)(v_0/v_1)(w_2/w_0) are algebraic units with x+y=1.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T00:00:00Z
updated: 2026-11-26T21:53:56Z
---

# theory/g0_cycles/unit_support/L7850_integral_completion

[[theory/g0_cycles/unit_support/_index|..]]

[[theory/g0_cycles/unit_support/L7850_integral_completion/_proof|_proof]]: Self-contained author proof with its exact scope and limitations.

[[theory/g0_cycles/unit_support/L7850_integral_completion/evidence/_index|evidence/]]: Exact control rows, completion certificates, mixed-unit searches, Pell witnesses and necessary norm tests.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) is not independently reviewed.

The rational completion is the construction in section 2 of Conrey, Holmstrom and McLaughlin, [*Smooth Neighbors*](https://arxiv.org/abs/1212.5161). The elementary proof here is self-contained; no priority or external completeness theorem is claimed.

A pair parameter $a$ denotes the pair $(a,a+1)$, not an orbit state.
The prime support is the union of the supports of the two input pairs, chosen before
the operation. Repeated integral completions therefore stay in that fixed support.

An output is a literal ordinary $3x+1$ equation when $t$ is an odd multiple of $3$:
write $t=3m$ and $t+1=2^e y$ with $y$ odd. For a possible periodic state one also
requires $3\nmid m$. Other outputs are legitimate intermediate integer pairs,
but are not counted as ordinary equations. No assertion places the output in
the source orbit.

The [exact evidence](evidence/_index.md) retains every control equation, finite
completion set and derivation, together with the mixed-unit and auxiliary tests.
The orbit of $7$ supplies five new ordinary equations without a new prime;
the retained product-balanced source has only thirteen completed pairs.

## Roadmap

The stated result is proved at author standing. [[research/g0_cycles/outside_cycle_mechanisms/unit_support_completion/_index|The support-generation sketch]] retains the separate ordered-source growth gap; this result does not settle the positive periodic-point target.
