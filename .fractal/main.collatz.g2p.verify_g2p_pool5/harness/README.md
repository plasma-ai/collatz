# Verification harness

These are independent, bounded, exact-arithmetic attacks on the frozen bytes at
commit `8ee55f1541b24c237907c71b685b8a01ad9d845a`.  All scripts use Python
arbitrary-precision integers and `fractions.Fraction` only; none uses a
floating-point operation or a third-party dependency.

Rerun from the worktree root:

```sh
timeout 120s python3 \
  .fractal/main.collatz.g2p.verify_g2p_pool5/harness/lot1_digit_reverse.py \
  --alphabet-max 3 --hops 4

timeout 120s python3 \
  .fractal/main.collatz.g2p.verify_g2p_pool5/harness/lot2_backward_weld.py \
  --max-modulus 63 --digits 6

timeout 120s python3 \
  .fractal/main.collatz.g2p.verify_g2p_pool5/harness/lot3_interface_identity.py \
  --hops 9

timeout 120s python3 \
  .fractal/main.collatz.g2p.verify_g2p_pool5/harness/lot4_parity_certificate.py \
  --hops 10 --endpoint-lifts 4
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
- **Lot 3.** The author routes use the forward carry recurrence and built-in
  modular inversion, then silently choose the minimal admissible `L_N`.  The
  verifier enumerates depth words terminal-first, forms the carry from the
  closed telescope, and solves the cylinder congruence one binary digit at a
  time.  `F_best+1` and the wrong-sign cylinder are failing mutations.  The
  statement attack uses an unmutated input: both `L_best` and `L_best+H_N`
  satisfy the frozen anchored lower bound, but the associated `F_N` values
  differ by `H_N`, disproving the written “up to one bit” identity unless
  `L_N` is explicitly defined to be minimal (or the theorem is existentially
  quantified).
- **Lot 4.** The author routes construct carries forward and use a built-in
  inverse.  The verifier enumerates the word backwards, forms the carry by a
  closed sum, computes `b_N` by repeated modular halving, and generates
  realizers backwards from endpoint lifts `m_N=b_N+kP_N`.  Flipping the
  even-parity trigger to odd fails on the realized `m_0=m_N=1` control, while
  strengthening the certificate from `2^H` to `2^(H+1)` fails on an explicitly
  printed even-`b_N` endpoint lift.
