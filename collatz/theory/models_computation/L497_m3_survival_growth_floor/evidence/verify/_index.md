---
name: theory/models_computation/L497_m3_survival_growth_floor/evidence/verify
desc: |
  Second-route check for L497, preserved from the fresh-context
  adversarial verification round: an independent rebuild of the
  circle-partition machinery (own breakpoint comparator, wrap-aware
  arc membership, collapse-optimized colsum DP) that recomputes both
  certificate constants B(3,512) and B(5,256) from scratch -- 144-
  and 77-digit integers matching the page's machinery exactly -- and
  checks the final floors against the verifier's own DP counts.
  Exit 0 = all legs pass, ~5 s.
tags: []
sources: []
created: 2026-07-23T18:20:00Z
updated: 2026-09-05T00:54:50Z
---

# theory/models_computation/L497_m3_survival_growth_floor/evidence/verify

[[theory/models_computation/L497_m3_survival_growth_floor/evidence/_index|..]]

[[theory/models_computation/L497_m3_survival_growth_floor/evidence/verify/N_counts.json|N_counts.json]]: ...

[[theory/models_computation/L497_m3_survival_growth_floor/evidence/verify/iv_l437.py|iv_l437.py]]: ...

[[theory/models_computation/L497_m3_survival_growth_floor/evidence/verify/iv_survival.py|iv_survival.py]]: ...

[[theory/models_computation/L497_m3_survival_growth_floor/evidence/verify/run.py|run.py]]: ...

***

**Provenance.** `iv_l437.py` was written by the fresh-context
verifier of the survival family from the L497 statement text alone
and is committed here with two filing-time repairs required by the
self-containment law -- the verifier's machine-local staging path
replaced by `tempfile.gettempdir()` (in both committed scripts) and
a session-memory reference dropped from `iv_survival.py`'s
docstring; the verification logic is byte-untouched. Frozen as
repaired before any author surface was opened. Its legs:
window-equals-block with interiority and the
superset claim for m in {3, 5} at L in {3, 5, 8, 13} to j <= 1500
plus spot checks at the certificate lengths L = 512/256; colsum
monotonicity in the excess (including a naive-recomputation diff);
the small-L floor formula against cached counts; the from-scratch
recomputation of B(3,512) and B(5,256) with the threshold
inequalities B(3,512) 10^512 > 19^512 and B(5,256) 50^256 > 99^256;
the final floors at every k <= 600/700; the exponent algebra; and a
planted-mutation leg (a lax excess floor must be caught).

**Inputs.** `N_counts.json` is the verifier's own DP survival counts
N3, N5 for k <= 700,
produced by the also-committed `iv_survival.py` (its `dp_N`; the
file is the verifier's word-side implementation)
-- so the floor comparison is against counts the page's author never
touched. `run.py` regenerates the cache from `iv_survival.dp_N` if
it is ever missing.

**Preserved labels.** The preserved checker's internal `L437` labels are the
ledger id this claim carried when the checker was written (now `L497`), and
the `L432`/`L433`/`L438` labels in the preserved `iv_survival.py` header are
the ids its statement sources then carried (now `L492`/`L493`/`L498`); the
checks themselves are never edited under the verify-leg law of
`wiki/anatomy.md`, so the labels and the checker filenames are preserved
rather than rewritten.

**Running it.** `python3 run.py` (~5 s; exact bigint arithmetic;
exit 0 = green). The runner stages the cache into a temporary
directory so the checker's `B_values.json` byproduct never lands in
the tree.
