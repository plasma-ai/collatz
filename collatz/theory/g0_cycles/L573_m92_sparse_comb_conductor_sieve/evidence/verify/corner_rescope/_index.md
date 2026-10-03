---
name: theory/g0_cycles/L573_m92_sparse_comb_conductor_sieve/evidence/verify/corner_rescope
desc: Independent five-leg harness preserved for L573 -- verify.py checks the Pocklington certificate at p = 17218217, the carry/crossing identity, all 337,650 exceptional classes by CRT subgroup logs, the 25 base floors, and the tail/count arithmetic, structurally disjoint from the author's route; author_reproduction.py re-runs the author evidence from the tree; dependency_attack.py and proof_surface_attack.py attack the dependency and proof surfaces.
tags: []
sources: []
created: 2026-08-05T01:37:13Z
updated: 2026-09-05T00:54:50Z
---

# theory/g0_cycles/L573_m92_sparse_comb_conductor_sieve/evidence/verify/corner_rescope

[[theory/g0_cycles/L573_m92_sparse_comb_conductor_sieve/evidence/verify/_index|..]]

[[theory/g0_cycles/L573_m92_sparse_comb_conductor_sieve/evidence/verify/corner_rescope/README|README]]: Rerun instructions and leg inventory for the batch subject-2 harness preserved for L573.

[[theory/g0_cycles/L573_m92_sparse_comb_conductor_sieve/evidence/verify/corner_rescope/author_reproduction.py|author_reproduction.py]]: ...

[[theory/g0_cycles/L573_m92_sparse_comb_conductor_sieve/evidence/verify/corner_rescope/common.py|common.py]]: ...

[[theory/g0_cycles/L573_m92_sparse_comb_conductor_sieve/evidence/verify/corner_rescope/dependency_attack.py|dependency_attack.py]]: ...

[[theory/g0_cycles/L573_m92_sparse_comb_conductor_sieve/evidence/verify/corner_rescope/proof_surface_attack.py|proof_surface_attack.py]]: ...

[[theory/g0_cycles/L573_m92_sparse_comb_conductor_sieve/evidence/verify/corner_rescope/verify.py|verify.py]]: ...

***

The independent harness preserved for L573's corner re-verification.
verify.py runs five real legs — Pocklington certificate, carry/crossing
identity, exceptional classes by CRT subgroup logs, base floors, and
the tail/count arithmetic — structurally disjoint from the author's
route and importing no author code, each with a verdict-flipping
planted control. author_reproduction.py re-runs the author evidence
from the tree; dependency_attack.py and
proof_surface_attack.py probe the dependency and proof surfaces; README
carries the rerun contract.

On 2026-10-02 `author_reproduction.py` and `proof_surface_attack.py` were
converted to read the claim folder from the tree by path; each exited 0 on
that tree, and the conversion is not a rerun of the verification. The
running checks are the claim's
`collatz/theory/g0_cycles/L573_m92_sparse_comb_conductor_sieve/evidence/main.py`
and
`collatz/theory/g0_cycles/L573_m92_sparse_comb_conductor_sieve/evidence/verify/main.py`,
which pass. `verify.py` reads the base floors the author's run recorded on
2026-07-30, which the tree does not hold, `dependency_attack.py` replays the
verdict-time ledger of that date, and `common.py` is the archive helper the
two keep; all three are declared historical and are not rerun.
