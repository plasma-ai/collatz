# L568 disjoint verifier harness

This harness is the verdict-carrying reproduction leg for the frozen L568
commission. It uses only Python standard-library arbitrary-precision integers.
It imports no code from the claim.

Structural disjointness:

- The frozen elementary leg walks the inverse-doubling state recurrence. This
  harness obtains the digits of \(-b/D\) from the modular inverse of \(D\)
  modulo \(2^{2P}\), derives residual states from exact rational long division,
  and reconstructs cyclic runs from those bits.
- The frozen table legs update one state at a time by forward doubling or
  reverse halving. This harness evaluates
  \(a\,2^t\bmod D\) independently at each offset using modular exponentiation;
  no transition state is shared between offsets.

Exact rerun from the worktree root:

```sh
PIN=363fde285d4b853069cfe1c820ea5d7b50278498
ART=.fractal/main.collatz.verify_l568_coset/tmp/verify/frozen
PY=.fractal/main.collatz.verify_l568_coset/tmp/venv_l568_59_1/bin/python
"$PY" .fractal/main.collatz.verify_l568_coset/harness/main.py \
  --artifact "$ART" \
  --max-odd-modulus 255 \
  --window-offset 0 --window-length 200000 \
  --full-period-max-steps 1200000 \
  --output .fractal/main.collatz.verify_l568_coset/tmp/verify/disjoint_results.json
```

The command assumes the report’s pinned `git archive` extraction command has
materialized `ART`. Every leg exits nonzero at its first mismatch and prints
the exact failing input schema.
