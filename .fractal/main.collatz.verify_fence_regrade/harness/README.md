# Repair-regrade verifier harness

Both keeper legs use only the Python standard library and import no author
evidence module. Run them from the repository root with Python 3.11 or newer.

## Lot 1 — schedule space

```sh
python3 .fractal/main.collatz.verify_fence_regrade/harness/lot1/disjoint_schedule_space.py
python3 .fractal/main.collatz.verify_fence_regrade/harness/lot1/disjoint_schedule_space.py --mutate-head
```

The first command must print `OVERALL=PASS` and return 0. It uses exact integer
power comparisons, exhausts all 126 nondecreasing five-depth prefixes in
`{21,...,25}`, reverse-parses the constructed words, and enumerates their
factor sets. This differs from the author's five logarithmic parameter rays.
The named failing input `--mutate-head` flips the first bit; it must print
`OVERALL=FAIL` and return nonzero because reverse recovery no longer matches.

## Lot 2 — exact LP and suffix automaton

```sh
python3 .fractal/main.collatz.verify_fence_regrade/harness/lot2/disjoint_lp_and_automaton.py
python3 .fractal/main.collatz.verify_fence_regrade/harness/lot2/disjoint_lp_and_automaton.py --drop-hereditary
```

The first command must print `OVERALL=PASS` and return 0. It enumerates LP
vertices over `fractions.Fraction`, counts factors with a suffix automaton, and
checks the extremal recurrence by exact integers. This is disjoint from the
author's discretized DP and direct substring-set route. The named failing
input `--drop-hereditary` removes `m_u >= (5/2)u`; it must print Case B minimum
`3/4`, `OVERALL=FAIL`, and return nonzero.
