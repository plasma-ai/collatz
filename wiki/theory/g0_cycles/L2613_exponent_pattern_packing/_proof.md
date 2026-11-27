---
name: theory/g0_cycles/L2613_exponent_pattern_packing/_proof
desc: Exact exponent words occupy one odd residue class and bound the size of a bounded invariant integer set.
tags: []
sources: []
created: 2026-10-28T02:23:43Z
updated: 2026-10-28T02:23:43Z
---

# theory/g0_cycles/L2613_exponent_pattern_packing/_proof

***

## Exact pattern classes

Let a word have length n, exponent sum s, and numerator B obtained by the
recurrence B<-3B+2^prefix, initially B=prefix=0. Composing its affine
rows gives 2^s*y_n=3^n*y_0+B. Requiring y_n odd gives the unique class

    y_0 = (2^s-B)*3^(-n) mod 2^(s+1).

This class has the prescribed *exact* valuations. To see the converse
without dividing a congruence by an unjustified power of two, induct on
prefix length. For the empty prefix all odd inputs form one class modulo
2. On the class for a prefix of sum s, its last odd value is
c+2*3^n*k as the initial value advances by 2^(s+1). The next numerator
is 3c+1+2*3^(n+1)*k. Since 3^(n+1) is odd, exact valuation e selects
one class of k modulo 2^e, giving one class modulo 2^(s+e+1).
This proves both existence and uniqueness.

## Packing

Any residue class modulo 2^(s+1) contains at most W/2^(s+1)+1 integers
in an interval of width W. Partition the invariant set by its first n
exponents. There are r^n permitted words, and summing the class bound gives

    K <= (W/2) * (sum_(e=1)^r 2^(-e))^n + r^n.

The finite set consists of actual integers; this cardinality estimate does
not apply to a rational or 2-adic source. No density assumption or random
choice of exponents enters. Analogous pattern packing holds for other odd
multipliers; by itself it excludes no cycle and passes that control.
