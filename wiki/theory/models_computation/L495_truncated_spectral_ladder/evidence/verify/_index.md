---
name: theory/models_computation/L495_truncated_spectral_ladder/evidence/verify
desc: |
  Verify leg for L495, preserved from the fresh-context
  adversarial verification round: the full 44-rung grid re-derived
  on the verifier's own engine, preserved -- Berkowitz characteristic
  polynomials, own Sturm isolation, primitivity at every rung,
  strict envelope in two forms, strict rung monotonicity by interval
  separation, the per-rung gap at all 12 shared flagship rungs by
  the exact 65th/7th-power comparison, and slope-1/2
  m-independence. Exit 0 = zero violations on the statement grid.
tags: []
sources: []
created: 2026-07-23T20:10:00Z
updated: 2026-09-05T00:54:50Z
---

# theory/models_computation/L495_truncated_spectral_ladder/evidence/verify

[[theory/models_computation/L495_truncated_spectral_ladder/evidence/_index|..]]

[[theory/models_computation/L495_truncated_spectral_ladder/evidence/verify/l434.py|l434.py]]: ...

[[theory/models_computation/L495_truncated_spectral_ladder/evidence/verify/l435.py|l435.py]]: ...

[[theory/models_computation/L495_truncated_spectral_ladder/evidence/verify/run.py|run.py]]: ...

***

**Provenance.** `l435.py` was written by the fresh-context verifier
of the spectral band from the L495 statement text alone, completed
before any author surface was opened, and is committed here
verbatim. It imports the same verifier's preserved L494 engine
(`l434.py`,
committed alongside so the estate is self-contained; the identical
file is preserved as L494's own second route).

**Harness-bug disclosure.** The preserved `mut` phase carries the
verification round's disclosed defect verbatim: its bracket-swap
probe was written as a Python chained comparison
(`F(5) < F(4) is False`), which evaluates to False and so reports
the planted swap as undetected -- a bug in the mutation harness,
not in any mathematical leg. The verifier diagnosed it during the
round and re-planted the swap through `run_ladder` with a reversed
ladder, which the real code path detected; that re-plant ran
outside the preserved file, so the file keeps its honest defect. The
gate therefore runs the `p1` phase (the statement grid), where
violations were and are zero; `mut` remains runnable by hand as a
record.

**What it re-establishes.** All 44 rungs of the statement grid with
per-rung squarefree chi, isolated dominant roots, and primitivity
exponents including the E = 1 cells (the machinery behind the
tightened primitivity clause); the strict envelope in both the
refined-interval and zero-Sturm-count forms; strict monotonicity at
every consecutive rung pair including the 10 -> 16 -> 20 jumps; the
per-rung m = 3 vs m = 5 gap at all 12 shared flagship rungs; and
slope-1/2 one-ladder m-independence. The `orig` phase extends every
clause to interpolating rungs E = 11..15 on both flagships and a
53/84 next-convergent spot ladder.

**Preserved labels.** The preserved checker's internal `L435` labels are the
ledger id this claim carried when the checker was written (now `L495`), and
the `L434` labels in the preserved engine it imports are the id that sibling
claim then carried (now `L494`); the checks themselves are never edited under
the verify-leg law of `docs/anatomy.md`, so the labels and the checker
filenames — including the by-filename `l434` import — are preserved rather
than rewritten.

**Running it.** `python3 run.py` (~11 s; exact integer/Fraction
arithmetic in every verdict; exit 0 = green). The preserved script
prints a JSON result object with a violations list and carries no
exit discipline of its own, so the wrapper parses the list and
fails if it is nonempty. Full phases by hand:
`python3 l435.py all` (~37 s, includes `orig` and `mut`).
