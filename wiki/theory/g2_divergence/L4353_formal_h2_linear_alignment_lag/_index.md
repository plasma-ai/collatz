---
name: theory/g2_divergence/L4353_formal_h2_linear_alignment_lag
title: "Linear alignment lag on nonrepeating formal H2 tapes"
desc: "Formal shallow-pd tapes can have logarithmic repetition length and linear alignment lag even at cofinal odd Hankel normal orders; no integer orbit is supplied."
tags: []
sources: []
id: L4353
statement: |
  There exists an aperiodic formal shortcut parity tape formed by blocks
  1^d 0 with d in {2,3}, all block boundaries present-dominated at depth
  at most 3, whose multiplicative products tend to infinity, with the
  following properties. The longest repeated parity word contained in
  its first N symbols is O(log N). Write O(t) for its prefix odd count,
  n=ceil(3m/2), O_i(s)=O(i+s)-O(i) and Omega_s=max_(0<=i<=n)O_i(s).
  On a cofinal sequence of m with odd leading order-(m+1) parity
  Hankel determinant, Omega_m-O_0(m)>=(8/195-o(1))m.
  On the same indices there is i<=3 with epsilon_(i+m-1)=0 and
  Omega_m-O_i(m)>=(8/195-o(1))m, so an active deposit coefficient in
  the maximum-clock alignment is exponentially large in m.
  Thus formal H2 plus absence of long repetitions does not force
  sublinear alignment lag, even at leading normal orders. This is a
  formal-tape statement, not an infinite positive-integer realization
  or a lower bound on selected primitive certificate height.
status: proved
tier: 0
depends_on: [L4350]
created: 2026-10-26T13:11:02Z
updated: 2026-10-26T13:20:17Z
---

# Linear alignment lag on nonrepeating formal H2 tapes

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4353_formal_h2_linear_alignment_lag/_proof|_proof]]: Formal shallow-pd tapes can have logarithmic repetition length and linear alignment lag even at cofinal odd Hankel normal orders; no integer orbit is supplied.

***

**Standing.** Author-recorded proof, tier 0. No independent examination
or Lean warrant is claimed. L528 remains open.

The [proof](_proof.md) gives the conventions, deductions and scope. The
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/weighted_completion/_index|weighted-completion sketch explains this result's role in the fixed-seed height problem]].

**How to verify.** Read the proof. From the repository root, run
`uv run --no-sync python -O wiki/research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/weighted_completion/evidence/main.py`.
The [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/weighted_completion/evidence/_index|shared evidence specifies the finite inputs and controls]];
the infinite conclusions rest on the written arguments.

**Dependency roles.** [[theory/g2_divergence/L4350_arbitrary_profile_integral_alignment/_index|L4350 supplies the exact first-defect identity and cofinality of normal orders used in the lag construction]].

## Roadmap

The stated proposition is proved at author standing. A uniform selected-height
bound for one hypothetical positive divergent H2 orbit remains open and is not
part of this proposition.
