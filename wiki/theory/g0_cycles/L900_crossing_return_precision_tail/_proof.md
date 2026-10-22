---
name: theory/g0_cycles/L900_crossing_return_precision_tail/_proof
desc: |
  A first-crossing reflection counts the two prefix paths exactly;
  the long-return class gives an exponential lower bound on the
  unconditioned precision moment in the positive deep strip.
tags: []
sources: []
created: 2026-10-21T02:00:45Z
updated: 2026-10-21T02:00:45Z
---

# theory/g0_cycles/L900_crossing_return_precision_tail/_proof

***

Use the notation of the [claim](_index.md). At index zero the cyclic
window count goes from `k-1` to `k`, because `w_0=0` and `w_a=1`.
Since the cyclic walk returns to its original value and changes by at
most one, a down-crossing exists before index `2m`. The first such
crossing is the claimed return `r`.

Fix `1<=r<=m-2` and `0<=h<=r-1`. At this first return the two
length-`r+1` blocks starting at indices zero and `a` have the forms

\[
 0p1,\qquad 1q0,
 \qquad |p|=|q|=r-1,\quad |p|_1=|q|_1=h.                \tag{1}
\]

Before the down-crossing, the window count stays at least `k`.
Thus every prefix of `q` has at least as many ones as the corresponding
prefix of `p`. Conversely this prefix inequality and (1) give precisely
the first down-crossing at `r`. Equality in an intermediate prefix is
allowed: it is a return to level `k`, not yet the downward crossing.
The removed prefix is `0p`, so its weight really is `h`.

There are `binom(r-1,h)^2` pairs before the prefix restriction.
For a bad pair, swap the prefixes through the first place where
`q` has one fewer one than `p`. The resulting words have weights
`h-1,h+1`. This is a bijection: for a pair with those weights,
the difference of the second and first prefix counts starts at zero
and ends at two; swap the prefixes through its first visit to one.
This recovers the unique first violation. Hence the allowed-pair count is

\[
 B_{r,h}=\binom{r-1}{h}^{\!2}
       -\binom{r-1}{h-1}\binom{r-1}{h+1}
       =\frac1r\binom rh\binom r{h+1}.                 \tag{2}
\]

The last identity follows by canceling factorials; it also holds at
`h=0` and `h=r-1` using the zero convention. The first two blocks
are disjoint because `r+1<=a`. Their prescribed bits consume `r`
letters of `u`, with `h+1` ones, and `r` letters of `v`, with `h`
ones. The remaining lengths and weights are therefore

\[
 (m-2-r,k-2-h),\qquad(m-r,k-h).
\]

Choosing these two suffixes independently proves the full count
on the card. No closure event or phase independence is used.

At `r=m-2`, the empty suffix of `u` forces `h=k-2`, and the
remaining suffix of `v` is `11`. Divide (2) by the original
product-space size to get

\[
 \Pr(r=m-2,h=k-2)
 =\frac{\binom{m-2}{k-2}}{(m-2)\binom mk}
 =\frac{k(k-1)}{m(m-1)(m-2)}.                           \tag{3}
\]

For `m=12n,k=7n`, `n>=1`, the ratio `K/A=7/12` exceeds `4/7`.
The exact inequality `3^14<2^23` gives
`3^(14n)<2^(24n-1)`, proving both the positive deep-conductor
condition and `K/A<log_3(2)`. Moreover

\[
 \frac{7n(7n-1)}{12n(12n-1)(12n-2)}
 \ge \frac{42n^2}{1728n^3}
 =\frac7{12A}.
\]

Keeping just this return class in the expectation yields

\[
 \mathbb E[2^r]\ge 2^{A/2-2}\frac7{12A}
                 =\frac7{48A}\,2^{A/2}.                \tag{4}
\]

For fixed `eta<1/2`, the quotient of the right side of (4) by
`C A^d 2^(eta A)` tends to infinity: the positive exponential
`2^((1/2-eta)A)` dominates `A^(d+1)`. This proves the eventual
strict inequality stated on the card, for every fixed choice of
its constants.

The law in (3)-(4) is the original whole crossing product law.
Restricting to pairs whose actual residue addresses share a cell
changes it. Nothing in this proof lower-bounds that joint event,
and no such conclusion is inferred. Repeated words were never removed.
