---
name: theory/g2_divergence/L4785_two_place_macro_lattice
title: Exact two-place macro lattice and positive height saturation
desc: The simultaneous congruences retain the original power as an exact lattice index; positive primitive pairs attain its critical height scale.
tags: []
sources: []
id: L4785
statement: |
  Let (u,v) be (23,32), (223,232) or (233,323). For a word w define
  T=sum(d+1), O=sum d and E(empty)=0, E(wd)=3^d E(w)+2^(T(w)+d).
  Write t=T(u)=T(v), o=O(u)=O(v), a=3^o, b=2^t, Q=a-b,
  Delta=E(u)-E(v)=2^delta*3^h, M=Q Delta, K=22E(v)-7Q.
  Fix N>=20 with N=20 modulo 30 and v_2(N) in {1,2}, and an actual
  nonempty m-macro future of z_0=7(3^N-1)/22, under
  f_d(z)=(3^d z+2^d)/2^(d+1), whose every anchor is an integer
  at least four with depth two or three. Code 1 denotes u and 0 denotes v.
  Put A_0=a(Qz_0+E(v)), A=A_0/Delta, U=3^(N+o-h),
  J=aKq+22Mp. Then A is a positive integer coprime to Q, and
  (22*2^delta)A=7QU+aK/3^h. For 0<=s<=tm-delta and the residue r
  of sum_(j=0)^(m-1) code_j*(b/a)^j modulo 2^s, the integer pairs
  p,q satisfying p=rq modulo 2^s and 3^(N+o)|J form exactly the
  lattice Aq+Qp=0 modulo D_s=2^s U. It has index D_s.
  Any two independent such vectors of heights H_i=max(|p_i|,|q_i|)
  obey D_s<=2H_1H_2. Congruences from earlier cuts of the same
  macro future add no index beyond the largest precision.
  There is sigma>=s with sigma-s bounded only by the alphabet,
  and two positive primitive vectors in the lattice at sigma,
  with odd denominators, determinant of absolute value 6D_sigma,
  and heights bounded by max(7A,D_sigma/A) and max(13A,D_sigma/A).
  Thus when 2^s/U is bounded above and below by fixed positive
  constants, their height product has the same order as D_s,
  with constants depending only on those bounds and the alphabet.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T10:26:06Z
updated: 2026-10-28T10:26:06Z
---

# Exact two-place macro lattice and positive height saturation

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4785_two_place_macro_lattice/_proof|_proof]]: Macro transport gives a single modular linear form; a primitive kernel and an explicit positive translate give the exact determinant and height scale.

***

**Standing.** Author-recorded proof by Plasma AI, tier 0, without
independent examination or Lean warrant. All cuts in the statement
belong to one fixed ordinary root and the same original N.

The theorem charges the three-power cancellation in this particular
two-place approximation instrument. It does not construct an actual
macro word at the first-boundary scale and does not refute boundary
exclusion. The larger auxiliary sigma concerns approximation to the
fixed rational source; it is not extra certified future time.

The [proof](_proof.md) derives the normal form and explicit positive
pair. The macro coordinate is also used in
[[theory/g2_divergence/L4783_thue_morse_macro_exclusion/_index|L4783's structured-code certificates]],
but the proof here re-derives its transport. The
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/power_separation/joint_residue_transfer/power_banks/common_slope/positive_approximants/source_lattice/_index|research sketch states the word-sensitive inequality still missing from this instrument]].

## Roadmap

The stated lattice and positive-pair theorem is complete at author
standing. A sharper inequality using guarded word structure,
uniform growing-period coverage and unrestricted H2 remain open.

**How to verify.** Read the proof and run the
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/power_separation/joint_residue_transfer/power_banks/common_slope/positive_approximants/source_lattice/evidence/_index|exact fixed-source, positive-pair and periodic-control evidence]].
Critical arithmetic tests are explicitly distinguished from actual cuts.
