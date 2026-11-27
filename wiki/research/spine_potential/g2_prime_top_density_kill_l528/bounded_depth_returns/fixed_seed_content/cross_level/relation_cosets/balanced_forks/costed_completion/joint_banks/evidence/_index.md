---
name: research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/fixed_seed_content/cross_level/relation_cosets/balanced_forks/costed_completion/joint_banks/evidence
title: Exact evidence for charged joint banks
desc: |
  Replayable original-source checks, polynomial witnesses, secant identities and formal-scope controls.
tags: []
sources: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T02:10:56Z
---

# Exact evidence for charged joint banks

[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/fixed_seed_content/cross_level/relation_cosets/balanced_forks/costed_completion/joint_banks/_index|..]]

[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/fixed_seed_content/cross_level/relation_cosets/balanced_forks/costed_completion/joint_banks/evidence/main.py|main.py]]: ...

***

From the repository root run

```sh
uv run --no-sync python wiki/research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/fixed_seed_content/cross_level/relation_cosets/balanced_forks/costed_completion/joint_banks/evidence/main.py
```

The same command with `python -O` retains every mathematical obligation.
Expected runtime is a few seconds, one CPU thread and under 4 GiB. Python
integers, Fraction and exact SymPy polynomial arithmetic are used; the
predecessor content helper certifies its factorization proposals by
recursive full-order Lucas checks. No network, private paths or Lean
build is required. The entry point returns nonzero on any failed check.

## Exact inputs and checked clauses

The sources, bank cuts and compact lift parameters are explicit in the
programs. `assets/witnesses.json` retains the polynomial weights and
completed primitive rows stated in the claims. It is a mathematical input,
not a cached success record. The runner reconstructs the rows from the
ordinary source and checks these witnesses; replacing a displayed weight,
primitive coefficient, value or cost with a wrong one fails its checks.
Other computed tables are written only to ignored `output/`.

- `util/joint_completion.py` checks the two exact completion cosets at 704
  and 704+2*2^53, including global pd and the small zero-cost searches.
- `util/coefficient_precision.py` checks j=1,8,32,128 on the fixed bank.
- `util/source_polynomials.py` recomputes the rank-three polynomial system,
  its double root, full content, global-pd lift tails, two zero-row repairs,
  and the full raw coefficients of the completed square.
- `util/tangent_exits.py` checks 992 ternary run exits from sources 2 through
  128, 704 and 704+2*2^53, using a 2000-step bound; and 69 quinary exits
  from 4,10,22,40 through at most 256 steps. It also checks 6065 algebraic
  sheared-square cases with z=2..12, a=1..9, coprime b=-9..9, n!=0,
  and delta in {-23,-2,0,1,37}. These are the finite domains, not orbit
  classifications beyond their horizons.
- `util/secants.py` checks the exact charged identities on the cost-22 and
  completed-square mixtures. Its finite reference is C_53, not a claimed
  infinite limit for the convergent source.
- `util/formal_controls.py` checks 33 rational real-tail targets through
  80 blocks, finite pd-boundary extensions, the three arithmetic-neighbour
  orbits, and the exact score formulas through 100 regular blocks and
  seven rapidly growing blocks. It reconstructs the cost-22 content as well.

The full raw-bank reconstruction helpers are reused by relative path from
the parent costed-completion evidence. They are retained in this corpus
and all their obligations also survive optimized Python. The quadratic
and secant checks share the freshly computed source data within one run;
they do not read previous success output.

## Mathematical limits

These are author checks, not independent verification. The infinite lift
tail is covered by a proved all-zero suffix and a global depth bound, not
finite extrapolation. The formal tape limits and the moving-history decay
are established by the claim proofs. No finite test supplies the open
arbitrary-H2 occurrence or full-height theorem in the [research sketch](../_index.md).
