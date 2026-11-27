---
name: theory/g1_tower/L10756_modified_source_irrationality
desc: A Pascal rank bound supplies a narrow Padé band and proves irrationality of the complete modified substitution source.
tags: []
sources: []
id: L10756
statement: |
  For h=2^r, r>=2, put D=3h/2 and
  G_h(z)=(z^(2h)-z^h-1)product_(j<r)(1-z^(2^j))+2(1+z^h).
  Its central Hankel matrix (g_(i+j))_(i,j<D) has rational rank at
  least D-1. There are two integer Padé pairs (Q_i,R_i), with
  deg Q_i<=n_i, deg R_i<n_i, n_1 in {D-1,D}, n_2=3h+1-n_1<=D+2,
  Q_i G_h-R_i divisible by z^(3h), cross-product kappa*z^(3h),
  kappa nonzero, and ||Q_i||_1+||R_i||_1<=(D+3)^2 B_h, where
  B_h=exp(6h(log14+sqrt(12r))). Consequently the compatible bank
  of the complete modified A,A,T word of L10753 is irrational at
  multiplier a=3, for both eta=1 and eta=-1. Its full-prefix integer
  affine forms have guaranteed raw valuation at least
  s+3h(2d+9)+d+4 and coefficient norm at most
  512*3^(m+(d+1)(2D+6))*(D+3)^2*B_h at stage k>=2, where
  h=4^k/2, d=k+8, m=((3k+23)4^k-23)/3 and s=m+7*4^k/2-3.
  Their guaranteed raw margin tends to infinity; full primitive
  division cannot worsen it. This is a fixed-word result, not the
  arbitrary-H1 supplier or L527.
status: proved
tier: 0
depends_on: [L10755, L10753]
created: 2026-10-28T21:33:27Z
updated: 2026-10-28T21:39:34Z
---

# theory/g1_tower/L10756_modified_source_irrationality

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L10756_modified_source_irrationality/_proof|_proof]]: An exact binary rank calculation replaces adjacent normality and closes the modified-source irrationality argument.

[[theory/g1_tower/L10756_modified_source_irrationality/evidence/_index|evidence/]]: Exact finite checks of the Pascal rank calculation, a singular Padé band and complete original-bank forms.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) proves
the rank bound, the general Padé-band lemma and fixed-word irrationality.
It does not establish L527 or a supplier on arbitrary H1 sources.

**Dependency roles.**
[[theory/g1_tower/L10755_stage_pade_cofactor_bound/_index|L10755 bounds every required cofactor and supplies the exact full-prefix affine construction]].
[[theory/g1_tower/L10753_periodic_h1_source_calibration/_index|L10753 defines the complete modified word, proves H1 and bounded source, and retains the four periodic-completion failures]].

The rank argument uses a Pascal basis over the integers followed by an
exact binary kernel calculation. A narrow degree band replaces the
unproved adjacent-determinant hypothesis of L10755. That stronger
normality hypothesis is not proved here and is not needed.

The sign control preserves the estimate. At multiplier five the same
construction has negative leading margin; no irrationality conclusion
for that control is claimed. The complete original bank, all prefix
factors and the entire specialized coefficient gcd remain in the
finite checks. No auxiliary bank is assumed rational.

**How to verify.** Read the proof and run
`uv run --no-sync python wiki/theory/g1_tower/L10756_modified_source_irrationality/evidence/main.py`
from the repository root. Finite author checks are distinct from an
independent verification record.

## Roadmap

The modified-word irrationality gap is closed at author standing.
The [[research/spine_potential/g1_tower_kill_l527/normalized_tail/nonroot_selection/full_prefix/degree_extension/source_shadows|whole-source sketch still requires a uniform supplier on one actual H1 bank]].
The binary spectral control of L10755 blocks only a direct raw-cofactor
extension; complete primitive content and source-selected structure
remain possible inputs.
