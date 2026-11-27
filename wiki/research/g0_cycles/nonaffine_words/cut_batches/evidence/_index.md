---
name: research/g0_cycles/nonaffine_words/cut_batches/evidence
desc: "Exact finite replay of cuts, reordered arcs, signed-clock merges and the complete lower native-period census."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T03:37:04Z
---

# research/g0_cycles/nonaffine_words/cut_batches/evidence

[[research/g0_cycles/nonaffine_words/cut_batches/_index|..]]

[[research/g0_cycles/nonaffine_words/cut_batches/evidence/main.py|main.py]]: ...

***

From the repository root run:

```sh
uv run --no-sync python -O wiki/research/g0_cycles/nonaffine_words/cut_batches/evidence/main.py
```

The full and `--quick` commands run the same deterministic checks, normally
in seconds. Exact integers and fractions are used throughout. Dependencies
are the repository environment, local `util/` modules and the shared
`Checker`/`evidence_parser`. All fixed source words and forcing controls
are explicit in `util/cuts.py`; no private files or network are used.
Generated reports go only to ignored `output/` and are never read as evidence.

The entry point runs all seven legs and propagates nonzero failure even
under Python optimization:

- `cuts.py` checks every proper cut and two disjoint retained arcs with
  nonempty omitted gaps, full prime-power admission, literal phases and
  inverses. It retains the positive phase-9 prime cut and both false
  carry-transfer witnesses.
- `reordering.py` enumerates all strict submultiset primitive necklaces,
  assigns actual source edges and checks the full seam identity. Repeated
  presentations cannot add another cycle to this enumeration.
- `merges.py` tests all 210 nonnegative pair/clock choices on the retained
  controls and the whole-word batch that bypasses first-step failure.
- `kernel_controls.py` uses 2^A<=(m+d)^K to make the positive small-period
  censuses complete and checks the multiplicative subgroup sizes.
- `batches.py` decides every ordered partition for the seven one- and
  two-copy targets, checks inverse traces and positive rational
  intermediates, and verifies the nonnegative minimum-cost table.
- `periods.py` proves the finite native prime reduction by exact modular
  checks and enumerates all minimum seeds through primitive period 14,
  without a target-height or target-clock cap.
- `insertions.py` checks the signed-clock five-merge witnesses for all
  seven native targets and the 116 negative-clock control choices.

The original clock-bounded graph check in `batches.py` is justified by
C_w<=3^(k-1)*(1+2^(a-k+1))-2^a. This follows from S_i<=a-k+i for i>=1,
with equality at the word (a-k+1,1,...,1). For 1<=k<=14 and k<=a<=24
with positive D, its largest forcing-13 phase bound is
3516917053/502829<6995, at (k,a)=(13,21). This separate graph check is
finite corroboration. The unrestricted lower-period theorem uses the
minimum-seed reduction of
[[theory/g0_cycles/L2815_prime_lower_cycle_batch_cost/_index|L2815]],
not that height bound.

Written proofs establish the universal identities and reach theorem.
The computation supplies only its stated finite controls and complete
census reductions. It proves no ordinary-source selection theorem and
confers no independent verification tier.
