---
name: theory/g2_divergence/L11560_original_shadow_floor
title: "An original minimum floor bounds an early rational shadow"
desc: "A long source odd run at the paid GE graph forces an exact contracting rational input shadow and an original-price drop at the first cut."
tags: []
sources: []
id: L11560
statement: "Let positive ordinary n,m have n beginning AA, M=m+1=(459(n+1)-312)/1024, and (T^14 n,T^6 m) on G:y=(17x-95)/36. If J9(T^t n)>=J9(n) for every t>=0, then d(T^6 m)<=61. More generally at any later actual G cut with shifted input X and source depth R, R>=31h forces X_after=76/17+(3^18/2^31)^h(X-76/17) after31h input steps and d(input_after)>=2, hence X_after>(n+1)/2 under the same original floor."
status: proved
tier: 0
depends_on: []
created: 2026-10-29T16:00:00Z
updated: 2026-10-29T16:13:17Z
---

# An original minimum floor bounds an early rational shadow

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L11560_original_shadow_floor/_proof|_proof]]: Complete author argument with ordinary guards and original-source scope.

***

The [complete author argument](_proof.md) has tier0 standing. No
independent review, target proof or all-positive alphabet exclusion is asserted.

The [[research/g2_original_source_carry/forced_outputs/evidence/_index|local exact evidence]] replays the
integer guards, prices and finite obligations. Run from the repository root:

```sh
uv run --no-sync python -O wiki/research/g2_original_source_carry/forced_outputs/evidence/main.py
```

The [[research/g2_original_source_carry/forced_outputs/_index|whole-source sketch]] identifies the missing arbitrary-H2
acquisition and same-source infinite continuation. Finite evidence does not
discharge those hypotheses.


## Roadmap

The stated result has a complete author argument. The remaining research
obligation is the whole-source acquisition and joint full-depth bound under
the complete minimum, beyond these restricted hypotheses and finite witnesses.
