---
name: theory/models_computation/annular_gluing/L5741_unbounded_reverse_shell
title: "Literal reverse shells survive every fixed depth"
desc: "An explicit positive integer family survives arbitrarily long all-one reverse shells with strict ballot and the tested common-gain floors, outside critical original height."
tags: []
sources: []
id: L5741
statement: "For every integer J>=5, let z=2*3^J-1 and x_j=2^(j+1)*3^(J-j)-1 for 0<=j<=J. Then x_0=z, each x_j=(2*x_(j-1)-1)/3 is an odd integer at least 33, and the literal reverse word of J ones has B_j=j and c_j=9j>0. It satisfies c_j>=23 whenever B_j>=11, and hence also the gain floor 4. Its original source x_J=2^(J+1)-1 has A_J=J<H(x_J). Thus no fixed-depth shell-extinction rule using only these conditions excludes all anchors; this family does not satisfy the critical original-height condition."
status: proved
tier: 0
depends_on: []
created: 2026-10-27T18:00:00Z
updated: 2026-10-27T18:14:49Z
---

# Literal reverse shells survive every fixed depth

[[theory/models_computation/annular_gluing/_index|..]]

[[theory/models_computation/annular_gluing/L5741_unbounded_reverse_shell/_proof|_proof]]: An explicit positive integer family survives arbitrarily long all-one reverse shells with strict ballot and the tested common-gain floors, outside critical original height.

[[theory/models_computation/annular_gluing/L5741_unbounded_reverse_shell/evidence/_index|evidence/]]: Exact finite replay with explicit coverage, integer arithmetic and no independent-verification claim.

***

The [argument](_proof.md) establishes the displayed statement at author
standing. No independent review or proof of integer P16 is claimed.

The [[research/models_computation/annular_gluing/finite_horizon/unit_carry/source_height/closure|source-height closure analysis]] explains the
uniform exclusion gap and the scope of the failed repairs.

## How to verify

From the repository root:

```sh
uv run --no-sync python wiki/theory/models_computation/annular_gluing/L5741_unbounded_reverse_shell/evidence/main.py
```

The [evidence specification](evidence/_index.md) states the exact coverage.

## Roadmap

The stated result is author-recorded, tier 0. Uniform exclusion of all
coherent original-source cells remains open; it is not inferred from these
finite constructions or examples.
