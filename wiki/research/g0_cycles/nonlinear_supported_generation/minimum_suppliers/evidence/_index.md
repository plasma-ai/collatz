---
name: research/g0_cycles/nonlinear_supported_generation/minimum_suppliers/evidence
desc: "Exact suppliers, complete finite selection panels, literal nonlinear examples and native minimum certificates."
tags: []
sources: []
created: 2026-10-29T09:52:27Z
updated: 2026-10-29T09:52:27Z
---

# research/g0_cycles/nonlinear_supported_generation/minimum_suppliers/evidence

[[research/g0_cycles/nonlinear_supported_generation/minimum_suppliers/_index|..]]

[[research/g0_cycles/nonlinear_supported_generation/minimum_suppliers/evidence/main.py|main.py]]: ...

***

From the repository root, run the full author check:

    uv run --no-sync python -O wiki/research/g0_cycles/nonlinear_supported_generation/minimum_suppliers/evidence/main.py

The full run checks all twenty bounded parameter panels in
`assets/panels.json`, all restricted supplier identities, the two-parameter
rotation audit, short-run macros, period multiplication, polynomial identities,
the quintic literalness failure, and decisive native minimum certificates.
It typically takes minutes and uses exact integer and Fraction arithmetic,
the standard library and the repository `tools.Checker` harness.
All obligations remain active under `python -O`.

For the supplier identities and nonlinear examples without the finite-state
panels, append `--quick`. This reduced mode explicitly announces the omitted
panels. It still checks both decisive endpoint native-minimum certificates,
the bounded isolated-expansion family, and the finite rotation audit.
No runtime output or cached success is an input. The optional standalone
utility entry points write only under ignored `output/` unless given an
explicit output path. Inputs and helper imports resolve within this evidence
home from an ordinary clone.

## Mathematical coverage

- `util/suppliers.py` checks L9130's six carry identities and margin,
  L9131-L9132's commuting affine identities and supplemental lengths,
  the native sign and multiplier controls, the 2-adic state filter and the
  exact least nonfixed native53 minimum. The written commutation proofs
  supply all lengths; samples do not.
- `util/finite_cover.py`, `lookahead_cover.py`, `context_cover.py` and
  `word_cover.py` enumerate every filtered state in their declared boxes,
  decode exact target words, check affine endpoint identities and payment
  roots, and iteratively remove states lacking a required edge. A separate
  literal-composition enumerator cross-checks spaced samples. The mixed
  P/Q panel also checks cyclic recurrence and its period-tripling control.
- `util/family_audit.py` classifies all maps in the declared two-parameter
  base-word panel. `macro_repair.py` checks all declared short excursions.
- `util/period_tripling.py` checks the closed identity and every three-part
  cut of its frozen target. `period_family.py` checks the finite threshold
  and exact rational itineraries for the isolated-expansion family.
- `util/nonlinear_certificate.py` checks the complete literal quadratic
  polynomial identity, the integral quintic with its nonliteral carry,
  and the binomial-polynomial repair test. It reruns every smaller odd
  start for native625 below 23375 and native28561 below 287807. A cutoff
  would be reported as unresolved and fail the certificate.

The native endpoint certificates also cover their smaller divisor offsets
by scaling. No candidate native minimum is discarded by a coprimality filter.
Returning to the initial point records a cycle; descending below it proves
it was not a minimum; repeating another point excludes its being cyclic.
Thus the exclusions do not impose a target-period cutoff. The clock ratio
is compared as an exact Fraction. The full native inputs are reconstructed
from the declared offsets and all smaller odd starts, not read from a cache.

## Limits of verification

These are author checks, not independent review. The proof of the free
closed-transfer lemma, the commutation deductions, L9102's rational
classification and its conductor/finite-cover consequences remain written
mathematics. Finite-panel emptiness has precisely its parameter and online
quantifier scope. Ordinary source coverage, source-conditioned scalar closure,
frozen support and rank descent remain open.
