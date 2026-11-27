---
name: research/cofactor_approximation/evidence
title: "Exact finite evidence for cofactor approximation"
desc: "Deterministic head decisions, integer capture witnesses, exact approximation trials and native controls."
tags: []
sources: []
created: 2026-10-28T03:46:30Z
updated: 2026-10-28T03:46:30Z
---

# Exact finite evidence for cofactor approximation

[[research/cofactor_approximation/_index|..]]

[[research/cofactor_approximation/evidence/main.py|main.py]]: ...

***

From the repository root:

```sh
uv run --no-sync python wiki/research/cofactor_approximation/evidence/main.py
```

The default run performs all listed checks; there is no reduced mode. Runtime
is normally under a few minutes. It uses Python integers and rational numbers,
the shared `tools.Checker`, and the repository's installed `gmpy2` for exact
rational linear algebra. No network, private paths, cached output, randomness
or discovery search outside the declared finite domains is required. Failure
exits nonzero, also under `python -O`.

## Declared coverage

- The exact recurrence modulo \(2^{1024}\), compatible eta lifting through
  600 bits, sharp tie witnesses, and five rational candidates rejected with
  64 unused bits after each training precision.
- Literal boundary transitions on the Cartesian product
  \(s,t\in\{0,1,2,8,32\}\), and the exact \(h=4\) successor nonclosure
  witness.
- Complete normalized residual searches for every excess \(1\le e\le12\)
  and every reserve allowed by the proved bound. Searches have no resource
  cutoff; an exception is a failure, not an excluded case.
- All 242 formal tails of letter length one through five beginning `u` or
  `p`, each at four fixed heights and two above its own proved threshold:
  1452 comparisons of the cost decoder, count decoder and normal form.
  Within this domain, separated-run tails beginning `uo` are also checked
  to lack a paying full head at each fixed height \(h=2,4,8,16\).
- All concatenations of 4, 6 or 8 blocks chosen from `uo` and `uoo`, and the
  explicit adjacent-`u` counterexample to the broader p-free claim. These
  finite checks supplement the written count proof.
- Four literal certificates in `assets/certificates.json`, recorded as exact
  mathematical words, parameters and endpoint times. Their search provenance
  is the complete inverse-head decoder on the actual modular cofactor tails.
  The checker reconstructs the original and donor, replays all nonpacket
  guards and uses the proved packet identity for long packet segments.
- Logarithm Padé valuations at powers of two \(2\) through \(128\), with
  coefficient cancellation through order \(16\); both displayed nested-log
  construction tables, with direct rational-system cancellation and separately
  lifted eta digits.
- Two nested generic-center stages for each terminal run \(2,3,4\), checking
  compatibility, separated itineraries, loop and shorter-window full-head
  exclusion, and the failure of the integer normalization \(A_0=1\).
- Four actual finite-cofactor defect failures and the displayed native
  \(3x-1\) and \(5x+1\) cycle and run formulas on the stated finite domains
  in `main.py`.

The implementations in `util/decoders.py` and `util/arithmetic.py` are local
helpers. They are separate exact formulations, not independently reviewed
verification legs. The cache limits affect retention of computed states, never
the search domain. Required witnesses are retained as inputs; no saved PASS
banner is used.

## Limits

The infinite results rest on the written proofs of
[[theory/models_computation/L9233_exact_cofactor_centers/_index|the exact center]],
[[theory/models_computation/L9234_fixed_tail_capture_normal_form/_index|the fixed-tail normal form]],
[[theory/models_computation/L9235_point_separation_capture_obstruction/_index|the generic-center obstruction]],
and [[theory/models_computation/L9236_dyadic_logarithm_pade_bound/_index|the one-log bound]].
The dimension argument, not two finite nested stages, supplies infinitely many
bad windows with eventual point separation. The
[[theory/models_computation/L9237_eta_integer_separation/_index|normalized eta estimate]]
and [[research/cofactor_approximation/_index|universal capture]] remain open.
