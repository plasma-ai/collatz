---
name: theory/spine_potential/L8960_full_window_fourier_concentration
desc: "Flat and fixed-v whole-band endpoint laws concentrate relative to the original band scale, so their first full-window Fourier mode tends to one."
tags: []
sources: []
id: L8960
statement: |
  Let T be positive shortcut Collatz, N=2^h, B_h={N,...,2N-1},
  z_h(n)=T^h(n), and v(n)=2^v_3(n+1)/(n+1)^(5/4).
  Then N^(-1)sum_(n in B_h)exp(2*pi*i*z_h(n)/N) tends to 1
  as h tends to infinity. The normalized v-weighted average of the same
  exponential also tends to 1. Thus whole-band full-h-bit uniformity
  fails for both measures. No assertion is made for survivor-conditioned,
  complete-b-weighted, or transported v*lambda_h^(1/4) measures.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-31T20:24:32Z
---

# theory/spine_potential/L8960_full_window_fourier_concentration

[[theory/spine_potential/_index|..]]

[[theory/spine_potential/L8960_full_window_fourier_concentration/_proof|_proof]]: An affine fractional-moment bound and a ternary divisor moment prove both Fourier limits.

***

The [analytic proof](_proof.md) retains the actual integer band and
its exact affine carry. The conclusion is a scoped obstruction to one
uniformity hypothesis, not to all Fourier or source-paid methods.

**Standing.** Author-recorded, tier 0. The
[[research/spine_potential/late_source_green/labelled_windows/diagnostics|finite Fourier tests]]
illustrate the stated measures separately from the late survivors.

**Verification.** The proof carries the limit. The
[[research/spine_potential/late_source_green/labelled_windows/evidence/_index|evidence]]
uses exact integer endpoints and floating FFT diagnostics.

## Roadmap

The stated limit is proved. It leaves conditional and
lower-resolution laws, and nonuniform main terms, available for the
[[research/spine_potential/late_source_green/labelled_windows/_index|labelled continuation]].
