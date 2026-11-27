---
name: theory/spine_potential/L1543_finite_positive_inverse_spectrum
desc: Each positive endpoint has a finite bounded-cost inverse spectrum, while properness of its physical minimum remains equivalent to no divergence.
tags: []
sources: []
id: L1543
statement: |
  For the shortcut 3x+1 map, let E(y) be all finite binary words v,
  including the empty word, with length s, odd count p and affine carry
  C_v such that 3^p divides 2^s*y-C_v, for a positive integer y.
  Put c(v)=2^s/3^p. For each real C>0 there are only finitely many
  v in E(y) with c(v)<=C. Thus V(y)=min_{v in E(y)} c(v) is attained,
  1/y<=V(y)<=1, and V(y)=1 when 3 divides y. The physical value
  h(y)=y*V(y) tends to infinity as y tends to infinity through positive
  integers if and only if no positive orbit diverges. If divergent
  sources exist and n_* has their minimum normalized completion L_*,
  then for y_t=T^t(n_*) and A_t=3^O_t/2^t one has
  V(y_t)=1/A_t and h(y_t)=y_t/A_t increasing to L_*.
  No effective bound on the last admissible word length or properness
  of h is asserted.
status: proved
tier: 0
depends_on: [L1542]
created: 2026-10-26T10:05:00Z
updated: 2026-10-26T10:21:39Z
---

# theory/spine_potential/L1543_finite_positive_inverse_spectrum

[[theory/spine_potential/_index|..]]

[[theory/spine_potential/L1543_finite_positive_inverse_spectrum/_proof|_proof]]: A finite source interval and increasing cycle-repeat costs prove local finiteness; the minimum divergent completion determines global scope.

***

Finite inverse spectra at a fixed endpoint do not give uniform control
as that endpoint moves along one actual orbit. The physical source bound
is the unresolved part of that comparison.

**Standing.** Author-recorded, tier 0; no independent review or Lean
verification. The complete proof is in [_proof.md](_proof.md).

**Dependency roles.**
[[theory/spine_potential/L1542_positive_source_height_envelope/_index|L1542 supplies the positive integer guard and the finite attained minimum completion of divergent sources]].
Its L6000 input is used only in the divergent-completion implications.

**How to verify.** Read the finite-source and cycle-repeat argument,
then check the exact scope of each properness implication. The finite
examples and controls run from the repository root with:

```sh
uv run --no-sync python -O wiki/research/spine_potential/adjacent_pair_trace/arithmetic_correction/inverse_height_spectrum/evidence/main.py
```

The
[[research/spine_potential/adjacent_pair_trace/arithmetic_correction/inverse_height_spectrum/_index|inverse-height sketch]]
uses the minimum-completion identity to state the missing improving-word
construction. The computation supplies no such construction in general.

## Roadmap

The stated local finiteness and equivalences are proved at author
standing. A moving-endpoint gain with bounded physical source is open;
fixed-endpoint bounded-cost words are eventually absent at large odd count.
