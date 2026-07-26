---
name: g2_divergence/bx/L96_backward_package_bx/evidence
desc: |
  Machine evidence for L96: exhaustive preimage and label laws for
  T and T_minus (BX1/BX2/BX3, level drop, enabledness), the gauge
  relabeling, the b = 5 threshold, the b = 3 no-labeling
  refutation, the j = 2 mixing example with its uniqueness half,
  the difference inequalities on exactly computed ancestor sets
  (roots 8 and 2), and the S* ghost-truncation BX1 failure.
tags: []
sources: []
created: 2026-07-23T20:57:40Z
updated: 2026-07-24T00:56:00Z
---

# g2_divergence/bx/L96_backward_package_bx/evidence

[[g2_divergence/bx/L96_backward_package_bx/_index|..]]

[[g2_divergence/bx/L96_backward_package_bx/evidence/main.py|main.py]]: Deterministic
verifier (exit 0 = green; --quick ~0.1 s, full ~0.4 s): the BX1/BX3 preimage
laws and BX2 label laws with Lemma A's level drop, both signs, verified against
brute-force preimage buckets; Lemma G's gauge relabeling on data; the b = 5
threshold and b = 3 refutation with the exhausted 18-assignment no-labeling
contradiction; the j = 2 mixing example with its uniqueness half; Theorem D's
(D1)-(D2) on exactly computed ancestor sets at roots 8 and 2; and the S*
ghost-truncation BX1 failure.

[[g2_divergence/bx/L96_backward_package_bx/evidence/verify/_index|verify/]]:
Second-route check for L96, preserved from the fresh-context adversarial
verification round: the difference system pushed to level k = 3 (the shipped
evidence stops at k = 2), the class-level C1-window form -- whose window
arithmetic no shipped evidence exercised -- tested on a perturbed-size member at
two window constants, and a fresh unmixed j = 2 threshold-converse instance.
Exit 0 = all checks green.

***

One entry point. `main.py` verifies the package's finite content
against brute-force preimage buckets (never against the formulas under
test): the BX1/BX3 preimage laws and BX2 label laws with Lemma A's
level drop for both signs, Lemma G's relabeling on data, the b = 5
threshold and b = 3 refutation (including the exhausted 18-assignment
no-labeling contradiction), the j = 2 mixing member, Theorem D's
(D1)-(D2) over exactly computed ancestor sets of genuine T (root 8)
and T_minus (root 2) with membership decided by forward iteration, and
the S* ghost-truncation BX1 failure. Exact integers throughout;
~0.1 s quick, ~0.4 s full.
