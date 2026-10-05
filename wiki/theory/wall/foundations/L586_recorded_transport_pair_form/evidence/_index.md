---
name: theory/wall/foundations/L586_recorded_transport_pair_form/evidence
desc: |
  Two exact legs for L586: bounded twin census with word reconstruction,
  transported-edge, mark-law, and germ-coboundary checks on the cyclic
  locus; sign-purity, itinerary-injectivity, component/tail-class
  equivalence, and mark-law checks on the whole line.
tags: []
sources: []
created: 2026-07-29T00:00:00Z
updated: 2026-09-05T00:54:50Z
---

# theory/wall/foundations/L586_recorded_transport_pair_form/evidence

[[theory/wall/foundations/L586_recorded_transport_pair_form/_index|..]]

[[theory/wall/foundations/L586_recorded_transport_pair_form/evidence/main.py|main.py]]: ...

[[theory/wall/foundations/L586_recorded_transport_pair_form/evidence/verify/_index|verify/]]: Preserved structurally disjoint integer-orbit verifier leg for the five
component claims used by the repaired pair-form assembly.

***

`main.py` drives two legs under `util/`, checking each leg's printed pass
sentinel rather than its exit code alone.  `util/cyclic_probe.py` covers the
cyclic clauses (twin census, mark law, word reconstruction from
\((E,k,\rho)\), transported-edge identities, germ-coboundary checks, and an
off-endpoint reciprocal-slope mutation); `util/full_interface_probe.py`
covers the full-line clauses (sign purity forward and on both backward
branches, the residue-to-parity bijection, itinerary periodicity from cycle
entry, same-component iff orbits merge iff exact eventual-periodic tail keys
agree on all bounded resolved pairs, with both directions checked,
per-component mark law, and a five-mutation battery whose component mutation
coarsens the implemented tail key and discovers its own failing pair).
Everything is standard-library-only,
uses integers and `Fraction`, keeps every check active under optimized
Python, accepts `--output-dir`, and defaults to the canonical `output/`
home.

The default finite census is corroboration only.  The universal pair-form
classification is the symbolic argument in `_proof.md`.
