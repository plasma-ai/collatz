---
name: theory/models_computation/ordered_phase_cover/L11000_signed_certificate_limits
desc: Exact complete rational words defeat universal three-phase and adjacent-gap separators; longer signed intervals and retained kernel vectors detect them.
tags: []
sources: []
id: L11000
statement: |
  Let rad_6(N)=|N|/(2^{v_2(N)}3^{v_3(N)}) for nonzero integers N.
  The retained 306-letter correlation word has positive conductor D,
  gcd(D,C_0)=1, distinct positive phases, and rad_6(C_i-2C_j+C_k)>=D
  for every triple in strictly increasing phase order; all these forms
  are nonzero. Nevertheless a difference of two adjacent original-rank
  gaps has rad_6 below D. The retained 15601-letter interval word also
  has gcd(D,C_0)=1 and distinct positive phases; every nonzero difference
  of two original-rank intervals of length at most two has rad_6>=D.
  A pair of intervals of length at most four has rad_6 below D.
  The two retained 306-letter wide and prime words admit exact signed
  kernel filters with nonzero compressed representatives of rad_6 below D.
  These statements concern complete rational unit-input profiles, not
  counterexamples to ordinary-cycle exclusion.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T23:00:00Z
updated: 2026-10-29T01:46:18Z
---

# theory/models_computation/ordered_phase_cover/L11000_signed_certificate_limits

[[theory/models_computation/ordered_phase_cover/_index|..]]

[[theory/models_computation/ordered_phase_cover/L11000_signed_certificate_limits/_proof|_proof]]: Proof with exact scope, original-unit arithmetic, and control checks.

***

Let rad_6(N)=|N|/(2^{v_2(N)}3^{v_3(N)}) for nonzero integers N.
The retained 306-letter correlation word has positive conductor D,
gcd(D,C_0)=1, distinct positive phases, and rad_6(C_i-2C_j+C_k)>=D
for every triple in strictly increasing phase order; all these forms
are nonzero. Nevertheless a difference of two adjacent original-rank
gaps has rad_6 below D. The retained 15601-letter interval word also
has gcd(D,C_0)=1 and distinct positive phases; every nonzero difference
of two original-rank intervals of length at most two has rad_6>=D.
A pair of intervals of length at most four has rad_6 below D.
The two retained 306-letter wide and prime words admit exact signed
kernel filters with nonzero compressed representatives of rad_6 below D.
These statements concern complete rational unit-input profiles, not
counterexamples to ordinary-cycle exclusion.

**Standing:** proved, tier 0 (author-recorded). No independent examination
or kernel construction is claimed. Any published-source qualification in the
proof remains part of this warrant.

**Significance:** Exact complete rational words defeat universal three-phase and adjacent-gap separators; longer signed intervals and retained kernel vectors detect them.

The [proof](_proof.md) states the hypotheses and limitations. Reproduce the
finite checks from the repository root with
`uv run --no-sync python wiki/research/models_computation/ordered_phase_cover/evidence/main.py`.
The [[research/models_computation/ordered_phase_cover/evidence/_index|shared evidence]] specifies its full and quick scopes.

## Roadmap

The stated result is closed at author level. The
[[research/models_computation/ordered_phase_cover/sketch|complete cycle-exclusion sketch]] distinguishes this result from
its missing all-source arithmetic consumer.

The [[theory/models_computation/ordered_phase_cover/L11007_green_numerator_nonvanishing/_index|Green numerator criterion]] proves nonvanishing for a sufficient sign class.
Its [[theory/models_computation/ordered_phase_cover/L11008_linear_norm_filter_consumer/_index|linear-norm consumer]] still needs a uniform simultaneous filter construction;
the restricted signed-subset nonvanishing statement remains open.
