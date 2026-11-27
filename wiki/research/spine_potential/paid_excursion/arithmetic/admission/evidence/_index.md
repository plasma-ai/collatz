---
name: research/spine_potential/paid_excursion/arithmetic/admission/evidence
desc: "Exact native witnesses, finite word checks, ancestor graph and bounded least-source searches."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T13:08:58Z
---

# research/spine_potential/paid_excursion/arithmetic/admission/evidence

[[research/spine_potential/paid_excursion/arithmetic/admission/_index|..]]

[[research/spine_potential/paid_excursion/arithmetic/admission/evidence/main.py|main.py]]: ...

***

Run from the repository root:

    uv run --no-sync python -O wiki/research/spine_potential/paid_excursion/arithmetic/admission/evidence/main.py

Full and quick modes perform identical checks with exact integers and
fractions. Runtime is seconds to a minute with a four-GiB ceiling.
The driver uses tools.Checker; helper failures raise even under -O.
Results go only to ignored output/. Required witness words and integers
are explicit in the helpers and are reconstructed independently by literal
native iteration. No cached success is read.

Coverage: 2046 A/B words, 769 ordered swaps, 1022 periodic centers,
2176 one-switch cases, common residue moduli for lengths one through five,
the compact-product family at exponents 1,2,4,8,16,32,64, all 4094
AB/BA codes through eleven pairs, and all 32766 nonempty parity words
through length fourteen. The complete primitive graph through 8192
certifies its own stopping cap, the ancestor witnesses and ranks.
The exact best-first constructor retains minimum source and endpoint
records through thirty blocks; monotonicity of extensions gives its
finite completeness, and exhaustion before every length is a failure.
Every least record is replayed literally. The two objectives can have
different minimizers. No finite search proves a uniform price or ordinary
positive avoidance. Analytic proofs are separate.

The negative fixed controls and the distinct J-map countercontrol remain
in the two-branch checks. Native five has different primitive admission;
no coefficient or price in this owner is transported to it.
