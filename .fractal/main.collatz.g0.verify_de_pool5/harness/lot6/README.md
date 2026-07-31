# Lot 6 — L618 size-law addendum

## Independence

The frozen checker constructs continued-fraction convergents by scalar
recurrence, evaluates \(H_n\) by a quotient, and evaluates \(K_{r,j}\) by a
scalar recurrence. The verdict-bearing reconstruction shares none of those
generation paths:

1. `independent_math.py` encloses \(\log_2 3\) between exact rational bounds
   obtained from atanh series with explicit positive-tail bounds, then extracts
   the common continued-fraction prefix by interval Euclid.
2. It forms convergents by products of \(2\times2\) matrices. It forms \(H_n\)
   by a division-free binary geometric-polynomial identity through level 13,
   with exact quotient evaluation only at the three enormous terminal levels
   after cross-checking both routes at every feasible earlier level.
3. It forms every \(K_{r,j}\) by transfer-matrix action on the initial column.
   It then checks all 135 pairs using integers and exact rational intervals:
   factor-two splitting, the c=4 sandwich, the valuation law, the stated
   fixtures, the exact maximum-deviation location, and the committed TSV.
4. It separately tests both natural interpretations of the addendum's claimed
   empty base window. This produces exact counterexamples at raw-K
   \((r,j)=(3,5)\) and valuation-stripped \((2,4)\).

No floating point or numerical logarithm enters this independent leg's
verdicts. `parity_surface.py` checks the disputed proof sentence by its smallest
exact matching expansion. `evidence_attack.py` intentionally executes or
mutates the frozen checker and receipt; those are behavioral/source-contract
attacks separate from the disjoint mathematical reconstruction.

All domains are finite in source: 18 certified digits, 135 ordered pairs with
\(0\le r<j\le16\), 75 actually exercised checker-sandwich rows, and six
receipt entries. The aggregate runner caps every subprocess at 300 seconds.

## Rerun

After installing the scratch-only pinned dependency `gmpy2==2.2.1`, run from
the repository root:

```sh
.fractal/main.collatz.g0.verify_de_pool5/tmp/venv/bin/python \
  .fractal/main.collatz.g0.verify_de_pool5/harness/lot6/run_all.py \
  --frozen-root \
  .fractal/main.collatz.g0.verify_de_pool5/tmp/frozen/lot6
```

The runner exits zero only if all five independent/finding legs return zero and
all five planted controls/repairs return nonzero. The controls:

- strengthen the proved factor-two boundary to a false factor-one boundary;
- replace the false parity sentence with the two-term correct statement;
- expand the frozen sandwich target set from 75 rows to all 135;
- install the missing exception-list exit gate; and
- repair the checksum receipt to list only present files.

Each control changes a real mathematical boundary, source sentence, predicate
domain, exit path, or receipt; no control is a runner-only forced status.
The latest complete printed run is preserved at
`transcripts/independent_run.txt`; as always, rerunning the command rather than
trusting committed output is the evidentiary check.
