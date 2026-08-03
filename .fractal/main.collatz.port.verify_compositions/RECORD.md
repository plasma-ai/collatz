# Compositions verification record

The central product is
`report/verify_report.md`.  It files the complete C1--C8 report-contract
sections and per-component verdicts for frozen commit
`30cb19ae82bde6635850e2bb28df26d5979295f3`.

The runnable independent harness and exact rerun instructions are in
`report/harness/README.md`; verifier outputs are `l315_result.json`,
`l568_result.json`, and `mutation_result.json` in that directory.

C4 is **refuted-as-stated** on a different tight-ladder prefix from the
withdrawn all-zero plateau: reading `r_1=1` has `E_1={5,6}`, while R1 gives
`c=7>=S'=5`, and all four valid next readings are singleton.  Thus a
nonsingleton finite prefix determines final fiber size 1, contrary to the
card's unqualified singleton-only stopping consequence.  Theorem 6 proper,
R1, and the S-dominance addendum survived.  C1--C3 and C5--C8 verdicts and
their live dependency standings are filed component-by-component in the
central report for the commissioning chain to classify.
