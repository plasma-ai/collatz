---
name: theory/spine_potential/L10874_even_source_profile_domination/_refutation
desc: "Author argument for L10874 at its stated scope."
tags: []
sources: []
created: 2026-10-29T04:27:30Z
updated: 2026-10-29T04:27:30Z
---

# theory/spine_potential/L10874_even_source_profile_domination/_refutation

***

For odd n>=1 take E_n=3^n-1 and Y_n=(3^(n+1)-1)/4. These are
positive even integers, l(E_n)=1 and S(E_n)=Y_n. Their valuations are
v_3(E_n+1)=n and v_3(Y_n+1)=1. The single actual source E_n gives

```text
[(P sigma)(Y_n)/sigma(Y_n)]^4
 >=(3/4)^7(3/2)^(7(n-1))(1+3^(-n))^6,
```

which tends to infinity. These E_n are the first-even images of the
positive originals 2^n-1. Thus the failure is on actual integer sources.
The family moves down in size by a factor tending to 3/4; a large local
valuation spike is delivered to a small target profile. This refutes every
finite C in the statement, not the aggregate pairing in [[theory/spine_potential/L10872_fixed_source_return_power_bound/_index|L10872]].

The bounded weighted band candidate with C=1 also fails: at H=7,g=11,
the exact fourth-root enclosures give N_(7,11)>1 and
N_(7,11)/(31/32)^11>2, where N is the normalized weighted return mass.
That finite witness is separate from the infinite pointwise counterfamily.

**Verification record.** Author refutation, tier 0. The identity is replayed
through n=129, and the B7 witness is enclosed by exact rational intervals.
The infinite conclusion follows from the displayed growing lower bound.
