---
name: theory/models_computation/burst_compression/L11450_constant_window_paid_spans
title: "Paid full native spans on constant binary windows"
desc: "Explicit polynomial relations give full integral spans below the native height budget on both constant binary windows, with a conditional fixed-source exclusion through L11441."
tags: []
sources: []
id: L11450
statement: "Let n>=2, q=8/9, e in {0,1}, and A_(i,k)=q^(binom(i-k,2)+e(i-k)) for rows 1<=i<=n and columns 2<=k<=2n. There are n-1 independent integral kernel vectors, explicitly given in the proof, each of sup height at most 2^n*9^((5n^2+3n)/2), strictly below R_n=9^(n^2+1)*2^(16n^2). Thus cofinal constant native windows at the strict anchors in the original-source setting of L11441 exclude an ordinary integer value F(z). This is a conditional source exclusion, not acquisition of such windows from H2."
status: proved
tier: 0
depends_on: ["L11441"]
created: 2026-10-29T15:45:00Z
updated: 2026-10-29T16:02:54Z
---

# Paid full native spans on constant binary windows

[[theory/models_computation/burst_compression/_index|..]]

[[theory/models_computation/burst_compression/L11450_constant_window_paid_spans/_proof|_proof]]: Exact argument and limits for paid full native spans on constant binary windows.

***

Let n>=2, q=8/9, e in {0,1}, and A_(i,k)=q^(binom(i-k,2)+e(i-k)) for rows 1<=i<=n and columns 2<=k<=2n. There are n-1 independent integral kernel vectors, explicitly given in the proof, each of sup height at most 2^n*9^((5n^2+3n)/2), strictly below R_n=9^(n^2+1)*2^(16n^2). Thus cofinal constant native windows at the strict anchors in the original-source setting of L11441 exclude an ordinary integer value F(z). This is a conditional source exclusion, not acquisition of such windows from H2.

Author-recorded, tier 0. The [proof](_proof.md) gives the exact scope. No independent or formal verification is claimed.

The [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/native_lattice_flags/evidence/_index|portable evidence]] checks the retained finite instances and counterexamples. It does not prove a cofinal supplier. The [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/native_lattice_flags/_index|native lattice route]] explains the mathematical use.

## Roadmap

The stated result is closed at author standing. The cofinal last-minimum estimate and all whole-target acquisition obligations remain open.
