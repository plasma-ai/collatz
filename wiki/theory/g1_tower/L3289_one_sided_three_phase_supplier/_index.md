---
name: theory/g1_tower/L3289_one_sided_three_phase_supplier
desc: |
  An alternate nonvanishing proof for L3335's d=1 mixed-grid supplier,
  with the identical primitive polynomial and cubic margin.
tags: []
sources: []
id: L3289
statement: |
  Put q=3/2, z=4/3 and phi(3u+r)=3u(u+1)/2+r(u+1), 0<=r<3.
  Let rho=-(1/3)sum_(j>=0) z^j q^(-phi(j)) in Z_2 and
  v_j(X)=q^phi(j)(-3X-sum_(l=0)^j z^l q^(-phi(l))).
  For positive n divisible by 3, set D_n(X)=det(v_(3i+j)(X))_(0<=i,j<n)
  and let P_n be its primitive integer normalization. It has degree n,
  D_n(rho)!=0, and
  v2(D_n(rho))=(n^3-n)/6+5n^2-3n+n phi(n)-sum_(j=0)^(n-1)phi(j).
  With V_n=v2(P_n(rho)), one has
  liminf_(3|n,n->infinity)(V_n-log2||P_n||_1)/n^3
    >=7/6-(103/144)log2(3)>1/45.
  Consequently rho is irrational, and no positive integer realizes the
  unit-gap reset tape d_j=1+ceil(j/3). These are one-sided decimated
  determinants, not the consecutive Hankel family or aligned lattice
  defining L1467 and L3002. No arbitrary-H1 transfer is asserted.
status: proved
tier: 0
depends_on: []
created: 2026-10-26T20:28:39Z
updated: 2026-10-26T20:39:52Z
---

# theory/g1_tower/L3289_one_sided_three_phase_supplier

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3289_one_sided_three_phase_supplier/_proof|_proof]]: A one-sided moment expansion gives exact nonvanishing; triangular
row filters supply enough q-power content for a cubic surplus.

[[theory/g1_tower/L3289_one_sided_three_phase_supplier/evidence/_index|evidence/]]: Exact polynomial row-filter checks and reconstructed primitive
decimated pencils with seed valuations and multiplier/sign controls.

***

**Standing.** Author-recorded, tier 0. The [complete argument](_proof.md)
derives a noncancelling dyadic moment term and a polynomial q-power
content divisor. No independent examination or Lean verification is
recorded. The [exact evidence](evidence/_index.md) checks both
constructions and the multiplier and sign controls.

**Canonical relationship.** This is the d=1, eta=1 specialization of
[[theory/g1_tower/L3335_three_phase_mixed_grid_supplier/_index|L3335's mixed-grid supplier]],
with a different proof of its least dyadic term. If Z_n is the
polynomial in that claim, then

    D_n(X)=q^(-2n(n-1)) Z_n(q,-3X).

Indeed w_j(q,-3X)=q^j v_j(X), and transposition exchanges the
indices 3i+j and i+3j. The primitive integer polynomials are
identical up to sign. The content rate 25/144 and cubic surplus
are the same bound. This is not an additional calibrated exclusion
or an independent examination of L3335.

The seed and reset convention agree with
[[theory/g1_tower/L1464_three_phase_hankel_valuation/_index|the three-phase calibration]].
The change of row indices is essential: this proposition does not prove
membership in [[theory/g1_tower/L3002_three_phase_squarefree_supplier/_index|L3002's original aligned lattice]],
or settle [[theory/g1_tower/L1467_three_phase_primitive_margin/_index|L1467's supplier for a different determinant]].
It does discharge positive-integer exclusion for their calibrated tape.

**Integrality.** One fixed rational bank has only a fixed numerator and
denominator. Its nth-power evaluation cost is linear in n in logarithmic
scale, whereas the proved margin is cubic. Finite compatible residues
do not supply such a bank. No real value of the seed series is identified
with its two-adic value.

**Controls.** The exact dyadic valuation and q-power algebra also hold
with q=5/2, z=4/5 and with offset sign reversed. The displayed cubic
lower estimate becomes negative at multiplier five. Sign reversal
negates the compatible seed and preserves irrationality of this
particular designed tape; it does not exclude the known cyclic words.
The original seed-seven root is not removed or substituted into this
different tape.

## Roadmap

The stated calibrated exclusion is closed at author standing.
The [[research/spine_potential/g1_tower_kill_l527/normalized_tail/coupled_phase_escape|whole-target arithmetic argument]]
still needs a replacement on arbitrary H1 words, with all shallow bursts
and the original bank retained. The proof uses exact three-phase
identities at its nonvanishing and content steps.
