---
name: theory/g2_divergence/L961_complementary_matrix_rank_obstruction/evidence
desc: |
  Exact controls check the period-six and period-eighteen carry loops,
  complementary words, common-norm identities, full positive boundaries
  and rank increases for same-sign and mixed-mode examples.
tags: []
sources: []
created: 2026-10-21T14:04:39Z
updated: 2026-10-21T14:07:03Z
---

# theory/g2_divergence/L961_complementary_matrix_rank_obstruction/evidence

[[theory/g2_divergence/L961_complementary_matrix_rank_obstruction/_index|..]]

[[theory/g2_divergence/L961_complementary_matrix_rank_obstruction/evidence/main.py|main.py]]: ...

***

Run `uv run --no-sync python wiki/theory/g2_divergence/L961_complementary_matrix_rank_obstruction/evidence/main.py`.

The driver uses exact rational arithmetic, the standard library, `tools`,
and the retained helper at
`wiki/research/g2_divergence/carry_four_gap_reduction_l566/routes/global_carry_interface/residue_rank_sat/ordered_word_bounds/evidence/util/ordinary.py`.
It checks both multiplier loops and complements; all parameters
`a,b,c,d` in `{1,2,3}` with nonzero kappa for the common-norm identity;
the alternating-bit product identity on both core words; and the
period-six trace formula on that grid. It replays complete positive
segments at `S=8`, `s=5`, and `t=0,1,4,32`, checking canonical
endpoints, actual guards, final carry and one-bit length gain.

Two finite mixed examples test the common-family consequence. The
first mixes symmetric matrices of both determinant signs as in the
owning research page. The second mixes the symmetric pair with
`C_0=[[2,1],[1,1]]` and the unit shear pair scaled by two on each
digit. The period-six family refutes the first and the period-eighteen
family refutes the second, at 32 repetitions with boundary vectors
`(1,1)` and a binary-length maximum. A changed period-eighteen output
and an omitted final carry bit must fail their exact projection checks.

Full and quick modes have identical scope, run in a few seconds and
write no files. Failure exits nonzero under `python -O` as well.
These examples and parameter grids are controls for the analytic proof,
not exhaustive rank searches or a certificate for any cap.
