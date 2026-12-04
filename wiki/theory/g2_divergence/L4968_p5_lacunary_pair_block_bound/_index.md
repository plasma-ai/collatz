---
name: theory/g2_divergence/L4968_p5_lacunary_pair_block_bound
title: "Uniform selected pair blocks on lacunary P5 bands"
desc: |
  L4968: Open linear allowance for a two- or three-digit signed pair
  block on the complete original ordinary P5 windows.
tags: []
sources: []
id: L4968
statement: |
  For b_j=floor(12*(3/2)^(j-1)), B=b_J and the complete ordinary
  sets F_b,P_b of L4967, let e_j(m) count (a,p) in
  F_(b_j) x P_(b_j) with (a-p)/4=0 mod m, and put
  Psi_J(m)=sum_(i!=j)e_i(m)e_j(m). There exists an absolute A>=0
  such that for every J>=1 and ell>=0 with
  m=4*3^ell<2^ceil(19B/20), some h in {2,3} satisfies
  Psi_J(3^h m)<=3^(-h)Psi_J(m)+A J. Every band interval, full
  forward and backward history, positive endpoint, terminal depth
  and affine guard is retained. Integers are counted once.
status: open
depends_on: []
created: 2026-10-27T17:30:00Z
updated: 2026-10-27T19:56:15Z
---

# Uniform selected pair blocks on lacunary P5 bands

[[theory/g2_divergence/_index|..]]

***

**Standing.** Open. Neither this estimate, P5 exclusion, nor L528 is
proved. No necessity or independently confirmed strict weakness is asserted.

The [[theory/g2_divergence/L4967_p5_lacunary_selected_consumer/_index|conditional consumer defines the exact count and derives P5 exclusion from this estimate]].
For its signed polynomial P_q=P_(2,q), the local input is equivalently

```text
min_(h in {2,3}) [P_(3^h)(1)-3^h P_(3^h)(0)]_+/3^(2h) <= A J.
```

The choice of h is made for the whole sum at a given J,m. Separate
choices on different word families cannot be combined without proof.
An allowance A B is not A J: B grows geometrically in J.

## Finite evidence and exact limitation

For the canonical labels 12,18,27,40,60,91, complete canonical past
prefixes give 852 nonempty distinct-band prefix-pair cells at ell=0..11.
Every q=27 prefix-pair test passes, while 23 q=9 tests fail. Both
allowed blocks contract the full signed six-label sum at each tested
ell. These are finite statements, not a uniform allowance. The
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/cross_scale_counts/selected_zero/band_selection/complete_prefix/finite_tests|complete-prefix tests preserve the frozen-current failures, signed determinant corrections and coarse-word counterexample]].

In eleven comparison label families through band 60, all 82 nonempty
cells across 48 prefixes pass both permitted no-toll block tests.
Eight one-digit tests fail. These overlapping finite profiles do not
establish a uniform bound. Only the family starting at 12 is in the
statement; the other starts are comparisons.

Automatic death of the smallest active band and one-exceptional-band
decay both fail on original P5 histories. Adjacent carry switches need
not preserve the real interval or selected phase. On two specified
guarded word-multiset families, allowing both terminal depths but only
one current residue still fails both no-toll block tests. Restoring all
legal current-depth residues makes both tests pass. The
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/cross_scale_counts/selected_zero/band_selection/guarded_switches|guarded witnesses give the exact counts and the scope of these repairs]].

## Roadmap

Bound the signed sum across complete history families, retaining both
current and terminal states, cross-family terms and true zero edges.
[[theory/g2_divergence/L4969_p5_complete_prefix_factorization/_index|Canonical ownership and the exact phase factorization]]
provide this partition. The
[[theory/g2_divergence/L4970_p5_shared_past_variance/_index|shared variance identity]]
controls all determinant corrections by one budget per band, and gives
an alternative weighted-path bound whose future mixed coefficients and
marginal defect still need arithmetic estimates.
A separate positive allowance for every family could be exponential;
it does not prove the linear allowance stated here. The weaker
weighted path error o(J^2) would suffice without this local claim.
The full-history equation and late-scale zero contribution are stated in
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/cross_scale_counts/selected_zero/band_selection/_index|the end-to-end construction]].
The fixed-source unrestricted-H2 connection remains a separate gap.

**How to check the finite scope.** Run the
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/cross_scale_counts/selected_zero/band_selection/evidence/_index|complete CRT, literal matching and guarded permutation evidence]].
