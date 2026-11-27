---
name: research/models_computation/nonlinear_divisibility_reserves/evidence
desc: "Exact native witnesses, rational balances and failed candidate coefficients for the lattice, profile, and peak-reserve claims."
tags: []
sources: []
created: 2026-10-28T09:00:00Z
updated: 2026-10-28T09:37:53Z
---

# research/models_computation/nonlinear_divisibility_reserves/evidence

[[research/models_computation/nonlinear_divisibility_reserves/_index|..]]

[[research/models_computation/nonlinear_divisibility_reserves/evidence/main.py|main.py]]: ...

[[research/models_computation/nonlinear_divisibility_reserves/evidence/produce.py|produce.py]]: ...

***

## Contract

Run from the repository root:

```sh
uv run --no-sync python wiki/research/models_computation/nonlinear_divisibility_reserves/evidence/main.py
```

The default and `--quick` both perform the full check. Individual components
may be selected with `--part lattice`, `gram`, `cones`, `transport`,
`moments`, `peaks`, `candidates`, `signed`, `controls`, or `diagnostics`.
Runtime is normally a few minutes. The optional discovery command
`uv run --no-sync python wiki/research/models_computation/nonlinear_divisibility_reserves/evidence/produce.py`
scans the stated finite filter boxes and writes exact gains only under ignored
`output/` (or `--outdir`). It tests 2065 primitive nonnegative filters and 97
primitive signed zero-sum filters, finding 666 and 71 positive filter/power
terms against the 53-path certificate. It proves neither a uniform filter
bound nor a global rank. Its batched integer arithmetic checks an explicit
int64 bound before each calculation; rational-weight sums use unbounded
Python integers. The checker uses exact integers and
Fractions, and SymPy for exact determinants. No optimizer or network is
used. Every failed check exits nonzero, including under `python -O`.

## Inputs and replay scope

- `assets/lattice_return.json` supplies the actual 1054 parity letters,
  positive source and target, and the expected common 256 lattice counts.
  The checker independently computes every count and matched datum.
- `assets/gram_return.json` supplies the literal path, integer endpoints,
  signed profiles and two Gram differences. All are recomputed from the
  endpoints, followed by all 24 positive leading-minor checks.
- `assets/energy_six.json`, `assets/energy_eleven.json`, and
  `assets/complement_seventeen.json` supply exact filters and positive
  rational edge weights. Every feature sum and local cancellation is
  recomputed; the supports are 144,235,286.
- `assets/balanced_paths.json` and `assets/shuffled_paths.json` supply
  actual parity blocks, 32-step continuation guards, integer endpoints
  and complete exit data. The latter supplies the 21 positive weights
  of the additive-moment balance. All 51 balanced paths support the
  finite candidate replay; the 21 weighted shuffled paths support the
  universal moment exclusion. Unused shuffled test rows are discovery
  inputs for further exact separation, not claimed all-input coverage.
- `assets/peak_cone.json` gives the full 65-filter list, 53 weighted
  native paths, and the exact negative-column count. The endpoints,
  exit arithmetic, histograms, all feature columns and local data are
  replayed. The same new filter (0,3,1,0) is evaluated on both this
  certificate and the 21-path balance and has positive gain in each.
- `assets/window_candidate.json` and `assets/window_candidate_native.json`
  give rational coefficient lists and their entire finite source sets.
  All 1254 literal edge payments, the 51 fitted terminal inequalities,
  held-out failures, named small counterexamples and a fitted path's
  unpaid interior edge are recomputed. A finite success is never treated
  as global payment.

`assets/peak_escapes.json` names the two exact escaping directions and
their terminal-state and height-power guards.

The signed quadratic diagnostic in `assets/signed_quadratic_candidate.json`
is also recomputed on the same 1254 sources. Its coefficients can be negative;
no global lower bound or all-input payment is asserted. The `signed` component
checks only its precise finite fit.

The two defining transition tables and complete machine semantics are
read by repository path from L9883's evidence. The original 191 packet
sources are read from L9884 and the 579 circulation sources from L9883.
The union with all unit sources below 1000 has 1254 distinct sources.
`util/profiles.py` contains the literal profile, histogram, moment,
peak, odd-exit and native replay code. No scratch state, solver output,
success log or machine-local file is needed.

The four control cycles are replayed exactly. The `diagnostics` component
checks the machine reset, closed class and transient-cycle facts, short
parity-window return fixtures, finite stationary carry populations and the
nonzero fixed-halving digit covariance; it does not establish L9890's analytic limit argument.
The finite-to-universal implications and exclusions are in L9891,
L9892, L9894, L9895 and L9896's proofs; L9893 supplies the general
transport and odd-run proof. All standing is author-recorded, tier 0.
