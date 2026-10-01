---
name: theory/g2_divergence/L568_coset_minimum_reduction/evidence/verify/disjoint_harness/README
title: L568 disjoint verifier harness
desc: |
  Rerun recipe for the verdict-carrying reproduction leg of the
  re-scoped-statement reviewer pass at pin 363fde28: structural
  disjointness statement and the exact self-contained invocation
  against a fresh git-archive extraction of the pin.
tags: []
sources: []
created: 2026-08-05T00:00:00Z
updated: 2026-09-05T00:54:50Z
---

# L568 disjoint verifier harness

***

This harness is the verdict-carrying reproduction leg for the frozen L568
commission at pin `363fde285d4b853069cfe1c820ea5d7b50278498`. It uses only
Python standard-library arbitrary-precision integers. It imports no code
from the claim.

Structural disjointness:

- The frozen elementary leg walks the inverse-doubling state recurrence. This
  harness obtains the digits of \(-b/D\) from the modular inverse of \(D\)
  modulo \(2^{2P}\), derives residual states from exact rational long division,
  and reconstructs cyclic runs from those bits.
- The frozen table legs update one state at a time by forward doubling or
  reverse halving. This harness evaluates
  \(a\,2^t\bmod D\) independently at each offset using modular exponentiation;
  no transition state is shared between offsets.

Exact rerun from the repository root, against a fresh extraction of the
pinned bytes (any scratch directory works for `ART` and the output path):

```sh
PIN=363fde285d4b853069cfe1c820ea5d7b50278498
ART=$(mktemp -d)
git archive "$PIN" math/g2_divergence/L568_coset_minimum_reduction | tar -x -C "$ART"
python3 collatz/theory/g2_divergence/L568_coset_minimum_reduction/evidence/verify/disjoint_harness/main.py \
  --artifact "$ART" \
  --max-odd-modulus 255 \
  --window-offset 0 --window-length 200000 \
  --full-period-max-steps 1200000 \
  --output "$ART/disjoint_results.json"
```

Expected terminal line: `L568_DISJOINT_REPRODUCTION PASS`. Every leg exits
nonzero at its first mismatch and prints the exact failing input schema; the
built-in `MUTATION_CONTROL` proves the table checks have teeth (a mutated
expectation names its failing cell).
