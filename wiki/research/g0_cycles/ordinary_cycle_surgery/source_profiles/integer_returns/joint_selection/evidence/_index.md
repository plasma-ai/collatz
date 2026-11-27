---
name: research/g0_cycles/ordinary_cycle_surgery/source_profiles/integer_returns/joint_selection/evidence
desc: "Portable exact inputs and complete finite checks for the native rank floor and joint near-return selection tests."
tags: []
sources: []
created: 2026-10-29T11:00:00Z
updated: 2026-10-29T11:15:22Z
---

# research/g0_cycles/ordinary_cycle_surgery/source_profiles/integer_returns/joint_selection/evidence

[[research/g0_cycles/ordinary_cycle_surgery/source_profiles/integer_returns/joint_selection/_index|..]]

[[research/g0_cycles/ordinary_cycle_surgery/source_profiles/integer_returns/joint_selection/evidence/main.py|main.py]]: ...

***

Run the full author check from the repository root:

```sh
uv run --no-sync python -O wiki/research/g0_cycles/ordinary_cycle_surgery/source_profiles/integer_returns/joint_selection/evidence/main.py
```

It uses exact Python integers and fractions, the repository `Checker`
and standard argument parser, and no third-party optimizer or external
service. Every helper failure raises even under optimization. The full
single-threaded replay takes about 40 seconds and less than 2 GiB;
there is no reduced quick mode. Expected conclusion: four check groups
pass. This is author evidence, not independent review or a uniform
ordinary selector.

`assets/scalar_rank_floor_witness.json` contains the complete forcing-14303
rank-floor word and states, its open fifteen-row prefix, the signed pole
return, and the binary 306-row source with its 29-row open prefix. These
are explicit exact witnesses found by finite searches. The long binary
word is also the source of the neighboring recursive-denominator
`variable_height_carries/evidence/assets/binary_pair_word.json`; the
present retained copy supplies a self-contained exact input to this
construction. All states, counts, divisors, endpoints and old pair
separations are recomputed. No search log or cached success is an input.

`assets/joint_selector_adversary_witness.json` contains the new nonbinary
306-row word, exact forcing and minimum, and the scalar repair at
shortcut phases 378,400. Its bounded search provenance supplies no
warrant: the checker reconstructs the whole cycle, all 485 shortcut
states, every one of the 471420 declared affine forms, and the complete
repair. Zero values and the boundary odd part c are retained explicitly.

The neighboring `integer_returns/evidence/assets/escape_flux_inputs.json`
is read by a path relative to this owner. It supplies the already retained
native19, native187, binary pole, binary c=14303 and mixed-target guards.
No private path or generated output is needed.

The four replay groups have these exact roles:

- `scalar_floor.py`: 34 determinant cells, fifteen ordinary starts
  through seventeen rows, 4465 high-cut words, complete legal low-height
  dilation seeds with the written high-height cutoff, literal signed
  repairs, the old long-word separation and seven controls. The
  [[theory/g0_cycles/L10823_native_primitive_rank_floor/_proof|finite reduction]]
  explains why these domains prove the native floor.
- `joint_windows.py`: exact ray-window versus direct-path checks,
  the prefix-pruning counterexample, the all-shortcut affine family,
  its next scalar repair, all three actual-source height laws and the
  signed/base/multiplier-five controls. The general interval identity
  is proved in
  [[theory/g0_cycles/L10824_joint_integer_near_return_window/_proof|L10824's proof]],
  not inferred from its samples.
- `binary_blocks.py`: all 7,7,127 cyclic cuts of the three declared
  binary sources, source-paid divisions, local count defects,
  repeated backward grouping and full target residues. It checks the
  complete table in [[research/g0_cycles/ordinary_cycle_surgery/source_profiles/integer_returns/joint_selection/binary_carries|the binary carry argument]].
- `raw_seeds.py`: all 187777,187725,188275 distinct raw signed seeds
  on the explicitly generated three-, four- and six-high 306-row words,
  and all 22761012,20993618,16180896 eligible prefixes respectively.
  The period bound is justified in
  [[research/g0_cycles/ordinary_cycle_surgery/source_profiles/integer_returns/joint_selection/affine_obstructions|the fixed-family argument]].

Required inputs are retained here. Disposable products belong in ignored
`output/`; the default check writes no discovery products. A finite
negative result is restricted to its declared family. None of these
checks rejects the ordinary base or the signed and multiplier-five
control cycles by an unqualified generalization.
