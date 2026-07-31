# L393(a)+(b), repaired — independent harness

This harness is standard-library-only. Every verdict path uses integers or
`fractions.Fraction`; logarithms are enclosed by the positive Mercator series
for `-log(1-u)` with an explicit geometric tail. A term cap that cannot certify
the requested width raises `BracketCapExhausted` and exits nonzero.

From the repository root, rerun the normal bounded pass:

```sh
python3 .fractal/main.collatz.g2p.verify_g2p_pool4/harness/l393/independent_l393.py \
  --frozen-root .fractal/main.collatz.g2p.verify_g2p_pool4/tmp/frozen \
  --max-depth 6 \
  --max-v 4 \
  --representatives 2 \
  --deep-word-count 64 \
  --deep-depth 40 \
  --word-state 39320260730 \
  --log-sample-cap 128 \
  --log-terms-cap 160 \
  --log-target-denominator 1000000000000000000000000000000 \
  --dip-constant 3 \
  --mutation none
```

## Structural disjointness

The frozen author leg advances four selected seeds with the repository
`syr_step` helper. The adopted leg advances an LCG-selected seed set by raw
one-step `T` iteration and encloses logarithms with an atanh series.

This leg instead begins with exponent words. It solves

```text
3^p x_0 + A_p == 0 (mod 2^e_p)
```

and reconstructs every row from
`2^e_j x_j = 3^j x_0 + A_j`, without a forward orbit iterator. Its cell leg
enumerates subsets as finite sets of typed objects and evaluates predicates by
set filtering, rather than enumerating an integer occupancy mask. Its logarithm
primitive is the positive Mercator series with a geometric tail, not atanh.
Thus a forward-step, bitmask-indexing, or atanh-tail bug is not shared.

## Teeth

Using the normal command above, each of the following single substitutions is a
failing input:

- `--mutation overlap_cell` makes the tame/finite axis hit two cells.
- `--mutation forget_drift` makes FLOOR ignore the drift/infinite cell.
- `--mutation demand_fake_empty` falsely makes clause (b) necessary for the
  factorization; the singleton-A semantic world is the countermodel.
- `--mutation corrupt_affine` corrupts the first reconstructed recurrence.
- `--dip-constant 100` strengthens the dip display beyond a certified sample.
- `--log-terms-cap 1` exhausts the enclosure cap and fails loudly.
- Changing either repaired frozen card/proof byte fails the SHA-256 binding leg.

The finite run is attack evidence, not a proof of the universal theorem. The
universal chain is re-derived in the report from the exact transfer identity,
the inequality `log(1+t) <= t`, and the divergent-orbit distinctness theorem.
