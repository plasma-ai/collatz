---
name: models_computation/L114_carry_language_nonregular/evidence/verify
desc: |
  Second-route check for L114, preserved from the fresh-context
  adversarial verification round: a survival-interval calculus
  (backward interval recursion, no BFS) that constructs Nerode
  separation certificates directly and verifies every certificate
  with a raw integer rho walker sharing no code with the builder.
  Certifies class floors 27/720/974 at (3, +-1) and 25/214/738
  at (5, +-1) for C = 1/2/4, plus the growth curve, equality
  probe, and mutation controls. Exit 0 = green (~65 s).
tags: []
sources: []
created: 2026-07-23T22:35:47Z
updated: 2026-07-23T22:35:47Z
---

# models_computation/L114_carry_language_nonregular/evidence/verify

[[models_computation/L114_carry_language_nonregular/evidence/_index|..]]

[[models_computation/L114_carry_language_nonregular/evidence/verify/carry.py|carry.py]]:
The verifier's machinery, written from the statement text alone: a
raw integer rho walker on the verifier side and normalized-carry
Fraction dynamics on the generator side (the two forms cross-check
the normalization derivation), the backward suffix-survival
interval calculus, and the certificate builder/checker pair —
certificates are constructed from interval cuts and re-verified
from raw rho simulation only.

[[models_computation/L114_carry_language_nonregular/evidence/verify/l114_sweep.py|l114_sweep.py]]:
Driver for the four legs on that machinery: the 12-cell certified
Nerode lower-bound sweep over rigs (3, +-1) and (5, +-1) at
C in {1, 2, 4}, the class-growth curve at increasing depths, the
strict-vs-non-strict equality probe, and three mutation controls
(corrupted signature bit, wrong-recurrence simulator, duplicate-row
certificate) that must all be caught; `--quick` runs a reduced
sweep.

[[models_computation/L114_carry_language_nonregular/evidence/verify/run.py|run.py]]:
Entry point: runs the frozen sweep in a scratch cwd and supplies
the summary gate the driver lacks — per-cell floors 27/720/974 at
m = 3 and 25/214/738 at m = 5 (both signs), a non-decreasing growth
curve with real growth, zero strict-equality events, and all
mutations caught. Exit 0 = green.

***

**Provenance.** `carry.py`
and `l114_sweep.py`
were written by the fresh-context verifier of the carry band from
the L114 statement text alone, written before any author surface —
_proof.md, evidence code, or outputs — was opened, and are committed
here verbatim. The machinery is a genuinely different second route
to non-regularity: where the page's evidence certifies committed
fooling families, this calculus computes the exact suffix-survival
interval of each state by backward recursion
I(cs) = f_c^{-1}(I(s) cap [-C, C]) and CONSTRUCTS binding-endpoint
separation certificates, each then re-verified by an assumption-free
raw integer rho walk. The certified floors (at least 27, 720, and
974 live classes at (3, +-1) for C = 1, 2, 4; at least 25, 214, and
738 at (5, +-1)) exceed the committed 24/40-class horizons by more
than an order of magnitude at the larger bounds.

**Running it.** `python3 run.py` (~65 s; exact integer arithmetic in
every verdict): runs the preserved sweep in a scratch directory and
gates on the certified floors, the growth curve, the zero-equality
probe, and the mutation controls — the preserved driver asserts per
certificate but does not gate its own summary, so the wrapper
supplies the gate. `python3 l114_sweep.py --quick` runs a reduced
sweep (~8 s) without the wrapper's floor gate.
