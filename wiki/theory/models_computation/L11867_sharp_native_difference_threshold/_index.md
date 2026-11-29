---
name: theory/models_computation/L11867_sharp_native_difference_threshold
desc: "The exact binary error threshold for finite differences of native increments is (16^q-(-1)^q)/17, with native equality witnesses."
tags: []
sources: []
id: L11867
statement: |
  Let positive integers g_n satisfy 8g_(n+1)=9g_n+e_n, e_n in {0,1},
  on a finite consecutive interval, and let K_n=(g_n+e_n)/8 and
  Delta a_n=a_(n+1)-a_n. Put T_q=(16^q-(-1)^q)/17 for q>=0.
  Whenever the indicated terms are available,
  8^q Delta^q K_n=K_n+sum_(j=1)^q 8^(j-1) Delta^j e_n, and the
  absolute value of the sum is at most T_q. Both extremes occur on binary
  words. K is nondecreasing, so K_u>T_q makes every available
  Delta^q K_(u+j) positive. For each q>=1 the positive native source
  g_0=8T_q-e_0, with e_i=(q-i) mod2 for 0<=i<=q, realizes
  K_0=T_q and Delta^q K_0=0. Thus the strict threshold cannot be lowered.
status: proved
tier: 0
lean: Collatz.L11867.claim
depends_on: []
created: 2026-10-29T14:06:49Z
updated: 2026-11-25T01:24:40Z
---

# theory/models_computation/L11867_sharp_native_difference_threshold

[[theory/models_computation/_index|..]]

[[theory/models_computation/L11867_sharp_native_difference_threshold/_proof|_proof]]: The exact binary error threshold for finite differences of native increments is (16^q-(-1)^q)/17, with native equality witnesses; proof.

***

**Standing.** Author-recorded proof, tier 0. The declaration named in
the `lean:` field, `Collatz.L11867.claim`, exists in the Lean corpus and
passes the axiom audit (propext, Classical.choice, Quot.sound; no sorry,
no native_decide). No `Fidelity.lean` pins and no independent
whole-statement fidelity audit of that declaration are retained, so the
tier stays as recorded. No independent review,
native infinite-source exclusion or proof of Collatz boundedness is asserted.

The exact binary error threshold for finite differences of native increments is (16^q-(-1)^q)/17, with native equality witnesses.

The complete argument is in [_proof.md](_proof.md). The
[[research/record_depth_duality/escaping_images/record_clocks/source_certificates/compiler_certificates/integer_sources/newton_filters/_index|mixed-filter research owner]] explains its role in
the original-source coverage attempt and retains the full boundedness consumer.

## How to verify

Read the exact statement and proof. From the repository root run:

```sh
uv run --no-sync python wiki/research/record_depth_duality/escaping_images/record_clocks/source_certificates/compiler_certificates/integer_sources/newton_filters/evidence/main.py
```

The [[research/record_depth_duality/escaping_images/record_clocks/source_certificates/compiler_certificates/integer_sources/newton_filters/evidence/_index|evidence page]] states the exact finite
coverage. The symbolic argument, not the finite replay, supports the
all-parameter conclusions.

## Roadmap

The sharp finite threshold is proved at author standing. The mixed-filter price consumes it; supplying useful, fully paid filters on every actual infinite integer tape remains open.
