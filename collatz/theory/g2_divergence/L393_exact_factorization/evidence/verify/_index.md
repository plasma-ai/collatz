---
name: theory/g2_divergence/L393_exact_factorization/evidence/verify
desc: 'Independent verify lane for L393: the adopted steward harness verify_l393_ab.py, structurally disjoint from evidence/main.py -- exhaustive Boolean cell-model enumeration over all 16 occupancy masks, raw one-step-T orbit prefixes from its own seed stream, Fraction-only atanh log enclosures with a proved tail bound, and a frozen-byte leg pinning the pre-repair page as the refutation record the repair answers.'
tags: []
sources: []
created: 2026-07-30T15:29:00Z
updated: 2026-09-05T00:54:50Z
---

# theory/g2_divergence/L393_exact_factorization/evidence/verify

[[theory/g2_divergence/L393_exact_factorization/evidence/_index|..]]

[[theory/g2_divergence/L393_exact_factorization/evidence/verify/staged_record/_index|staged_record/]]: The kernel node's staged L393(a)+(b) statement-correspondence
package, kept in the claim's verify lane as the object of the open
re-audit: the staging README (module digests at filing, the
auditor's reading list, the disclosed safe-direction rendering
choices) and the sentence-by-sentence correspondence note.

[[theory/g2_divergence/L393_exact_factorization/evidence/verify/verify_l393_ab.py|verify_l393_ab.py]]: ...

***

The independent verify lane for L393(a)+(b): a single adversarial
harness, structurally disjoint from the claim's own evidence — it
attacks the factorization by exhaustive Boolean cell-model
enumeration, builds orbit prefixes by raw one-step T iteration from
its own seed set, and encloses every logarithm in exact rational
arithmetic with a proved tail bound. It reads the frozen prose
artifacts only through git show at its explicit pin. Beside it,
staged_record/ keeps the staged statement-correspondence package —
the object of the fragment's open non-author re-audit.

The complete rerun invocation, from the repository root (every bound
parameter is required by the harness and recorded here so the run is
self-contained; exit 0 = green):

```sh
python3 collatz/theory/g2_divergence/L393_exact_factorization/evidence/verify/verify_l393_ab.py \
  --root . --pin a4704788ed8a73ab7c6cef0aa2532ca27a86d24e \
  --seed-count 48 --seed-max 1000001 --seed-state 20260730 \
  --anchor-seed 31 --odd-cap 96 --t-step-cap 8192 --w-max 12 \
  --log-sample-cap 256 --log-terms-cap 512 \
  --log-target-denominator 1000000000000000000000000 \
  --dip-constant 3
```

Expected terminal line: `ALL INSTRUMENT CHECKS PASS` (its trailing
verdict-carrier sentence concerns the pre-repair pin and is historical
provenance). Named failing inputs: `--mutation partition_overlap`,
`--mutation wrong_kill_fd`, `--mutation assert_b_required`,
`--dip-constant 100`, `--log-terms-cap 1`, or a wrong `--pin`.
