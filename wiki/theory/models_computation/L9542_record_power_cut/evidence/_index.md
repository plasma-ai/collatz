---
name: theory/models_computation/L9542_record_power_cut/evidence
desc: "Exact rational renewal and cut tests, native record counterfamilies and source-budget controls."
tags: []
sources: []
created: 2026-10-28T05:32:03Z
updated: 2026-10-28T05:32:03Z
---

# theory/models_computation/L9542_record_power_cut/evidence

[[theory/models_computation/L9542_record_power_cut/_index|..]]

[[theory/models_computation/L9542_record_power_cut/evidence/main.py|main.py]]: ...

***

From the repository root:

```sh
uv run --no-sync python wiki/theory/models_computation/L9542_record_power_cut/evidence/main.py
```

The default check uses Python integers and rational numbers. It computes
strict inverse trees and independently recognizes first-record parents by
forward native replay at every endpoint through 2048. It checks the kernel
renewal at $\beta=63/64,s=2$, the max-plus depth identity and the square-root
cut identity. It checks distinct cut sources and the source band at every
endpoint through 32768, with exact pressures at $\beta=1/2$ and
$t=2,8,32,128,1024$. All parameters and source families are in `main.py`.

Expected output is four successful checks. The renewal range contains 4815
native vertices; its largest parent set has 68 entries at 1619. The only
nonempty square-root cut roots through 32768 are
$2,890,1079,1619,2429,3644,4616$. Except for 2, each passes $Q<1$ at $t=2$
and has a single term above one at every tested $t\ge8$. These are finite
observations, not counterexamples to an eventual bound.

Native counterfamilies support L9544 and the source-budget discussion in
the research sketch. The checker also retains the stated $3x-1$ and
$5x+1$ cycles. Exact mechanical parsing uses the declared helpers under
`wiki/theory/models_computation/L9541_exact_guarded_composition_certificates/evidence/util/`.
There are no external datasets or scratch dependencies. Runtime is usually
under one minute. `--quick` reduces the renewal range to 256 and cut range
to 4096 and reports those ranges; the specified family and cycle checks
remain. Any failed obligation exits nonzero, including under `python -O`.

No finite check establishes the uniform passage-time premise, eventual
contraction, arbitrary-path charge, or the boundedness target. The infinite
claims rest on their exposed author proofs.
