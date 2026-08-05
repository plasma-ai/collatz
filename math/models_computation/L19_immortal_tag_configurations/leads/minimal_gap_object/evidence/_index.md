---
name: models_computation/L19_immortal_tag_configurations/leads/minimal_gap_object/evidence
desc: |
  Machine evidence for the minimal-gap object: the residue decoder;
  the offset compiler rebuilt from displayed formulas, step-exact on
  untuned machines, 6Q the least period; mutation falsifiability; the
  sign-site counts; the purely multiplicative compiler; the
  single-completion fence on 1,458 prime-power tuples; the
  modulus-axis facts; the state-sharing fence (solved re-derivation,
  75,005-compiler sweep, least modulus 6 b(P)); and the grade
  boundary (orbit-only witness, profile grid, census).
tags: []
sources: []
created: 2026-07-30T00:00:00Z
updated: 2026-08-05T02:50:54Z
---

# models_computation/L19_immortal_tag_configurations/leads/minimal_gap_object/evidence

[[models_computation/L19_immortal_tag_configurations/leads/minimal_gap_object/_index|..]]

[[models_computation/L19_immortal_tag_configurations/leads/minimal_gap_object/evidence/checks/_index|checks/]]: Exact-arithmetic check programs for the lead's fences and repairs:
the repaired modulus-1 identity, totalization bridge, and
coupled-6Q scope; the bounded-microcode masking and radical fence
probes with the repaired T' threshold; the two-adic island probe;
the five-class floor, screen, and decidable checks; b(U_2) from its
table; and the leg-B orbit check — with planted-fault mutation
audits that must exit nonzero.

[[models_computation/L19_immortal_tag_configurations/leads/minimal_gap_object/evidence/data/_index|data/]]: Committed input data for the minimal-gap object's evidence: the
transcribed instruction table of Ivanov's U_2, the one input the
driver reads rather than derives; the checks recompute its
270-class bisimulation quotient from this table.

[[models_computation/L19_immortal_tag_configurations/leads/minimal_gap_object/evidence/main.py|main.py]]:
entry point; exit 0 = green. Runtime a few minutes (`--quick`: a few seconds,
minute-scale sweeps skipped).

[[models_computation/L19_immortal_tag_configurations/leads/minimal_gap_object/evidence/verify/_index|verify/]]: Preserved disjoint verifier leg and candidate refuted-as-stated record for MINGAP's frozen evidence surface.

***

Run `python3 main.py`; exit 0 = green. The full run is the check; `--quick` is
a smoke test that skips the two minute-scale sweeps (sections 11 and 13's
profile grid and census) and section 12's three-state half. Standard library
only. Every load-bearing predicate uses exact integers or `Fraction`;
floating conversion, where present, is report formatting only and never feeds
a check. Runs are deterministic (two runs produce identical output). Section 14 reads the committed input
`data/u2_machine.json`; all other tables are derived. Helper legs live in
`util/` and are driven by `main.py`, which writes their JSON reports to
`output/`.

The branch tables are **built from the displayed branch formulas**, not read from
any stored artifact, so the run re-derives the compiler rather than replaying it.
The checks print their own claim and the numbers read:

- the repaired modulus-1 identity, the missing totalization bridge, and the
  coupled-\(6Q\) scope are checked exactly, with three killing scratch-copy
  mutations;
- the bounded-microcode denominator/masking and radical probes run at
  prime-power and composite moduli; a fresh exact checker guards T′'s
  valuation threshold and refutes the former pointwise reading of G
  with exact `Fraction` ratios; both
  original probes' planted-fault twins must exit nonzero;
- the one-step two-adic-island obstruction is checked on 1,024 exact
  reachable four-point cells, and decrement erasure is a killing fault twin;
- the decoder \((1+2^x3^y)\bmod6\) separates the four counter statuses and never
  hits 0;
- the offset compiler is step-exact on `doubling` and `zero_test` over
  \([0,7]^2\) and on five adversarial machines over \([0,12]^2\) — self-jump,
  zero target equal to source label plus one, collapsed `DECJZ` targets, a single
  `HALT` state, and a seven-state machine zero-testing both counters — with
  encode/decode round-trips and branch integrality and positivity checked on each
  residue class, 5,925 configuration checks in total;
- \(6Q\) is the least semantic period of every generated coupled-\(6Q\) table carrying a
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
  \(\mathrm{GCF}(2)\not\subseteq\mathrm{GCF}(3)\);
- the four rich \(2^x3^y\bmod6\) buckets reconstruct the exact six-phase
  forced-slope table for labels congruent modulo \(Q\), and every compatible
  pair has the same instruction type;
- all 22,400 alleged DEC-target escapes on \(Q=1,\ldots,32\),
  \(|k|\le12\), both counters, and all 25 ordered instruction-type pairs have
  zero type-mismatch survivors;
- the precise mutation left open by the former fence is live under the old
  same-status equations (source-label gap 18, target gap 9) but is rejected by
  the phase-3 cross-status comparison when its target types are changed to
  `HALT`/`INC(0)`;
- a non-vacuity cascade with six states, \(Q=3\), and modulus 18 realizes
  source-label gaps \(m,m/2,m/6\): one integral positive affine rule per residue
  fits the complete representative set, and the resulting table is step-exact
  on all 486 configurations in \([0,8]^2\); each paired state is bisimilar, as
  the symbolic theorem predicts;
- the sharing fence is re-derived independently (`util/relations.py`): with the
  GCF coefficients and target labels as unknowns, exact Gaussian elimination on
  the full \([0,5]^2\) grid *solves* for the slope table (deriving \(p=1\) as
  the unique unforced bucket), the six-phase compatibility table, and the
  forced target relations \(\ell_{t.\mathrm{inc}}-\ell_{s.\mathrm{inc}}=P_iQh\),
  \(\ell_{t.\mathrm{nz}}-\ell_{s.\mathrm{nz}}=Qh/P_i\),
  \(\ell_{t.0}-\ell_{s.0}=Qh\) — nothing hard-coded, every verdict invariant
  in \(Q\) and \(C\);
- the non-vacuous whole-compiler sweep (`util/compiler_sweep.py`): five
  declared cells (\(q\in\{2,3\}\), \(Q\) up to 3, labels over \([-6Q,6Q]\),
  12,419,692 raw candidates with the forced counts pinned) yield **75,005**
  genuinely table-compatible compilers; none contains a congruent
  non-bisimilar pair; at \(Q=1\) every compatible machine has exactly one
  bisimulation class; the nine-representative filter agrees with the full
  \([0,6]^2\) grid on every instance; and four detection-power controls fire
  (including all six single-label off-by-one perturbations of the cascade
  breaking its fit);
- the bound is attained: all 169 two-state and all 15,625 three-state programs
  compile at \(Q=b(P)\) with labels equal to the bisimulation class —
  step-exact on \([0,6]^2\), integral and positive on whole classes — so
  inside the coupled \(m=6Q\) discipline the least modulus is exactly
  \(6\,b(P)\);
- the grade boundary: with both states unrestricted all 360 cross-type joint
  systems are inconsistent, while reachability profiles open **6,126** of the
  27,000 (profile, profile, phase, type, type) cases to genuine cross-type
  sharing (`util/profile_escapes.py`); a certified witness (`DECJZ(0)`/`HALT`,
  \(b(P)=2\), six reachable configurations, modulus-6 table integral and
  positive on whole classes) beats \(6b(P)=12\) at the orbit-only grade and
  breaks off the reachable set exactly as the fence requires; the exhaustive
  census (`util/grade_census.py`, `util/grade_quality.py`) counts **3,897**
  such witnesses with truncated orbits and unreachable states excluded, 3,889
  needing no constant rule.

The symbolic arguments on the lead are the proofs. This run certifies that the
tables, the collisions, and the slope contradiction are real at every sampled
parameter, that the compiler survives machines it was not built against, that
the finite phase table closing the DEC-edge gap is exactly as stated — solved
independently as well as reconstructed — that the modulus floor it proves is
attained, and that the closure's grade boundary is real in both directions.
