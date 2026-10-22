# L411 verification package, 2026-10-21

The exact subject that the independent review of 2026-10-21 examined, and the
reviewer's independent finite leg, retained unchanged. The review and its
separate grade are filed at `../../verify/fixed_proof_review/`. The markdown
snapshots carry a `.txt` suffix, so that the repository's page and link checks
leave the examined bytes as they were read.

- `subject/statement.md.txt`: the complete `statement:` field of
  `wiki/theory/g0_cycles/L411_theorem_tp_christoffel_exclusion/_index.md`.
- `subject/proof.md.txt`: the supplied proof, extracted from
  `wiki/research/spine_potential/no_nontrivial_t_cycles_l526/routes/positive_block_cones/_index.md`;
  `[cut]` marks omitted text.
- `subject/grid_scope.md.txt` and `subject/grid.py`: the claim's evidence scope,
  from `evidence/_index.md`, and its complete program, `evidence/main.py`, as
  they stood on 2026-10-21.
- `subject/cone_scope.md.txt` and `subject/cone.py`: the route's evidence scope and
  its complete program, from the route's `evidence/` folder.
- `subject/dependency_statement.md.txt` and `subject/dependency_standing.txt`: the
  statement of L1 and its standing row as read at the examination.
- `independent_check.py`: the reviewer's independent exact finite leg. It
  imports only the Python standard library and reads no file.

Rerun the finite leg from this folder:

    python -I -S -O independent_check.py

The expected exit is 0. Each of its five deliberate failure controls must exit
nonzero:

    python -I -S -O independent_check.py --negative-control equations
    python -I -S -O independent_check.py --negative-control engine
    python -I -S -O independent_check.py --negative-control commutator
    python -I -S -O independent_check.py --negative-control bound
    python -I -S -O independent_check.py --negative-control census

The finite leg supports the review; the universal conclusions rest on the
review's derivations, not on any finite count.
