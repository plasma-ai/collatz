---
name: research/record_depth_duality/escaping_images/record_clocks/evidence
desc: "Rerun finite record clocks, native excursion witnesses and complete binary macro cylinders with explicit failure checks."
tags: []
sources: []
created: 2026-10-28T14:40:00Z
updated: 2026-12-04T04:00:12Z
---

# research/record_depth_duality/escaping_images/record_clocks/evidence

[[research/record_depth_duality/escaping_images/record_clocks/_index|..]]

[[research/record_depth_duality/escaping_images/record_clocks/evidence/main.py|main.py]]: ...

***

From the repository root run:

```sh
uv run --no-sync python -O wiki/research/record_depth_duality/escaping_images/record_clocks/evidence/main.py
```

The full check needs the repository Python environment and a C99 compiler
named `cc`. It runs sequentially, uses about $0.4$ GiB, and normally takes
under a few minutes. `--quick` reduces the C source interval from
$[1,2^{24})$ to $[1,2^{12})$ and the binary macro depth from $16$ to $8$;
it does not warrant the omitted finite census. Output is disposable and
written only under ignored `output/`.

The default checks every retained finite obligation:

- Increasing-record dynamic programming for every start below $2^{24}$,
  followed by all $2796203$ boundary paths through convergence to one.
  The C program fails on its integer or time caps. Native states and clocks
  use exact integers. Numerical logarithmic rankings and exploratory slow
  thresholds use floating point and are not exact real comparison certificates.
- Independent direct traversal of every first-exit cutoff through $512$
  for $3x+1$, $3x-1$ and $5x+1$, retaining nonescaping cycles; direct
  reconstruction of the two displayed record witnesses, previous maxima and
  distinctness.
- Odd-run overpayment at lengths $12,41,53,306,665$; each of the three
  down-up blocks repeated two, three and four times; every mixed word of
  one through four such blocks; the shallow $665$ source and the three
  joined deep-past examples. All parity guards and record inequalities
  are checked with Python integers.
- Every binary macro cylinder through $16$ blocks, distinct original residue
  classes, the exact maps and minimizing native paths with bounded valuation.

The assets are mathematical comparison inputs, not cached success records.
`clock_audit.json` retains exact paths, blocks and joined-source witnesses;
`ge_bin.json` retains every finite minimum and its attaining code;
`record_clock.json` retains integer census observations and selected witnesses.
Floating-point values are deliberately absent from these input files. Each
run reconstructs them. Explicit exceptions and `tools.Checker` propagate
failure even under `python -O`; no removable assertion carries an obligation.

The suite supports the finite interfaces and examples of L9565--L9567.
Their universal statements rest on their written proofs. It does not prove
the open L9568 exclusion, a uniform joint source floor, wide-path coverage,
matching FAST, or Collatz boundedness. No independent review is asserted.

`assets/README.md` and `util/README.md` describe the files in those
folders.
