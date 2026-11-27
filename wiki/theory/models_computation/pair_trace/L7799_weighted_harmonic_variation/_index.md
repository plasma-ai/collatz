---
name: theory/models_computation/pair_trace/L7799_weighted_harmonic_variation
desc: "The all-depth binomial-tail payment for positive harmonic marked variation remains open."
tags: []
sources: []
id: L7799
statement: |
  For the positive shortcut Collatz root tree (2,3), let M_{n,k}
  be the harmonic marked mean of L7795 and define
  V_0=0 and
  V_n=sum_{k=0}^{n-1}[7^{-n}sum_{j=k+1}^n binom(n,j)6^{n-j}]
  (M_{n,k+1}-M_{n,k})_+.
  There exists a finite C such that V_n <= C(500/487)^n
  for every integer n>=0.
status: open
depends_on: [L7795]
created: 2026-10-28T10:00:00Z
updated: 2026-10-28T12:49:56Z
---

# theory/models_computation/pair_trace/L7799_weighted_harmonic_variation

[[theory/models_computation/pair_trace/_index|..]]

***

The definitions come from
[[theory/models_computation/pair_trace/L7795_harmonic_marking_identities/_index|the harmonic marked means]].
[[theory/models_computation/pair_trace/L7798_harmonic_variation_consumer/_index|The conditional consumer]]
shows that this bound would imply no divergent positive orbit, subject
to L6000's recorded standing. Its necessity and any strict weakening of
L529 are unknown. No K classification or independent review is asserted.

The stronger zero-variation assertion is false:
[[theory/models_computation/pair_trace/L7796_harmonic_variation_witnesses/_index|exact counterexamples]]
have $V_{27},V_{28}>0$, but both are below $1/8$.
Those finite payments are compatible with this statement and give no
all-depth estimate.

## Roadmap

The
[[research/spine_potential/fixed_source_phase_discrepancy/harmonic_variation/exchange|common-conductor exchange route]]
keeps fine residues and actual joint source multiplicities. Bound its
ordered nonzero-mode current, including the first-position boundary and
all-even suffix, strongly enough to pay this variation. The positional
majorant $W_n$ is one sufficient construction, not a proved estimate.

[[theory/models_computation/pair_trace/L10421_summable_marked_carry/_index|The complete marked primitive is equivalent to this variation budget]], up to an explicit vanishing error after weighting. Its carry terms are summable; the biased forcing remains unpaid. [[research/spine_potential/fixed_source_phase_discrepancy/harmonic_variation/ordered_transport/_index|The ordered transport argument]] retains the exact remaining estimate.
