---
name: theory/models_computation/L11199_periodic_thue_contact/_proof
title: "Proof of periodic-prefix source contact"
desc: "Paired Thue bits locate the first mismatch, whose deposit difference dominates the whole binary tail."
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T00:00:00Z
---

# Proof of periodic-prefix source contact

***

Use the [statement's conventions](_index.md). For an even period 2p,
both the true and repeated tapes consist of pairs epsilon_m,1-epsilon_m,
with m read modulo p in the repeated tape. Their first mismatch is
therefore twice the first mismatch for period p. Period one repeats 0
and first differs at index one.

For odd p>=3 the first p bits agree by construction. Agreement through
indices p+2 would force the true bits at p+1 and p+2 to equal
epsilon_1=epsilon_2=1. Since p+1 is even, these adjacent true bits are
complements, a contradiction. Thus p<=k(p)<=p+2. Write p=2^v u with
u odd. If u=1, repeated halving gives k(p)=p. Otherwise
k(p)/p<=1+2/u<=5/3. Directly k(3)=5, so equality holds for 3*2^v.

At the first mismatch k, the cumulative exponents differ by exactly
one and the earlier deposits coincide. The common earlier cumulative
exponent is E_(k-1). Since r-1=-1/3 is a dyadic unit, the difference
of the k-th deposits has exact valuation

```text
10C(k)+38k+E_(k-1).
```

For a later index l with distinct cumulative exponents a,b,
v2(r^a-r^b)=min(a,b). Both exponents are at least E_(k-1), whereas
10C(l)+38l is strictly larger than its value at k. Later nonzero
deposit differences therefore have strictly larger valuation and
cannot cancel the first difference. Finally multiplying by -c/27
adds 11 and gives the complete original contact claimed.

No real embedding is identified with this dyadic sum. The proof says
nothing about the least possible height of an auxiliary form used with
xi_p. A growing period may be paired with a bounded internal order,
so short agreement alone cannot rule out every periodic construction.
