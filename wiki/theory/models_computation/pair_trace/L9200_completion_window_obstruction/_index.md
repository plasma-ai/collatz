---
name: theory/models_computation/pair_trace/L9200_completion_window_obstruction
desc: "Least-source exhaustion equals positive endpoint folding; completion slacks have unbounded residue-window occupancy and generally rational normalized shadows."
tags: []
sources: []
id: L9200
statement: |
  For an actual n-step positive odd Collatz prefix from y, write
  2^A_n x_n=3^n y+B_n. Then y<2^(A_n+1) iff x_n<2*3^n.
  For an integer Lambda>=y and a prefix with L_n=2^A_n x_n/3^n<=Lambda,
  D_n=3^n Lambda-2^A_n x_n lies in [0,3^n(Lambda-y)] and is congruent
  to 3^n Lambda-2^A_n modulo 2^(A_n+1). It satisfies
  D_(n+1)=3D_n-2^A_n. If A_n>v2(Lambda), then
  v2(D_n)=v2(Lambda), and d_n=D_n/2^A_n has reduced denominator
  2^(A_n-v2(Lambda)) and recurrence d_(n+1)=(3d_n-1)/2^a_n.
  For every k>=1, y=2^(k+1)-1 and Lambda=2^(k+1) follow k valuations
  equal to 1, with x_k=2*3^k-1, D_k=2^k, and residue-window occupancy
  floor((3^k+2^k)/2^(k+1)), which is unbounded. Occupancy counts only
  the displayed residue window, not other fully admissible prefixes.
status: proved
tier: 0
depends_on:
  - L9188
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T05:10:30Z
---

# theory/models_computation/pair_trace/L9200_completion_window_obstruction

[[theory/models_computation/pair_trace/_index|..]]

[[theory/models_computation/pair_trace/L9200_completion_window_obstruction/_proof|_proof]]: Full inverse guards identify the least pair; exact slack recurrences and an all-odd family refute the displayed window closures.

***

The [complete proof](_proof.md) is author-recorded at tier 0. It
excludes the displayed singleton-spacing and integer-shadow closures,
not arbitrary full-history estimates or L529.

**Dependency roles.**
[[theory/models_computation/pair_trace/L9188_source_exhaustion_balance/_index|L9188 supplies the complete odd-source guard modulo 2^(A_n+1)]].
The proof retains the final oddness bit and both affine coordinates.

The [[research/spine_potential/reachable_pair_potential/source_banks/completion_windows|completion-window discussion records the actual finite first test and the missing segment estimate]].

## Verification

The [[research/spine_potential/reachable_pair_potential/source_banks/evidence/_index|shared evidence checks the actual guards, the source 3 and source 665215 witnesses, and the family through k=30]].
The algebraic proof covers every k; the finite census is diagnostic only.
No independent verification or whole-target conclusion is claimed.

## Roadmap

The stated arithmetic identities and obstruction are proved at author
standing. A full-prefix bound that forces completion past every fixed
cap remains open.
