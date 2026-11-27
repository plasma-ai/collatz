---
name: theory/g2_divergence/pole_excursions/L4622_bounded_window_controller_obstruction/_proof
title: "No universal bounded-window exponent decrement — argument"
desc: "Exact argument, original guards, controls and scope."
tags: []
sources: []
created: "2026-10-27T08:24:35Z"
updated: 2026-10-27T08:24:40Z
---

# No universal bounded-window exponent decrement — argument

***

Fix h>=1. Choose an even d>h, large enough that

    q=49*3^d=1 modulo 2^(h+6),
    B=-2^(h+6),             0<-B/q<1/2.

Such d exist. The powers of 9 exhaust the units congruent to1 modulo 8
modulo any2^s: induction by squaring gives v2(9^(2^k)-1)=k+3, and at
each lift adding2^k to an exponent toggles the next bit. Since 49 is 1
modulo 8, a suitable exponent of 9 gives 49*9^k=1. Adding its full period
makes d=2k arbitrarily large. B is a ternary unit.

For any output word v of length h, choose a positive integer z in its
literal binary cylinder, sufficiently large, and put

    x=64z,                  y=qz-2^h.

Both are positive integers and 64y=q*x+B. Also y=z modulo 2^h, so y has
exactly the word v through the stated horizon. The input x starts with
six zeros and then follows z; its word is the length-h prefix of 000000v.
At every t<=h, its number of ones is no larger than the output's. The
slope exponent therefore satisfies

    d_t=d+O_y(t)-O_x(t)>=d.

Since d>h, no intermediate negative-exponent convention is needed. This
covers every possible output choice. It also shows the obstruction is
compatible with ordinary positive finite histories, rather than only with
symbolic edges. Different words may use different positive z; no one
integer is being given freedom to choose its next bit.

The finite replay uses h=10,d=13988,B=-65536 and checks all 1024 words and
all their prefixes; the exponent change lies between 0 and 6. The proof,
not that finite enumeration, supplies all horizons.

This rules out a universal fixed-window decrement. It leaves amortized
control and controllers restricted to a proved canonical source history
open. No original price, bridge from the canonical burst, infinite ordinary
realization, or bounded-depth conclusion is attached to these states.
The congruence mechanism has cousin analogues and is not a3x+1 exclusion.
