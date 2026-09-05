---
name: research/g2_divergence/exact_factorization_l393/leads/wave_minima_sunit_count/evidence
desc: |
  Exact integer evidence for the bounded-depth pd-checkpoint S-unit
  lead: true D3 on full eventually-periodic orbits, dyadic counts,
  affine carry identities and monomials, maximal-run compression,
  explicit L582 completions, the classical-anchor four-term
  equation and its nondegeneracy subsums, and signed twin controls. Standard
  library only; quick and full modes; outputs go to the argv-given
  directory, defaulting to a fresh temp directory outside the tree.
tags: []
sources: []
created: 2026-07-31T12:21:32Z
updated: 2026-09-05T00:54:50Z
---

# research/g2_divergence/exact_factorization_l393/leads/wave_minima_sunit_count/evidence

[[research/g2_divergence/exact_factorization_l393/leads/wave_minima_sunit_count/_index|..]]

[[research/g2_divergence/exact_factorization_l393/leads/wave_minima_sunit_count/evidence/main.py|main.py]]: ...

[[research/g2_divergence/exact_factorization_l393/leads/wave_minima_sunit_count/evidence/requirements.lock|requirements.lock]]: ...

***

Quick rerun from the repository root:

```sh
python collatz/research/g2_divergence/exact_factorization_l393/leads/wave_minima_sunit_count/evidence/main.py \
  --quick /tmp/wave_minima_quick
```

Full rerun:

```sh
python collatz/research/g2_divergence/exact_factorization_l393/leads/wave_minima_sunit_count/evidence/main.py \
  /tmp/wave_minima_full --record-limit 10000
```

Both modes must end with `RESULT PASS`.  The quick mode checks the named
35-monomial/13-run interval, 229 consecutive anchor-hop records, 868 expanded
anchor windows, and explicit
completions through `r=7`; the full mode checks 5,188 `(orbit,V)`
selected-interval records (with repeats across depth cutoffs), 258 consecutive
anchor-hop records, 984 expanded anchor windows, and completions through
`r=10`.  The grouped-run structure is checked on all 3,737 positive-run
records, with proper subsums exhausted on the 3,661 records of run count at
most four.  Exact
Python integers and `Fraction` are used throughout; there are no third-party
dependencies.  Run outputs (`results.json`, `summary.txt`) are written to the
argv-given directory — by default a fresh directory under the system temp
dir — never into `evidence/`; committed outputs carry zero evidentiary
weight, so verify by re-running the commands above.

The computation verifies finite identities and the advertised examples.  It
does not prove an asymptotic block count, minimal signed S-unit length, (BRR),
the conditional ESS lemma, or the imported-theorem steps in the classical
anchor theorems.
