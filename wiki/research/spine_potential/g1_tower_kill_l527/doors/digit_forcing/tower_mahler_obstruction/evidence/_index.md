---
name: research/spine_potential/g1_tower_kill_l527/doors/digit_forcing/tower_mahler_obstruction/evidence
desc: |
  Exact reconstruction of eleven tower blocks, all run telescopes,
  seed factors and kernel ranks, pd and carry-mutation controls,
  reduced-height comparisons, ten block groupings, and the dyadic
  polynomial relation probe with a known Mahler positive control.
tags: []
sources: []
created: 2026-10-20T01:14:12Z
updated: 2026-10-20T01:14:12Z
---

# research/spine_potential/g1_tower_kill_l527/doors/digit_forcing/tower_mahler_obstruction/evidence

[[research/spine_potential/g1_tower_kill_l527/doors/digit_forcing/tower_mahler_obstruction/_index|..]]

[[research/spine_potential/g1_tower_kill_l527/doors/digit_forcing/tower_mahler_obstruction/evidence/main.py|main.py]]: ...

***

`main.py` is the single reconstruction entry point. From the repository
root, run:

```sh
uv run --no-sync python wiki/research/spine_potential/g1_tower_kill_l527/doors/digit_forcing/tower_mahler_obstruction/evidence/main.py
```

It uses stdlib integer arithmetic and the shared `tools.Checker` and
`evidence_parser`; `--quick` has the same coverage. A full author run
took about twelve seconds. `--output PATH` optionally writes a
disposable JSON report to an explicit scratch path; no report is needed
for verification.

The domains are eleven full word blocks (162988 letters, 80 runs),
sixty symbolic blocks, all ten groupings of one to four consecutive
blocks through block 24, and the order-four degree-64 polynomial box
using exact coefficients through degree 20000 modulo 65521. All field
operations are exact; the modulus is checked for primality. The known
series `sum_j 2^j x^(2^j)` is a positive control for the relation search.
No floating-point value enters a mathematical check.

The asset `assets/witnesses.json` retains the actual seed residue as
hexadecimal digits, first positions of all length-12 factors, and the
coefficient-matrix pivot exponents, with their finite domain. The
checker reconstructs and validates these witnesses. They are inputs to
check, not cached success records. In particular the seed must replay
the parity word; each factor position is checked against that seed;
and the selected coefficient rows must retain full rank.

The main account states the resulting data and corrections. The
finite ranks, factor counts and beta values do not imply an infinite
seed property. L781's unbounded obstruction rests on its written proof;
the quality limits rest on the separate derivation. Deleting a boundary
term breaks the finite telescope, deleting the growing slack exposes a
small-depth pd time, and the carry mutation preserves only the bits
strictly below 17. No independent verification tier is claimed.
