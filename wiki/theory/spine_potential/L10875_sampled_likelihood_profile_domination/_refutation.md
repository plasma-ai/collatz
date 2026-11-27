---
name: theory/spine_potential/L10875_sampled_likelihood_profile_domination/_refutation
desc: "Author argument for L10875 at its stated scope."
tags: []
sources: []
created: 2026-10-29T04:27:30Z
updated: 2026-10-29T04:27:30Z
---

# theory/spine_potential/L10875_sampled_likelihood_profile_domination/_refutation

***

For H>=2 take z_H=3*2^(H-1)-1. Its H-step window has H-1 odd
inputs and endpoint y_H=(3^H-1)/2. Also v_3(z_H+1)=1 while
v_3(y_H+1)=0. Hence its single source contribution satisfies

```text
u(z_H)q(z_H)/u(y_H)
 >=[2^a/((3/2)3^beta)]*[(6/5)(3/2)^beta]^H.
```

The base exceeds one for every beta>0. No finite C works, for any a.
This refutes pointwise domination by this family of profiles. It does not
refute the originally labelled 28-window sum in [[theory/spine_potential/L10869_joint_likelihood_bound/_index|L10869]]: an individual
absolute source charge can be small while its target profile is far smaller.

**Verification record.** Complete author refutation, tier 0. The exact
moving-source formulas are replayed at H=2,3,4,8,16,32,64,128,256.
