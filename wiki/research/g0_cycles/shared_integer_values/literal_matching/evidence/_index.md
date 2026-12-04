---
name: research/g0_cycles/shared_integer_values/literal_matching/evidence
desc: Reconstruct literal matching witnesses, native controls, Boolean invariants, full graph closure and eight exact capped-path cells.
created: 2026-10-28T05:01:44Z
updated: 2026-12-04T04:00:12Z
---

# research/g0_cycles/shared_integer_values/literal_matching/evidence

[[research/g0_cycles/shared_integer_values/literal_matching/_index|..]]

[[research/g0_cycles/shared_integer_values/literal_matching/evidence/main.py|main.py]]: ...

***

From the repository root, run:

```sh
uv run --no-sync python wiki/research/g0_cycles/shared_integer_values/literal_matching/evidence/main.py
```

This is author evidence. It uses Python integers, exact fractions and
finite GF(2) elimination, with the repository's `tools.Checker` and
`evidence_parser`; no additional dependency or compiler is needed.
Default execution checks the full scope below. Expected runtime is
about ten seconds for the full check and one second for `--quick`,
with less than 4 GiB of memory. A source or state limit aborts with
a nonzero exit instead of reporting an exclusion.

The obligations are:

- Seven capped ordinary paths and their least lifts; every odd seed
  from 3 through 100001, with every positive-gap nondecreasing prefix.
- Nine signed and changed-forcing native cycles, checked in their
  original integer rows and binary digits.
- Four complete short-boundary counterexample constructors in cells
  (306,485) and (971,1539), anchored at 41 and 71.
- Literal bit gates against independently composed rational values,
  including all 428 specified necklaces through length eight; the
  full monotone-domination witness and every matched bit of its return.
- The exact charge on all states of the three listed small machines;
  complete GF(2) systems at every degree up to the first separator,
  with actual separating coefficient lists regenerated and checked.
- The matched mod-three floor-cycle counterexample; full mod-nine
  and mod-27 graphs restricted to vertices below 2^20; the ordinary
  stopping-time counterexample.
- Eleven integer realizations of the general periodic-potential
  obstruction, the positive-gap positive-offset block, and the exact
  failure of greedy remainder deletion.
- Six specified one-jump floor returns, retaining all sixteen literal
  rows and the complete nonliteral closing row, without an exhaustiveness
  claim for their discovery search.
- Complete cyclic remainder boxes of sizes 1, 1, 1, 4 and 114;
  complete endpoint boxes for (4,1,5) at 41 and 1^16,11 at 126113.
- Complete source-dominance propagation in all eight cells listed in
  the transport page, without a cutoff on intermediate values.
- The entire forward closure from all domain vertices below 2^20,
  without a height cutoff, followed by a separate audit of every rank
  inequality on all its edges.

The `--quick` invocation omits the GF(2) degree search, both bounded
mod-nine/mod-27 graph searches, the mod-three discovery and ordinary
stopping-time comparison, all eight complete capped-path cells, and
the entire reachable-graph closure.
It retains the exact boundary, domination, periodic-potential, block,
remainder-box and native-control witnesses, together with the small
rational necklace and 50,000-seed checks. It prints these omissions
explicitly and supports no claim to the omitted finite censuses.

Each helper is copied into a fresh directory below ignored `output/`.
Intermediate JSON is produced and consumed only during that invocation,
then removed. No cached success data is read. All helper obligations
use explicit failure branches; the driver deliberately executes them
under `python -O` and propagates every failure. Exact inputs are the
deterministic constructors in `util/`, not prior output files.

The general arguments for
[[theory/g0_cycles/L8662_matched_remainder_criteria/_index|L8662]],
[[theory/g0_cycles/L8663_periodic_shift_obstruction/_index|L8663]] and
[[theory/g0_cycles/L8665_literal_binary_transport/_index|L8665]] are
their written proofs. This evidence reconstructs
[[theory/g0_cycles/L8664_short_boundary_sign/_index|L8664's refutation]]
and finite calibrations; it does not prove the open N9 or R9 statements.

`util/README.md` describes the files in `util/`.
