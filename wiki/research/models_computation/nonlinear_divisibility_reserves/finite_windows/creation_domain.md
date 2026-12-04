---
name: research/models_computation/nonlinear_divisibility_reserves/finite_windows/creation_domain
title: "The power-linked quotient in an infinite creation family"
desc: "For every odd k the source 2^k minus 1 and quotient (3^k minus 1)/2 give an exact still-open tail inequality."
tags: []
sources: []
created: "2026-10-29T00:00:00Z"
updated: 2026-10-29T05:00:56Z
---

# The power-linked quotient in an infinite creation family

***

Use the boundary comparison of [[theory/models_computation/L9927_quadratic_window_core_reserve/_index|L9927]].

The boundary comparison can be specialized without treating the source
and quotient as independent. For every odd k>=3, set

```text
m=2^k-1, E=3^k-1, z=(3^k-1)/2, w=k+1,
g=h(z)=bitlen(3^k-1)-1, L=2k^2-k-1.
```

All are literal ordinary inputs. The source and image are ternary units.
Since k is odd, 3^k-1=2 mod4, so the even-run length is exactly one.
The prefix ceiling in BD is exactly (g+1)^2-1, and hence

```text
F_2(m) = k+1 + max((g+1)^2-1, V_L(z)).
```

Its still-open payment is precisely that every legal score
h(T^j z)^2+j, with the halt override, for L<j<=2g^2 is at most
max((g+1)^2-1,V_L(z)). This is already a nondecreasing-height creation
domain. A proof has to use the power-linked quotient z=(3^k-1)/2;
arbitrary positive endpoint pairs or separate valuation realizers do not
provide it.

The exact first test checks k=3,5,7,9,13,21,33,95,127,255,511. All pay.
The k=5 source is 31, whose window is unfinished but captures its peak.
No all-k assertion follows. The other original u families, including
7*2^(k+1)-2 at k=95,127, the competing 14->26 and 178->134 obligations,
and the normalized halving witnesses all remain in force. This explicit
subfamily does not replace them or the full unit inequality.

The [[theory/models_computation/L9930_power_family_continuation/_index|exact continuation theorem]]
determines the second core and shows that every finite odd-start suffix
is possible after it. The
[[theory/models_computation/L9931_moving_offset_core_bound/_index|moving-offset estimate]]
bounds each fixed number of further cores, with a cost that depends on
that number. Neither statement supplies the all-k tail inequality.
The [continuation analysis](../compatible_continuations/power_continuation.md)
retains the actual exponent, exact failure witnesses and the missing
uniform payment input.
