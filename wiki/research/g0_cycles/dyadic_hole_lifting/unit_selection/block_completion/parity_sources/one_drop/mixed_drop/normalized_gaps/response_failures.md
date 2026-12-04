---
name: research/g0_cycles/dyadic_hole_lifting/unit_selection/block_completion/parity_sources/one_drop/mixed_drop/normalized_gaps/response_failures
desc: "The exact planar-cylinder counterexample and the conditioning/offset repairs."
tags: []
sources: []
created: 2026-10-28T11:08:15Z
updated: 2026-10-28T11:08:15Z
---

# research/g0_cycles/dyadic_hole_lifting/unit_selection/block_completion/parity_sources/one_drop/mixed_drop/normalized_gaps/response_failures

***

The exact response and conditioning repair is [[theory/g0_cycles/L8599_mixed_block_response/_index|L8599]].

Put P=Lambda*x0 and C=Z-P. On the same exposed cylinder,

```text
dP/dc_B = nu_B Lambda*rho/(1-rho),
dC/dc_B = nu_B (Lambda-Lambda_<=r).
```

Their sum is BRL. Loud variation in the plane does not bound the mass of
the unbounded strip |P+C|<2. Within one gap all response vectors are
collinear; a direction close to (1,-1) is precisely the unpaid direction.

**Exact kill test.** The retained K=306,E=485 BOD word has k=106.
Use labels 4,8,160,164; the blocks from 4 and 160 have constants 65 and 89.
Write a=81/64, M=mu_160/mu_4, and

```text
W = x4 - rho*x160/M,
sL=17M, sU=-17rho,
B=64(M-rho), b=(64*(1-sL*W)-89B)/(65-89), d=B-b,
c=(sL-a*b, b, sU-a*d, d).
```

These coefficients lie in Z[1/6], have sum zero, and give Z=1.
The middle-gap response is identically zero. The usable Z counts in the five
gaps are (1,0,0,0,0), while 15 middle blocks have large planar responses.
Varying blocks 5,11,20 over all 64 completions gives 64 distinct P values,
pairwise separated by more than four, and exactly one Z value, namely 1.
The four label heights remain fixed on the entire test cylinder.

This **refutes the planar-strip inference**, not B-G. The coefficients fail
the necessary canonical identity sum c_i*2^(-h_i)=0, and D*Z is odd,
whereas an actual normalized gap has even numerator. Thus it is not a
counterexample satisfying the original-family and actual-normalizer rules.
Those rules are precisely the extra information a repair must use. Counting
separated planar points without using them cannot prove the required bound.

Post-mortem: discard an unconditional two-dimensional small-ball estimate.
Retain exact responses and attack canonical/valuation compatibility instead.
An independent transverse condition on (P,C) has not been proved; the two
normalizer congruences are correlated constraints on the same blocks and
cannot be multiplied as independent probabilities.
