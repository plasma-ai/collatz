---
name: theory/g1_tower/L699_mahler_genre_no_escape_strip/evidence
desc: |
  The filed NT driver: exact certificates, closing-degree grid,
  Pade construction on four integer grammars, finite H_g support
  checks, and a rebuilt rational-solution mutation.
tags: []
sources: []
created: 2026-07-31T23:25:09Z
updated: 2026-09-05T00:54:50Z
---

# theory/g1_tower/L699_mahler_genre_no_escape_strip/evidence

[[theory/g1_tower/L699_mahler_genre_no_escape_strip/_index|..]]

[[theory/g1_tower/L699_mahler_genre_no_escape_strip/evidence/main.py|main.py]]: ...

[[theory/g1_tower/L699_mahler_genre_no_escape_strip/evidence/threshold_witness.py|threshold_witness.py]]: ...

***

The byte-preserved filed driver is deterministic and stdlib-only, takes an
optional report destination (default `output/report.json` beside itself),
and exits nonzero if any of its five registered checks fails. It verifies
the exact power certificates and closing-degree grid, constructs auxiliary
pairs by exact linear algebra on four general grammars, checks denominator
integrality and valuations on the stated finite cells, records finite support
evidence for `H_g`, and rebuilds the rational mutant `H=x` to name the
nonrationality hypothesis it breaks. The quantified theorem rests on the
proof, not this sampling.

Run from this claim directory:

```sh
python evidence/main.py evidence/output/report.json
```
