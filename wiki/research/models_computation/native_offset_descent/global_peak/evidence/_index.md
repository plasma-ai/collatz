---
name: research/models_computation/native_offset_descent/global_peak/evidence
title: "Global peak and native-state evidence"
desc: "Exact affine certificates, complete production bounds, native integer paths, rational calibrations and bounded scope counterexamples."
tags: []
sources: []
created: 2026-10-28T06:46:00Z
updated: 2026-10-28T07:19:04Z
---

# Global peak and native-state evidence

[[research/models_computation/native_offset_descent/global_peak/_index|..]]

[[research/models_computation/native_offset_descent/global_peak/evidence/main.py|main.py]]: ...

***

Run from the repository root:

    uv run --no-sync python wiki/research/models_computation/native_offset_descent/global_peak/evidence/main.py

The same obligations remain active with `python -O`. The checker uses
Python integers, `Fraction`, the repository `Checker`, and the retained
word `assets/binary_guard.txt` and the three words in
`assets/additive_controls.json`. It reads no cached success record or
private working data and normally finishes within a minute. Failures
raise an error and give a nonzero exit status.

The evidence supports the author-recorded arguments of
[[theory/models_computation/L9687_global_peak_pq_descent/_index|L9687]],
[[theory/models_computation/L9688_unbounded_partner_height_increase/_index|L9688]],
[[theory/models_computation/L9689_binary_native_state_descent/_index|L9689]],
[[theory/models_computation/L9690_odd_order_valuation_filter/_index|L9690]], and
the [[research/models_computation/native_offset_descent/global_peak/limits|scope counterexamples]].
It is not independent or formal verification.

| Part | Exact coverage | Boundary |
|---|---|---|
| P/Q constructor | Two word identities; all production-line maxima on $u\geq211/13$; native integer P/W paths; all 35 orders with four P and three Q blocks. | The proof supplies all-order coverage within the language; the finite orders do not imply arbitrary-source coverage. |
| Unbounded reverse family | The grouped cut formulas and complete maxima at $(p,q)=(4,3),(29,23)$, plus pure W/P. | Irrational balance and divergence of both minima are proved analytically in L9688, not inferred from the samples. |
| R/Q constructor | Four polynomial identities; outgoing Q and incoming/outgoing R congruences; all twenty target production lines on the stated half-line; exact type changes. | These are the finite symbolic certificates in the all-run proof. |
| R/Q native replays | Three ordinary finite paths, including one exercising all four transitions; all 143 orders at R/Q counts $(1,1),(2,5),(3,7)$; grouped $(9,23)$; the low QR-to-IK height increase. | The integer paths are finite, not integer countercycles. The rational examples do not supply integrality. |
| Carry and one-state limits | The eight-step ordinary height escape; the factor-seven denominator-loss example; the signed negative anchor's exact preperiod and cycle. | These refute the specified local or one-state repair only. |
| Binary floor witness | All phases through their first floor failure; all 623322 specified nontrivial positive affine candidates. | Odd slopes through 15 and offsets of absolute value at most 127 only; no unbounded-partner obstruction. |
| Additive controls | Exact $3x+k$ cycles for $k=61,251,283$; complete finite functional graphs through their greatest labels; all stated bounded affine partners. | Leastness is within the stated normalized class; these supply no ordinary $3x+1$ source. |
| Odd-order filter | $3\leq n\leq60$, ordinary E range, and odd powers through $4E$; the only found minimal odd order is $(n,E,b)=(4,7,23)$. | The all-parameter necessary condition has a separate Jacobi-symbol proof. The scan neither classifies all exceptions nor forces source closure. |
| Map controls | First valuations at integer inputs 95 and 1095 for $3x+1$, $5x+1$ and $3x-1$. | The complete signed, positive control-cycle and terminal replays remain in the parent evidence entry point. |

For the inherited controls also run:

    uv run --no-sync python wiki/research/models_computation/native_offset_descent/evidence/main.py

Neither entry point proves the open universal native-cover selector or
infinite reapplication of any target language.
