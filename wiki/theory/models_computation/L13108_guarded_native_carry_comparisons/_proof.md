---
name: theory/models_computation/L13108_guarded_native_carry_comparisons/_proof
desc: "Bounded denominators recover the output guards; explicit carry edges prove the three denominator-17 rules and retain the original clock."
tags: []
sources: []
created: 2026-10-30T08:05:35Z
updated: 2026-10-30T08:05:35Z
---

# theory/models_computation/L13108_guarded_native_carry_comparisons/_proof

***

Substitution gives the rational identity

$$
8h_{t+1}=9h_t+\eta_t.
$$

Every denominator of $h_t=(u g_t+c_t)/v$ divides v. If $h_0$ is integral,
every later denominator is a power of two. Once $v_2(h_t)<0$, the term
$9h_t$ has smaller valuation than the integer $\eta_t$, so
$v_2(h_{t+1})=v_2(h_t)-3$. An infinite fractional tail contradicts the
fixed denominator bound. This proves integrality for infinite paths;
positive $h_0$ then gives positivity at every step.

For a finite path let $a=v_2(v)$ and $L=\lceil a/3\rceil$.
A fractional value at $t\le N-L$ would have denominator exponent at least
$1+3L>a$ by index N, impossible. Thus the stated finite lookahead holds.
When v is odd, integrality propagates on each edge directly because 8
is invertible modulo v.

The lookahead cannot simply be dropped. At
$u=1,v=2,g_0=7,h_0=3,c_0=c_1=-1,e_0=\eta_0=1$, the integer carry
equation holds and the input goes to 8, but the output would be $28/8$.
This is a finite inadmissible output, not a counterexample to the
infinite bounded-denominator argument.

## Explicit comparisons

Write each edge as $(c,e,\eta,c')$. For $u=1,v=17$, the following
two paths return to $c=-8$:

$$
(-8,0,0,-9),\quad(-9,0,1,-8);
\qquad
(-8,1,1,-7),\quad(-7,1,0,-8).
$$

They read inputs 00 and 11, and emit 01 and 10. All satisfy the carry
equation and the interval bound. The condition $g_0\equiv8\pmod {17}$
makes $h_0=(g_0-8)/17$ integral; $g_0>8$ makes it positive and strictly
smaller. Odd denominator 17 preserves every finite output guard.

For $u=8,v=17$, use

$$
(0,0,0,0);\qquad (0,1,0,-1),\quad(-1,1,1,0).
$$

For $u=9,v=17$, use

$$
(0,0,0,0);\qquad (0,1,1,1),\quad(1,1,0,0).
$$

The input tokens are 0 and 11. The two carries are negatives of one
another and the two slopes add to 1. Therefore their output states add
to g, while their output digits add to e. The condition
$g_0\equiv0\pmod {17}$ makes both roots integral; positivity and strict
descent follow from $0<8/17,9/17<1$.

These constructions need the indicated input tiling from the initial
position. They do not claim that every binary sequence has such a tiling
or that the output retains the input tiling.

## The price at the original source

Put $r=9/8$. The input recurrence gives

$$
g_s+1\le r^s(g_0+1).
$$

A comparison starting at time s has root
$h_0=(u g_s+c_s)/v\le(u/v)(g_s+1)$, since $c_s\le u$. Hence

$$
h_0\le\theta(g_0+1),\qquad \theta=(u/v)r^s.
$$

The stated inequalities make the right side strictly less than $g_0$.
The root's positivity and divisibility are separate hypotheses.
For a least positive eternal original, a qualifying positive comparison
contradicts leastness within the full native grammar. For an arbitrary
original, a smaller eternal source is not by itself a contradiction.
No forced occurrence or complete family of qualifying comparisons is
proved.
