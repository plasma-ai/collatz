---
name: theory/models_computation/moving_height_blocks/L9739_four_jump_large_sources/_refutation
desc: |
  Exact inputs and replay obligations for the four-jump counterexamples above 2^500.
tags: []
sources: []
created: 2026-10-28T04:10:00Z
updated: 2026-10-28T04:10:00Z
---

# theory/models_computation/moving_height_blocks/L9739_four_jump_large_sources/_refutation

***

**Verification record.** Author-recorded exact finite computation from the
stated shortcut definition. No literature result is a premise.

One source is the integer

```text
4112904845478194281403881197484808526596100199840871654518158057264717017641989475185062442734861277269655798914444192897431586290092453958399161270271
```

It is at least 2^500. With J(n)=T^(bitlength(n))(n), its first four
J endpoints are at least this unchanged original source and its fifth is
smaller. The shared checker performs every shortcut step with exact
integers and verifies those comparisons. Eight further sources are retained
in `../evidence/assets/witnesses.json` under `EFS_5_1_ft_5`.

The complete runnable obligations are described in the
[[theory/models_computation/moving_height_blocks/evidence/_index|shared evidence index]].
This refutes the bound stated on the card. It neither proves convergence
for every source nor identifies a minimal counterexample to that bound.
