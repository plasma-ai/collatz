---
name: theory/g0_cycles/shifted_gcd/L2759_unbounded_same_state_returns/_proof
title: "Unbounded same-state returns and the shifted valuation repair"
desc: "Author-recorded argument for L2759."
tags: []
sources: []
created: 2026-10-27T17:10:00Z
updated: 2026-10-27T17:10:00Z
---

# Unbounded same-state returns and the shifted valuation repair

***

Use n=6U-1 and the exact odd numerator map (3n+1)/2^e, with e odd. Put

    P=(1,1,1,1,1,3,3,1,3,3).

The low path has word 1^t. The high path has word P,9 for t=11, and P,7,1^(t-12),3 for t>=12. These words are exact for u=2^(t+5)z, z odd and 3^t z=-1 modulo eight.

To verify all t, the first ten high rows send 256u-32 to X-7, where the low rows send u to X=3^10 u/2^10. Their consecutive affine signatures (l,a), including the initial pair, are

    (4,32),(4,48),(4,72),(4,108),(4,162),(4,243),
    (3,91),(2,34),(2,51),(1,19),(0,7).

The allowed strict interval is (4^l-1)/9<a<(4^l-1)/6. Only the first signature is in it. At these initial rows u>=2^16*5, and every positive-level pair remains between the neighboring lower power and 4^l at both centers; thus a crossing at another level cannot be hidden by the affine signatures. This follows directly from a<(4^l-4^(l-1))U_low and the displayed bounds. The level-zero pair X-7,X has ratio less than four at both centers.

If t=11, X=2^6*3^10*z. The shifted valuation expression for the high input X-7 is 9(X-7)-1=9X-64=2^6*(3^12*z-1). Since z=5 modulo eight, its valuation is eight, so the physical numerator exponent is nine. This gives R_11 and swaps the pair.

If t>=12, v2(X)=t-5>=7, and 9(X-7)-1=9X-64 has valuation six, giving exponent seven. That high row sends X-7 to 3X/128, while the other row sends X to 3X/2. The pair is S(3,0). Its smaller value has valuation t-12, so exactly t-12 common exponent-one rows follow. The resulting odd smaller value is 3^(t-1)z=5 modulo eight, whose shifted valuation v2(9U-1)=2 gives exponent three. The resulting ordered pair is S(4,32), with

    R_t(u)=(3^t z+1)/8.

Zero-offset intermediate pairs are not strict crossings. These calculations also verify positivity and every exact valuation. They prove the first-return assertion for every t, rather than inferring it from samples.

For t=14, R_14(u)=4782969u/4194304+1/8. Its exact cylinder is u=3670016 modulo 2^22. The least positive such input gives

    (3670016,939524064)->(4185098,1071385056).

For any N>=1 choose the least positive representative

    u_N=-524288/588665 modulo 2^(22N).

The fixed rational center c=-524288/588665 lies in the return cylinder. The identity R_14(u)-c=(3^14/2^22)(u-c) shows that the first N iterates retain that cylinder, and the actual integer row words make them ordinary. Positivity is preserved and both entries increase.

For a single positive ordinary u, however,

    Z(u)=588665u+524288>0,
    Z(R_14(u))=(3^14/2^22)Z(u).

Thus its finite valuation decreases by 22 each return, making infinite repetition impossible. More generally, for f(u)=3^h u/2^s+c with rational fixed point p/q, qf(u)-p=(3^h/2^s)(qu-p). This gives a valuation rank whenever qu-p is a nonzero ordinary integer, and may cover several maps only if they share that center.

Here the center is 2^(t+5)/(2^(t+8)-3^t). Already R_11 has center 65536/347141, different from R_14. Therefore the displayed common-center repair does not handle arbitrary switches. For t=11,12,13 the map decreases every u>=1; for t>=14 it increases every positive u. An ordinary scalar cycle must mix those two ranges. Neither real expansion nor its shifted-valuation repair decides mixed closure.
