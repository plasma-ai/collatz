# Lot 3 — finite frame-rule pair

## Independence

The two frozen target checkers obtain continued-fraction digits by direct
integer power comparison, build standard words by their recursion, and build
the continuant by its two-term recurrence.  Their endpoint code uses the
checker-local staircase-max routines.

The verifier mathematical leg shares none of those construction paths:

1. it encloses \(\log_2 3\) by a positive exact-rational atanh series and
   accepts only continued-fraction digits common to both endpoints;
2. it constructs every prefix height from the certified mechanical formula
   \(E_s=\lfloor(s+1)\log_2 3\rfloor-1\), never from a standard-word recursion;
3. it constructs \(K_{r,j}\) by direct matching enumeration, never by the
   continuant recurrence;
4. it scans monomial exponent pairs using the certified real interval, then
   performs the eleven decisive inequalities with unbounded integers;
5. it independently enumerates the \(j=8\) exceptional tie slice and derives
   each horizon block valuation from exact sums.

The separate source-fidelity legs intentionally inspect or invoke the frozen
checkers.  They are findings about the claimed evidence surface, not the
disjoint mathematical reproduction.

All searches are bounded: five named levels; at most 192 atanh terms; at most
\(q_{13}=190537\) height/max rows per table; 160 fixed Lemma-R pairs per
level; the finite \(S_3=611\) tie slice; and a 30-second subprocess limit on
each dossier-mutation run.  Every verdict-bearing arithmetic operation uses
integers or `Fraction`.

## Rerun

From the repository root:

```sh
.fractal/main.collatz.g0.verify_de_pool5/tmp/venv/bin/python \
  .fractal/main.collatz.g0.verify_de_pool5/harness/lot3/run_all.py \
  --frozen-root .fractal/main.collatz.g0.verify_de_pool5/tmp/frozen
```

The runner exits zero only if all four clean/finding legs pass and all seven
controls return nonzero:

- `j8_A_63` moves the \(j=8\) F0 boundary down by one and checks the exact
  letter-valid witness at seams \((63,100,200)\);
- `horizon_A_682` moves the minimal shared horizon F0 boundary down by one;
- `valuation_cap_p8` falsely strengthens the \(2p_8\) block bound to \(p_8\);
- `lemma_R_slope_plus_one` replaces \(p_j/q_j\) by \(p_j/q_j+1\);
- the checker-attribution repair assigns the commissioned `797/797` and
  `120/120` counts to the checker that actually carries them;
- the table-label repair inserts the missing floor operators;
- the covered-census control changes a dossier phrase the j8 checker really
  gates, in contrast to the accepted false threshold mutation.
