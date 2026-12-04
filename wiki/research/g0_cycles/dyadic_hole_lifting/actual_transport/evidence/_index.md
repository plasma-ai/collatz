---
name: research/g0_cycles/dyadic_hole_lifting/actual_transport/evidence
desc: "Exact transport, affine-response and cluster certificates, literal counterexamples and native controls."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-12-04T04:00:12Z
---

# research/g0_cycles/dyadic_hole_lifting/actual_transport/evidence

[[research/g0_cycles/dyadic_hole_lifting/actual_transport/_index|..]]

[[research/g0_cycles/dyadic_hole_lifting/actual_transport/evidence/main.py|main.py]]: ...

***

From the repository root run:

```sh
uv run --no-sync python wiki/research/g0_cycles/dyadic_hole_lifting/actual_transport/evidence/main.py
```

The full deterministic check uses exact integers and Fractions, gmpy2 for
fast literal numerator construction, the repository Python environment,
and local helpers and fixed inputs. Expected runtime is
a few minutes. No quick mode is supplied. Every subordinate check runs with
optimized Python and explicit failure guards; cached output supplies no warrant.
Disposable JSON output goes under ignored `output/`. The original literal
words, types, permutations, closing exponents and long-return witness are in
`assets/literal_inputs.json`. Complete LOW and periodic words, comparison
labels and small exact affine coefficients are in
`assets/residual_inputs.json`; large rational gaps are reconstructed.
`assets/cluster_inputs.json` pins eight descent fixtures and the relaxed-sign
counterexample. The other cluster legs enumerate the fixed windows stated in
their code over those existing words; they do not consume search logs.
No private path or prior process is required.

| Leg | Exact domain and role |
| --- | --- |
| `psi_bod_certificate.py` | 162239 expanded-window triples with n<=400 and all parity-compatible n<=F<=3n; the 42136 BOD-density triples are included. Integer powers check the 1.01 height window. Only E1/E3 collide. The analytic reduction in L8603 makes this a complete finite remainder, not extrapolation. A separate 31245-value Fraction computation checks the class formula. |
| `word_forcing_certificate.py` | 32587 different equal-total word pairs through length 9; 100 E3 constant defects; the overlap counterexample; all four native cycles. These verify identities and sharpness, not universal word enumeration. |
| `nonzero_ll_probe.py` | Rebuilds the pinned K=41 positive closed source, both actual primitive forms, signed units, full affine BT and AMP, and the exact nonzero close projection. It performs no discovery search. |
| `periodic_nonzero_ll.py` | Certifies the 121-point rotation cover, 16 cyclic formula checks over all terminal remainders, and actual witnesses at K=306 and K=15601. The infinite-family conclusion uses L8604's analytic phase argument. |
| `endpoint_regressions.py` | Rebuilds all 93419 retained ratio comparisons and 66223 actual amplitudes, including divisor and orientation checks. Keeps the long-return pair (9,153,283)/(5,154,284), its projected pair (10,5), and nonunit scalar 25185954575304774473045/486. These finite zero gaps do not imply universal zero gaps. |
| `pt_structure.py` | Four literal sources, 15615 actual matches and 1482 pure-unit terminal presentations; all 29 potential odd shifts retained. The realized shifts are -1,23,35,53. There are 912 strict shifted states and no distinct close gap. The complete initial 32-row local catalog fails for the 123 positive-shift matches. |
| `pt_support_bound.py` | 528 exact boundary cases covering both large-gap thresholds, both signs and ternary branches, including 65 nonunit primitive divisors. L8605's inequalities, not this sample, give the universal support bound. |
| `pt_integer_decoder.py` | All five inverse block formulas, the entire six-state trapping remainder and 28 nonfixed members of the 29-shift sample. No exhaustion of all local roots is claimed. |
| `pt_unit_shapes.py` | All formal full-span phase shapes at one through four blocks: 13,171,2327,17043 cases and 4,0,48,192 unit slopes. These are local formal shapes, not actual full-source matches. |
| `pt_shift_forks.py` | Two-sided congruence compatibility on the sampled shifts, with actual past residue 2 modulo 3 and interior positions only. Surviving negative-shift forks show that compatibility alone does not give the four-shift classification. |
| `pt_core_transport.py` | 27 forward and 23 backward integral transports, 2040 exact word cylinder masses, the -45 nonfixed virtual zero, the long -3 predecessor exception, and all four native controls. |
| `mixed_tail_certificate.py` | Exact integer enclosure of log2(3), every DENS/parity pair through length 35 for the proof-bearing separation by 1/26, and the analytic length-36 threshold. All 625 K17 words for 12500 ternary and 15000 binary decoder tests, with no true-word input to the ternary decoder. These decoder tests alone do not prove the asymptotic probability bound. All four native cycles retain their shifted constants. |
| `residual_certificate.py` | 48 fixed close comparisons on two complete BOD sources and three additional nonperiodic-root witnesses: actual coefficients, units, primitive divisors, full affine identities, and exhaustive zero-subset/remainder optimization for the recorded expansions. All 306 labels are checked for pair nonprojection on each witness; canonical/bounded nonprojection is checked only on the first 28 labels, with inactive anchors and coalescing labels. Also checks an independent strict original pair in each source. |
| `residual_certificate.py`, periodic and adaptive legs | Four fixed periodic-prefix sources with 3654,572,578,162 common-phase forms. The divisor-five gap is checked against every pair on its full 306-label source. Binary padding on 1177 retained close comparisons, of which its sufficient threshold pays 508. All 28 adaptive expansions, including six actual large-divisor cases. Four separate PS severe-loss inputs and the PS six-label root, without claiming they are BOD. |

The additional `cluster_certificate.py` leg runs these fixed domains, with
all subordinate processes checked under optimized Python. It deletes old
result files before each run, and no claim reads cached success.

| Leg | Exact domain and role |
| --- | --- |
| `affine_responses.py` | 51 gap identities, 102 single-form identities and 624 permutation predictions before, within and after support; reconstructs every full cyclic numerator. |
| `wrapped_responses.py` | Four initial strict examples, the long-return full wrapped identity and 12 frozen-recipe permutations; the K17 missing-1/rho counterexample and the odd closing constant negative control. |
| `tagged_expansion.py` | 57 examples, 641 unit tags, 48 minimal zero groups and 168 separated cuts. The observed cut ranges are not a universal bound on minimal S-unit relations. |
| `binary_packets.py` | 99 clusters in 55 examples, including all six large-divisor comparisons and the long return; tests the elementary packet lower bound without discarding lower packets. |
| `response_controls.py` | 28 pair response identities on all four native control cycles, retaining the shifted constants. |
| `pair_projections.py` | 5726 two-upper projections, including 3277 nonzero, and 500 three-upper projections, with both orientations; 517 further native-control projections. |
| `upper_cluster_matches.py` | 3888 actual forms on three fixed sources; 3070 full higher-coefficient matches, including 365 nonzero projections. Equal slopes alone are not used to infer equal intercepts. |
| `three_cluster_projection.py` | The long-return nonunit scalar and complete affine constants; five primitive-pattern counterexamples to eliminating a small middle residual in isolation. |
| `quiet_descent.py` | Eight pinned fixtures, six strict descent margins; a large-bottom fixture and a nonzero high slope are retained as negative controls. |
| `local_ratio.py` | 1785 leading matches on three fixed sources; 1494 zero carries and 291 nonzero carries, all tested nonzero targets negative. Every residual slope and the full rho-dependent error identity is exact. |
| `large_divisors.py` | 1252 actual comparisons with divisor exponents 1024 or 1025; 15 small top and 64 small middle cases; four exact leading/next-term countertests, including the unit-bottom exception. |
| `sign_relaxation.py` | Reconstructs the fixed positive-target witness after replacing exactly one actual normalizer. This particular witness refutes only the unit relaxation; transport_checks.py supplies the actual-normalizer refutation. |
| `repunit_certificate.py` | The complete reduction remainder at lengths at most 63, with 42 same-prime-to-three-part pairs and maximum ternary difference two. The retained analytic argument makes this finite leg proof-bearing. |

The `residual_transport_certificate.py` leg reconstructs its inputs from
`assets/actual_sign_input.json`, `assets/mixed_identity_input.json` and the
previous literal source assets. `assets/mixed_edge_prefixes.json` contains
the complete local obstruction leaves, not cached success output. The
checker enumerates every admissible full prefix, checks unique leaf
coverage, recomputes literal residues and valuations, and checks that all
forced oddness bits lie within the known precision. It derives the two
content caps from those checked leaves.

| Leg | Exact domain and role |
| --- | --- |
| `transport_checks.py` | 164 actual three-cluster matches on two fixed windows, plus the three-comparison chain and the literal R=51/128 witness. Checks actual units, divisors, complete residuals and denominator floors. Also retains 8 singleton and 15 spanning-pair examples and 110 local high cancellations; these are separate finite classes. |
| `terminal_slope_checks.py` | 356 fixed comparisons, including 125 ending at K-1, 214 involving pair/reduced presentations, 2 fallbacks and 3 canceled-label cases. Checks the terminal bound from internal responses alone. Reconstructs the positive integer path giving a full-alphabet constant collision; the path is not closed. |
| `mixed_resonance_checks.py` | 177 actual top matches on K15601: 147 quotient-one and 30 quotient-three cases. Checks the full geometric-quotient middle identity; quotient nine remains in the analytic proof. |
| `transport_controls.py` | All four native cycles, 15 generic affine identities, 3905 complete-map decodings, weighted-word and coincident-scale negative controls, and all 30 short contractions in the declared density superset. |
| `aligned_collapse_checks.py` | A fixed aligned primitive zero-sum form and its exact n*x0 collapse. The constructed first form is explicitly noncanonical; this is no original-family counterexample. |
| `mixed_polynomial_checks.py` | 25 actual mixed high-leading matches in the fixed windows, with the complete q-polynomial identity. Their nonzero K1 values are not extrapolated. |
| `mixed_single_edge_checks.py` | The actual H/L witness with units 1/24 and 1/162 and K1=0; its entire remaining gap satisfies the one-edge exclusion. Also checks the first-defect algebra for r=1,...,20 and the false height relaxation. |
| `mixed_three_edge_certificate.py` | Proof-bearing complete prefix cover: 4 leaves cover 5 words at length 5; 24 leaves cover 490 at length 15. Required precision is at most 7 or 22 bits, giving s_H<=6 or 21. Checks 12 actual forms and the full gap with both uncanceled defects; the H word 11 negative control retains an allowed next 3. |

The controls retain the shifted expressions x-1 for 3x-1 and x+1/3 for
5x+1. The actual sign and bare mixed nonvanishing assertions are refuted by
fixed exact witnesses. No finite test certifies ARB, an external S-unit
or logarithmic-form proof, a practical
asymptotic onset, simultaneous rational avoidance, or L526. The mixed
and tail conclusions use their retained analytic arguments. All mathematical
standing remains author-recorded. The claims and scope are collected in
[[research/g0_cycles/dyadic_hole_lifting/actual_transport/_index|the transport sketch]].

`assets/README.md` describes the files in `assets/`.
