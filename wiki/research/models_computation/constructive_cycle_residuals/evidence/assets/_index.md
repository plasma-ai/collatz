---
name: research/models_computation/constructive_cycle_residuals/evidence/assets
desc: "Exact primitive exponent words and a guarded ternary path for residual witnesses and finite geometric rejections."
tags: []
sources: []
---

# Residual witness input

***

`rising_word.json` contains its first 190536 exponents as a string over
`1,2`, followed by the uniquely large final exponent 73325. Its total
length is 190537 and its total exponent sum is 301994. The unique final
exponent proves the word primitive. The full conductor and the required
rotation and block numerators are rebuilt by the parent evidence entry
point; no cached decimal residual is a premise.

`composition_word.json` retains the complete positive composition of
301994 into 190537 exponents used by the geometric rejection checks.
It was selected by sampling 190536 cuts from 1 through 301993 with
`random.Random(1).sample`, sorting them, and taking consecutive
differences including the endpoints zero and 301994. The evidence
reads the retained word directly.

`ternary_path.json` stores 33 transitions on the rising word. A null
entry denotes free division by three; a four-integer row gives the
two coordinate indices, the removed 3-valuation, and the balanced
digit. Indices at least K denote block quotients at index minus K.
The constant and coordinate coefficients specify the cleared vector
independently of the transition replay. The parent entry point checks
both descriptions against the full word.
