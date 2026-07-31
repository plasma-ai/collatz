# Lot 5 — adjacent-cluster transport

## Independence

The frozen programs build continued-fraction convergents by scalar recurrence,
standard words by recursive concatenation, the 32 coefficients by a hard-coded
three-term formula, and per-site numerators by a Horner `rho` evaluation.  The
verdict-bearing reconstruction here shares none of those generation paths:

1. `cluster_exact.py` forms convergents as products of \(2\times2\) matrices and
   generates each standard word directly as a phased upper mechanical word.
   It checks the recursive word law only after generation.
2. Its 32 coefficients come from direct differences of full carry sums on
   generic local words.  Its finite-site route sums only the carry monomials
   whose heights changed and computes residue classes from modular powers.
3. It classifies T/H by exact integer power comparison and checks the seven
   envelopes by direct integer inequalities.  No floating point or logarithm
   enters a verdict.
4. `generalization_attack.py` constructs two new wider, letter-valid clusters
   directly from the candidate statement.  They are not rows of either frozen
   program.

`evidence_gate.py` and `source_coverage.py` intentionally inspect or execute
mutated frozen source.  They are behavioral/source-contract attacks, separate
from the disjoint mathematical reconstruction.  `cyclic_scope.py` uses the
independent mechanical words to distinguish fixed-cut interior counts from
cyclic totals.

All searches are finite in source: 32 table cells, the 1,960 fixed-cut
letter-valid rows at \(3\le j\le8\), the cyclic rows at \(j=7,8\), and seven
envelope levels.  The aggregate runner caps every subprocess at 180 seconds.

## Rerun

From the repository root:

```sh
.fractal/main.collatz.g0.verify_de_pool5/tmp/venv/bin/python \
  .fractal/main.collatz.g0.verify_de_pool5/harness/lot5/run_all.py \
  --frozen-root \
  .fractal/main.collatz.g0.verify_de_pool5/tmp/frozen/lot5
```

The runner exits zero only if all five independent/finding legs return zero and
all seven planted controls return nonzero.  The controls:

- strengthen the exact table maximum from 74 to 73;
- delete the last carry term from the coalescence formula;
- raise the envelope coefficient input from 47 to 500;
- repair “every site” to fixed-cut interior scope;
- restrict the general transport to exactly three moves;
- install the missing envelope exit gate; and
- repair the per-site script's own coverage note.

Each control changes a real input, boundary, source sentence, or exit path; no
control is a runner-only forced status.
