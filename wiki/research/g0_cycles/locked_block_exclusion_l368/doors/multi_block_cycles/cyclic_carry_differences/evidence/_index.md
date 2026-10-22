---
name: research/g0_cycles/locked_block_exclusion_l368/doors/multi_block_cycles/cyclic_carry_differences/evidence
desc: |
  Deterministic exact checks of complete cyclic differences, their
  whole-gcd and recovery formulas, first-return domains, and the
  retained support, height, signed-mass and nonsmooth-coefficient controls.
tags: []
sources: []
created: 2026-10-20T11:37:31Z
updated: 2026-10-20T11:37:31Z
---

# research/g0_cycles/locked_block_exclusion_l368/doors/multi_block_cycles/cyclic_carry_differences/evidence

[[research/g0_cycles/locked_block_exclusion_l368/doors/multi_block_cycles/cyclic_carry_differences/_index|..]]

[[research/g0_cycles/locked_block_exclusion_l368/doors/multi_block_cycles/cyclic_carry_differences/evidence/main.py|main.py]]: ...

***

Run from the repository root:

```sh
uv run --no-sync python wiki/research/g0_cycles/locked_block_exclusion_l368/doors/multi_block_cycles/cyclic_carry_differences/evidence/main.py
```

The same full domain runs with `--quick`. Expected runtime is a few
seconds. The program uses integer and rational arithmetic, the shared
`Checker`, and otherwise only the Python standard library. It writes
no files and fails through a nonzero exit even under optimized Python.

The small-word domain is every word of length \(2\le K\le6\),
letters in \(\{1,2,3,4\}\), \(A\le2K+2\), and \(\Delta>0\).
It contains 2,350 words and 10,776 nonzero proper-window differences,
with 17,996 maximum-window cuts. It checks each full numerator
against literal composition, positivity, the affine recurrence, and
the exact gcd formula. The 2,046 prime-length differences also check
every nonzero shift of the new support.

All named witnesses are defined in `main.py`, with their mathematical
specifications on the owning pages:

- The integer first returns from 23, 25 and 27 at \(M=4\), their
  exact cylinders, and 11's earlier return.
- The two distinct source and image rank sets \(\{11,89\}\) and
  \(\{17,67\}\), preventing a transitive rank permutation from
  being mistaken for set closure.
- The fixed-carry height-transfer family at \(N=4,8,16,32,64\).
- The gcd enlargement, failed recovery, and signed mass increase
  from \(e=(1,1,3)\).
- The two prime-length families at \(p=307,1009\), including their
  literal circuit counts, corridor, and the second family's height
  growth.
- The zero-arrow compression and pairwise coprime carry coefficients
  from primes \(5,7,11,13,17,19,23\).

The checks do not assert integer realization of the ambient word
families. They prove no universal bound by sampling, verify no
external source theorem, and confer no independent tier. The
infinite-family and support arguments are on the owning pages.
