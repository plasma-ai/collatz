---
name: theory/g2_divergence/L4351_paired_modular_nonvanishing_selection/_proof
title: "Proof: Modular nonvanishing in the paired return lattice"
desc: "A normal binary Hankel order selects an integral paired-window relation whose value cannot vanish at an integer seed; coefficient height remains open."
tags: []
sources: []
created: 2026-10-26T13:11:02Z
updated: 2026-10-26T13:11:02Z
---

# Proof: Modular nonvanishing in the paired return lattice

***

Let C be the first m column constraints written as m rows
`(epsilon_s,...,epsilon_(n+s),-1)`. Full rank of the rectangular
Hankel matrix implies that C has rank m modulo ell: a dependence of
its rows would give a nonzero degree-at-most-(m-1) polynomial annihilating
the first n shifts, contrary to the hypothesis. The same odd-minor
lifting argument over the localization at ell as in the normal-order
proof of L4350 shows that ker_Z C reduces onto ker_(F_ell) C.

Suppose f vanishes on the whole integer kernel. Its coefficient row
`(-9,...,-9,1)` therefore lies in the row space of C modulo ell.
There are w_0,...,w_(m-1) with

```text
sum_s w_s epsilon_(i+s)=-9  (0<=i<=n),
-sum_s w_s=1.
```

Subtract successive equations. The nonzero polynomial
`(X-1)sum_s w_s X^s`, of degree at most m, annihilates every shift
0<=i<n. It is nonzero because `sum w_s=-1`. This contradicts the
rectangular rank hypothesis and proves selection.

For one integral chain define
`N_s=R sum gamma_i v_(i+s)+f` and
`delta_s=sum gamma_i epsilon_(i+s)-t`. Direct substitution gives

```text
q N_(s+1)=p N_s+R delta_s.
```

The first m defects vanish, so q^m divides N_0. Since ell divides R
and does not divide f, N_0 is nonzero modulo ell, hence nonzero as an
ordinary integer. In the positive chain `v_i<=(p/q)^i v_0`; the
displayed height bound follows. If the next defect has valuation below
7, reduction of the next transport equation modulo 128 gives
`v_2(N_m)=v_2(delta_m)` because p and R are odd. This proves the
last assertion without using the modular f test.

In particular an odd leading order-(m+1) determinant modulo ell is a
sufficient rank hypothesis. Aperiodic binary tapes have cofinally many
normal orders by the elementary first-defect argument reproduced in
[[theory/g2_divergence/L4350_arbitrary_profile_integral_alignment/_proof|the alignment proof]].
A Q-spanning set of short kernel vectors need not generate its reduction
modulo ell, so rational spanning does not supply a short selected vector.

## The exact Collatz coordinate and pullback

In the paired-depth class, x_i=36v_i-5 at macro starts and zero/one
denote the depth pairs 32/23. This is a restricted class of H2, not an
extraction from general H2. The alternate y=115v-9 coordinate must keep
`y=106 mod 115`; the recurrence `q y'=p y+115epsilon` alone loses it.

Write `q^i v_i=p^i v_0+D_i`. The complete pullback is

```text
q^n N_0=A v_0+B,
A=115 sum gamma_i p^i q^(n-i),
B=115 sum gamma_i D_i q^(n-i)+f q^n.
```

Since `|D_i|/q^i <= (9/115)((p/q)^i-1)`,
`|A|+|B| <= (124/115)q^n W`. Removing the entire content
`2^e h=gcd(A,B)` leaves surplus at least
`7m-log_2 W-log_2(124/115)+log_2 h`. Passing to x_0 or across an
earlier prefix must also clear its denominator and account for its
content. A fixed prefix costs a fixed constant; a moving prefix does not.

## Controls

The retained legal zero-line witness has f divisible by 115 and next
defect divisible by 128, so both selectors correctly reject it despite
its primitive surplus. Full-digit seed-four controls satisfy the
transport and next-defect selector, but their selected weights are too
large for an unbounded-surplus contradiction. Finite binary lifts are
positive integers for the displayed finite words only; they do not
provide one seed across increasing word lengths.
