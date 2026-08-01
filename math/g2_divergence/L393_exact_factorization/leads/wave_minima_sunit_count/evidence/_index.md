---
name: g2_divergence/L393_exact_factorization/leads/wave_minima_sunit_count/evidence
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
updated: 2026-07-31T20:04:35Z
---

# g2_divergence/L393_exact_factorization/leads/wave_minima_sunit_count/evidence

[[g2_divergence/L393_exact_factorization/leads/wave_minima_sunit_count/_index|..]]

[[g2_divergence/L393_exact_factorization/leads/wave_minima_sunit_count/evidence/main.py|main.py]]:
The deterministic exact-arithmetic driver.  It follows each integer orbit to
an actual repeated state, solves D3 by cycle maxima and backward recursion,
checks the recursion and independent direct maxima, then emits every selected
checkpoint, block count, and carry term.  It checks the four-term classical
anchor identity and all six nonempty proper left subsums on every anchor hop;
on widths `1,...,4` it also expands the iterated identity, checks the strict
valuation order, and exhausts every proper subsum.  It verifies the explicit
run-grouped interval equation's boundary/valuation structure on every selected
interval and exhausts its proper subsums whenever the run count is at most
four.  It verifies the explicit L582 completion congruence and full orbit for the
family `0^ceil(3r/2)1^r00`.

[[g2_divergence/L393_exact_factorization/leads/wave_minima_sunit_count/evidence/requirements.lock|requirements.lock]]: Pinned environment for the probe run.

[[g2_divergence/L393_exact_factorization/leads/wave_minima_sunit_count/evidence/wave_minima_probe_output/_index|wave_minima_probe_output/]]: Committed output of the wave-minima exact bounded-depth pd-checkpoint probe: 25 successive record seeds to 10000, synthetic all-odd Terras prefixes, the symbolic/L582 carry family r = 1..10, 5188 intervals, with twin controls (exact 3n-1 cycles) — RESULT PASS.

***

Quick rerun from the repository root:

```sh
python math/g2_divergence/L393_exact_factorization/leads/wave_minima_sunit_count/evidence/main.py \
  --quick /tmp/wave_minima_quick
```

Full rerun:

```sh
python math/g2_divergence/L393_exact_factorization/leads/wave_minima_sunit_count/evidence/main.py \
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
