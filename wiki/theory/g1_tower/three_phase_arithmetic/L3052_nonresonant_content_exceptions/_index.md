---
name: theory/g1_tower/three_phase_arithmetic/L3052_nonresonant_content_exceptions
desc: Exact nonresonant content surpluses at 211 and 29, with the 29 defect localized to
  a formal-variable confluent finite minor.
tags: []
sources: []
id: L3052
statement: 'For the common three-phase moment conventions with d=1 and eta=1,

  the generic Phi_5 multiplicity of W_35 in Q[q,X] is exactly 5, but

  v_211(content_X W_35(3/2,X))=7. The generic Phi_7 multiplicity of W_49

  is exactly 7, but v_29(content_X W_49(3/2,X))=8 and

  v_71(content_X W_49(3/2,X))=7. The primes 211,29,71 are nonresonant.

  At p=211 the homogeneous and particular Fourier supports have sizes 15

  and 13; at p=29 they both have size 21. For the first-confluent matrices

  J_n defined in the proof at m=7, their F_p(X) ranks are 48,48,50 for

  p=29 and n=48,49,50, and 49 for p=71,n=49. Among the six primitive

  seventh roots modulo 29 only q_0=16 gives rank 48 at n=49.

  [exact finite result; no asymptotic content equality]'
status: proved
tier: 0
depends_on:
- L1465
- L3051
created: 2026-10-26T06:44:00Z
updated: 2026-10-26T06:44:00Z
---

# theory/g1_tower/three_phase_arithmetic/L3052_nonresonant_content_exceptions

[[theory/g1_tower/three_phase_arithmetic/_index|..]]

[[theory/g1_tower/three_phase_arithmetic/L3052_nonresonant_content_exceptions/_proof|_proof]]: Exact coefficient gcds and local-order certificates prove two nonresonant exceptions; formal-variable elimination isolates the first-confluent defect.

[[theory/g1_tower/three_phase_arithmetic/L3052_nonresonant_content_exceptions/evidence/_index|evidence/]]: Executable exact finite checks supporting L3052, with coverage and limitations stated in the driver.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) includes
an exact computational certificate with X kept formal. It refutes equality
between the known generic cyclotomic order and specialized p-content at
every nonresonant prime. It does not refute the primitive-margin supplier.

**Dependency roles.**
[[theory/g1_tower/L1465_three_phase_hankel_content/_index|L1465 supplies the generic divisibility lower bounds]];
matching exact auxiliary local evaluations give upper bounds at the two
specified orders.
[[theory/g1_tower/three_phase_arithmetic/L3051_nonresonant_fourier_defects/_index|L3051 explains the missing particular modes at 211 and their absence at 29]].

The [evidence](evidence/_index.md) recomputes the full rational polynomial
content, generic local-order certificates, and polynomial confluent ranks.
It also retains the initial surplus and both-sign multiplier controls.
[[research/spine_potential/g1_tower_kill_l527/adaptive_carry/arithmetic_surplus|The arithmetic-surplus sketch states the remaining cofinal gap]].

## Roadmap

The finite statements are closed at author standing. A uniform arithmetic
theory of confluent finite minors is needed before inferring an all-prime
cofinal surplus rate.
