---
name: theory/models_computation/pair_trace/L10710_source_priced_growing_repetitions
desc: "An original-source bound on growing repeated words excludes Thue–Morse switching in three shortcut block families."
tags: []
sources: []
id: L10710
statement: |
  Let ell>=1 be an integer, let P>Q=2^ell be coprime integers, and let a finite positive integer
  history satisfy Q x_(i+1)=P x_i+C_i, with x_0=m and all C_i in a fixed
  finite set of positive integers. Set S=max(C_i allowed)/(P-Q). Suppose
  that, after k blocks, a word V of s>=1 carries occurs r>=2 consecutive
  times. Write C_V=sum_(j=0)^(s-1) P^(s-1-j) Q^j C_(k+j), and
  g=gcd(C_V,P^s-Q^s). Then
  Q^(rs) <= ((P^s-Q^s)/g)(P/Q)^k(m+S), and consequently
  Q^(k+rs) <= P^(k+s)(m+S).
  In particular, if Q^3>P^2, no infinite such positive integer history
  can have its two distinct carries selected by the Thue–Morse sequence
  tau_i=popcount(i) mod 2, or its complement, including after a finite
  initial history. This excludes precisely those switching tapes for the
  shortcut pairs (110,101), (1101110,1110110), and
  (11110111000,11110110100), with respective ratios 9/8,243/128,2187/2048.
  Arbitrary switching in these three pairs is not excluded.
status: proved
tier: 0
depends_on: []
created: 2026-10-29T01:23:39Z
updated: 2026-10-29T04:17:02Z
---

# theory/models_computation/pair_trace/L10710_source_priced_growing_repetitions

[[theory/models_computation/pair_trace/_index|..]]

[[theory/models_computation/pair_trace/L10710_source_priced_growing_repetitions/_proof|_proof]]: Positive primitive pole forms pay actual repetitions, including periods growing with the horizon.

[[theory/models_computation/pair_trace/L10710_source_priced_growing_repetitions/evidence/_index|evidence/]]: Exact native growing-repeat, source-price, primitive-content and control checks.

***

The [proof](_proof.md) retains the initial positive integer, the repeated
word's entire primitive content, and its actual endpoint. The repeated word
may grow with the tested horizon. No assumption of a fixed eventual period is
made.

The bound supplies a restricted arithmetic payment for the
[[research/spine_potential/fixed_source_phase_discrepancy/harmonic_variation/ordered_transport/pair_energy/phase_density/anchored_current/finite_cut/_index|fixed-cut signed-current problem]].
It supplies neither an occurrence theorem for suitably placed repetitions nor
a bound on arbitrary switched histories. The two generalized-Z embeddings in
[[theory/models_computation/pair_trace/L10708_generalized_z_block_embedding/_index|L10708]]
are contextual applications of the same block maps, not premises or newly
settled band problems.

## Standing and verification

Author-recorded, tier 0. There is no independent review or Lean warrant.
[Executable evidence](evidence/_index.md) checks native positive sources,
growing-word prices, full-content source forms and cyclic controls using exact
integer and rational arithmetic. The infinite conclusion comes from the
written bound, not from the finite realizer tests.

## Roadmap

The stated restricted result is complete at author standing. Arbitrary
switching and the full no-divergence target remain open; neither is reduced to
the occurrence of these repetitions by this result.


[[theory/models_computation/pair_trace/L10712_shifted_morphic_thue_exclusion/_index|The signed Hankel-row exclusion]]
uses the weaker numerical condition Q squared greater than P, pays every
fixed shift, and treats arbitrary two-word Thue parity encodings. It does
not alter the repetition bound or supply arbitrary switching.
