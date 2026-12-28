---
name: theory/models_computation/burst_compression/L11447_cutoff_two_prime_support
title: Short-order prime support at cutoff two
desc: "Short-order prime support at cutoff two."
tags: []
sources: []
id: L11447
statement: "For every n>=2, every binary sequence epsilon_h on h=1-2n,...,n-3 with epsilon_(-1)>=epsilon_(-2), and every prime p other than 2 and 3, let C_h be its cumulative sums, u_h=binom(h,2)+C_h-C_0, q=8/9 in F_p, and A_ik=q^u_(i-k) for 1<=i<=n and 2<=k<=2n. If A has row rank less than n over F_p, then the multiplicative order of q is at most 2n."
status: open
depends_on: []
created: 2026-10-29T14:33:47Z
updated: 2026-12-28T06:12:29Z
---

# Short-order prime support at cutoff two

[[theory/models_computation/burst_compression/_index|..]]

***

For every n>=2, every binary sequence epsilon_h on h=1-2n,...,n-3 with epsilon_(-1)>=epsilon_(-2), and every prime p other than 2 and 3, let C_h be its cumulative sums, u_h=binom(h,2)+C_h-C_0, q=8/9 in F_p, and A_ik=q^u_(i-k) for 1<=i<=n and 2<=k<=2n. If A has row rank less than n over F_p, then the multiplicative order of q is at most 2n.

This is open. All strict words through order six and the specified samples through order ten pass the exact all-prime test. A proposed proof via a single minor with only small-order factors fails, and extending the assertion to cutoff three is false. Collective minor arithmetic is still a possible route. Even a proof would not bound multiplicities or the required odd representative.

The [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/span_and_native_prices/native_arithmetic|native construction]] gives the exact definitions, first tests and failed repairs. The [[research/models_computation/nine_row_independence_l11447/_index|reported nine-row argument]] claims independence of every nine selected rows above an explicit large cutoff, at primes whose order of $8/9$ exceeds $2n$. That report is author-recorded, awaits independent mathematical review, and has no Lean verification. It does not prove this claim. The [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/span_and_native_prices/remaining_gap|whole implication]] retains every other obligation toward L528. No independent hardness comparison or proof of a strictly weaker keystone is claimed.

## Roadmap

Prove or refute the stated uniform input on one fixed word. Retain full polynomial division and multiplicities, the actual specified odd class, and the same anchor. The finite evidence establishes only its declared finite ranges. The reported nine-row argument leaves smaller sizes and larger supports open, and it still needs independent mathematical review.
