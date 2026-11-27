---
name: research/g0_cycles/nonone_returns/commutator_sources/evidence
desc: "Deterministic exact source witnesses, native transport certificates, unequal-tail failures and complete conductor checks."
tags: []
sources: []
created: 2026-10-30T03:35:48Z
updated: 2026-10-30T03:35:48Z
---

# research/g0_cycles/nonone_returns/commutator_sources/evidence

[[research/g0_cycles/nonone_returns/commutator_sources/_index|..]]

[[research/g0_cycles/nonone_returns/commutator_sources/evidence/main.py|main.py]]: ...

***

Run from the repository root:

```sh
uv run --no-sync python -O wiki/research/g0_cycles/nonone_returns/commutator_sources/evidence/main.py
```

The default is the full retained evidence, including when --quick is
passed; no mathematical coverage is reduced. It uses Python exact
integers and Fractions plus the repository Checker. All outputs go to
ignored output/. Failed obligations return nonzero even under -O.
The expected default runtime is under a minute on an ordinary workstation.

| Leg | Exact coverage and role |
| --- | --- |
| transport | Four constants; 4065 comparable pairs through five blocks; 1200 changing-context comparisons and 188512 transfers. The infinite proof is L8649. |
| interpolation | All sixteen vertices and twenty-four edges, ordinary endpoints and paired pasts, the retained potential and an attaining path for L8650; the seven-vertex smaller test is retained. |
| relaxation | The sharp-interval/congruence two-conductor candidate (73,199), its native-word rejection, general signed transfer constants, and all four positive control cycles. |
| tall | Exact crossing endpoints, a uniform positive height constant, and all native phases of six primitive examples for L8651. Infinitely many tails and unbounded height use its written proof. |
| high_certificate | Complete retained atom order, all boundary-strip inequalities, primitive period, both reduced conductors, uniform all-phase height bound and actual 21-row crossing for L8652. |
| unequal_tails | All 134 complete paired sources in the declared two-tail domain, retaining 57 unguarded failures and ten guarded successes. |
| sources | 140 complete sources and 115296 native phases; sum/difference denominators, complete chained half-turns, commutators, and the thin family at parameters 1 through 80. |
| shifts | All proper shifts and sign-changing integer levels of six complete sources; exact all-phase denominator and count-subdivision tests. |

The high_source.json asset contains the exact 148-label atom and all
913 atoms of the guarded large witness. failed_guard_source.json keeps
the different order that fails the real seed guard. tall_counts.json
specifies six exact finite tail inputs; interpolation.json retains the
full sixteen-row potential. These are input witnesses, not success logs.

To additionally stream every native phase of both large atom orders:

```sh
uv run --no-sync python -O wiki/research/g0_cycles/nonone_returns/commutator_sources/evidence/main.py --full-phases
```

This takes several minutes and bounded memory. The default all-phase
height statement is proved by the prefix bound, not by omitted native
phase sampling. Both long phase checks were also run with exact integers.
The Decimal candidate search is not part of the retained evidence.

These are author checks, not an independent audit. Every rational
counterexample has its scope stated on the owning claim; none is an
ordinary positive unit-forcing countercycle.
