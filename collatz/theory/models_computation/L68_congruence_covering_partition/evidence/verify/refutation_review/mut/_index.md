---
name: theory/models_computation/L68_congruence_covering_partition/evidence/verify/refutation_review/mut
desc: |
  The nine mutation probes of the L68 review as unified diffs against the
  frozen evidence/util/ndk.py as of 2026-09-18, each changing one line --
  the rho recurrence's sign, the dead sink dropped, the step's sign, the
  ray start off by one, the DP drift test made non-strict, the
  hash-consing default, the affine sibling offset doubled, the piece
  bound U off by one, and first-dip levels relabeled in classify_residue
  -- with the runner that reconstructs and runs them.
tags: []
sources: []
created: 2026-09-18T21:10:00Z
updated: 2026-09-18T22:10:39Z
---

# theory/models_computation/L68_congruence_covering_partition/evidence/verify/refutation_review/mut

[[theory/models_computation/L68_congruence_covering_partition/evidence/verify/refutation_review/_index|..]]

[[theory/models_computation/L68_congruence_covering_partition/evidence/verify/refutation_review/mut/M1_rho_sign.patch|M1_rho_sign.patch]]: ...

[[theory/models_computation/L68_congruence_covering_partition/evidence/verify/refutation_review/mut/M2_dead_sink.patch|M2_dead_sink.patch]]: ...

[[theory/models_computation/L68_congruence_covering_partition/evidence/verify/refutation_review/mut/M3_step_sign.patch|M3_step_sign.patch]]: ...

[[theory/models_computation/L68_congruence_covering_partition/evidence/verify/refutation_review/mut/M4_lo_offbyone.patch|M4_lo_offbyone.patch]]: ...

[[theory/models_computation/L68_congruence_covering_partition/evidence/verify/refutation_review/mut/M5_dp_ge.patch|M5_dp_ge.patch]]: ...

[[theory/models_computation/L68_congruence_covering_partition/evidence/verify/refutation_review/mut/M6_hashcons_default.patch|M6_hashcons_default.patch]]: ...

[[theory/models_computation/L68_congruence_covering_partition/evidence/verify/refutation_review/mut/M7_affine_offset.patch|M7_affine_offset.patch]]: ...

[[theory/models_computation/L68_congruence_covering_partition/evidence/verify/refutation_review/mut/M8_piece_U.patch|M8_piece_U.patch]]: ...

[[theory/models_computation/L68_congruence_covering_partition/evidence/verify/refutation_review/mut/M9_classify_rep.patch|M9_classify_rep.patch]]: ...

[[theory/models_computation/L68_congruence_covering_partition/evidence/verify/refutation_review/mut/run_mutations.py|run_mutations.py]]: ...

***

The nine mutation probes of the report's Attack 11, filed as unified diffs
against the frozen author evidence as of 2026-09-18 rather than as the
mutated copies the reviewer ran. Each `M<n>_<name>.patch` changes one line
of `evidence/util/ndk.py`; the reviewer's recorded full-mode outcomes are in
`mutations_out.txt` in the parent folder, one summary line per probe with
its exit code and the `[FAIL]` lines. The frozen `main.py`, `util/dfa.py`
and `util/ndk.py` of that date are retained under the card's
`evidence/assets/frozen_subject/` at their repository paths (the committed
`main.py` and `util/ndk.py` carry the repair of 2026-09-19). To reconstruct
a probe, in an empty folder inside a clone:

```sh
F=<repository root>/collatz/theory/models_computation/L68_congruence_covering_partition/evidence/assets/frozen_subject/collatz/theory/models_computation/L68_congruence_covering_partition/evidence
mkdir util
cp $F/main.py main.py
cp $F/util/dfa.py util/dfa.py
cp $F/util/ndk.py util/ndk.py
patch -p1 < <record folder>/mut/M1_rho_sign.patch
PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=<repository root> python3 main.py
```

`main.py` imports `tools` from the repository root, which is what
`PYTHONPATH` supplies; the repository's `.venv` has what `tools` needs.
`run_mutations.py` here does the same for all nine probes: it copies the
three files from the retained copy into a temporary folder (or from the
evidence folder given as its first argument), applies each mutation from
its own list, runs full mode with the repository root on `PYTHONPATH`, and
prints one line per probe with the exit code and the failing check lines:

```sh
python3 <record folder>/mut/run_mutations.py
```

At this filing every reconstructed copy was byte-identical to the mutated
copy the reviewer ran, and the runner reproduced `mutations_out.txt` apart
from the temporary folder and the Python-version caret formatting in the M7
traceback. The mutation in each, by the line of the frozen `util/ndk.py`:

- `M1_rho_sign.patch`, line 254: the rho recurrence reads
  `rn = m * rc - b * size`; caught, exit 1, 3 failures (the three layer-2
  legs: rho_neg, 71,102 pieces for (3, +1), no pieces for (3, -1)).
- `M2_dead_sink.patch`, line 180: the minimal size reads
  `sizes.append(total)`, dropping the dead sink; caught, exit 1, 5
  failures (every |ND_k|min sequence and Moore cross-check one short).
- `M3_step_sign.patch`, line 22: the odd step reads
  `return (m * val - b) >> 1, 1`; caught, exit 1, 9 failures (the affine
  sibling identity against `tools.t_step`, the definitional oracle, the
  lo attainers and the ND_2 languages).
- `M4_lo_offbyone.patch`, line 101: the ray start reads `nthr = rho // d`;
  caught, exit 1, 2 failures (the first-dip lo legs read lo = 0).
- `M5_dp_ge.patch`, line 201: the DP drift test reads
  `if (1 << j) >= m ** a1:`; uncaught, exit 0, all 39 checks pass --
  mathematically inert, since 2^j = m^a is impossible for j >= 1.
- `M6_hashcons_default.patch`, line 172: the hash-consing default reads
  `ids.get(c, 0)` in place of `-1`; caught, exit 1, 5 failures (the
  |ND_k|min sequences collapse to k + 2 and the Moore cross-checks fail).
- `M7_affine_offset.patch`, line 47: the affine sibling offset reads
  `v0 = val + 2 * ma`; caught, exit 1 (23 `[FAIL]` lines across every
  rig's identity, survivor, staircase, size, oracle, Moore, DP and sweep
  legs, then the author's mutation leg crashes on an empty alive set,
  `max() iterable argument is empty`).
- `M8_piece_U.patch`, line 280: the piece bound reads `U = -(rn // (-d))`;
  caught, exit 1, 1 failure (pieces = 1,767, first entry (1, 1, 1)).
- `M9_classify_rep.patch`, line 127: `classify_residue` returns
  `j + 1 if j < k else j`, relabeling every first-dip level below k;
  uncaught, exit 0, all 39 checks pass -- the DC2 leg compares levels by
  inequality only and the k = 2 witness check reads level k (Finding 5).

On 2026-10-02 `run_mutations.py` was converted to copy the three files from
the tree by path; it exited 0 on that tree, and the conversion is not a
rerun of the review. The running check is the claim's
`collatz/theory/models_computation/L68_congruence_covering_partition/evidence/main.py`,
which passes.
