---
name: theory/g1_tower/L3354_critical_density_h1_sources
desc: A positive-entropy family of formal H1 words obeys one fixed real depth envelope and has bounded positive source without any exponential source decay in odd ordinal.
tags: []
sources: []
id: L3354
statement: |
  Put delta=log2(3)-1. At each stage q>=20 choose q blocks 100 or
  110, with h_q<=floor(q/2) blocks of the latter kind, then append
  1^(3q)0^E_q. Set M_q=sum_(j=20..q)(4j+h_j),
  J_q=floor(delta M_q)-5(q-19), M_19=J_19=0, and
  E_q=J_q-J_(q-1)-(2q-h_q). Every E_q is positive.
  Every resulting infinite word satisfies H1: the remaining odd
  depths tend to infinity along its present-dominated times for
  B_t=3d_t-2t, and every suffix has an attained maximum of B.
  The same bank Y=2^89 obeys 2^(t+d_t)<=Y 3^s_t at every time,
  where s_t is the number of preceding odd steps. The complete
  positive source has S_infinity<2^35, but its final stage atoms
  obey 2^(-5(q-19)-2)<g_(M_q)<2^(-5(q-19)). Since M_q=Theta(q^2),
  neither g_m nor the source tail is O(2^(-epsilon m)) for any
  epsilon>0. The odd density is 1/log2(3), and the family's limsup
  binary prefix entropy is at least 5/36. These are formal words
  with a real envelope, not asserted integer realizations.
  For n<N<=C n, C fixed, a current row (Y+S_(j-l))_(l=0..n),
  n<=j<N, has range at least 2^(-O(sqrt(n))). Hence the best
  single-row projection lower bound on the unit-root lift norm is
  at most 2^(O(sqrt(n))). This bounds that lower-bound method,
  not the true joint-row norm or its arithmetic root multiplier.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T10:40:00Z
updated: 2026-12-09T08:08:24Z
---

# theory/g1_tower/L3354_critical_density_h1_sources

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3354_critical_density_h1_sources/_proof|_proof]]: Explicit stage estimates prove tending present-dominated depths, one all-time real bank, bounded but subexponentially decaying source, positive family entropy and the single-row projection boundary.

[[theory/g1_tower/L3354_critical_density_h1_sources/evidence/_index|evidence/]]: Exact all-time finite envelope and dominance checks on critical words, full rectangular quotient probes through degree 160, and joint versus single-row root comparisons.

***

Author-recorded, tier 0. The [proof](_proof.md) is uniform over all
allowed choices. The [exact checks](evidence/_index.md) construct
finite samples by integer comparisons and verify every tested time,
including shallow blocks and even steps. Finite quotient tests are
calibration only.

[[theory/g1_tower/_index|The g1 frame requires one positive integer orbit for the whole target]].
[[research/spine_potential/g1_tower_kill_l527/normalized_tail/rectangular_contact|The rectangular route uses this family to test proposed analytic estimates]].
[[theory/g1_tower/L3353_rectangular_odd_filters/_index|Paid rectangular filters remain a candidate arithmetic repair beyond single-row bounds]].

No source congruence at Y=2^89 is asserted. The real envelope is
strictly weaker than the full original-bank constraints. The family
therefore refutes the exponential-decay shortcut from those real
hypotheses, not the actual-orbit supplier or L527.

## Roadmap

The stated positive-entropy formal H1 family is closed at author standing (tier 0; no independent review or Lean formalization). Constructing an actual-orbit arithmetic supplier beyond real depth envelopes in [[research/spine_potential/g1_tower_kill_l527/normalized_tail/rectangular_contact|the rectangular-contact route]] remains open.
