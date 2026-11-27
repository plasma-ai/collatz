---
name: theory/models_computation/minimum_heads/L12176_cofinite_b_run_entrances
desc: "An unbounded B-run supplier with paid entries from actual A-runs of length three or four."
tags: []
sources: []
id: L12176
statement: |
  For shortcut Collatz put A=110, B=101, r=9/8 and p=13041/16384.
  Let C consist of words product_i A^d_i B^m_i with finite integers
  d_i>=5 and m_i>=3. Every positive
  ordinary source n in C has a positive divergent donor F(n)=p(n+5)-5<n
  with L(F(n))=p L(n). For an actual source word A^D B^m C with
  D in {3,4}, m>=3, set a_D=(161/256)r^(D-3). Both
  J_(D,c)(n)=a_D(n+5)-c, c in {5,6}, are positive integer divergent
  donors below n with L(J_(D,c)(n))=a_D L(n). Complete literal heads
  are given for every m>=3, and the two adjacent donors merge after
  their first nine steps. These classes exclude a global completion
  minimum, but do not cover arbitrary earlier prefixes or repeated
  later short A-runs.
status: proved
tier: 0
depends_on: []
created: 2026-10-29T17:07:35Z
updated: 2026-10-29T17:07:35Z
---

# theory/models_computation/minimum_heads/L12176_cofinite_b_run_entrances

[[theory/models_computation/minimum_heads/_index|..]]

[[theory/models_computation/minimum_heads/L12176_cofinite_b_run_entrances/_proof|_proof]]: Complete argument for L12176, including admission, original prices and precise limitations.

***

The statement concerns one ordinary positive source and its complete history.
It supplies conditional descents in the minimum-source sketch; it does not
assert the missing source incidence, E_min9, or H1 DOMAIN.

[[theory/models_computation/minimum_heads/L12176_cofinite_b_run_entrances/_proof|The proof]] gives the full words, admission conditions,
clock comparison and native controls.

## Standing and verification

Author-recorded, tier 0. No independent review or formal verification is
claimed. [[research/minimum_source_descent/paid_families/evidence/_index|The exact evidence]] checks the
coefficient identities, complete ordinary histories and stated finite
compiler tests. The all-parameter reduction remains part of the proof.
From the repository root:

```sh
uv run --no-sync python -O wiki/research/minimum_source_descent/paid_families/evidence/main.py
```

## Roadmap

The stated conditional construction is closed at author standing.
[[research/minimum_source_descent/paid_families/_index|The paid-family sketch]] retains the open incidence
obligation and the tested limits of proposed extensions.
