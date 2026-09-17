---
name: theory/models_computation/L347_automatic_certificate_kills/evidence
desc: |
  Machine evidence for L347: family and block form re-derived
  (|F| = 2587, cmax = 35, exact u (0,0)^t v at every window point),
  the solver-free 3-state kill (4.25M complete machines, zero
  survivors at all six exponents, relaxed-closure variant, the exact
  40-survivor residue control at m = 33), the collapse lemma
  forward/backward with mutation controls, pumping mechanics on
  random machines, the two-state control, and pinned-asset
  consistency for the SAT-derived N = 4 window. Quick ~5 s, full
  ~30 s.
tags: []
sources: []
created: 2026-07-23T21:23:11Z
updated: 2026-09-05T00:54:50Z
---

# theory/models_computation/L347_automatic_certificate_kills/evidence

[[theory/models_computation/L347_automatic_certificate_kills/_index|..]]

[[theory/models_computation/L347_automatic_certificate_kills/evidence/main.py|main.py]]: ...

***

Entry point `main.py` (`--quick` for the reduced sweep). The leg
inventory, expected verdicts, and the re-run/pinned split for the
N = 4 window are documented in the module docstring and on the claim
page. Exit 0 iff all checks pass; exact integer arithmetic in every
verdict-bearing path; deterministic (fixed seeds).

`main.py` imports the shared `tools` package and `numpy`; the second
is not in the repository's dependency groups, so supply it on the
command line. From the repository root:

```sh
uv run --no-sync --with numpy python collatz/theory/models_computation/L347_automatic_certificate_kills/evidence/main.py
```

Add `--quick` for the reduced sweep (about 5 s); the full run takes
about 30 s. The battery was exercised with numpy 2.5.3; no
verdict-bearing path depends on the numpy version. The fixed-seed
sweeps draw their random words, chain pairs and machines through
`numpy.random.default_rng`, so a numpy release with a different
generator stream would change which samples the properties are
checked on, not the properties or the exact integer arithmetic.

The pinned inputs under `assets/` are provenance records of the
original SAT-derived window runs (N = 3 and N = 4 verdicts + cores)
and the nine-obligation core used by the residue control; `main.py`
checks their consistency against the re-derived family but does NOT
re-establish the twelve N = 4 UNSAT verdicts — that requires a SAT
solver (see the claim page's scope note).
