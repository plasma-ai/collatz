---
name: theory/g1_tower/L3462_quotient_contact_price/evidence
desc: Fifteen exact successive quotient updates verify the scalar defect variance and an all-direction norm price below eighteen bits.
tags: []
sources: []
created: 2026-10-27T14:58:22Z
updated: 2026-10-27T14:58:22Z
---

# theory/g1_tower/L3462_quotient_contact_price/evidence

[[theory/g1_tower/L3462_quotient_contact_price/_index|..]]

[[theory/g1_tower/L3462_quotient_contact_price/evidence/main.py|main.py]]: ...

***

Run from the repository root:

```sh
uv run --no-sync python wiki/theory/g1_tower/L3462_quotient_contact_price/evidence/main.py
```

For the retained burst source at $D=80$, the driver constructs the full
contact kernels for $L=145,\ldots,160$ independently. It computes each
old residual and restricted dual norm and checks the predicted metric
against the new exact quotient. It verifies the determinant ratio,
the source dimension changes, each of the first fourteen squared norm
prices below 16, and the full product below $2^{36}$.

The driver imports `util/quotient.py` from
[[theory/g1_tower/L3461_projective_source_quotient/evidence/_index|L3461's evidence]], where the actual source inputs, size bounds, root-guard failure and captured controls are also checked. Default and `--quick` run the same finite collection within a minute. No scratch input or output cache is required, and checks remain active under `python -O`.
