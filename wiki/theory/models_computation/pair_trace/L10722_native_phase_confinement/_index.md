---
name: theory/models_computation/pair_trace/L10722_native_phase_confinement
desc: "A narrow phase band has a source-dependent duration bound on one positive integral native history."
tags: []
sources: []
id: L10722
statement: |
  Let P>Q>=2 be coprime integers and 0<c0<c1 integers, with Delta=c1-c0
  and P^2<Q^3. Suppose one ordinary positive integer m has an infinite
  integral history Q*x_(n+1)=P*x_n+c_n, c_n in {c0,c1}, x_0=m.
  Set beta=P/Q, k=log_Q(beta),
  theta=m+sum_(j>=0) c_j*Q^j/P^(j+1), and r_n=theta*beta^n-x_n.
  If n0>=0 and N>=1 are integers and the N phases r_n for
  n0<=n<n0+N lie in an interval of length less than Delta/P, then
  N <= (2*k*n0+2*log_Q(theta)+3)/(1-2*k).
  In particular such a history is not eventually confined to any interval
  of length less than Delta/P. The same finite bound holds for a finite
  positive integral window with a compatible positive phase sequence and
  one theta satisfying r_n=theta*beta^n-x_n throughout that window.
status: proved
tier: 0
depends_on: []
created: 2026-10-29T10:20:00Z
updated: 2026-10-29T10:33:09Z
---

# theory/models_computation/pair_trace/L10722_native_phase_confinement

[[theory/models_computation/pair_trace/_index|..]]

[[theory/models_computation/pair_trace/L10722_native_phase_confinement/_proof|_proof]]: A monotone lift gives at most L plus one words, and the original integer source supplies the finite count.

***

The [proof](_proof.md) constructs a monotone degree-one lift and counts
distinct ordinary integers in their prescribed residue classes. It uses no
external symbolic-dynamics theorem. The condition is $P^2<Q^3$, equivalently
$\log_Q(P/Q)<1/2$; it is not equivalent to a bound of $1/3$.

## Standing and verification

Author-recorded, tier 0. No independent review or Lean warrant is asserted.
[[research/spine_potential/fixed_source_phase_discrepancy/harmonic_variation/ordered_transport/pair_energy/phase_density/anchored_current/finite_cut/periodic_planes/phase_returns/evidence/_index|The exact evidence tests 108 rational phase windows, finite source histories and the map controls]].
The universal theorem is supported by the proof, not by those finite tests.
The proof is self-contained; the surrounding fixed-cut argument is context,
not a premise of this claim.

## Roadmap

The stated confinement proposition is closed at author standing.
[[research/spine_potential/fixed_source_phase_discrepancy/harmonic_variation/ordered_transport/pair_energy/phase_density/anchored_current/finite_cut/periodic_planes/phase_returns/_index|The complete argument retains the unpaid fixed-cut current]].
[[research/spine_potential/fixed_source_phase_discrepancy/harmonic_variation/ordered_transport/pair_energy/phase_density/anchored_current/finite_cut/periodic_planes/phase_returns/sparse_returns|Formal sparse tapes occur in anchored bands immediately above the threshold]].
This does not exclude unrestricted native switching or prove L529.
