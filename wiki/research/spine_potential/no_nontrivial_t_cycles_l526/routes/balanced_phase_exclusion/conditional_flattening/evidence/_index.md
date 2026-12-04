---
name: research/spine_potential/no_nontrivial_t_cycles_l526/routes/balanced_phase_exclusion/conditional_flattening/evidence
desc: |
  Exact finite controls for central rotation coverage, conditional coarse
  norms, joint address covariance, rounding and complete exceptional-mass
  accounting, folded signed kernels and a rotation-band filter. Named
  false closures and delayed parity cancellation retain their binary words.
  Fixed-sum laws and affine renewal operators are checked with exact
  integers and Gaussian rationals, including their signed count interface.
tags: []
sources: []
created: 2026-10-20T23:19:32Z
updated: 2026-12-04T04:00:12Z
---

# research/spine_potential/no_nontrivial_t_cycles_l526/routes/balanced_phase_exclusion/conditional_flattening/evidence

[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/balanced_phase_exclusion/conditional_flattening/_index|..]]

[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/balanced_phase_exclusion/conditional_flattening/evidence/main.py|main.py]]: ...

***

From the repository root, run

```sh
uv run --no-sync python wiki/research/spine_potential/no_nontrivial_t_cycles_l526/routes/balanced_phase_exclusion/conditional_flattening/evidence/main.py
```

Default and `--quick` have identical coverage. The driver uses integer
and `Fraction` arithmetic, the Python standard library and repository
`tools.Checker`. It reads `assets/witnesses.json` relative to its own
path, writes no files, and retains all checks under `python -O`.
Expected runtime is a few minutes. Failed obligations return a
nonzero exit.

The finite domains are:

- Every even binary word cell through length 12 for the central
  rotation cover, exact hypergeometric weight and normalized closing
  count inequality, including shorter orbits of repeated words.
- Every valid balanced fiber through length 10 for prefix reconstruction,
  the conditional suffix law, the full joint-table covariance identity
  and both directions of the quotient-rounding norm comparison.
- The prescribed `(6,3)` cell at original normalization 256 and windows
  8 and 16. All four fibers, their weights, both closing carries and
  the wrong separately rounded law are checked explicitly.
- The folded central `(6,3)` factors, padded to the circle of length
  256 at width 8. Both pullback grids are checked at meshes
  `256,128,64,32,16,8`, for all nine translation pairs with source
  coordinates in `{0,3,7} x {0,5,11}`. This checks integer reflection's
  `+1`, regular-tree incidence where the finite trees are regular,
  the sharp terminal width loss, and the two located convolution bins.
  A negative control distinguishes reduction at 37 from padding at 256.
  Median-mass bin extraction on all four fibers at widths `1,2,8`
  checks exact rectangular coverage, singleton retention and the complete
  layer mass recurrence. It does not simulate the inverse theorem's
  choice of regular sets or prove the open aggregate incidence estimate.
- The first entropy-thin fiber `(24,14,j=3)` with 2640 pairs, and its
  support, dilation and conductor inequalities for `1<=n<=64`.
- Both literal central and offset crossing products at `(A,K)` equal
  to `(6,3)`, `(12,7)`, `(16,9)`, `(20,12)`, `(22,13)` and
  `(24,14)`. The widths are 2 and `2^floor(log_2 A)`; the
  padded circle is `2^(A+1)`. Each product is checked on its full
  left factor, the words sharing the first left word's first two
  bits, and that singleton word, always with the full right factor.
  Exact enumeration checks the integer lift, coarse and refined row
  capacities, square norms, both literal closing addresses and
  signed kernels with Gaussian-integer input weights. The small
  cells test the general counting argument, not the `A>=1024`
  exponential specialization or the source's large-scale theorem.
- The polynomial absorption inequality at every even
  `1024<=A<=4096`, and exact integer powers of the relative norm
  bound at `A=1024,2048,4096`, `K=floor(3A/5)`.
- Every positive-conductor even central product through length 12,
  at widths 2 and 4 whenever `D>5(2w-1)`, for the rotation-band
  filter. Directly recomputed rotated carries test the residual
  transition, grouped divisibility and prefix-barrier condition, exact
  zero event and signed recurrence, retaining
  actual trivial closing words.
- The entire `(24,14,j=7)` central product of 627264 pairs at
  width 16 and padding `2^25`. Exactly one pair lies in the two
  coarse target bins. Its literal words, joint address `(0,16)`,
  six symmetric residuals, survivor counts `(1,1,1,1,1,0)`,
  signed parity masses, boundary escapes and convolution norm are
  checked against the retained fixture. The four false one-half
  survival bounds are negative controls, not an asymptotic refutation.
- The central protected-prefix identities and conditional square norms
  for even `12<=A<=24`, every positive-conductor `K` in the specified
  strip whose half densities lie in `[1/2,2/3]`, and every prefix of
  each length `t<=floor(A/8)`. The further quotient window is
  `2^floor(A/16)`; below 16 this is a boundary identity test.
- The explicit integer inequalities behind L889 and L892 for every
  even `32<=A<=256` in the strip. Half-window entropy uses block
  lengths `1,2,4,8,16,32` when `A>=max(128,8B)`; protected-prefix
  entropy checks every `t` and prefix weight in its stated range.
- Located-overlap upper bounds at the central cells `(6,3)`, `(10,6)`,
  `(12,7)` and `(16,10)`, at windows with exponents `1,floor(a/2),a`
  smaller than `D`. The partitions include both integer endpoints and
  every conductor wrap.
- The retained central `(22,13)` incompatible-address witness, its
  complete product-marginal lattice points and their rational mass,
  and every positive candidate integer `1<=n<=312` for that cell's
  22-step closure. The range follows from the exact carry maximum.
  Its positive first located-overlap increment is checked by both
  direct overlap and the branching covariance formula.
- The retained central `(34,20)` incompatible-address witness, with
  even `K` and equal-weight halves. All length-17 weight-10 right
  carries are checked for the required missing carry. This witness
  certifies a false product-marginal address, not an exhaustive cell
  census or any all-length obstruction.
- The protected-prefix `(40,24)` witness at `t=5,h=2`, the same
  scale as L892. The driver checks the prefix and two literal half-words,
  the exact residual mass `4/15`, and every one of the four integers
  in the relevant coarse column against the complete half carry sets.
  Only residual `E=2` is represented; its product with the other
  marginal invents the target `E=0`. This certifies that one false
  address, not an exhaustive statement about the cell.
- A specified nontrivial two-child rejection rule on every binary
  word through length 12, compared with its full conditional recurrence.
  Constant child states stop exactly; this checks both child errors
  and their intersection term.
- Literal positive-cycle repetitions through eight copies, the negative
  cycle through `-17` and its positive `3x-1` twin through `17`
  at repetition counts `1,2,4,8`, and their balanced centered identities.
  The positive `3x+5` cycle `1,4,2,1` checks that changing the
  affine offset can change the closing divisibility condition. These
  test the consumer's scope fences, not any unproved signed estimate.
- All positive-conductor binary cells with `D>1` and `2<=A<=12`
  for odd anchoring, the total count including repetitions, the exact
  positive exponent tuples, the actual offset modulo `D`, and an
  independent multiplication of the transition-series coefficients.
  The balanced length mixtures retain both singleton boundary blocks.
  Every tuple is also evaluated at starts `0,1,D-1` to check that
  the conditioned maps are translations and that their trace is `Q`.
  The exact collision energy checks the sparse-law norm lower bound.
  Cell `(12,7)` has zero closing count and still has the stated large
  norm. Replacing the conductor by `D+6` changes the linear part,
  a negative control for the conductor-specific translation identity.
- Conditioned Syracuse laws at `(A,K)=(8,5),(12,7),(16,10)`, at
  their source modulus `3^K`, for fine-coset scales `m=1,floor(K/2),K`.
  Full-sum total variation is evaluated exactly, including its zero
  boundary at `m=K` and the support lower bound. These checks
  corroborate the definitions; the infinite counterfamily in the
  source-test page is proved by its integer inequalities.
- The renewal operator at `D=5,13,37,139`, every tilt in
  `{4/7,3/5,5/8,2/3}` and every length phase in `{1,i,-1,-i}`.
  Its infinite geometric series is summed exactly on permutation
  cycles over Gaussian rationals. Explicit mean-zero input vectors
  test the resolvent identity, affine commutator, both dissipation
  inequalities, the dyadic Poincare bound and the two-step contraction.
  A mod-five impulse distinguishes the literal order `CB` from `BC`.
  The all-input and all-modulus assertions use L894's proof, not
  these finite vector tests or a numerical spectral calculation.
- The literal length-18 weight-11 trajectories from 218 and 219,
  their carries, the interval `[3,263]`, and the `(36,22)` deep-strip
  inequalities. This certifies the specified endpoint-order inversion,
  without a no-cycle claim for that cell.

The JSON contains hand-specified inputs derived by exact carry arithmetic
and bounded membership searches. It is a witness fixture, not a success
manifest or a hash-pinned input. The driver reconstructs the carry laws
from binary words, checks the supplied numbers, and checks the absent
carry by complete membership in its finite cell. Removing the rounding
carry or replacing the joint law by independent marginals must change
the declared answers; these are deliberate negative controls.

These checks corroborate author-recorded proofs in L889-L894 and the
local research pages. No finite enumeration proves the all-length
claims; their general proofs are retained beside the claim cards.
No source proof, independent verification tier or signed central
closing estimate is certified by this driver.

`assets/README.md` describes the files in `assets/`.
