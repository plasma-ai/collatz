---
name: theory/models_computation/guarded_mod8/L1223_adjacent_pair_phase_endpoint_law
desc: "Adjacent-11 parity mixes independently of any finite digit group by an exact Fourier energy identity."
tags: []
sources: []
id: L1223
statement: |
  Let G=<u,v> be any finite marked group and h(w) the parity of the
  number of overlapping adjacent 11 pairs in a binary word w. For every
  unitary representation rho of dimension d, the signed Fourier sums F_n
  and H_n defined in the proof satisfy ||F_n(theta)||_F^2+||H_n(theta)||_F^2
  =2^(n+1)d for all theta and all n>=0. Fixed leading words and final
  parity preserve the resulting O(sqrt(d)*2^(-n/2)) normalized signed bound.
  On each fixed-length arithmetic progression fiber of L1221, h is
  asymptotically uniform on C2 independently of the group endpoint, after
  increasing its length-to-modulus constant if needed. The fair-bit chain
  (g,h,l)->(g*g_b,h+l*b,b) is irreducible with uniform stationary law;
  each fixed length-ell window decoration has rate 1/(4|G|*2^ell) and an
  O_(G,ell)(N+1) squared maximum-prefix-discrepancy moment bound.
  [the empty word has h=0 and initial last bit 0; fixed prefixes use their own last bit]
status: proved
tier: 0
depends_on: ["L1221", "L1222"]
created: 2026-10-24T23:53:22Z
updated: 2026-10-25T00:03:00Z
---

# theory/models_computation/guarded_mod8/L1223_adjacent_pair_phase_endpoint_law

[[theory/models_computation/guarded_mod8/_index|..]]

[[theory/models_computation/guarded_mod8/L1223_adjacent_pair_phase_endpoint_law/_proof|_proof]]: Adjacent-11 parity mixes independently of any finite digit group by an exact Fourier energy identity. Complete argument at author standing.

***

The [complete argument](_proof.md) retains the stated hypotheses and exact scope.

**Dependency roles.** [[theory/models_computation/guarded_mod8/L1221_finite_digit_group_reader_quotient/_index|L1221 supplies the unsigned progression law]]. [[theory/models_computation/guarded_mod8/L1222_joint_permutation_guarded_comparison/_index|L1222 supplies the periodic-chain Poisson estimate and its actual-top transfer]].

## Standing and scope

Proved, tier 0, author-recorded. No independent acceptance is asserted.
This is not a proof or refutation of YAH Conjecture 4.13.

## How to verify

Read the mathematical argument. From the repository root run
`uv run --no-sync python wiki/research/models_computation/guarded_mod8_termination/joint_configurations/evidence/main.py`.
The [[research/models_computation/guarded_mod8_termination/joint_configurations/evidence/_index|evidence account gives finite coverage and limitations]].
The asymptotic assertion rests on the proof, not on finite samples.

## Roadmap

The stated conditional or scoped result is complete at author standing.
[[research/models_computation/guarded_mod8_termination/configuration_frontier|The configuration frontier states the remaining endpoint, boundary, wall-supply and certificate gaps]].
