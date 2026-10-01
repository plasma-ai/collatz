---
name: theory/g2_divergence/L565_ks_mass_closing_composite/evidence/st_free_charge_financing/verify/subject_b/README
title: Subject (b) verifier harness
desc: |
  The reviewer's subject-(b) harness note, adopted: the disjoint
  reverse-graph census and the exact boundary/consequence attack that
  refutes the filed exact-slope equality, with their disjointness
  arguments, negative controls, and rerun commands.
tags: []
sources: []
created: 2026-08-05T05:52:10Z
updated: 2026-09-05T00:54:50Z
---

# Subject (b) verifier harness

***

Both legs use only exact Python integers and `fractions.Fraction`; there is no
floating-point verdict arithmetic and no third-party dependency. The reviewer
ran them under a local CPython 3.13 standard library environment; any
standard library Python 3 serves.

## Rerun

From the repository root:

```sh
python3 collatz/theory/g2_divergence/L565_ks_mass_closing_composite/evidence/st_free_charge_financing/verify/subject_b/independent_split_census.py

python3 collatz/theory/g2_divergence/L565_ks_mass_closing_composite/evidence/st_free_charge_financing/verify/subject_b/boundary_audit.py
```

`independent_split_census.py` is structurally disjoint from the pinned author
leg. The author iterates each odd exit in `B_j` and follows its orbit forward.
The verifier builds a finite reverse adjacency graph on all relevant odd
integers, starts at possible returns, and traverses predecessors back to
exits. The routes share only the defining Syracuse map, not enumeration
direction or orbit-generation primitive. A filed HIGH weight changed from 578
to 577 is a concrete failing input and is rejected in the built-in negative
control. Its terminal line is `INDEPENDENT REVERSE CENSUS PASS`.

`boundary_audit.py` attacks the exact LOW/HIGH equality boundary, rejects the
concrete `>` to `>=` mutation at `(j,c)=(50,34)`, checks the three summability
power balances, and treats the displayed finite decimal slopes as exact
rationals. It exposes that the route's claimed exact equality
`1/1.5056439 - 1/1.50658 = 0.00041267` is false; the left side is
`468050000/1134186493431`. Its terminal finding line is
`FILED EXACT-EQUALITY SENTENCE REFUTED`.

## Adoption

Both legs are adopted from the reviewer's filing with their checks unchanged;
under convention 9 the batch vocabulary of `boundary_audit.py`'s docstring was
edited. The only change to this page is that the invocations name the committed copies and a plain
`python3` instead of the runtime storage's interpreter path. The verdict this
harness serves is on
[[theory/g2_divergence/L565_ks_mass_closing_composite/evidence/st_free_charge_financing/verify/README|the batch record]];
neither the harness nor its adoption asserts a tier.
