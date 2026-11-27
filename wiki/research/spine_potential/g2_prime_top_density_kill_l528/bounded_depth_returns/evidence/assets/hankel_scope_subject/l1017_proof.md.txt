---
name: theory/g2_divergence/L1017_quantitative_integer_hankel_nonvanishing/_proof
title: Proof of quantitative Hankel nonvanishing for a divergent integer orbit
desc: "An explicit exponential bound on the next nonzero leading Hankel order uses one fixed positive divergent seed. It supplies no primitive-height estimate."
tags: []
sources: []
created: 2026-10-24T23:20:58Z
updated: 2026-10-24T23:20:58Z
---

# Proof of quantitative Hankel nonvanishing for a divergent integer orbit

***

Use the conventions of [[theory/g2_divergence/L1017_quantitative_integer_hankel_nonvanishing/_index|the precise statement]].

## A fixed-integer repetition bound

For a binary word u of length p>=1 and odd count o, define its ordinary
affine deposit C by `2^p x'=3^o x+C`. Set `Delta=2^p-3^o`, which is
odd and nonzero. If u repeats k times beginning at time a, exact iteration gives

```text
2^(kp)(Delta x_(a+kp)-C)=3^(ko)(Delta x_a-C).             (1)
```

The integer `Delta x_a-C` is nonzero: equality makes x_a a fixed point
of this actual period, and determinism makes the future periodic, contrary
to divergence. Hence `2^(kp)` divides a nonzero ordinary integer. For
every word, `|Delta|<3^p` and `0<=C<=3^p-2^p<3^p`; the bound on C
follows by induction through its two branches. Also
`x_a+1<=(3/2)^a(n+1)`. Consequently

```text
2^(kp)<=|Delta x_a-C|<=3^p(x_a+1),
kp<=p log_2 3+a log_2(3/2)+log_2(n+1).                 (2)
```

This is the point where the same positive integer n is indispensable.
An arbitrary two-adic realizer does not give the real size bound in (2).

## Finite recurrence windows

Suppose the recurrence in the statement holds. Normalize
`(b_j,...,b_(j+r-1))` by its last entry. Its r-1 successive ratios lie
in `{1,1/3}`, so there are at most `D=2^(r-1)` normalized states.
The recurrence determines the next ratio from the current state, and
every b_j is nonzero.

If `N>=r-1+D`, two of the first D+1 states agree at
`a<=j_0<j_1<=a+D`. Put `p=j_1-j_0<=D`. The r-1 ratios already in
the state, followed by deterministic transitions wherever the recurrence
is available, show that the parity segment from j_0 through a+N-1 is
periodic with period p. This includes its final r-1 bits; no recurrence
outside the displayed window is needed.

Write its length as kp plus a remainder less than p. If k=0 the bound
below is immediate; otherwise apply (2) at j_0. Since j_0-a<D,

```text
N < (1+2 log_2 3)D+a log_2(3/2)+log_2(n+1)
  < 5D+a+log_2(n+1).                                  (3)
```

If `N<r-1+D`, the final inequality holds directly, since r-1<=D.
This proves the recurrence-window assertion, including empty windows.

## The first Hankel defect

Since H_m is nonzero, solve uniquely for q_0,...,q_(m-1) so that

```text
e_j=h_(j+m)-sum_(k<m)q_k h_(j+k)=0, 0<=j<m.            (4)
```

Suppose J>=m is the first later nonzero residual. In the order-J+1
Hankel matrix, for each column j>=m subtract the combination of columns
j-m,...,j-1 with coefficients q_0,...,q_(m-1), in descending j order.
The new entry in row i and column j is e_(i+j-m). The upper-right
block is zero because all its residual indices are below J. The
lower-right block is anti-triangular, with e_J on its anti-diagonal.
Therefore

```text
H_(J+1)=(-1)^((J-m)(J-m+1)/2) H_m e_J^(J-m+1)!=0.     (5)
```

For 0<=j<=J-2, subtract adjacent zero equations (4), using
`h_(t+1)-h_t=2^t c_t` and `3b_(t+1)-b_t=2c_t`. This gives

```text
c_(j+m)=sum_(k<m)q_k 2^(k-m)c_(j+k),
3b_(j+m+1)-b_(j+m)
 =sum_(k<m)q_k 2^(k-m)(3b_(j+k+1)-b_(j+k)).            (6)
```

The second equation is a constant-coefficient recurrence of order
m+1, with nonzero leading coefficient 3. Its window starts at zero
and has N=J+m-1. Equation (3) gives
`J+m-1<5*2^m+log_2(n+1)`. If there were no later nonzero residual,
arbitrarily long such windows would violate (3), so J exists.
Take s=J+1 in (5). This proves the stated bound. Starting with
H_1=n+1!=0 also proves unbounded nonvanishing.

## Controls and limits

For 3x-1 and 5x+1, the affine repetition identity has the same form,
with 3 replaced by the odd multiplier and C by the signed deposit.
Positive-integer size bounds give analogous constants. A known cycle
can have `Delta x_a-C=0`, so it loses the nonzero clause supplied here
by divergence. The theorem does not rule out an aperiodic divergent
control orbit. The normalized-state argument itself is sign blind.

The result bounds nonzero indices, not the primitive coefficients or
their scalar content. It cannot align favorable heights on an unrelated
subsequence, and does not transfer nonvanishing to arbitrary separated
minors. The primitive-height supplier for L528 remains open. ∎
