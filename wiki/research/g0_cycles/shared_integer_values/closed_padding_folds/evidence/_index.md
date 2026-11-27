---
name: research/g0_cycles/shared_integer_values/closed_padding_folds/evidence
desc: "Reconstructible exact padding folds, complete scoped obstructions, native controls and prime-power witnesses."
created: 2026-10-28T15:30:00Z
updated: 2026-10-28T15:40:29Z
---

# research/g0_cycles/shared_integer_values/closed_padding_folds/evidence

[[research/g0_cycles/shared_integer_values/closed_padding_folds/_index|..]]

[[research/g0_cycles/shared_integer_values/closed_padding_folds/evidence/main.py|main.py]]: ...

***

From the repository root run:

```sh
uv run --no-sync python wiki/research/g0_cycles/shared_integer_values/closed_padding_folds/evidence/main.py
```

The same command with `python -O` checks all obligations. Full and quick
modes have the same coverage. A run takes about half a minute on one
thread, using Python integers, `Fraction`, python-flint, the shared
`tools.Checker` and `evidence_parser`. No network, Lean, scratch input,
private file or cached successful result is needed. The code imports
`cyclic_return_decoders/evidence/util/arithmetic.py` by its repository
path for the actual two-sheet source construction, word decoder and
same-forcing check; that dependency is retained with its owning research.

The retained `assets/witnesses.json` contains the resonant padding word,
the grouped-return loops and the prime-degree foreign-factor word/profile.
These exact mathematical inputs are the witnesses. The check reconstructs
full source words, maps, minima, primitivity and target values. Saved
numerators and norms are compared only after recomputation; they are not
premises or per-file integrity hashes.

The checked clauses are:

- Uniform affine identities on paddings 0 through 100, all 35 centered
  base words, the exact $J$ formula and the resonance congruence. The
  infinite all-padding result uses L8684's symbolic proof.
- All 13 three-chart identities, cyclic boundary assignment, and all
  5802 positive-denominator padding necklaces of lengths 1, 3, 5, 7 in
  the allowed language, including 502 primitive minimum-five sources.
  The complete 300-row source is replayed at every block boundary.
- All four grouped identities and the primitive 834-row resonant source,
  with every actual hub join and the source/target denominator comparison.
- The entire L8687 finite reduction: 579620 charts, the forced state cuts,
  all five remaining chart tuples and all 25 transitions. This is complete
  only for the exact previous-label, fixed-odd-length class.
- The complete finite intervals for arbitrary even carries on all 35
  templates, the cyclic path test, and the dyadic clocks $\{0,1\}$ and
  $\{0,1,2\}$. The limitations page gives the infinite-to-finite bridge.
- Reachable states for dyadic chart clocks $0,\ldots,4$ and
  $-5,\ldots,4$, including acyclicity of all 12 additional states.
- The height-one norm-size counterexample, the exact foreign-factor
  witness and its profile, and 2500 deterministic full-power samples
  at $K=37,E=59,p=5$. L8688's proof, not the samples, gives the lemma.
- All unit powers $(\rho-1)^t$ with $|t|\le K$, monomial shifts and
  matched-binomial remainders on the three retained small-norm failures.
- The four two-return chart repairs, the noncentered unbounded-padding
  identity's finite checks, and the three hub-family base and repeat checks.
- Actual cycles for $3x-1$ through 5 and 17, $5x+1$ through 13 and 17,
  offset-five through 19, 23 and 187, and offset-59 through 133 and 217;
  the actual matched residue-correction transient and the nonzero
  boundary of the sixteen-edge 27-to-593 path. Coprime native controls
  also check full-forcing norm divisibility, retaining the entire norm
  for multiplier five, whose denominator can contain a factor three.

Failure raises an exception or fails `Checker`, giving a nonzero exit even
under optimization. The evidence does not verify an unrestricted supplier,
prove a new integer cycle absent, or substitute for independent review.
