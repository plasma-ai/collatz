---
name: theory/g0_cycles/L8652_guarded_extra_shift_selection
desc: "A guarded primitive paired rational source above the no-extra-shift height threshold has only its antipodal reversing comparison."
tags: []
sources: []
id: L8652
statement: |
  Every primitive positive native rational cycle of unit 3x+1 whose cyclic exponent word is paired, with even counts K=2k,A=2a, label sum divisible by six, and nontrivial reduced minus-conductor denominator at a balanced half cut, has the following property: if an actual antipodal reversing positive-debt excursion has a crossing seed L>=1 at debt at least three and final debt-one M>=5, then some proper shift 0<s<K and integer level c, other than (k,a), has both positive and negative values of X_(i+s)-2^(c-sum_(j<s)e_(i+j))X_i over its source phases.
status: refuted
tier: 0
depends_on: []
created: 2026-10-30T03:35:48Z
updated: 2026-10-30T03:35:48Z
---

# theory/g0_cycles/L8652_guarded_extra_shift_selection

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L8652_guarded_extra_shift_selection/_refutation|_refutation]]: Height obstruction, complete source certificate and actual seeded excursion excluding every extra reversing proper shift.

***

**Standing.** Refuted at author tier 0. No independent review
or Lean verification is asserted. The exact argument is in
[_refutation.md](_refutation.md).

The retained source has (K,A)=(381074,603988) and minimum above
138271178573. Its actual seed is between one and 7/3, and final M
is between six and seven. Only the half-turn can reverse, and its
carries omit a nontrivial minus-conductor factor. The source is
explicitly nonordinary; the ordinary selector is not refuted.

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
