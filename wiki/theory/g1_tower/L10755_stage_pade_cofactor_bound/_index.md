---
name: theory/g1_tower/L10755_stage_pade_cofactor_bound
desc: A sublinear-in-log-order cofactor bound and a conditional nonperiodic Padé supplier for a modified substitution word.
tags: []
sources: []
id: L10755
statement: |
  For h=2^r, r>=1, let F_h(w)=product_(j=0..r-1)(1-w^(2^j)) and
  G_h(w)=(w^(2h)-w^h-1)F_h(w)+2(1+w^h). Put
  B_h=exp(6h(log 14+sqrt(12r))), with natural logarithm. Every square
  minor of the 6h-circulant whose coefficient list is G_h followed by
  3h zeros has absolute value at most B_h. For n=3h/2 or 3h/2+1,
  there is a nonzero integral Padé pair (Q,R) with deg Q<=n, deg R<n,
  QG_h-R divisible by w^(2n), and ||Q||_1+||R||_1<=(n+1)^2 B_h.
  Extend the coefficients g_j of G_h by zero and write
  H_n(g)=det(g_(i+j))_(i,j<n). For the modified A,A,T word of L10753,
  put p=4^k, h=p/2, d=k+8, D=3h/2, m=((3k+23)p-23)/3 and
  s=m+7p/2-3. If H_D(g)H_(D+1)(g) is nonzero for cofinally many k,
  its compatible bank is irrational. More precisely, at every such k
  the complete-prefix construction (P10) gives two independent integer
  affine forms in the original bank, with guaranteed valuation at least
  s+3h(2d+9)+d+4 and coefficient 1-norm at most
  512*3^(m+(d+1)(2D+4))*(D+2)^2*B_h. Their guaranteed raw margin is
  at least (4-(5/2)log2(3))*k*4^k-O(4^k sqrt(k)); primitive division
  cannot worsen it. The cofinal nonvanishing premise is not asserted.
status: proved
tier: 0
depends_on: [L10753]
created: 2026-10-28T21:00:00Z
updated: 2026-10-28T22:07:26Z
---

# theory/g1_tower/L10755_stage_pade_cofactor_bound

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L10755_stage_pade_cofactor_bound/_proof|_proof]]: Finite-root logarithmic moments bound every stage cofactor; complete prefix forms give a conditional irrationality criterion.

[[theory/g1_tower/L10755_stage_pade_cofactor_bound/evidence/_index|evidence/]]: Exact finite stage, Padé, root, block and spectral-control checks with their scope retained.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) establishes
the all-order cofactor bound and the conditional implication. The cofinal
rank hypothesis remains open. There is no assertion that this word is
irrational, that it has an integer realizer, or that L527 is solved.

**Dependency role.** [[theory/g1_tower/L10753_periodic_h1_source_calibration/_index|L10753 supplies the complete modified word, its H1 property, bounded source and full-prefix counts]].
The scalar stage formula and the coefficient bound are derived here.

**Scope.** These are nonperiodic Padé approximants to a complete stage.
They are distinct from the original nonlinear three-phase moments,
normalized affine-tail determinants and the four periodic completions.
The full specialized coefficient gcd is retained in the finite checks;
the all-order upper bound is valid even before that reduction.

Both offset signs and multiplier five are retained. The closing coefficient
becomes 4-(5/2)log2(5)<0 at five. An explicit binary spectral control in
the proof has H1 and bounded source but violates the small spectral-sum
bound for arbitrary symbols; it is a formal word, not an integer orbit.
[[theory/g1_tower/L10757_walsh_cofactor_content/_index|Complete Walsh-core content nevertheless gives small primitive cofactors on that spectral-control family]].
The raw spectral obstruction therefore remains distinct from a primitive
coefficient-height obstruction.

**How to verify.** Read the proof and run, from the repository root,
`uv run --no-sync python wiki/theory/g1_tower/L10755_stage_pade_cofactor_bound/evidence/main.py`.
The finite author checks do not establish cofinal normality or independent
verification standing.

## Roadmap

The stated bound and conditional implication are closed at author standing.
[[theory/g1_tower/L10756_modified_source_irrationality/_index|A Pascal rank bound supplies a degree-D+2 contact band and proves modified-word irrationality]].
The stronger adjacent-rank premise remains open and is not needed by
that construction. The explicit block and Schur matrices retain that
separate rank question. Uniform orbit-selected arithmetic remains an
obligation in the
[[research/spine_potential/g1_tower_kill_l527/normalized_tail/nonroot_selection/full_prefix/degree_extension/source_shadows|whole-source proof sketch]].
