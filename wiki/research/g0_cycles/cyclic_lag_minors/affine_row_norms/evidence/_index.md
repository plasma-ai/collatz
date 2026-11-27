---
name: research/g0_cycles/cyclic_lag_minors/affine_row_norms/evidence
desc: "Exact cofactor counterexamples, native local lattices and a charged preserved-row certificate with all ordinary clearings."
tags: []
sources: []
created: 2026-10-29T13:16:33Z
updated: 2026-10-29T14:51:49Z
---

# research/g0_cycles/cyclic_lag_minors/affine_row_norms/evidence

[[research/g0_cycles/cyclic_lag_minors/affine_row_norms/_index|..]]

[[research/g0_cycles/cyclic_lag_minors/affine_row_norms/evidence/main.py|main.py]]: ...

***

Run from the repository root:

```sh
uv run --no-sync python wiki/research/g0_cycles/cyclic_lag_minors/affine_row_norms/evidence/main.py
```

Default and `--quick` check the same six domains, normally within one minute
and four GiB. Python and SymPy are the declared dependencies. All mathematical
decisions use exact integers, rational arithmetic, resultants, HNF, or rational
enclosures. Root bounds use 100 rational bisections; the required nearest
integer weights must be certified at both endpoints or the check fails.
No floating-point comparison or Python `assert` carries an obligation.

The universal identities and lattice theorem are proved in
[[theory/g0_cycles/L12281_closed_cofactor_scope/_proof|the cofactor proof]] and
[[theory/g0_cycles/L12282_preserved_affine_row_norm/_proof|the preserved-row
proof]],
[[theory/g0_cycles/L12283_cofactor_norm_denominator/_proof|the denominator
proof]] and [[theory/g0_cycles/L12284_component_forcing_lattice/_proof|the
component-forcing proof]]. These finite checks neither prove uniform height selection nor
exhaust the complete coefficient lattice.

- `util/first_tests.py` checks cofactor integrality scope, the formal algebra,
  determinant signs, a selected minor, a primitive zero norm and uniformizer
  reduction. It examines the first 27 lexicographic positive compositions
  at totals K=8,A=13 until the displayed norm-only witness is reached.
  Fourteen fixed sources and controls receive the declared scalar shifts.
- `util/phase_repair.py` checks 48 phase moves over twelve fixed inputs:
  exact two-adic gain, multiplier-adic preservation or loss, all-conjugate
  height, and both changed affine forcings including the cyclic boundary.
- `util/local_ideal_repair.py` checks 24 selections at two precisions over
  those twelve inputs. It retains the complete local basis and intersection
  index. LLL and exact nearest-plane propose vectors; recomputed resultants
  and paid bounds decide the outcomes. The finite policy fails strict height.
- `util/anchored_repair.py` checks 22 selections over the twelve inputs,
  including the row forcing, complete coefficient lattice, exact ceiling,
  above-ceiling incompatibility, norm valuations, all-conjugate height and
  literal clearing of every selected certificate.
- `assets/anchored_certificate.json` is the exact accepted polynomial input
  on word (1,2,2,2,2,2), with its declared native norm and outward height
  target. The checker recomputes the certificate and compares it to this
  input; the input's recorded values alone warrant nothing.

- `util/component_checks.py` checks sixteen full-word denominator inputs
  with three integer polynomial choices each, the complete (1,4) row norm
  polynomial and actual rotation, the symbolic two-state norm identity,
  component values and degree clearings, and twelve retained coefficient
  certificates. All six named ordinary inputs are checked against their
  actual starting labels, signs and native multipliers.
- `assets/component_certificates.json` holds those twelve exact words,
  forcings and polynomial vectors. They include the degree-eight1/233
  certificate at the proved denominator floor. The checker recomputes
  norms, row preservation, exact binary ceilings, complete multiplier-local
  membership and every literal clearing; no trial-count claim is retained.
- `util/component_forcing.py` checks the lost full row under projection,
  Gaussian binary bases and indices, their row images, the complete
  coefficient parametrization and native quadratic, global minimum
  identities, exact component heights and the rank-one boundary case.
  Multiplication matrices and reduced resultants independently agree on
  each displayed component norm. The universal criterion and all-integer
  minima are proved in prose, not inferred from sampled coefficients.

The six native ordinary inputs are positive 3x-1 through 5 and 17, positive
5x+1 through 13 and 17, and negative 3x+1 through -5 and -17. The three
coprime rational inputs are 19/5 on (1,1,3), 1805/1319 on (1,2,2,2,2,2)
and 1079/233 on (1,1,1,1,2,2,1,4); their literal ordinary clearings complete
the twelve-input set. The scalar scope tests also include 5/7 on (1,3), its
clearing and the trivial positive unit cycle. All signs and native primes
are preserved. The broader 31-control positive-quadratic corpus retains its
separate evidence; this entry point does not claim to replay that domain.

All exact words, controls and policy choices are retained in the helper
sources. Generated JSON and logs belong only in ignored `output/`. There
is no private path, prior cache, outside data fetch or external theorem
needed to execute the checks. Every failed check returns nonzero, including
under optimized Python. Passing this entry point confers no independent tier.
