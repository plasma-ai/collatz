---
name: research/spine_potential/g2_prime_top_density_kill_l528/leads/post_floor_residual/fixed_endpoint_defect_transfer/evidence
desc: |
  Exact finite source slices, endpoint and path factors, guarded
  synchronized ancestors, and rigorous remainder enclosures on actual
  finite and formal controls. No strict renewal or infinite positive
  residual source is certified.
tags: []
sources: []
created: 2026-10-21T16:42:28Z
updated: 2026-10-21T16:42:28Z
---

# research/spine_potential/g2_prime_top_density_kill_l528/leads/post_floor_residual/fixed_endpoint_defect_transfer/evidence

[[research/spine_potential/g2_prime_top_density_kill_l528/leads/post_floor_residual/fixed_endpoint_defect_transfer/_index|..]]

[[research/spine_potential/g2_prime_top_density_kill_l528/leads/post_floor_residual/fixed_endpoint_defect_transfer/evidence/main.py|main.py]]: ...

***

The entry point checks the finite identities used by the
[transfer account](../_index.md). It uses `tools.Checker`, integers
and rational arithmetic, with a nonzero exit on a failed obligation,
including under `python -O`. It reads no cached outputs or private files
and makes no network requests. All inputs are the explicit seeds, words,
depth rule and cutoffs in `main.py`; no external witness asset is needed.

From the repository root, run:

```sh
uv run --no-sync python wiki/research/spine_potential/g2_prime_top_density_kill_l528/leads/post_floor_residual/fixed_endpoint_defect_transfer/evidence/main.py --quiet
```

The expected runtime is a few seconds. This is the full finite domain;
there is no reduced mode. The infinite reserve and the absence of a
derived strict price are analytic arguments on the owning pages, not
conclusions from passing samples.

## Finite source and inverse controls

- The seeds `3,7,13,27`, lengths `2,...,8`, their actual counts
  `0<K<A`, and every `1<=m<=K` give 76 fixed-count slice cells.
  Every word in each cell and every canonical suffix cut is included.
  Direct endpoint equality is compared with the cut identity, retaining
  the original prefix coefficient, literal ternary residue and source
  indicator. Binomial boundary fibers are included.
- Every accepted suffix is replayed as a positive integer trajectory.
  Its even endpoint is completed to an odd root, and its complete
  odd-block weight at the auxiliary `p=5/8` is compared with the
  original suffix weight. Cases with a nontrivial completion factor
  detect its omission. A source mark is divided by its actual event
  mass; dropping that normalization is a separate negative control.
- The first six odd steps of `27` are compared with the explicit
  guarded synchronized ancestors obtained by trailing additions of
  `2,6,18,54,162,486` ordinary even steps. Their source-normalized
  masses are checked exactly at `p=5/8` and `p=3/4`.
  The latter equals the quadratic Green weight `Q_2`; it is used only
  in the independent path identity, outside the subcritical L908
  statement. These are six constructed paths, not a census or a
  calculation of the complete infinite Green function.
- An unequal-count pair from the actual odd orbit of `27` tests the
  count-offset factor at `s=3`, `p=7/8`, `Lambda=7/9`.
  These rational parameters test the general algebra only. They are
  outside the supplied subcritical theorem and avoid the coincidence
  `Lambda=1` that would conceal a missing factor at `s=2`.

The ancestor checks certify first **synchronized** coalescence. They do
not claim first coalescence among all odd-count shifts. The code compares
the common-tail weights and the finite bound
`theta*b < 2^(E_j)u_j/3^j`; existence of an infinite completion is not
asserted for this finite control.

## Real remainders on an actual finite trajectory

The first 20 shortcut steps from `27` have word
`11011111010110111011` and endpoint `395`. Two distinct remainder
experiments are retained.

First, the remainder is exactly the finite sum ending at time 20,
with terminal value zero. This is unconditional finite-orbit arithmetic,
not the real completion of the infinite trajectory. Second, append the
**formal** periodic word `1110` after time 20. Its terminal remainder
is exactly `19/11`. Truncating this formal continuation after `R`
periods leaves exactly

\[
 \frac{19}{11}\left(\frac{16}{27}\right)^R
 \tag{1}
\]

of the terminal real remainder. The checker uses `R=64` and propagates
both interval endpoints backwards by
`e_i=(2e_(i+1)+w_i)/3^w_i`. The resulting enclosure fixes every
displayed floor. The defects are

```text
2, 1, -1, 0, 2, 1, 0, -1, -1, 1, -1, 2, -1, 0, 0, 2, -1, 0, 0, 0
```

Every contiguous window in this 20-step prefix is checked against the
ordinary and rounded carry identities. The terminal floor is one and
fails the original prefix's full ternary conductor at the rounded
endpoint. This is a support counterexample for that proposed finite
coupling. The real orbit of `27` reaches one; the checker confirms a
hit within 100 shortcut steps. It supplies no Div+F orbit, and (1)
is expressly not an upper bound on its actual infinite remainder.

## Formal controls and their exact scope

For `110`, the real remainder cycle is `5,7,10`, and every rounded
defect is zero. For `1110`, it is `19/11,23/11,29/11,38/11`,
with defects `2,-1,1,-1`. Both densities are above `log_3(2)`.
For one through eight repetitions the checker constructs the least
positive binary-cylinder realizer of that finite prefix and checks its
literal path. These changing finite sources are not one infinite
positive source.

It also computes the canonical ternary endpoint representative. For
a period with negative rational fixed point `-a/b`, that representative
at `j` periods satisfies

\[
 q_j\ge\frac{3^{jO}-a}{b},\qquad
 \frac{2^{jN}q_j}{3^{jO}}\ge\frac{2^{jN}}{2b}
 \quad\text{when }3^{jO}\ge2a.
 \tag{2}
\]

Indeed `bq_j+a` is a positive multiple of `3^(jO)`. Thus these
formal controls do not possess the bounded original-source completion
needed by the transfer. They reject word-only extensions of the tested
comparison, never the positive-source target. The `110` finite
realizers also satisfy `2^(jN) | n+5`, displaying exactly the finite
binary reserve that permits a zero-defect prefix.

For the quadratic control, concatenate blocks `1^(d_j)0`. Choose
`d_j=2` for `j<74`; subsequently choose two if
`A_(r_j)<(j+2)^2`, and one otherwise. Here `r_j` is the start of
block `j`. The multiplier is `9/8` or `3/4`, respectively.
The exact initial comparison and induction give

\[
 \frac{(j+2)^2}{2}<A_{r_j}<2(j+2)^2\qquad(j\ge74).
 \tag{3}
\]

For the lower bound after a depth-two block use
`(9/16)(j+2)^2>(1/2)(j+3)^2`; after a depth-one block use
`(3/4)(j+2)^2>(1/2)(j+3)^2`. The greedy choice gives the
needed respective premises. The upper bounds are immediate from the
same two multipliers. These inequalities hold for all `j>=74`, so
the finite check of the first 1024 blocks is corroboration, not the
infinite band proof.

The block contribution to the normalized tail is
`b(d_j)/A_(r_j)`, with `b(d)=1-(2/3)^d` between `1/3` and
`5/9`. Integral comparison of `sum_(i>=J)(i+2)^(-2)` with
`1/(J+2)` and `1/(J+1)` gives

\[
 \frac1{6(J+2)}\le
 \sum_{i\ge J}\frac{b(d_i)}{A_{r_i}}
 \le\frac{10}{9(J+1)},\qquad
 \frac{J+2}{12}\le e_{r_J}
 \le\frac{20(J+2)^2}{9(J+1)}.
 \tag{4}
\]

The checker takes `J=1024` and propagates the latter enclosure
backwards. It fixes the first 20 defects, all zero, and encloses the
block-74 remainder between 42 and 54; it does not assign its exact
floor. It also checks actual endpoint residues and all geometric
completion factors for finite CRT realizers at block ends 74, 128 and
256. Again the source is allowed to change between these **controls**,
never in the target argument.

Every last-one position is a full pd point of depth one: its next depth
is zero and, at distance at least two, all future depths are at most
two, so `3d_(k+s)<=6<=3+2s`. This proves formal H2 for the whole
future, not just the checked prefixes. The band proves NT and summable
reciprocal clock. During an odd run, `(3e-1)/2>=e` for `e>=1`,
so (4) also proves unbounded rounding storage at those formal pd
positions. None of these facts asserts positive integer realizability.

## Standing and exclusions

These controls are author evidence. No independent tier is conferred.
The infinite source reserve follows from summing over distinct actual
positive ancestors and the finite completion, not from any finite list.
The checks supply no positive debit per certificate, no common-source
realizer for the formal controls, and no strict inverse estimate.
