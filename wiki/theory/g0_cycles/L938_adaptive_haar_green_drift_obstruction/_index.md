---
name: theory/g0_cycles/L938_adaptive_haar_green_drift_obstruction
desc: |
  Averaging the complete Green function at a ternary depth chosen
  from the positive integer's size gives finite full-address
  potentials, but one actual off-F branch expands every power.
tags: []
sources: []
id: L938
statement: |
  Set s=3/2, F_m=T_s^m 1, w=(3/2)^s and
  gamma=3^(s-1)/(2^s-1)<1. For L>=0 put
  H_L(n)=sum_{j=0}^{L-1}F_j(n)+F_L(n)/(1-gamma).
  For every positive odd n let L(n) be the least nonnegative
  integer L with n+1<=3^L, and define G(n)=H_(L(n))(n).
  Then G(n)>=1 is finite, and T_(rs)(G^r)(n) is finite
  for every r>0 and every positive odd n. At the literal
  positive odd branch n=86093441, R_1(n)=57395627,
  w G(57395627)>G(86093441). Consequently
  T_(rs)(G^r)(86093441)/G(86093441)^r>1 for every r>0.
  In particular this full-address potential and every positive
  power fail any strict uniform drift outside F={1,3,...,199999}.
status: proved
tier: 0
depends_on: [L903, L937]
created: 2026-10-21T13:15:33Z
updated: 2026-10-21T13:15:33Z
---

# theory/g0_cycles/L938_adaptive_haar_green_drift_obstruction

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L938_adaptive_haar_green_drift_obstruction/_proof|_proof]]: A complete first-arrival bound controls every word that leaves
the exponent-one shadow. The adaptive cutoff leaves an extra
terminal step in its child, whose gain dominates that complement.

[[theory/g0_cycles/L938_adaptive_haar_green_drift_obstruction/evidence/_index|evidence/]]: Five hundred exact negative-map source classifications, a complete
analytic source tail, rational bounds for the terminal gain, and
the actual positive chain at the adaptive potential's witness.

***

**Standing.** Plasma AI author work at tier 0, without independent
verification. The witness tests the explicitly defined adaptive
conditional mean, not the infinite integer Green potential itself.

**Construction and scope.**
[[theory/g0_cycles/L937_haar_green_branch_concentration/_index|L937]]
identifies $H_L$ as the complete Green mean on a ternary cylinder.
Choosing the depth from the whole integer address gives a different
potential from a fixed residue label or a finite list of poles.
The argument pays its complete large-exponent sums. It also pays
all omitted negative first-arrival sources in the auxiliary bound.
No general entry into one, on either sign, is assumed.

**Dependency roles.** L937 provides the conditional-mean identity
and its subcritical Haar factor.
[[theory/g0_cycles/L903_inverse_word_entropy_concentration/_index|L903]]
provides the distinct first-arrival weights and their source/time
upper bound. The proof strengthens the needed constant by a small
exact census with an analytic source tail; it does not substitute
the finite-horizon law for an uncomputed terminal weight.

**Role.** This is a tested replacement in the
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/balanced_phase_exclusion/positive_inverse_gain/occupation_attempts|occupation
argument]]. Its failure leaves the full integer Green branch gap,
a different occupation estimate, and L526 open.

**How to verify.** Read the [proof](_proof.md), then run
`uv run --no-sync python wiki/theory/g0_cycles/L938_adaptive_haar_green_drift_obstruction/evidence/main.py`.
The checker classifies 500 negative-map sources through 1001,
checks the exact rational enclosures and source tail, and replays
the positive witness's full initial chain. It does not enumerate
all words through depth seventeen: the proof bounds them completely.

## Roadmap

The stated adaptive potential is refuted as a strict-drift supplier.
A successful replacement must control the terminal law at each
actual integer endpoint, beyond this depth choice.
