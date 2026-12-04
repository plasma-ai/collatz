---
name: theory/g1_tower/L3360_direct_source_congruence/evidence
desc: "Exact complete-content certificate, direct-family comparisons and endpoint geometry."
tags: []
sources: []
created: 2026-10-27T15:56:59Z
updated: 2026-12-04T04:00:12Z
---

# theory/g1_tower/L3360_direct_source_congruence/evidence

[[theory/g1_tower/L3360_direct_source_congruence/_index|..]]

[[theory/g1_tower/L3360_direct_source_congruence/evidence/main.py|main.py]]: ...

[[theory/g1_tower/L3360_direct_source_congruence/evidence/produce.py|produce.py]]: ...

***

Run `uv run --no-sync python -O wiki/theory/g1_tower/L3360_direct_source_congruence/evidence/main.py`.
The default full check replays the retained integer witness from
`assets/direct_congruence_n181.json`, derives its two-coefficient lift,
recomputes six exact lattice comparisons, and checks endpoint geometry
against every potentially improving bounded vector for B=1..8, four
rational S, e=1..5 and guards 1,3,5. Sixty further rows test the
pinning threshold and active overshoot up to e=128. Expect seconds
to a minute; dependencies are Fraction, python-flint and the retained
L3356/L3353 helpers. No network or cached success is used.

`--quick` omits only the six kernel reconstructions; it retains the
complete integer witness, endpoint lift and geometry checks. The replay
uses a separate integer/Fraction calculation, which is algorithmic
separation and not independent mathematical review. The asset retains
all coefficients, source data, parity prefix, both endpoints, full gcd,
primitive direction, original bank and exact prices. The optional
`produce.py` writes a freshly constructed candidate only under ignored
`output/`; it cannot overwrite the retained asset. The proof, rather
than the finite grid, establishes the universal formulas.

`assets/README.md` and `util/README.md` describe the files in those
folders.
