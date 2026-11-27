---
name: theory/spine_potential/L10878_sampled_ordinary_survival_inclusion/_refutation
desc: "Author argument for L10878 at its stated scope."
tags: []
sources: []
created: 2026-10-29T04:27:30Z
updated: 2026-10-29T04:27:30Z
---

# theory/spine_potential/L10878_sampled_ordinary_survival_inclusion/_refutation

***

For every H>=2 take z_H=2^(H+1)-2. Then ell(z_H)=H and

```text
T(z_H)=z_H/2=2^H-1,
R(z_H)=2*3^(H-1)-1>z_H/2.
```

Ordinary killing occurs at the first step, although the first sampled
endpoint survives. The formula follows from one even step followed by
H-1 odd steps. The smallest witness is z=6, with T(6)=3 and R(6)=5.
Thus ordinary and sampled survival sets cannot be identified. This
does not refute a different implication between their uniform bounds.

**Verification record.** Complete author refutation, tier 0. The moving
formula is replayed through H=256 at the declared finite exponents.
