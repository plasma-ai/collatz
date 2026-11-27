---
name: theory/g1_tower/L3519_integer_target_coset_minimum/_proof
title: "Proof: Exact target-coset minimum at an integer"
desc: A linear representative attains the weighted evaluation lower bound, including the odd congruence.
tags: []
sources: []
created: 2026-10-27T16:40:00Z
updated: 2026-10-27T16:40:00Z
---

# Proof: Exact target-coset minimum at an integer

***

If W_M(E)<|N|, then |E(a)+N|<2|N|<2^n. The congruence forces E(a)=-N, contradicting |E(a)|<=W_M(E). This proves the lower bound without a degree restriction.

For N=0 take E=0. Otherwise write s=sign(a), sigma=sign(-N), and choose 0<=t<h/g satisfying

```text
sigma*s*(1-a)*t = N modulo h.
```

After division by g its coefficient is a unit modulo h/g, so such a t exists. Put c=sigma*s*t and E(z)=-N+c(z-a). Its two required evaluations are exact. The size hypothesis gives Mt<=|N|, so its constant coefficient is sigma(|N|-Mt). Thus

```text
W_M(E)=|N|-Mt+M*t=|N|,
W_b(E)=|N|+t(b-M).
```

For a source target N=(p^L a-B_L)/2^J, the condition g|N follows from B_L=p^L modulo the stable odd h. At a negative bank a=-M the exact minimum of the image correction divided by p^L+B_L is (M+F_L)/(1+F_L), provided the moderate-size and attainment hypotheses hold. It is at least one. This does not construct an H1 integer orbit or refute an H1-specific small-image theorem.

## Verification record

Author-recorded proof; the finite evidence is an internal check and confers no independent tier. No external value theorem is imported.
