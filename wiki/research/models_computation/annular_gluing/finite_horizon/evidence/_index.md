---
name: research/models_computation/annular_gluing/finite_horizon/evidence
title: "Exact finite-horizon evidence"
desc: "Deterministic exact checks for horizon costs, finite suppliers, control cycles, rational lifts, and the coarse-rate counterexample."
tags: []
sources: []
created: 2026-10-26T10:35:53Z
updated: 2026-10-26T10:35:53Z
---

# Exact finite-horizon evidence

[[research/models_computation/annular_gluing/finite_horizon/_index|..]]

[[research/models_computation/annular_gluing/finite_horizon/evidence/main.py|main.py]]: ...

[[research/models_computation/annular_gluing/finite_horizon/evidence/produce.py|produce.py]]: ...

***

From the repository root, using the prepared repository environment:

```sh
uv run --no-sync python wiki/research/models_computation/annular_gluing/finite_horizon/evidence/main.py
```

The default run checks all retained obligations. Expect a few minutes and
less than 2 GiB. `--quick` reduces the orbit forest from odd starts below
\(2^{20}\) to odd starts below 2048 and retains all fixed witnesses.
`--select L5007`, `L5008`, `L5009`, or `L5010` runs the relevant group;
the claim entry points delegate to these groups. The two open window
claims share their finite tests. No network, Lean build, private scratch
file, or cached success output is needed.

Every decision in `main.py` and its `util/` helpers uses Python integers
or `Fraction`. Horizons are exact binary floors; no floating logarithm
decides an inequality. Failed obligations raise an error or fail the
shared `Checker`, including under `python -O`. The script writes only
disposable diagnostic JSON to ignored `output/` or `--outdir`. Necessary
inputs are explicit integer starts and finite parameter sets in the code;
the trajectories and finite data are regenerated, not read from success
logs.

## Coverage

- L5007: direct defect bounds at \(c=8,12,16\) on odd integers below 2048
  and five large witnesses; coupled affine identities on returns 21 and 12
  and the four full control cycles; naive gluing at 7 and 11; exact signed
  bank conservation and event recycling. These calculations supplement the
  written proof and do not establish its universal clauses by enumeration.
- L5008 and L5009: the exact forest reached from every positive odd start
  below \(2^{20}\), including all larger intermediate integers. The forest
  has 832482 distinct states, 5412 positive defects, and 4242 eligible
  finite-core windows. The endpoint and growth predicates have no failure
  there. The largest eligible scaled gain ratio is \(101/61\) at 3711.
  Exact cycle detection refuses a nonterminal cycle encountered while
  constructing this finite forest.
- Named families: starts 7, 11, 41 and 27; \(2^k-1\) for
  \(k=5,10,20,30,60,120,240\); \(10\cdot2^k-1\) for
  \(k=1,5,10,25,60,120\); \((2^{6k+2}-13)/9\) for
  \(k=1,2,3,5,8,16\); \(5\cdot2^N-1\) for
  \(N=21,53,117,245,757\), together with the logarithmic-delay parameters
  defined by \(v_2(5\cdot3^N+1)\ge t\), \(7\le t\le12\), in the
  separate \(c=12\) family screen. The three large starts are
  29298405119, 1136939359903, and 35140604398799008052524135.
- Controls: the odd \(3n-1\) cycles through 5 and 17 and the odd \(5n+1\)
  cycles through 13 and 17; the \(c=1\) failure at 9; the positive rational
  cycles with words \(113\) and forty 1s followed by 25; their specified
  integer lifts; and repetitions \(r=1,2,4,8,16\) of the affine reset word.
- Conditional consumers: the complete finite core and exact margin
  certificates; polynomial and finite-core block policies on starts
  27, 204447, the three large starts above, and 52832768957887423.
  The evidence checks those actual runs. The universal implications are
  supplied by the written conditional arguments.
- L5010: the positive integer 52832768957887423, both exact local maxima,
  the 270-step shifted endpoint, failure of the coarse growth rate, and
  success of the true endpoint rank comparison.

The forest is finite; the two universal suppliers remain open. A finite
local horizon is defined even on a control cycle and is not a proof of
first-exit solvability. All recorded standing is author-level.

## Optional inverse construction

`produce.py` searches actual positive odd predecessors, with exponents
1 through 6, and keeps a bounded beam. Its default is seed 270271,
\(c=8\), width 128, depth 500 and the growth selection mode. It writes
proposed witnesses to ignored `output/`; it is not part of the evidence
entry point. Floating scores select which integers are explored, while
all rank and record-gain comparisons use exact arithmetic. This is not
an exhaustive word search or a certificate of a universal inequality.

```sh
uv run --no-sync python wiki/research/models_computation/annular_gluing/finite_horizon/evidence/produce.py --mode growth
```

The tested growth and hybrid modes each consider 189693 candidates,
counting repeats if generated again, and encounter respectively 11174
and 8858 positive-defect candidates. They find no endpoint failure;
their largest scaled gain ratios are \(368/212\) and \(344/223\), below
3 even without testing core avoidance. The pure normalized-margin
search at width 256, depth 750 encounters no positive-defect candidates
and therefore gives no pressure on the proposed supplier. These are
search outcomes, not inputs to the proof or the default checker.
