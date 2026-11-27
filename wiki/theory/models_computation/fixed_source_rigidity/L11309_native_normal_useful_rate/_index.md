---
name: theory/models_computation/fixed_source_rigidity/L11309_native_normal_useful_rate
title: "L11309: a source-aware useful-row rate at normal windows"
desc: "An open same-source exponential useful-row supplier would fit inside all three native geometric price margins; effective shifts remain additional."
tags: []
sources: []
id: L11309
statement: "For each native ratio p/q in {9/8,243/128,2187/2048}, every hypothetical infinite positive ordinary binary path q y_(i+1)=p y_i+(p-q)e_i satisfying its unchanged physical source chart and all native guards, and each fixed shift m, there exist C>0 and infinitely many odd-normal N with k=floor(N/2), and an integral lambda in ker H_(m,N-1,k)^t, such that sum lambda_r y_(m+r) is nonzero and ||lambda||_1<=C 2^(5N/4). The charts y0=(a n+b)/h are (1,5,2),(115,251,36),(139,2363,128), with one fixed positive ordinary n."
status: open
depends_on: []
created: 2026-10-29T19:00:00Z
updated: 2026-10-29T22:09:38Z
---

# L11309: a source-aware useful-row rate at normal windows

[[theory/models_computation/fixed_source_rigidity/_index|..]]

***

**Standing.** Open. No proof, refutation or independent tier is claimed.

Here H_(m,R,k)=(e_(m+r+i))_(0<=r<=R,0<=i<k), and an odd normal
order N>=2 means det(e_(m+r+i))_(0<=r,i<N) is odd. Every state and
endpoint in a window belongs to the same positive ordinary path.

This source-conditional statement is equivalent by vacuity and the proved price implication to exclusion on the same native infinite-path domain. It is not a strictly weaker keystone. The [[research/models_computation/source_arithmetic_tools/rigidity/normal_windows/_index|editable sketch]] also considers the stronger word-only spanning-rate supplier. The conditions 32p^4<q^6 hold at all three native ratios, so the asserted nonzero value would eventually have price below q^k. The full integer divisor floor in [[theory/models_computation/fixed_source_rigidity/L11305_normal_window_nonvanishing/_index|L11305]] yields a contradiction. Neither the asserted row nor the source-uniform shift threshold is supplied by that implication.

## Roadmap

The [[research/models_computation/source_arithmetic_tools/rigidity/normal_windows/_index|normal-window sketch]] states the remaining native height and uniform-shift obligations. A source-aware useful direction with the stated price is missing. The generic determinant bound has order N log N in its logarithm. The word-only subexponential substitute is false.

The [[research/models_computation/source_arithmetic_tools/rigidity/geometric_rows/_index|geometric-row sketch]] supplies a conditional integral lift on an already given sparse nonroot support and an eventual geometric guard. It also refutes unrestricted word-only sparse acquisition. This advances the lift on a specified class without establishing the useful-row rate here; general dense directions and actual-source support acquisition remain open.
