---
name: theory/g0_cycles/L869_finite_radix_path_reduction/evidence
desc: Exact rational checks of finite-word evaluation, carry guards, integer encodings and the fractional path rank.
tags: []
sources: []
created: 2026-10-21T12:47:08Z
updated: 2026-10-21T12:47:08Z
---

# theory/g0_cycles/L869_finite_radix_path_reduction/evidence

[[theory/g0_cycles/L869_finite_radix_path_reduction/_index|..]]

[[theory/g0_cycles/L869_finite_radix_path_reduction/evidence/main.py|main.py]]: ...

***

Run from the repository root:

```sh
uv run --no-sync python wiki/theory/g0_cycles/L869_finite_radix_path_reduction/evidence/main.py
```

The driver uses exact integers and rational numbers. It checks all
trimmed words of lengths one through seven, including noninteger words,
against the carry identity and terminal guard, comparing the halving
domain with a separate lookup of exact word values. It checks every accepted
halving edge and each append edge against value arithmetic. For
noninteger values it checks the denominator-length rank, including the
climb counters for caps zero through four. The integer grid is
$1\leq n\leq4096$: each encoding is evaluated independently, each odd
append and even halving is compared with the canonical next integer,
and the trivial cycle is retained explicitly.

`--quick` uses word lengths at most four and integers at most 256.
Both modes retain rejection of the nonzero terminal carry on input
`1`: discarding that carry would give an incorrect halving edge. They
also check that every word of length at least six has value greater
than three, as used by the research reduction to a regular vertex set.
Expected runtime is a few seconds. The shared `Checker` keeps every
check active under `python -O`; no cached output is consumed.

The uniform bound and cycle correspondence are proved in the prose
proof. Finite agreement is an author control, not an independent review
or an enumeration of all cycles.
