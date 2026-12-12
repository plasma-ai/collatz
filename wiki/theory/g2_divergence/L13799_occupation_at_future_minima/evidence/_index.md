---
name: theory/g2_divergence/L13799_occupation_at_future_minima/evidence
desc: |
  Check the order twelve spectral bound and the two
  inequalities for its use on growing profiles.
tags: []
sources: []
created: 2026-12-12T14:08:14Z
updated: 2026-12-12T14:08:14Z
---

# theory/g2_divergence/L13799_occupation_at_future_minima/evidence

[[theory/g2_divergence/L13799_occupation_at_future_minima/_index|..]]

[[theory/g2_divergence/L13799_occupation_at_future_minima/evidence/main.py|main.py]]: ...

***

Run from the repository root.

```sh
uv run --no-sync python wiki/theory/g2_divergence/L13799_occupation_at_future_minima/evidence/main.py
```

Both modes check all entries. The calculation uses the
certificate routine of
[[theory/spine_potential/L13630_base2_spectral_transfer_operator/evidence/_index|L13630]]
at level eleven, order twelve and weight $41/25$. It
reconstructs the vector from those inputs. Only the final
integer inequalities and rigorous bounds on logarithms
are needed in the proof.

The check covers the finite input to Section 1 of the proof.
The count of orbit images and the use of the Subspace
Theorem are analytical.
