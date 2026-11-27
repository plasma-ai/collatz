---
name: theory/models_computation/source_elimination/L5496_changed_companion_exits/evidence
desc: "Exact finite regressions of affine prefixes, native guards, original exponent lifts, terminal words and control cycles."
tags: []
sources: []
created: 2026-10-27T10:20:00Z
updated: 2026-10-27T10:23:03Z
---

# theory/models_computation/source_elimination/L5496_changed_companion_exits/evidence

[[theory/models_computation/source_elimination/L5496_changed_companion_exits/_index|..]]

[[theory/models_computation/source_elimination/L5496_changed_companion_exits/evidence/main.py|main.py]]: ...

***

Run `main.py` from the repository root with `uv run --no-sync python`.
The default full check takes a few seconds and uses exact integer and
rational arithmetic. Required inputs are generated from the formulas in
the owning proof. Disposable JSON reports are written only under ignored
`output/`; they are not evidence inputs.

The q panel covers0 through24 and all three endpoint valuations. Terminal
panels cover q=3..11,k=0..9 and q=0..11,h=3..18. The three-value panel
covers r=1..40 and eligible odd C<=101, retaining U=1 mod3. The checks
construct actual original exponent congruences rather than substituting
small A for the original family. The four native control cycles remain
intact. A separate exact guard checks permanent-domination failure.

The [claim proof](../_proof.md) supplies the unbounded deductions and the
explicit B>=72(L+1) early-rank guard. Finite counts, binary guard sizes and
cached success reports give no global original-source exhaustion theorem.
