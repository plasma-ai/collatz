---
name: research/g0_cycles/shared_integer_values/moment_closure/evidence
desc: >-
  Exact interval and collision certificates, all-mass moment graphs, literal
  population constructions and bounded all-phase residue comparisons.
tags: []
sources: []
created: 2026-10-26T00:00:00Z
updated: 2026-12-04T04:00:12Z
---

# research/g0_cycles/shared_integer_values/moment_closure/evidence

[[research/g0_cycles/shared_integer_values/moment_closure/_index|..]]

[[research/g0_cycles/shared_integer_values/moment_closure/evidence/main.py|main.py]]: ...

***

This evidence belongs to the
[[research/g0_cycles/shared_integer_values/moment_closure/_index|moment-closure
argument]]. From the repository root run:

```sh
uv run --no-sync python wiki/research/g0_cycles/shared_integer_values/moment_closure/evidence/main.py
```

The default run checks every stated clause, in about ten seconds and below
512 MiB. It uses exact integers and fractions, the Python standard library
and the repository `Checker`. It writes no files and reads no cached success.
The same command with `python -O` retains every obligation.

The retained inputs in `assets/witnesses.json` are ten literal integer
cycles, two bases of equal-subset incidence differences, the four signed
weight rows of the terminal-hull repair, and two positive population cycles.
They were obtained by exact finite construction and subset enumeration.
The entry point checks their equations and domains afresh, including all
subset incidences and a rank lower bound modulo the prime 101. It does not
trust a stored rank or a search transcript.

The integer graph checks visit every odd value in each stated interval, use
the actual affine successor and delete to the exact finite recurrent core.
The connection to every multiplier-power mass is the separate proof in
L2175-L2176. The terminal-hull check performs every rational interval
intersection in the four-round certificate; its all-period consequence uses
the complete sections in L2177. L2178's rank/control claim has its own entry
point into the same retained witnesses and full finite graph check.

The complete small cells are: geometric comparisons with 2<=K<=8 and
3^K<2^E<4^K; the index-eight hypothesis on all cyclic rotation classes
with 2<=K<=8,E<2K for multiplier three and 2<=K<=5,E<3K for five,
including either forcing sign; and all 428 positive minimum-greater-than-one
classes in the first range for the shifted gcd. Exponents are positive in
every enumeration, so E>=K. Repeated presentations are retained in these
calibrations rather than silently treated as primitive words.

The all-phase comparison tests delta=3,...,11, every stated admissible
denominator and seeds u=1,...,20000. Hitting the 10000-step or 10^15-value
guard fails the run; it cannot be reported as an empty orbit. All 960
parameter pairs and 25,601,342 newly visited states are checked. This is a
finite seed statement, with no uniform cutoff on a candidate cycle.

`--section terminal`, `collision`, `prefix` or `comparison` explicitly
reduces coverage. The default `all` also checks the small cells. Failures
give nonzero exit, including under optimization. There is no independent
verification record or tier promotion attached to these author checks.

`assets/README.md` and `util/README.md` describe the files in those
folders.
