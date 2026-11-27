---
name: theory/models_computation/L5057_delayed_packet_compensation_failure
desc: Explicit repeated and delayed growth packets refute uniform compensation by the next reflection and by a rank that prices one entire packet.
tags: []
sources: []
id: L5057
statement: |
  For the return map S of L5054, let Pi be the forward-spine
  policy with probes F,V,R,B defined in the proof. Put
  Psi(x)=(x+1)(3/2)^v_2(x+1), ell(x)=floor(v_2(x+3)/3),
  Xi(x)=(x+3)(9/8)^ell(x), and Rho=max(Psi,Xi).
  For r>=1, set q=12 if r is odd and q=60 otherwise, and
  n=8^r q-3. Pi has no output before spine time 2r.
  The next case-A reflection has endpoint (9^r q-4)/2,
  which exceeds n for r>=6 and has Psi larger than Psi(n)
  for r>=10. For the least positive q modulo 1944 satisfying
  q=4 mod 8 and 8^r q=210 mod 243, set
  y=8^r q-3=9u and n=(64u-5)/9. Then
  (v_2(n+1),v_3(n),v_2(n+3))=(2,0,1), S^4(n)=y,
  Pi has no output before time 4+2r, Rho(n)=16u+1, and
  Xi(y)/Rho(n)>(9/16)(9/8)^r. In particular, the packet
  potential has unbounded growth before any successful probe.
status: proved
tier: 0
depends_on: [L5054]
created: 2026-10-26T09:13:12Z
updated: 2026-10-26T09:13:12Z
---

# theory/models_computation/L5057_delayed_packet_compensation_failure

[[theory/models_computation/_index|..]]

[[theory/models_computation/L5057_delayed_packet_compensation_failure/_proof|_proof]]: Complete probe enumeration on two exact integer families proves unbounded policy delays and the two compensation failures.

***

The [proof](_proof.md) specifies the complete policy and every integer
in the counterexample prefixes. It refutes these compensation suppliers,
not universal termination of the policy and not a uniform run bound for
arbitrary inverse suffixes.

**Dependency role.**
[[theory/models_computation/L5054_odd_run_reflection/_index|L5054]] supplies
the reflection probe and its peak-potential identity.

**Area frame.** The [[theory/models_computation/_index|models and computation
chapter]] retains exact failures of proposed certificate constructions.
The [[research/basin_section_rigidity/stateful_descent/capture|stronger
capture search]] allows all inverse suffixes and has a distinct open gap.

## Standing and evidence

Author-recorded proof, tier 0. The
[[research/basin_section_rigidity/stateful_descent/evidence/_index|finite
evidence]] checks every possible policy probe along the prescribed
prefixes, then replays valid certificates for the tested starts.
Those subsequent finite successes are not a termination theorem.

## Roadmap

The stated failures have no remaining author proof gap. No universal
compensation rule across arbitrary successive packets is supplied.
