---
name: theory/models_computation/pair_trace/L7751_negative_carry_potential
desc: "A finite measure on negative carry centers has an exact ordered potential identity, including all short-word terminal atoms."
tags: []
sources: []
id: L7751
statement: |
  Let S_H be the shortcut parity words with every nonempty prefix
  coefficient greater than one, S_0 containing the empty word. For
  F_w(x)=(P_w*x+B_w)/2^H put nu=sum_{H>=0}2^-H sum_{w in S_H}
  delta_{-B_w/P_w}, Z=nu(total), and Z1=sum_H H*|S_H|/2^H.
  Both Z and Z1 are finite. For every ordinary positive integer m,
  W(m)=integral v_2(m-z) dnu(z) is at most
  Z*log_2(m+1)+(log_2(3)+1)*Z1.
  For 1<r<=2, U_r(m)=integral r^{v_2(m-z)}dnu(z), as a nonnegative
  extended integral, obeys the tight-word identity and the ball
  decomposition specified in the proof. In particular U_2>=1+K_1 U_2
  for the kernel of L7750, and U_2(m) is finite if and only if
  sigma(m) is finite. These statements do not assert finiteness of U_2
  at every positive integer.
status: proved
tier: 0
depends_on: [L7750]
created: 2026-10-27T08:41:12Z
updated: 2026-10-27T08:41:12Z
---

# theory/models_computation/pair_trace/L7751_negative_carry_potential

[[theory/models_computation/pair_trace/_index|..]]

[[theory/models_computation/pair_trace/L7751_negative_carry_potential/_proof|_proof]]: Nonnegative word sums give finite logarithmic control and exact critical, ball and terminal-term formulas.

***

The source is one positive ordinary integer throughout. Negative rational
centers ensure a finite logarithmic potential, but do not supply its critical
inverse-distance moment.

**Dependency role.**
[[theory/models_computation/pair_trace/L7750_tight_word_integer_renewal/_index|L7750 supplies the unique ordered factorization and the integer kernel]].
The [proof](_proof.md) derives the fair bounds and every potential formula.

## Verification

Author-recorded, tier 0. The
[[research/spine_potential/fixed_source_phase_discrepancy/evidence/_index|exact finite checks]]
compare complete word sums with the ball formula through depth 12 and with
the ordered-kernel formula through depth 10. They also retain the terminal
even-run contribution at the fixed starts 27 and 31 through depths 22 and 55.
These checks neither prove the infinite identities nor supply critical
finiteness; the written argument establishes only the stated identities and
classification.

## Roadmap

The stated result is proved at author standing. The
[[research/spine_potential/fixed_source_phase_discrepancy/abel_area|Abel and area argument]]
isolates a remaining source-dependent bound on the renormalized potential.
