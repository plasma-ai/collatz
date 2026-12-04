---
name: research/record_depth_duality/escaping_images/cutoff_windows/evidence
desc: "Recompute exact cutoff envelopes, maximum classes, narrow cylinders and native counterexamples, with complete three-map dyadic censuses."
tags: []
sources: []
created: 2026-10-28T13:15:00Z
updated: 2026-12-04T04:00:12Z
---

# research/record_depth_duality/escaping_images/cutoff_windows/evidence

[[research/record_depth_duality/escaping_images/cutoff_windows/_index|..]]

[[research/record_depth_duality/escaping_images/cutoff_windows/evidence/main.py|main.py]]: ...

***

Run from the repository root:

```sh
uv run --no-sync python wiki/research/record_depth_duality/escaping_images/cutoff_windows/evidence/main.py
```

The full check needs the repository Python environment and a C99 compiler
named `cc`, about 2 GiB peak memory and several minutes. It runs sequentially.
`--quick` reports reduced coverage: the C census stops at $q=12$, and
large maximum-class scans, complete envelopes and real swap enumeration
are omitted. The default executes every retained check. The same full check
works with `python -O`; obligations use explicit exceptions and the shared
`Checker`, not removable assertions. Disposable products go to ignored
`output/`. No private path, prior output or external download is needed.

The three `assets/dyadic_*.txt` files are exact finite census witnesses,
with columns cutoff, maximum first-exit time, escaping-source count, least
maximizing source, and its first exit value. `util/hexit.c` recomputes all
rows for $q=1,\ldots,30$, separately for $3x+1$, $3x-1$ and $5x+1$.
It stops a source upon exit, a known smaller source, or a cycle, and checks
exit-time storage limits. The fixed input bounds keep arithmetic within
signed 64-bit range. Independent direct traversal checks all sources through
cutoff $256$ for each map. The data are comparison targets, never trusted
success receipts. The other tests use arbitrary-precision integers and
exact rational intervals.

The full suite checks:

- Partial-injection word counts through length $40$ for $a=3,5$ and
  $z=1,2,3,7,31,257,65537$; native narrow paths from every source below
  $2^{16}$; the minus-three collision that blocks sign transfer.
- Exact nested-factor counts on the retained plus-three paths at
  $q=20,\ldots,30$, and every real swap variant. These outer paths are
  deliberately not asserted to be integer parity realizations.
- Complete record-event envelopes through $2^{18}$ for all three maps,
  independently replayed at every cutoff through $256$; the displayed
  minimum-height and interval-mass tables.
- Maximum-class versus finite-tail union equality at every cutoff through
  $4096$, for $m=8,16,32,48,64$ and all three maps; actual prefix
  distinctness and disjointness; complete class construction through $2^{18}$;
  lower-cap label merging and the stated crossing witnesses.
- Odd-run interval-width witnesses at $B=12,41,53,306,665$, and
  distinct valuation resets at $B=3,5,9,17,65,129$.

These checks support the finite examples and interfaces of L9559--L9564.
The infinite arguments are the claim proofs. The suite does not prove
LI, a uniform class-mass bound, hard-factor supply, wide-path coverage,
matching FAST, or Collatz boundedness.

`assets/README.md` and `util/README.md` describe the files in those
folders.
