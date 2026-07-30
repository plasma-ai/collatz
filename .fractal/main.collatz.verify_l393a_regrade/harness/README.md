# L393 repaired-statement reproduction harness

`verify_l393_repaired.py` checks the repaired pinned L393(a)+(b) artifact by two
routes distinct from both frozen evidence programs:

- canonical ROBDD reduction of the partition and factorization formulas, rather
  than a 16-mask truth-table loop;
- additive affine-composition identities and denominator-cleared integer
  inequalities on a verifier-owned SHA-256 seed stream, rather than the
  multiplicative \(P_p\) recurrence, repository orbit helper, or rational
  logarithm enclosure.

From the repository root, run:

```sh
.fractal/main.collatz.verify_l393a_regrade/tmp/venv/bin/python \
  .fractal/main.collatz.verify_l393a_regrade/harness/verify_l393_repaired.py \
  --root . \
  --pin 363fde285d4b853069cfe1c820ea5d7b50278498 \
  --seed-state 39320260730 --seed-count 80 --seed-max 1000001 \
  --odd-cap 96 --t-step-cap 4096 --w-max 12 --max-bits 4096
```

The program prints the exact mutation inputs that make each leg fail.
