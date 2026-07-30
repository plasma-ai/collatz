---
name: g2_divergence/L568_coset_minimum_reduction/leads/succinct_witness_form/evidence
desc: |
  Exact obstruction-confirming probe for the succinct-witness
  costume at D = 5, 13, 7153: no-walk/walk agreement at every
  offset and cyclic window, witness-count correctness, run-closer
  census correctness, and refutation of the proposed equality
  between those two distinct counts.  Exit 0 confirms the docket.
tags: []
sources: []
created: 2026-07-30T03:48:00Z
updated: 2026-07-30T03:48:00Z
---

# g2_divergence/L568_coset_minimum_reduction/leads/succinct_witness_form/evidence

[[g2_divergence/L568_coset_minimum_reduction/leads/succinct_witness_form/_index|..]]

[[g2_divergence/L568_coset_minimum_reduction/leads/succinct_witness_form/evidence/main.py|main.py]]:
The deterministic exact-integer driver.  It reconstructs
\(D=|2^A-3^K|\) and every anchor
\(\pm3^\beta D_{\rm prev}^{-1}\) at \((A,K)=(5,3),(8,5),(19,12)\);
deduplicates to four \(\langle2\rangle\)-cosets; checks direct modular
exponentiation against every borrow-machine offset; exhausts every cyclic
window (5,814,210 total); verifies square-and-multiply operation counts and
witness bit bounds; independently checks L568's maximal-run/run-closer census;
and requires the proposed equality of that census with small-section witness
counts to fail.  The \(D=7153\) plus/negated half-section counts (862/843)
exercise the sign-bearing section.

***

Run `python3 main.py` for the full docket or `python3 main.py --quick` to omit
only the quadratic all-window enumeration.  Pass `--output-dir PATH` to keep a
verification rerun separate; the default is `output/` beside the driver.
Expected full runtime is below ten seconds.  The script uses only Python's
standard library and exact integers.

Exit 0 confirms every positive identity and the declared N3 obstruction.  It
does not test an asymptotic lower bound, recognize L568's unpinned
wall-relevant family, or decide the global emptiness fragment.
