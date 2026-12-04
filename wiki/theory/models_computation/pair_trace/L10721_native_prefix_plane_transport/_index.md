---
name: theory/models_computation/pair_trace/L10721_native_prefix_plane_transport
desc: "Native prefix planes equal periodic-source certificates with exact backward content, forward departure phase and switch transport."
tags: []
sources: []
id: L10721
statement: |
  For any native family (P,Q,{C0,C1})=(9,8,{5,7}),
  (243,128,{251,287}), or (2187,2048,{2363,2491}), fix one finite
  positive integer block history Q*x_(n+1)=P*x_n+c_n from m.
  Write Q^n*x_n=P^n*m+C_n and Y_n=(P^n,Q^n,-C_n).
  For k=h+d put D=P^d-Q^d and F=D*C_h+Q^h*C_V, with C_V the segment
  carry. Then Y_h cross Y_k=Q^h*(-F,P^h*C_V,-P^h*D), and
  gcd(F,P^h*D)=gcd(F,P^h*D,P^h*C_V).
  For a_n=P^n*(P-Q), b_n=(P-Q)*C_n+Q^n*c_n and V_n=a_n*m+b_n,
  V_n=Q^(n+1)*(x_(n+1)-x_n)>0 and
  V_(n+1)-P*V_n=Q^(n+1)*(c_(n+1)-c_n).
  Put P=3^p, Q=2^ell, Delta=|C1-C0|, nu_i=v_i(Delta), and g(c)=gcd(P-Q,c).
  After the latest carry switch j>=1, gcd(a_n,b_n)=g(c_n)*3^(nu_3+p*(n-j));
  before the first switch it is g(c_n)*P^n. The full content of
  Y_n cross Y_(n+1) is Q^n*gcd(a_n,b_n).
  If k>n is the next switch and block k is realized, then
  v2(V_n/gcd(a_n,b_n))=ell*k+nu_2. Consequently, after switch j,
  2^nu_2*Q^k <= (P-Q)*P^j*(m+Cmax/(P-Q))/(g(c_n)*3^nu_3).
  These are finite same-source identities and a run-length price;
  they do not bound the number of future switches or the full fixed-cut current.
status: proved
tier: 0
depends_on: [L10720]
created: 2026-10-29T08:20:00Z
updated: 2026-10-29T08:34:38Z
---

# theory/models_computation/pair_trace/L10721_native_prefix_plane_transport

[[theory/models_computation/pair_trace/_index|..]]

[[theory/models_computation/pair_trace/L10721_native_prefix_plane_transport/_proof|_proof]]: Native prefix planes equal periodic-source certificates with exact backward content, forward departure phase and switch transport.

***

The [proof](_proof.md) gives the definitions, arithmetic identities and
full scope of the proposition.

**Dependency roles.** [[theory/models_computation/pair_trace/L10720_fixed_source_plane_transitions/_index|L10720 supplies the complete integer transition identity]].

## Standing and verification

Author-recorded, tier 0. No independent review or Lean warrant is asserted.
[[research/spine_potential/fixed_source_phase_discrepancy/harmonic_variation/ordered_transport/pair_energy/phase_density/anchored_current/finite_cut/periodic_planes/evidence/_index|The exact finite evidence checks source phases, whole content and the stated counterexamples]].
The universal statement relies on the proof, not on a finite census.

## Roadmap

The stated conditional proposition is closed at author standing.
[[research/spine_potential/fixed_source_phase_discrepancy/harmonic_variation/ordered_transport/pair_energy/phase_density/anchored_current/finite_cut/periodic_planes/_index|The complete fixed-cut argument retains the missing supply of connected planes or a paid transition inequality]].
This claim does not settle L529.
