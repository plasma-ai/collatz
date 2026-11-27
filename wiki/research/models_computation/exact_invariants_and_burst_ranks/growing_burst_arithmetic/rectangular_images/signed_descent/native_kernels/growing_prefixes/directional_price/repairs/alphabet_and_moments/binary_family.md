---
name: research/models_computation/exact_invariants_and_burst_ranks/growing_burst_arithmetic/rectangular_images/signed_descent/native_kernels/growing_prefixes/directional_price/repairs/alphabet_and_moments/binary_family
title: "Buffers and the original source price"
desc: "The delayed family survives larger jump buffers but its ordinary realizers pay an exponentially growing source."
tags: []
sources: []
created: "2026-10-29T01:20:00Z"
updated: "2026-10-29T01:20:00Z"
---

# Buffers and the original source price

***

The [[theory/models_computation/growing_burst_arithmetic/L8219_binary_nonjump_skew_family/_index|rank-three tail bound]] gives (CF): skew >= (7/4)^((L-3)/3)/18.

## Enlarged jumps


Let D=L+b, b>=1, 2b+2<=N-L, and define an enlarged jump by
delta<=D and order>=delta+D+3. This order glues at consecutive scales
when D grows by at most2. Take F=X^(D-1)H/Q instead. Its reduced numerator
has degree D+2, and the same degree/order comparison excludes a jump.
Its nonzero kernel columns are the construction at N'=N-b+1 with the same L, and b-1
additional zero columns. The rank-three tail still has length L, so(CF)
is unchanged. This covers constant and O(log N) buffers.

The exact enlarged tests at N48,80,160, b=1 and ceil(log N), all have positive
non-jump slack. A buffer is not a repair at the false calibration rate.

### Source price and the surviving repair

The original family has L initial zero digits. Any positive integer chart
realizer must satisfy q^L|y_0, hence y_0>=q^L. Its source necessarily
changes with N. The evidence reconstructs full ordinary CRT realizers at N24/48 in all
three charts, replaying every parity and original affine bank.

For a zero run of length h starting at clock u of ONE source,

    q^h | y_u <= r^u(y_0+1),
    h log q <= u log r+log(y_0+1).

This pays the delayed prefix. Trimming it must retain that original
endpoint price. A source-conditioned inverse theorem could use such
paid transients and rational descriptions, rather than universal ASL.
It is not yet a theorem. L8211 forbids substituting the simpler full-span
height/literal-repeat dichotomy. Its known two-period fixtures have weak
jumps; this new family has a source-paid constant prefix. No classification
of all remaining full-index non-jump source windows was obtained.
The same fixed-source useful-row input remains unknown.
