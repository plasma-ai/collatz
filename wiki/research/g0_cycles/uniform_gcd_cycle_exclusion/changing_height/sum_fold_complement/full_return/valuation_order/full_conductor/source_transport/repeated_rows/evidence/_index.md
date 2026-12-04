---
name: research/g0_cycles/uniform_gcd_cycle_exclusion/changing_height/sum_fold_complement/full_return/valuation_order/full_conductor/source_transport/repeated_rows/evidence
desc: "Rerunnable ordinary-source packing and mean identities, nine complete seed unions, shortening and companion controls, and all H31 phases."
tags: []
sources: []
created: 2026-10-27T11:57:28Z
updated: 2026-12-04T02:12:50Z
---

# research/g0_cycles/uniform_gcd_cycle_exclusion/changing_height/sum_fold_complement/full_return/valuation_order/full_conductor/source_transport/repeated_rows/evidence

[[research/g0_cycles/uniform_gcd_cycle_exclusion/changing_height/sum_fold_complement/full_return/valuation_order/full_conductor/source_transport/repeated_rows/_index|..]]

[[research/g0_cycles/uniform_gcd_cycle_exclusion/changing_height/sum_fold_complement/full_return/valuation_order/full_conductor/source_transport/repeated_rows/evidence/main.py|main.py]]: ...

***

Run the entry point from the repository root:

```
uv run --no-sync python -O wiki/research/g0_cycles/uniform_gcd_cycle_exclusion/changing_height/sum_fold_complement/full_return/valuation_order/full_conductor/source_transport/repeated_rows/evidence/main.py
```

Default and quick mode have the same coverage. Typical runtime is under
a minute. The entry point uses the repository's Checker and evidence_parser;
helpers use explicit failure guards that remain active under optimization.
Arithmetic is integer or Fraction. Inputs resolve relative to the files.
The existing source_transport/evidence/util/paired.py supplies exact paired
return reconstruction; no workspace data, network or Lean build is used.

The finite checks are:

- 206 deterministic positive ordinary changed-forcing sources with $k=2,\ldots,8$,
  checking both full planes, every inverse phase and original literal rank;
  1078 high cuts, 51 differing groups, 2219 wrapped high-window groups,
  684 variable groups and 1525 wrapped variable-window groups.
- 474 exact scalar resolvent cases and 525 rational reset-envelope systems.
  These are arithmetic controls; the all-period reset argument is in L2349.
- 35 absolute-order exchanges, 51 exact mean valuations, 20 coupled normal
  cylinders, 5741 exceptional normal prefixes and four balanced-profile
  comparisons. The forcing-25 control preserves its factor $f$.
- Complete seed unions for exactly $d=5,19,31,127,3949,4933,5461,8191,26777$.
  Every odd crossing seed is visited, every outgoing edge is checked,
  and an exhausted five-million-vertex cap raises an error. There is no
  conclusion for other denominators or infinite unions.
- The exact paths retained in assets/seed_witnesses.json. Each asset row
  states the denominator, order, maxima, complete vertex count and a path
  from its crossing seed. The entry point independently replays every path
  and recomputes every finite closure; the asset is not a success cache.
- The complete rank-24 joint-residue shortening counterexample of L2353,
  every shortened plane and inverse phase, the reversal-exchange failure,
  the local rounded-companion failure, and the seven literal positive
  $3x-1$, $5x+1$ and negative $3x+1$ controls.
- All 11545611 H31 normal edges, with exact sum-floor classification,
  the exponent total and high event checked from the orbit. The $3^3<2^5$
  enclosure and exact initial fractions justify every floor comparison.
  This is one actual-difference orbit, not a complete $\Gamma(2^{31}-1)$
  computation or a guarded ordinary source.

The nine seed witnesses are exact mathematical inputs produced by complete
seed closure and retained for their paths, especially the noneligible
failures of the single-order bound. Ordinary changed-forcing controls are
generated deterministically from the fixed seed in packing.py; no search
output is needed to reconstruct them. The two small operation failures
are stored directly as exact constants in their helpers.

L2349 and L2350 have written infinite proofs at author standing; this
finite evidence supplies neither an independent verification nor a proof
of the open uniform supplier L2351. L2352 and L2353 have explicit
counterexamples at their stated scopes. The target $E_{\min}$ stays open.
