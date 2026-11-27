---
name: theory/g0_cycles/L8651_tall_guarded_paired_sources
desc: "Primitive paired rational sources of arbitrarily large minimum retain an actual seed above one and final debt-one carry above five."
tags: []
sources: []
id: L8651
statement: |
  For every real H>0 there is a primitive positive native rational unit 3x+1 cycle with a cyclic paired word over 22,122,1122, even counts K,A and label sum S divisible by six, whose minimum exceeds H and which has an actual antipodal positive-debt reversing excursion with a seed 1<L<7/3 at debt three and final debt-one carry 5<M<7. Thus no fixed lower bound on source minimum makes M<5 hold for every such rational guarded source.
status: proved
tier: 0
depends_on: []
created: 2026-10-30T03:35:48Z
updated: 2026-10-30T03:35:48Z
---

# theory/g0_cycles/L8651_tall_guarded_paired_sources

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L8651_tall_guarded_paired_sources/_proof|_proof]]: Infinite balanced-tail construction with exact guarded crossing and a uniform linear lower bound on every source phase.

***

**Standing.** Proved at author tier 0. No independent review
or Lean verification is asserted. The exact argument is in
[_proof.md](_proof.md).

**Conventions.** At a balanced antipodal cut, put
d_j=A(x_<j)-A(y_<j) and L_j=Y_j-2^d_j X_j. A reversing excursion
has zero debt at its endpoints, positive debt inside, and starting
positive and ending negative carry. Its final debt-one value is M=-L.
Native rational phases have odd reduced numerator and denominator,
and their listed exponents are the exact valuations of 3X+1.

The construction refutes a rational threshold-five substitute for ordinary
retained forcing, even after imposing any fixed minimum. Its balanced
starting gap lies strictly between 14/5 and 16/5, so it is explicitly
nonordinary. It does not refute a comparison that uses the integral
residue of M and both conductors of one ordinary source.

**Area frame.** [[theory/g0_cycles/_index|The cycle chapter frames the ordinary-source exclusion problem]].
The [[research/g0_cycles/nonone_returns/commutator_sources/_index|commutator-source account]] explains the role and limits of this result.

## How to verify

From the repository root, run the shared exact evidence:

```sh
uv run --no-sync python -O wiki/research/g0_cycles/nonone_returns/commutator_sources/evidence/main.py
```

Its [[research/g0_cycles/nonone_returns/commutator_sources/evidence/_index|evidence account]] states the input domains,
arithmetic, runtime, and the distinction between a witness check and an
infinite mathematical argument.

## Roadmap

The stated result is complete at author standing. The native realization
and payment step for one ordinary closed source remains open; this result
does not settle that step or exclude every paired source.
