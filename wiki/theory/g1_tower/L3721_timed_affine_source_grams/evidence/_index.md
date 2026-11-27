---
name: theory/g1_tower/L3721_timed_affine_source_grams/evidence
desc: Exact replay of timed slopes, pinned source fibres, full pair-center and mixed Grams, complete gradients and signed return balances on original integer prefixes.
tags: []
sources: []
created: 2026-10-27T17:58:00Z
updated: 2026-10-27T18:05:42Z
---

# theory/g1_tower/L3721_timed_affine_source_grams/evidence

[[theory/g1_tower/L3721_timed_affine_source_grams/_index|..]]

[[theory/g1_tower/L3721_timed_affine_source_grams/evidence/main.py|main.py]]: ...

***

From the repository root run:

```sh
uv run --no-sync python wiki/theory/g1_tower/L3721_timed_affine_source_grams/evidence/main.py
```

Allow three minutes, one thread and 4 GiB. Default and `--quick` run
the same full finite domain. No output files are written. Integer and
rational arithmetic is exact; checks use `tools.Checker` and stay active
under `python -O`. The checked Bareiss linear solver is imported by
file-relative path from L3717's evidence; no private inputs are needed.

The driver reconstructs all graph terms and full polynomial products.
It checks the source-9 bidisk witness with both norms and its same-word
source-1033 control; six core/collision cases; the local divisibility
identity on 896 states; and a formal mixed-word model, explicitly with
four separate finite realizers. Timed slope triples are exhausted on
all length-13 words over {1,3}, all length-13 words over {1,5}, and
all length-six words over {1,3,5,7,9}. No toll label separates those triples.

`assets/cases.json` retains exact witness values for eight scalar
and eight separate-center tests at sources 9,1033,33,123,27,65535
and the signed/quinary controls. It also retains five joined carry and
repeated-difference tests, including source 97. Multipliers are regenerated
from the actual orbit and rational normal equations. The full gradients
at sources 65535 and 27 include 327560 and 896110 product coefficients,
respectively; they are all summed in the complete energy. Source 9's
profile gradient is checked against whole-profile stationarity.

Fixed-final-space transport is replayed through every complete return
group for sources 9,123,65535,27, retaining both reference and actual
costs and savings. Periodic controls independently retain h=1-s^p
and complete energy 2+2p. The data are mathematical witnesses of
finite behavior, not cached success outputs. The all-parameter lemma
depends on its prose proof; no finite sample establishes the unresolved
cofinal H1 estimate or changes the author's verification tier.
