---
name: theory/g0_cycles/L11060_anticycle_conductor_resonance/evidence
desc: "Exact target spectra, literal signed paths and prime-order certificates for the twenty-one-edge conductor resonance."
tags: []
sources: []
created: 2026-10-29T02:35:00Z
updated: 2026-10-29T02:53:06Z
---

# theory/g0_cycles/L11060_anticycle_conductor_resonance/evidence

[[theory/g0_cycles/L11060_anticycle_conductor_resonance/_index|..]]

[[theory/g0_cycles/L11060_anticycle_conductor_resonance/evidence/main.py|main.py]]: ...

***

From the repository root run:

    uv run --no-sync python -O wiki/theory/g0_cycles/L11060_anticycle_conductor_resonance/evidence/main.py

The full deterministic check uses Python integers and Fraction plus the
repository Checker/parser, takes seconds to a minute and less than 1 GiB,
and writes nothing. Failures remain active under optimization.

The exact input in assets/template.json contains the complete fifty-letter
forcing-251 source, its root, stripped twenty-one-edge path, seven positive
maximal-divisor certificates, four minimal failed moduli, and prime-order
data. The source is the full_u_251_50_7 word also retained in
wiki/research/g0_cycles/full_u_weighted_selection/evidence/assets/source_controls.json.
This owner recomputes its closed rational unit cycle, full U, missing
ordinary unit S, fixed-edge prefix and complete signed anticycle.

Positive certificates are checked directly. Negative cases are recomputed
by the complete split-position method proved in the owning proof, including
all allowable profile shifts in the boxed mode. The bare calculation
represents all 3247943160 positive 21-words of clock 36; the restored
control represents all 25140840660 positive 25-words of clock 40.
Divisibility closure covers every one of the 32 core divisors. Separate
small direct enumerations check the search implementation.

The driver also checks the exact orders modulo all five primes, the
1398020 resonance modulus, the strict product constant excluding
nonpositive resonances, and the stated block-count lower bound. The proof
supplies the ordinary divisibility and all-order implications; finite
success output alone is not an infinite theorem. This is author evidence,
not independent verification or an ordinary source search.
