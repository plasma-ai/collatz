---
name: research/spine_potential/late_source_green/packet_envelope/ownership
desc: "Exact owned segments, complete finite owner changes, and the remaining squared-moment alternative."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T00:00:00Z
---

# research/spine_potential/late_source_green/packet_envelope/ownership

***

The [[theory/spine_potential/L8945_dominant_stream_partition/_index|dominant-stream theorem]]
partitions positive endpoints by the least source and then least time
attaining K. Each source owns an initial segment with no repeated state:

```text
sum_y K(y)^2=sum_n u(n)^2 sum_(t<sigma*(n))lambda_t(n)^(1/2).
```

The equality is extended nonnegative. The
[[theory/spine_potential/L8944_three_renewal_dyadic_half_moment/_index|complete three-renewal half-moment estimate]]
pays its initial portion. Square summability is therefore equivalent to
finiteness of the remaining owned mass after T_3(n). This SQPACK
alternative remains open. If it holds, K is bounded and the
[[theory/spine_potential/L8946_subcritical_maximum_consumer/_index|direct consumer]]
proves L529 without using the provisional L6000/L6001 bridge. That
does not alter either bridge's recorded standing.

The explicit local predecessor gives K(y)>=v(y), and a stream loses
ownership by its first repeat or once its own value falls below
(y+1)^(-5/4). The deterministic descent threshold and sufficient DESC
sum are stated and proved in L8945. Those sufficient bounds are not
known necessary; extra consequences do not establish strictness.

## Exact finite owner changes

The evidence uses Q(sqrt(6)) fourth-power comparisons, with no floating
decision. It builds the complete forward closure of every n<N and
retains the full contracting cycle. For y<Y, all omitted sources are
excluded by

```text
2^12*13^8*(Y-1)^2*Y^10 < (N+1)^9*N^2.
```

This compares positive carry with the universal lower bound
F_0(y)>=2^(-3/2)(y+1)^(-5/4), obtained from source y or its even
predecessor 2y. The pairs (Y,N)=(4096,131072) and (8192,262144)
both satisfy the certificate. Separate exact tail comparisons cover
the entire owned segments even when they leave these endpoint windows.

| Old source | First lost endpoint | Time | Odd inputs | Renewals | New pair (source,time) |
| ---: | ---: | ---: | ---: | ---: | --- |
| 7 | 5 | 7 | 4 | 2 | (3,1) |
| 31 | 23 | 56 | 35 | 7 | (15,1) |
| 703 | 314 | 82 | 51 | 6 | (123,5) |
| 2047 | 1067 | 58 | 36 | 4 | (711,1) |
| 7527 | 3533 | 74 | 46 | 4 | (2355,1) |

These are full-segment certificates, not just comparisons at the last
point. Source 31 retains ownership across seven renewals, and source
703 across six. In the complete original band [16,32), the sources still
owning their endpoints at renewals 3,4,5,6,7 are exactly {31}, and the
set is empty at renewal 8. Every queried endpoint lies in the globally
certified larger window. Thus survivor counts plateau at a single actual
atom; a uniform factor below one fails at these consecutive renewals.
No well-founded invariant forcing an eventual owner change has been
proved from the displayed events.

An explicit resampling test keeps source 31's incoming value at renewal
j, but substitutes all states of its current dyadic band for the true
endpoint. Survival through the next complete block against the local
(y+1)^(-5/4) competitor has counts 54/64, 243/256, 243/256, 1008/1024,
2030/2048 and 54/64 at j=2,...,7. The actual endpoint survives every
such tested block. These are exact counts of a resampled model, not an
estimate on the original evolved population or its correlation with price.

For comparison, at y=433 the full owner is (31,47), with 32 odd inputs,
whereas the short comparator's owner is (433,0). Its failure is not only
a finite large ratio: L8947 supplies an infinite family defeating every
constant. The larger eligible comparator in the packet construction
retains that family but exposes actual boundary defects.
