---
name: models_computation/L19_immortal_tag_configurations/leads/minimal_gap_object/evidence
desc: |
  Machine evidence for the minimal-gap object: the residue decoder;
  the offset compiler built from its displayed formulas, step-exact
  on two toys and five machines it was not tuned on, with
  integrality and positivity on whole residue classes and 6Q
  confirmed as the least semantic period; mutation falsifiability;
  the sign-site counts plus the machine that produces a +1
  intercept; the purely multiplicative compiler with all intercepts
  zero; the single-completion fence on 1458 prime-power tuples; and
  the modulus-axis facts.
tags: []
sources: []
created: 2026-07-30T00:00:00Z
updated: 2026-07-30T00:00:00Z
---

# models_computation/L19_immortal_tag_configurations/leads/minimal_gap_object/evidence

[[models_computation/L19_immortal_tag_configurations/leads/minimal_gap_object/_index|..]]

[[models_computation/L19_immortal_tag_configurations/leads/minimal_gap_object/evidence/main.py|main.py]]:
entry point; exit 0 = green. Runtime ~2.4 s.

***

Run `python3 main.py`; exit 0 = green. Standard library only, exact integers and
`Fraction` throughout, no input files, no floating point, deterministic (two runs
produce identical output).

The branch tables are **built from the displayed branch formulas**, not read from
any stored artifact, so the run re-derives the compiler rather than replaying it.
Twenty-seven checks print their own claim and the numbers read:

- the decoder \((1+2^x3^y)\bmod6\) separates the four counter statuses and never
  hits 0;
- the offset compiler is step-exact on `doubling` and `zero_test` over
  \([0,7]^2\) and on five adversarial machines over \([0,12]^2\) — self-jump,
  zero target equal to source label plus one, collapsed `DECJZ` targets, a single
  `HALT` state, and a seven-state machine zero-testing both counters — with
  encode/decode round-trips and branch integrality and positivity checked on each
  residue class, 5,925 configuration checks in total;
- \(6Q\) is the least semantic period of every generated table carrying a
  non-`HALT` instruction; the all-`HALT` machine compiles to the identity, of
  modulus 1;
- perturbing one live branch by \(+1\) breaks the step-exactness check;
- the toys' tables carry no branch of affine intercept exactly \(+1\), while the
  zero-target-plus-one machine carries three — the absence is a labelling
  artifact and carries no structural weight;
- the purely multiplicative compiler on `zero_test` has modulus
  \(770=2\cdot5\cdot7\cdot11\), is step-exact on \([0,7]^2\), and has every
  affine intercept zero — the structural form of the sign story;
- the single-completion fence instantiates on 1,458 tuples
  \((p,e,A,B,Q)\) covering all three cases (\(p\mid A\), \(p\mid B\),
  \(p\nmid AB\)): the four demands share one residue class mod \(p^e\), the zero
  outcome forces slope 1, and the nonzero outcome forces a unit-fraction slope
  \(1/\text{base}\ne1\);
- the exact arithmetic criterion is matched against a direct brute-force search
  for the four-point collision over 29,736 tuples \((m,Q,A,B)\) with
  \(m\le60\): **no disagreement**; of the 1,010 tuples surviving both zero tests
  none has prime-power modulus, the least surviving modulus is 6, at 6 every
  surviving base pair splits \(\{2,3\}\) one prime per base, and the compiler's
  own \((6Q,Q,2,3)\) survives for \(Q=1,\dots,32\);
- the exact map is a modulus-2 GCF in both presentations; the modulus-1
  coefficient pairs surviving positivity are exactly those the decidability case
  split assumes; and integers congruent mod 3 of opposite parity witness
  \(\mathrm{GCF}(2)\not\subseteq\mathrm{GCF}(3)\).

The symbolic arguments on the lead are the proofs. This run certifies that the
tables, the collisions, and the slope contradiction are real at every sampled
parameter, and that the compiler survives machines it was not built against.
