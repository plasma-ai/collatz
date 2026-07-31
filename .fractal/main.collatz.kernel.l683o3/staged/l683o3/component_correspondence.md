89.1

# Full-component statement correspondence

Outcome status in this ATTACK seat: **candidate proof awaiting adversarial
audit**. No tier is asserted.

## Fixed target and final composition

`GT6CensusAssembly.lean` imports
`L683QualitativeTarget.lean` at the custody-pinned digest rather than restating
its target. Consequently:

- `Collatz.GT6Census` is exactly the seed definition, with existential
  \(C\ge0\), \(0\le r<1\), and \(J\), universally quantified over every
  synchronized-collision-free set and every finite subset of a dyadic block.
- `o3d_gt6Census : GT6Census` is a proof of that exact target.
- `o3d_garciaTalFloor : GarciaTalFloor` is literally
  `garciaTalFloor_of_gt6Census o3d_gt6Census`, using the seed's
  parent-verified reduction.

The fresh build log prints only
`[propext, Classical.choice, Quot.sound]` for both declarations:
`tmp/attack/fresh_driver/GT6CensusAssembly.log`.

## O3.d: Fundamental Lemma 3

`O3dFundamental.lean` carries the following paper correspondence.

| Frozen source | Lean declaration | Correspondence |
|---|---|---|
| Lemma 1, lines 108–122 | `o3d_collatzT_iterate_add_mul_two_pow` | At \((m,d)=(3,2)\), \(T^N(n+t2^N)=T^N(n)+t3^{q(n,N)}\). |
| Lemma 2, lines 123–129 | `o3d_collatzT_collision_transport` | Equal images at the fixed \(N\), plus equal parity counts, transport under the same \(2^N\)-translation. |
| Lemma 3, lines 159–161 | `o3d_exists_anchor`, `o3d_interval_residual_dichotomy` | Covers the length-\(k\) window by the two adjacent translations. |
| Lemma 3, lines 162–166 | `o3d_two_colour_pigeonhole`, `o3d_exists_large_translated_residual` | First pigeonhole; the residual finset retains its witness in the original window. |
| Lemma 3, lines 169–172 | `o3d_range_pigeonhole`, `o3d_exists_large_oddSteps_fiber` | Second pigeonhole into one of the \(N+1\) parity-count fibres. |
| Lemma 3, lines 173–178 | `o3d_fundamentalLemma3`, `_synchronized` | Applies the fixed-time image collision core and transports it back to two distinct members of the original window. |

Two repairs are explicit:

1. the anchor is \((x-1)/2^N\) and may be zero, repairing the source's false
   requirement \(z_1\in\mathbb N^*\) when \(x\le2^N\);
2. the residual set is formed from the original window, not from arbitrary
   \(q\in A\), repairing the source's lines 163–177, which as printed recover
   membership in \(A\) but not membership in the stated window.

The synchronized checkpoint is **YES**: the same `N` occurs in the conclusion.
The exact source-line audit is `tmp/attack/o3d_obligation_map.md`.

## Affine carry and parity/residue component

The staged `L683AffineCarry.lean` was custody-verified. The new module contains
and consumes a deterministic refinement:

\[
2^N T^N(n)=3^{q(n,N)}n+c(n,N),
\qquad c(n,N)+2^N\le3^N,
\]

in `o3d_two_pow_mul_iterate_eq` and
`o3d_carry_add_two_pow_le_three_pow`. Its existential weakening is the staged
AffineCarry statement. Determinism of \(c(n,N)\) is needed to prove
`o3d_sameParity_modEq`, which yields the full bijection

\[
[1,2^N]\;\longleftrightarrow\;\mathcal P(\{0,\ldots,N-1\})
\]

in `o3d_oddPositions_bijOn_Icc`. Thus the staged component is subsumed rather
than assumed as an unused import.

The **sign-site** is the odd recurrence
\(c_{N+1}=3c_N+2^N\): the shortcut map's \(+1\) becomes the added \(2^N\)
after clearing the denominator. The same sign enters the translation identity
as the factor \(3\) on odd steps. Every subsequent census estimate uses this
carry bound; the route is not sign-blind.

## Direct collision census

The assembly takes a shorter route than the paper's intermediate drop
function \(g(k)\).

1. High-count starts
   \(H_N=\{1\le n\le2^N:11N\le20q(n,N)\}\) inject into high-weight binary
   parity words. Hence
   \[
   |H_N|\le\sum_{20q\ge11N}\binom Nq
       \le2^N e^{-N/200}.
   \]
   The first inequality is
   `o3d_card_highParityStarts_le`; the second is the custody-verified staged
   `binomial_upper_tail_le`.
2. If \(20q(n,N)<11N\), the affine/carry identity and exact block
   certificates \(3^5<2^8\), \(3^{11}<2^{18}\) give
   \[
   T^N(n)\le 2^{18\lfloor N/20\rfloor+17}
   \quad(1\le n\le2^N).
   \]
   This is `o3d_iterate_le_of_low_count`.
3. Therefore any subset of \([1,2^N]\) larger than
   \[
   Q_N=|H_N|+2^{18\lfloor N/20\rfloor+17}+1
   \]
   contains two distinct points with the same image under the same \(T^N\).
   This is `o3d_collisionCore_two_pow`.
4. Fundamental Lemma 3 gives, for every synchronized-collision-free dyadic
   block subset \(F\),
   \[
   |F|\le2(N+1)Q_N.
   \]
   This is `o3d_dyadic_card_le`.
5. The exact rational certificate
   \(2^{18}\le(19/10)^{20}\) gives
   \[
   2^{18\lfloor N/20\rfloor+17}+1
     \le2^{18}\,2^N(19/20)^N.
   \]
   Taking square roots of the two ratios and absorbing \(N+1\) with
   `linGeom_le_tsum` supplies existential \(C\) and
   \[
   r=\max\!\left(e^{-1/400},\sqrt{19/20}\right)<1.
   \]
   This is `o3d_collisionThreshold_scaled_le`.

No real-power rounding seam remains, and the proof actually permits `J=0`.

## Dependency and reproducibility

- `O3dFundamental.lean` imports only `Collatz.Core` and Mathlib.
- `L683CensusCore.lean` imports only Mathlib.
- `L683QualitativeTarget.lean` is the pinned plain-namespace reduction over
  `Collatz.Core` and Mathlib.
- The source scan found no `sorry`, `native_decide`, `Collatz.L<m>`, custom
  axiom, `unsafe`, or `admit` token.
- Fresh reproduction:

  ```sh
  .fractal/main.collatz.kernel.l683o3/tmp/attack/recheck.sh /tmp/l683o3-check
  ```

  The driver takes its output destination as its argument and writes every
  custody, compiler, axiom, and source-fence log there.
- The scratch clone also passed `lake build` and
  `lake exe audit --check`; logs are `tmp/attack/lake_build_log.txt` and
  `tmp/attack/audit_check_log.txt`.
- As refutation-oriented redundancy,
  `tmp/attack/audit_direct_census.py` exhaustively checked depths \(0\) through
  \(20\) (starts \(1,\ldots,2^N\)) with exact integers: parity-word
  bijectivity, affine/carry identities, three nonzero translations, the
  low-image bound, the binomial count, and the direct collision threshold.
  It passed; artifact: `tmp/attack/audit_direct_census.json`. Re-run with

  ```sh
  .fractal/main.collatz.kernel.l683o3/tmp/audit_venv/bin/python \
    .fractal/main.collatz.kernel.l683o3/tmp/attack/audit_direct_census.py \
    /tmp/l683o3-finite-audit.json 20
  ```

  This is labeled computational evidence and cannot establish the universal
  theorem; the Lean terms do that work.
