# post_floor_residual — independent audit harness

This harness uses only the Python standard library. Every exact calculation is
an `int` or `fractions.Fraction`; it uses no floating point, numeric tolerance,
or capped bracket routine.

From the repository root, run the bounded normal pass:

```sh
python3 .fractal/main.collatz.g2p.verify_g2p_pool4/harness/residual/independent_residual.py \
  --frozen-root .fractal/main.collatz.g2p.verify_g2p_pool4/tmp/frozen \
  --max-word-length 11 \
  --representatives 3 \
  --max-block-power 10 \
  --max-scale 64 \
  --max-width 64 \
  --mutation none
```

## Structural disjointness

The author's `mantissa_clock.py` starts from odd seeds and advances each actual
orbit by the shortcut map, retaining consecutive bounded-depth cells. The
author's ghost leg scans times upward and guesses the boundary with
`math.log2`, then checks two neighboring integer inequalities.

This harness instead starts from every parity word through the stated bound,
solves its unique residue cylinder modulo `2^N`, and evaluates all states from
the closed affine formula

```text
2^j x_j = 3^(number of odd bits before j) x_0 + b_j.
```

It never calls or implements a forward `T` iterator. It searches each ghost
boundary from the exact upper bound `2W` downward, using integer comparisons
only. The equivalence and PACKAGE legs enumerate Boolean models rather than
orbits. The instrument attack constructs exact sequence and scale-count
countermodels, an algorithmic primitive absent from all author legs. Thus the
routes do not share a forward-step, floating-boundary, or sampled-seed bug
class.

## What the countermodels prove

1. Pointwise domination `0 <= c_j <= K a_j` supplies only
   `sum(c_j)=infinity => sum(a_j)=infinity`, not equivalence. Take
   `a_j=1/j`, `c_j=1/j^2`: the first series diverges by dyadic blocks, the
   second telescopes below `2`, while `c_j <= a_j`.
2. Pointwise domination is not necessary for equal total mass. For
   `a_j=2^-j`, move each block's mass to its right endpoint. Then
   `sum c_j = sum a_j` block by block, while at the endpoint of a block of
   length `L`, `c_j/a_j=2^L-1`, unbounded.
3. Nonsummable reciprocal mass does not require scale occupancy comparable to
   `2^j` infinitely often. With
   `n_j=ceil(2^j/j)` values in `[2^j,2^(j+1))`, the mass is at least
   `n_j/2^(j+1) >= 1/(2j)`, but
   `n_j/2^j <= 1/j+2^-j -> 0`. From `j>=3`, this fits within the shell's
   inventory of distinct odd integers.
4. At width `W=0`, the all-one ghost tame set over `N>=1` is empty because
   `3^N>2^N`. It therefore has no last element. The displayed formula becomes
   correct at the boundary only after replacing `max(T_W)` by
   `max(T_W union {0})`, or after restricting to `W>=1`.

The word-first finite run corroborates the two-sided mantissa bound but does
not prove it universally. The report gives its direct algebraic proof.

## Teeth

Each input below changes one premise or erases one witness and must exit
nonzero:

- `--mutation drop_nt_ground`: remove the L325(e) implication from the
  PF-H2-minus Boolean reduction.
- `--mutation drop_bound_factors`: drop both `2^(V+1)` factors.
- `--mutation erase_regrouping`: replace the block-regrouped instrument by the
  pointwise original.
- `--mutation erase_sparse_occupancy`: replace `ceil(2^j/j)` by `2^j`.
- `--mutation erase_ghost_boundary`: omit width zero.
- `--mutation package_unconditional`: pretend the with-PACKAGE exclusion
  implies L528 without `Div and H2 => PACKAGE`.
- Changing the frozen lead card byte fails the SHA-256 binding leg.

The normal command with only the final `--mutation` value changed exercises
each programmatic tooth.
