# Verification harness

These are independent, bounded, exact-arithmetic attacks on the frozen bytes at
commit `8ee55f1541b24c237907c71b685b8a01ad9d845a`.  Both scripts use Python
arbitrary-precision integers and `fractions.Fraction` only; neither uses a
floating-point operation or a third-party dependency.

Rerun from the worktree root:

```sh
timeout 120s python3 \
  .fractal/main.collatz.g2p.verify_g2p_pool5/harness/lot1_digit_reverse.py \
  --alphabet-max 3 --hops 4

timeout 120s python3 \
  .fractal/main.collatz.g2p.verify_g2p_pool5/harness/lot2_backward_weld.py \
  --max-modulus 63 --digits 6
```

## Structural disjointness and failing inputs

- **Lot 1.** The author routes use the forward carry recurrence followed by
  rational-numerator valuations or modular inversion.  The verifier instead
  unrolls the telescope, enumerates coordinates terminal-first, and extracts
  binary digits by schoolbook one-bit lifting.  An extra-divisibility mutation
  fails at every cut because the returned tail residue is `2**H`, not zero
  modulo `2**(H+1)`; dropping the cutoff bit fails because the finite and
  infinite residues differ by `2**H`.
- **Lot 2.** The author routes iterate `s_0=C` forward or scan canonical residue
  orbits.  The verifier chooses a terminal state and digit string and generates
  the entire lift backwards.  Wrong-sign digits and parity-changing early
  reductions are counted as failing inputs.  The script also preserves the
  literal-domain counterexample `P=3, C=-2, i=0, ell=1`: the section's written
  hypotheses and its parenthetical `s_i<P` hold, but `s_1=-1` is not the least
  residue `[C 2^{-1}]_3=2`.  Adding `C>0` (equivalently, writing the canonical
  strip as `0<s_i<P` in this context) removes this counterexample.

