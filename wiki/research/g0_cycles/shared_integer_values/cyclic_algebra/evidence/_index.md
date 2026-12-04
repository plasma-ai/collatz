---
name: research/g0_cycles/shared_integer_values/cyclic_algebra/evidence
desc: Reproducible full-algebra identities, exact counterexamples, finite norm censuses, grouped literal rows, and complete signed-return graphs.
created: 2026-10-28T08:32:06Z
updated: 2026-12-04T04:00:12Z
---

# research/g0_cycles/shared_integer_values/cyclic_algebra/evidence

[[research/g0_cycles/shared_integer_values/cyclic_algebra/_index|..]]

[[research/g0_cycles/shared_integer_values/cyclic_algebra/evidence/main.py|main.py]]: ...

***

From the repository root, run:

```sh
uv run --no-sync python wiki/research/g0_cycles/shared_integer_values/cyclic_algebra/evidence/main.py
```

The default check takes about 15 minutes on a single core. It replays
every finite scope in the owning calibration page, including all
17368680 and 42181080 capped words in the two largest full cells.
It uses Python integers and fractions and the repository's python-flint
dependency for exact polynomial resultants. It uses no floating-point
comparison. Disposable JSON output goes only under ignored `output/`.
The returned exit status, including under `python -O`, is the check result.

The optional `--quick` omits the two largest full cells, the larger
minimum-five norm cells, height-one selector censuses, and offset-orbit
calibration. It still checks all retained counterexamples, the complete
finite leg of the one-interval proof, five complete grouped-forcing
cells, all paired identities in the two specified cells, and the entire
signed-return graphs through separation 20. It normally takes under a
minute. This reduced mode makes no claim to have replayed the omitted
large censuses.

The mathematical coverage is:

- Full cyclic-algebra identities and native forcing at every rotation of
  nine integer controls; the nonzero boundary of the 27 transient; the
  primitive nonfaithful-projection counterexample; derivative residues;
  and 17842 reconstructed interval profiles.
- Exact finite comparisons through $K=511$ and four residual profiles
  for the one-interval exclusion. The infinite comparison consumes the
  logarithm input stated in L8669; this program does not re-prove that
  published input.
- Complete additive candidate comparisons, the exact matched-factor
  repair, the unrestricted selector failure, and its bounded 539-state
  unit search. Large-cell counts are recomputed, never accepted from
  a saved success summary.
- Grouped literal equations, weighted averages, positive folded exponents,
  the denominator criterion on actual integral inputs, and five finite
  censuses. These checks illustrate L8670; its arbitrary-length proof
  is the retained symbolic argument.
- Paired difference identities, odd exchange parity and exchange exponent
  bounds. The $3x+59$ cycle through 133 retains forcing 177 in the
  difference equation and survives the target exclusion.
- Entire reachable signed graphs for $1\le t\le20$, with no omitted
  successor. The return checker rejects any cutoff before testing all
  eligible critical anchors. A second signed-component check runs
  through 18. Together with the mathematical reduction in L8672,
  this is an all-period exclusion for the stated finite separation range.
- The exact 164-edge counterexample to the unrestricted magnitude rank,
  stored in `assets/negative_anchor_counterexample.json`. This witness
  was produced by finite exact graph search. The checker independently
  validates each row, continuity, signs, and exponent threshold, without
  needing the discovery search or a cached conclusion.

Helpers are in `util/`; their callable functions also support focused
reproduction. The main entry point runs the required helpers and propagates
failure. `full_selector.py` reports progress as well as its final exact
rows; these are not accepted as certificates without its complete domain
count and the entry point's checks. Graph and factor-search safety limits
raise failures where closure or exhaustion is required.

This is author evidence. It does not establish uniform L8674 or L8675,
universal grouped-forcing availability, or the whole cycle target. The
[[research/g0_cycles/shared_integer_values/cyclic_algebra/_index|owning sketch]]
keeps those gaps separate.

`util/README.md` describes the files in `util/`.
