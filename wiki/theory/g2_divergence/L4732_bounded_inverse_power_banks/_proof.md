---
name: theory/g2_divergence/L4732_bounded_inverse_power_banks/_proof
title: Proof of finite-bank inverse properness
desc: Exact inverse-power divisibility and positive height bounds remain proper under a bounded number of word changes.
tags: []
sources: []
created: 2026-10-28T22:37:28Z
updated: 2026-10-28T22:37:28Z
---

# Proof of finite-bank inverse properness

***

**Verification.** Author-recorded proof only; no independent review.

For a fixed nonempty
literal word with affine map (Pz+C)/H, P=3^O>H=2^L, C>0, put
Delta=P-H and W=Delta X+C. Its h-fold inverse satisfies

    P^h(Delta Y+C)=H^h W.

Since P is coprime to H and Delta, integrality is equivalent to P^h|W.
For sufficiency, reduce the quotient modulo Delta and use P=H modulo
Delta. The resulting integer lies in the unique literal parity cylinder;
positivity must still be checked. The inequality P^h<=W gives

    Y >= [W^(log H/log P)-C]/Delta -> infinity as X -> infinity,

uniformly in h among the positive integral predecessors. If instead P<H,
the inverse power is at least X whenever X>=C/(H-P), so it too is uniformly
proper at infinity. Pure even words have the same elementary property.

Now fix ANY finite bank of nonempty words and a bound R on the number of
successive inverse powers. Each member has an increasing lower bound
tending to infinity, uniform in its power; take their finite minimum together with the identity function, denoted g,
above all contracting-word thresholds. Including the identity covers zero
powers and fewer than R slots. Composing at most R such bounds
still tends to infinity, uniformly over the word choices and powers.

Therefore a bounded number of changing powers from a fixed bank cannot
supply bounded-height ancestors of arbitrarily late positive outputs.
Factoring through L4730 gives the same conclusion for a competing entry
prefix followed by its binary suffix: y>=x tends to infinity, the earlier
source z does too, while full payment requires z to remain below a bounded
quantity tending to Lambda(n). It does NOT cover unbounded word changes or a
growing bank. It is a properness obstruction, not a GE exclusion.

An integer solution of a shortcut word's affine congruence lies in its
unique parity cylinder modulo 2^L. Positivity then makes its intermediate
states the actual positive shortcut trajectory. This proves that no formal
or rational inverse is being substituted for the stated ordinary sources.

The late-entry corollary uses the bounded offset of
[[theory/g2_divergence/L4730_ge_inverse_entry_factorization/_index|L4730]]
and x/P_entry -> Lambda(n) from
[[theory/g2_divergence/L4706_drop_charged_occupancy/_index|L4706]].
Payment requires z<(x+H)/P_entry with H=287/115, while the finite-bank
properness lower bound tends to infinity.

For 3x-1 the word 110 has P=9,H=8,C=-5, and W=0 at its positive fixed
source X=5. The proof's required positive W fails there. Native 5x+1
also has finite-bank properness after replacing P by 5^O; that statement
alone excludes no quinary orbit. Neither this result nor its finite tests
covers unboundedly many changes or a growing bank of words.
