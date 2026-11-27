---
name: theory/g0_cycles/L12168_rational_reset_admission/evidence
desc: "Standalone exact reset words, denominator and prime-order certificates, local pole controls and finite interface checks."
tags: []
sources: []
created: 2026-10-29T11:35:00Z
updated: 2026-10-29T11:37:48Z
---

# theory/g0_cycles/L12168_rational_reset_admission/evidence

[[theory/g0_cycles/L12168_rational_reset_admission/_index|..]]

[[theory/g0_cycles/L12168_rational_reset_admission/evidence/main.py|main.py]]: ...

***

Run [main.py](main.py) from the repository root:

    uv run --no-sync python -O wiki/theory/g0_cycles/L12168_rational_reset_admission/evidence/main.py

[assets/witnesses.json](assets/witnesses.json) contains the two four-words,
the symbolic family constants, and thirty coefficients, sixty reset words,
denominators and complete prime-order certificates. Direct numerator sums
check the word identities. Symbolic coefficient identities certify the
unbounded family; sampled denominator checks merely calibrate its proof.
Exact integer and rational arithmetic and SymPy's deterministic primality
test in the retained range below $2^{64}$ check the finite certificates.

[util/controls.py](util/controls.py) reads [assets/pole.json](assets/pole.json).
It checks the ordinary finite window and powers the enormous rational
order modulo small prime cubes, without constructing its exponent word.
It also replays the stated finite two-anchor tests and compares all thirty
rational coefficient classes. Native signed and multiplier cycles are
checked by the main driver. The closed control is rational and only
locally ordinary at the listed primes.

The driver takes a few seconds, writes no files and fails explicitly under
Python optimization. Discovery searches and cached success reports are
not inputs. The owning proof supplies arbitrary cyclic concatenation;
these author checks confer no independent tier.
