---
name: theory/g0_cycles/L2491_cyclic_norm_exact_gcd/_refutation
desc: >-
  Argument for L2491, with its hypotheses and limitations explicit.
tags: []
sources: []
created: 2026-10-27T12:01:00Z
updated: 2026-10-27T12:01:00Z
---

# theory/g0_cycles/L2491_cyclic_norm_exact_gcd/_refutation

***

Take the word

```text
(1,2,1,2,1,1,3,1,2,1,1,2,4,1,2,2,1,1,4).
K=19, E=33, D=7427673125, N=8497258055,
gcd(D,N)=59421385=D/125,
C_cyc=297106925=D/25.
```

Direct rotation verifies primitivity. The actual source, multiplied by
125, is

```text
(143,277,239,421,347,583,937,367,613,491,799,
 1261,977,191,349,293,251,439,721).
```

Its minimum is 143/125>1. Every consecutive pair satisfies the literal
unit equation before scaling, or the offset-125 equation after scaling.
The retained exact resultant computation evaluates every phase; the
five-adic valuations of its odd norms in order are

```text
(2,4,2,2,6,3,5,6,2,6,2,4,5,4,4,2,2,9,5).
```

Their gcd is the stated C_cyc, whereas v_5(D)=4 and v_5(N)=1.
At phase zero P'_0(3)=3 modulo five, and the only common irreducible
residue factor of F1 and P_0 is X-3. Its simple lifted root beta has
v_5(beta-3)=1. Since v_5(K+1)=1, the binomial valuation of
beta^20-3^20 is two. F1(3) has valuation four, so F1(beta) has
valuation two. This explains why even a simple phase can retain the
extra factor five.

The displayed valuation explanation concerns the closure root; the full
resultant calculation is retained to account for every other factor.
