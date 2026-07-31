# Compositions verification record

The central product is
`report/verify_report.md`.  It files the complete C1--C8 report-contract
sections and per-component verdicts for frozen commit
`30cb19ae82bde6635850e2bb28df26d5979295f3`.

The runnable independent harness and exact rerun instructions are in
`report/harness/README.md`; verifier outputs are `l315_result.json`,
`l568_result.json`, and `mutation_result.json` in that directory.

The C4 tight-ladder counterexample claim was withdrawn on audit: the exhibit
shows a permanent plateau (live L691(iv) content), not a finite stopping
certificate — dropping extensions exist at every depth.  C4's verdict awaits
the re-posed attack; the mathematics of C1--C3 and C5--C8 survived attack,
with (e) dependency standings recorded separately in the central report for
the commissioning chain to classify.
