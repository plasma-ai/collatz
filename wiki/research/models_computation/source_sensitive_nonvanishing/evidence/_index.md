---
name: research/models_computation/source_sensitive_nonvanishing/evidence
title: "Exact finite evidence for the source-sensitive tool"
desc: "A deterministic entry point retains positive zero fixtures, every short GE word, full reset endpoints, uniform recurrence tests and native controls."
tags: []
sources: []
created: 2026-10-28T22:54:28Z
updated: 2026-12-04T04:00:12Z
---

# Exact finite evidence for the source-sensitive tool

[[research/models_computation/source_sensitive_nonvanishing/_index|..]]

[[research/models_computation/source_sensitive_nonvanishing/evidence/main.py|main.py]]: ...

***

Run from the repository root:

```sh
uv run --no-sync python wiki/research/models_computation/source_sensitive_nonvanishing/evidence/main.py
```

The default runs every part in one process. Expected runtime is a few minutes on the tested host; slower hosts
may take several minutes.
Python integers, Fraction, SymPy and the repository's python-flint dependency
carry exact obligations. Floating logarithms are diagnostic only.
All obligations use the shared Checker and remain active under
`python -O`; no theorem check uses bare assert. `--part NAME` explicitly requests reduced coverage.
Disposable transcripts and JSON go only to ignored `output/`.

Required exact inputs are in the local helper functions. In particular
the entire gamma vector is retained in `util/fixtures.py`; the long
interleaving periods are deterministically reconstructed from the fixed
integer seed in `util/recurrences.py`. No cached success or private file
is read. Re-entry uses the displayed fixed j and symbolic original
powers, with modular arithmetic only to decide finite bits and valuations.

| Part | Exact coverage |
| --- | --- |
| fixtures | Three positive zero lines, their full original forms, reset expansion through40, and complete native cycles |
| words | All8190 words of lengths1--12, guards, inverse roots, switches, clocks, signed S-unit identities and548862 periodic comparisons |
| height | All4777 eligible words of lengths2--12; exact powered height bounds; Gram-square quotients through length8; structured prefixes through192 and semigroup words through1147 |
| cyclotomic | Products Phi1 through Phi128 at selected indices, all three geometric chart tests, the4096-block interleaving source and complete primitive price |
| rigidity | Four exact semigroup counterexamples and8000 deterministic transformations of the degree-five example |
| separation | Factor-four seed exhaustion through degree7 and unit-value adversaries through degree128, including exact binary-volume rejection |
| filters | All511 nonzero minimum filters of length-nine words, full reset endpoints, quinary native normalizations and delayed indicator overlap |
| charts | Actual finite sources at243/128,9/8,2187/2048 with all native steps and complete original content |
| normal_indices | First-discrepancy determinant identities at normal orders5,17,43, with terminal orders11,56,420 |
| lattices | Full integer kernel membership/rank, weighted dual certificates, pivot minors, sparse relations and periodic-defect controls |
| reentry | One unchanged enormous original, complete finite donor bank, native state updates, failed EE exit, merger at121 and rank above the original price |
| carries | Exact light-supplier counting tail; native two-relation obstruction and sharp backward-return example; nine verified finite zero lattices, with no optimum inferred from reduction |
| quotient_lifts | Four fixed native originals,26 windows,22 normal; actual nonzero lifts, narrow restriction and full primitive original-coordinate prices |
| quotient_index | Same22 normal windows, full rank-two determinant and both exact integer indices; independent lifted images and exact cofactor-bound comparisons through sampled order10000 |
| positive_selection | The fixed L12 integer separator and six explicit semigroup-defect families through L129,B4160; all margins, both normality conventions, complete native originals, clocks and signed repairs |
| endpoint_prices | Exact reset normalization denominators through40; finite source-floor rounding; complete deep native common-endpoint paths below512 |
| staircases | All8190 complete-root words, full primitive content and both nonunit endpoints; all8166 switched tuples pass the stronger finite inequality, plus the two frozen source inputs |

| boundary_content | Every switched complete-root short word, both physical fixtures and50 sources of lengths32--512; exact q^f p^l content, whole nonunits and the exponent-cleared USU-half consumer |
| switch_jumps | Eight native families g=1,2,4,8,16,32,64,128, with both local Z ratios and complete inverse roots |
| completed_runs | All8190 words,69 further completions, whole primitive-vector invariance, exact Z/W constants and the512/243 native flux counterexample |
| affine_codes | All66644 binary output rules through memory5,135168 switch windows over8190 words, all interior nonunits, and the finite Thue image's exact denominator115 |
| bounded_run_words | The paid repetition bound on510 words and frozen fixtures;126 exact collision probabilities; a seeded8192-letter word with3445153 distinct tested windows and its entire native source |
| switch_compression | All8190 words and69 completions, frozen sources,20 long sources and the8192-letter source; primitive variables, weighted content, coefficients, both cutoffs and the fully priced CSU-log finite estimate |
| reset_uniform | All40 whole reset endpoints and expanded tuples, full nonunit products and the separate RSU-half calibration |
| reset_compression | All40 grouped reset endpoints,20 paired-series identities,8 formal state descents, and one ordinary ceil(3y/2) source through8200 transitions |

The positive zero-line inputs are:

1. y0=173654016, word001, F=128X-243, N0=0, next residual128.
2. zeta0=14038596381612258492094717403681372, primitive pair
   (1,-zeta0), value zero at precision126.
3. v0=389961010600340513669297705657816 and
   x0=14038596381612258492094717403681371=zeta0-1, word
   111100000010110001, m=6,d=12, full13-entry gamma of norm
   251299856273, column value -35848908916, source factor1,
   A=115,B=-115v0, content115, primitive(1,-v0), precision126.
   All126 initial native steps and887 steps to1 are replayed.

The complete native control cycles are

```text
3x-1: 5,7,10;
       17,25,37,55,82,41,61,91,136,68,34.
5x+1: 13,33,83,208,104,52,26;
       17,43,108,54,27,68,34.
```

The new fixed positive-cone certificate is L=12, the36-digit word
100001001001011000110100101101101110 and integer separator
(-24,-30,-37,-26,-15,2,20,26,33,39,29). No numerical LP result is
used by the evidence. The explicit family uses a=8,12,20,32,40,64,
b=a+1, with only the digit at2(a+b) changed in the binary semigroup
prefix of length ab. The scripts reconstruct these exact inputs,
including the single earlier inverse step in the a=20 example.

The common-endpoint target is an open interface, not a checked theorem.
All finite sources here are calibration. No finite minimum is promoted
to a global bound, and no changing family of CRT representatives is
treated as one infinite ordinary source. These are author checks, not
independent verification.

The arithmetic inputs are reconstructed by `util/source_inputs.py`:
the same CRT-defined switch families, the fixed seed10907 for the
bounded-run word and its one native source, and the entire40-reset
original. No helper reads a cached JSON result. The reset and GE
candidates pass C=1 only on their stated finite native domains.
The generic ceil(3y/2) control fails the compressed bound and is not a
native Collatz counterexample. Complete proofs and open statements are
retained with L10906--L10915; arithmetic replay confers no independent tier.


Additional retained parts, all included by default:

| Part | Exact coverage |
| --- | --- |
| shadow_identities | Six deterministic finite native histories; two-sided valuations,4000 rational sided-window checks,624 integer polynomial convex-hull norms and the direct zero fixture |
| triple_code | Seeded20000-letter bounded-run word, ten tested factor lengths; full factor-count inequality, with no inference from one early collision |
| shadow_returns | Rational local shadows,120 four-source native bounded-run fixtures,705 allowed return words and3833 edges, all40 entire reset endpoints and the explicit noninterval image |
| collision_rates | Complete native roots of encoded de Bruijn words of orders8,12,14; no repeated2h+2 factor, exact rational leverage margins and full clocks |
| sourcewise_height | All277 prefixes of three unchanged finite roots,270 switched grouped systems, full source and coefficient prices |
| coupled_prefixes | All8190 short words,270 switched prefixes of three unchanged sources,134 selected long prefixes; exact LC/QG inequalities,840 cap-two words and the full periodic comparison price |
| periodic_prices | All305371 distinct periodic-reference pairs and16768 cuts of128 tight finite-source instances; full native contents, both local valuations and original-source transport |
| transport_prices | All8190 short words plus the direct,L4292 and256-letter Thue histories;90458 prefixes and378614 interior windows, complete primitive content and nonunit products |

The checks reconstruct their inputs and write products only through the
owning entry point. Their mathematical scope and proofs are in
[sourcewise height](../sourcewise_height.md), [repetition prices](../repetition_prices.md),
[shadow repairs](../shadow_repairs.md) and [transport prices](../transport_prices.md).
They establish no infinite ordinary source or native height bound.

The two additional parts use only integer and Fraction obligations. Their
179323 and3460034 checks respectively remain active under python -O.
Exact witnesses and deterministic family generators are in their util
modules; neither reads cached output or a private source. Expected additional
runtime is under a minute on the tested host. Their scoped statements are
[the coupled and periodic-comparison prices](../coupled_prices.md).

`util/README.md` describes the files in `util/`.
