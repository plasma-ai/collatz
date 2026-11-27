---
name: theory/models_computation/L5829_mixed_guard_cover_barrier
desc: "The mixed-adic point (-1,1) excludes a finite fixed-word descent cover while allowing arbitrarily close positive integer captures."
tags: []
sources: []
id: L5829
statement: |
  Consider fixed certificates consisting of a finite literal forward S word
  f followed by a finite guarded inverse word G, with affine endpoint An+B.
  Forward guards are evaluated in Z_2 and inverse guards in Z_3. At the mixed
  point (n_2,n_3)=(-1,1), every valid certificate has A>=1, and A=1 forces
  B=0. Consequently every finite list of such fixed certificates fails to
  give a smaller endpoint for arbitrarily large positive integer originals.
  Nevertheless covered positive integers approach this mixed point at every
  finite binary and ternary precision: for odd h>=k with
  h=1 mod(2*3^(ell-1)), n=2^h-1 satisfies n=-1 mod2^k, n=1 mod3^ell
  and has a literal smaller-owner reflection certificate to (n-1)/2.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T12:45:00Z
updated: 2026-10-27T13:12:19Z
---

# theory/models_computation/L5829_mixed_guard_cover_barrier

[[theory/models_computation/_index|..]]

[[theory/models_computation/L5829_mixed_guard_cover_barrier/_proof|_proof]]: A slope obstruction at a mixed guard point and explicit integer reflection certificates in every finite neighborhood.

[[theory/models_computation/L5829_mixed_guard_cover_barrier/evidence/_index|evidence/]]: Exact positive reflection witnesses approaching the mixed guard obstruction at increasing precisions.

***

This is a limitation on finite lists of fixed affine words, not on growing
packet macros or unbounded recursive grammars. The finite guard neighborhoods
are incompatible with a descent cover, while positive integrality lets the
reflection certificates have growing lengths.

The [[research/basin_section_rigidity/stateful_descent/shadow_grammar/_index|capture sketch]]
therefore keeps unbounded forward and inverse depth. The mixed point is not
asserted to be an orbit of a positive integer or a counterexample to Collatz.

## Standing and evidence

Author-recorded proof, tier 0. No independent review or formal verification
is claimed. Run the retained exact checks from the repository root:

```sh
uv run --no-sync python wiki/theory/models_computation/L5829_mixed_guard_cover_barrier/evidence/main.py
```

## Roadmap

The stated local result has no remaining author proof gap. The
[[research/basin_section_rigidity/stateful_descent/shadow_grammar/_index|recursive capture sketch]]
still lacks universal forward-meeting selection and an outer termination measure.
