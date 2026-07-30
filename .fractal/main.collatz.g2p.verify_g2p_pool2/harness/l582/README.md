# L582 independent attack harness

This verifier is structurally disjoint from the frozen author evidence.  The
author enumerates words with `itertools.product`, brute-forces each discrete
logarithm, and advances every completion to \(1\).  This harness instead:

- composes the affine branches to derive the carry;
- enumerates residues modulo \(2^N\) to reconstruct the parity cylinders;
- uses cached baby-step/giant-step tables for discrete logarithms; and
- evaluates the infinite \(0^{E-N}(10)^\infty\) tail by an exact closed-form
  maximum in the \(D3\) score.

All arithmetic is Python integer arithmetic.  The exhaustive fence is stated
on the command line; the universal result still rests on the proof's algebra
and L260(T1), not extrapolation from the finite fence.

From the worktree root, rerun the main leg:

```sh
.fractal/main.collatz.g2p.verify_g2p_pool2/tmp/venv/bin/python \
  .fractal/main.collatz.g2p.verify_g2p_pool2/harness/l582/verify_l582.py \
  --root .fractal/main.collatz.g2p.verify_g2p_pool2/tmp/frozen \
  --max-length 10 \
  --jsonl .fractal/main.collatz.g2p.verify_g2p_pool2/harness/l582/completion_table.jsonl
```

The table contains one deterministic row per nonzero word.  The exact witness
is reconstructed as

\[
  n_E=(2^E-\mathrm{carry})/3^O.
\]

It stores that formula's integer inputs rather than enormous decimal
expansions, plus the independently enumerated residue, endpoint exponent,
finite-prefix \(D3\) values, pd positions, and largest post-cutoff score.

Sensitivity check (must print a carry mismatch and exit nonzero):

```sh
.fractal/main.collatz.g2p.verify_g2p_pool2/tmp/venv/bin/python \
  .fractal/main.collatz.g2p.verify_g2p_pool2/harness/l582/verify_l582.py \
  --root .fractal/main.collatz.g2p.verify_g2p_pool2/tmp/frozen \
  --max-length 6 \
  --negative-control
```
