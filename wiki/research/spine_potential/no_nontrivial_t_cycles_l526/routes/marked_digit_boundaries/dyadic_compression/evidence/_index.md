---
name: research/spine_potential/no_nontrivial_t_cycles_l526/routes/marked_digit_boundaries/dyadic_compression/evidence
desc: |
  Exact rational checks of normalized carries, full-conductor recovery,
  a falsely shortened primitive quotient, and an unbounded-denominator
  family. These are controls for a failed descent, not cycle exclusions.
tags: []
sources: []
created: 2026-10-20T15:53:03Z
updated: 2026-10-20T16:06:08Z
---

# research/spine_potential/no_nontrivial_t_cycles_l526/routes/marked_digit_boundaries/dyadic_compression/evidence

[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/marked_digit_boundaries/dyadic_compression/_index|..]]

[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/marked_digit_boundaries/dyadic_compression/evidence/main.py|main.py]]: ...

***

From the repository root, run

```sh
uv run --no-sync python wiki/research/spine_potential/no_nontrivial_t_cycles_l526/routes/marked_digit_boundaries/dyadic_compression/evidence/main.py
```

The default is the full deterministic check, taking a few seconds.
It uses Python exact integers and fractions and the repository's
shared `Checker`. It also runs under `python -O`. No download,
private input, optimizer, cached result, or retained search output
is required.

The bounded domain consists of all primitive words of lengths one
through eight over exponents one through four with positive
conductor and every rational row at least one. Each is cut at its
least row and checked at width one and at its maximal least-row
width, counting a coincident width once. There are 3948 quotient
instances, with cyclic rotations not deduplicated. The checks cover
the local signed-carry equation, exponent range and sum, quotient
closure, original numerator recovery, and exact denominator retention.
This enumeration is an algebraic control, not a search certificate
excluding large cycles.

The exact word \((1,1,1,2,1,4)\) retains the false period deletion
and denominator 59. Removing its remainder term or changing one
carry must break the relevant recovery or closure identity.
The family \((1,2,\ldots,2)\) is checked for \(8\le K\le256\),
including its closed formulas, one-bit quotient, primitivity and
denominator. Sixty-three actual integer steps test negative
normalized carries. The path \(23\to35\to53\to5\) tests false
endpoint closure, and the trivial cycle tests zero remainder.

The
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/marked_digit_boundaries/dyadic_compression/_index|owning
page]] proves the identities and all-\(K\) family algebra, including
the quadratic determinant lower bound. Finite tests do not establish
those universal statements. The nonintegral controls are not
elements of the surviving integral domain. No unrestricted
cycle exclusion or independent verification is claimed.
