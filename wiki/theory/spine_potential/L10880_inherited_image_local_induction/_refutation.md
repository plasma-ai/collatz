---
name: theory/spine_potential/L10880_inherited_image_local_induction/_refutation
desc: "Author argument for L10880 at its stated scope."
tags: []
sources: []
created: 2026-10-29T04:27:30Z
updated: 2026-10-29T04:27:30Z
---

# theory/spine_potential/L10880_inherited_image_local_induction/_refutation

***

The original z=61 in B_5 has state (o,b)=(3,26) and endpoint 53.
Exact rational enumeration of the two source-bit extensions gives

```text
QF/F=133/75,
Q^2F/F=2143/1000,
Q^4F/F=72972119/37968750,
Q^8F/F=405538605191041/192216796875000.
```

Every ratio exceeds one, so no listed L works. Also the original 22
in B_4 reaches (2,4), endpoint 13, where QF/F=97/50.
At that state the two branch ratios are 3/2 and 54/25; hence no
positive mixing bias fixes the one-extension inequality. With odd
probability 3/5 the ratio is 237/125. Adding a constant to F cannot
repair the drift, because Q1=1.

These are source-word extensions, not independent future orbit windows.
They refute only the unrestricted local inequalities stated here. A
different signed aggregate bound, an eventual restricted cone, and the
conditional moment in [[theory/spine_potential/L10867_conditional_inherited_image_moment/_index|L10867]] remain open.

**Verification record.** Exact author refutation, tier 0. The witness
originals, states and every finite extension branch are recomputed.
