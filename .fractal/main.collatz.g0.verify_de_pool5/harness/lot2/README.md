# Lot 2 — post-surgery selector and reduction

## Independence

The frozen selector checker derives its CF digits by an exponent-pair power
comparison, constructs \(K\) by the two-term recurrence, locates endpoint
maxima with the convergent \(p_j/q_j\), and samples configurations with an
LCG. This harness shares none of those routes:

1. it encloses \(\log_2 3\) by exact rational atanh series and accepts only CF
   digits common to both interval endpoints;
2. it constructs \(K_{r,j}\) by direct path-matching enumeration;
3. it constructs heights directly from the mechanical-word floor law and
   scans every one-seam endpoint family using the rational enclosure;
4. it rebuilds selected \(j=8\) numerators by their defining finite sum rather
   than the frozen recurrence/LCG route;
5. it checks the low-slice exception separately at \((r,j)=(13,15)\).

All arithmetic is integer or `Fraction`. Searches are bounded at dispatch:
five horizon pairs, eleven finite endpoint families per pair, the
\(q_8=665\) equal-height inventory, finitely many representative full rebuilds,
and one exceptional pair. The source-audit leg reads frozen text only.

## Rerun

From the repository root:

```sh
.fractal/main.collatz.g0.verify_de_pool5/tmp/venv/bin/python \
  .fractal/main.collatz.g0.verify_de_pool5/harness/lot2/run_all.py \
  --frozen-root .fractal/main.collatz.g0.verify_de_pool5/tmp/frozen
```

The runner exits zero only if all three clean/finding legs pass and all five
planted controls return nonzero.  The third finding leg is intentionally not a
disjoint mathematical reproduction: it mutates the frozen claim page and
reruns the frozen author checker to audit that checker's own coverage.

- `f0_plus2` reinstates the one-bit error separated by
  \(K=1,b=10,D=17,E_A=8\);
- `a_too_small` lowers the exact (A)-rule threshold by one;
- `h4_uniform` falsely demands the positive H4 floor in the
  \((13,15)\) low slice;
- `repaired` removes the frozen evidence-coverage mismatches, so the finding
  leg must cease to find them;
- `covered_clause` mutates a census-count string that the author checker
  actually gates, demonstrating that the checker can reject a mutation even
  though it accepts the mutually incompatible zero-hit mutation.
