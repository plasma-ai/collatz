---
name: theory/g1_tower/L3969_bounded_defect_coefficient_lift/evidence
desc: "Exact source reconstruction, determinant bounds, full primitive price, complete blocking and actual-cycle controls."
tags: []
sources: []
created: 2026-10-28T16:27:49Z
updated: 2026-10-28T16:27:49Z
---

# theory/g1_tower/L3969_bounded_defect_coefficient_lift/evidence

[[theory/g1_tower/L3969_bounded_defect_coefficient_lift/_index|..]]

[[theory/g1_tower/L3969_bounded_defect_coefficient_lift/evidence/main.py|main.py]]: ...

***

Run `main.py` from the repository root using the command on the claim
card. The default checks 23 actual-word cases (46 primitive forms), two
amplitude-ten complete-block cases, four full circuit hulls and two
actual signed-cycle orders. It checks all 256 binary length-eight score
prefixes and replays the retained seed-seven zero with its ordinary orbit.
The artificial residue seven is separately labeled and is not an actual
realizer of the tested mixed-gap word.

`--quick` reduces the arithmetic grid as stated in the entry point. The
full check uses exact rational and integer arithmetic; logarithms in the
disposable output are descriptive. All guards remain active under
optimized Python. Required parameters are in the code; there is no cached
success input. The implementation reuses the retained L3965-L3967 hull,
primitive-price and lattice utilities and L1451's explicit zero controls.

The expected runtime is seconds to a minute. The proof's infinite
uniform estimate is an analytic argument, not a consequence of this finite
grid. Source irrationality, cofinal nonzero selection and arbitrary-H1
selection are not checked or claimed. Outputs go only to `output/`.
