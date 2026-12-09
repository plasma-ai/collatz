---
name: theory/g2_divergence/L4675_paid_translate_full_depth_escape/_proof
title: Proof of the full initial-depth escape and its minimum limitation
desc: A 23-step rational transient forces long output odd runs; the global original minimum
  excludes this particular zero shadow.
tags: []
sources: []
created: '2026-10-27T18:00:00Z'
updated: 2026-12-09T08:21:53Z
---

# Proof of the full initial-depth escape and its minimum limitation

***

For the positive shortcut map $T$, write $x_t=T^t(n)$,
$y_t=T^t(y_0)$, $z_x(t)=x_t+1$ and $z_y(t)=y_t+1$. Let $O_x(t)$ and
$O_y(t)$ count odd steps before clock $t$, and put $\Delta_t=O_y(t)-O_x(t)$.
For any fixed $a_0>0$ define the actual coordinates

$$
a_t=a_0 3^{\Delta_t},\qquad z_y(t)=a_tz_x(t)+b_t.
$$

These coordinates always refer to the same two ordinary positive integers.
With their actual parities $\epsilon_t,\eta_t$, substitution into
$z'=3^\epsilon z/2+(1-\epsilon)/2$ gives

$$
a_{t+1}=a_t3^{\eta_t-\epsilon_t},\qquad
b_{t+1}=\frac{3^{\eta_t}b_t+1-\eta_t-a_{t+1}(1-\epsilon_t)}2.
$$

Set $d(x)=v_2(x+1)$, $J(x)=2^{d(x)}\operatorname{oddpart}(x+1)^9$, and
$D(x)=\sup_{s\ge0}(3d(T^s(x))-2s)$. The last supremum is finite:
$z(T^sx)\le(3/2)^sz(x)$ and $27<32$. H2 means cofinal pd clocks of
bounded depth; a clock at $x$ is pd when $D(x)=3d(x)$.

Write a depth block $j$ for $1^j0$, and let
$P=(4,2,3,2,4)=11110110111011011110$. Its guard is
$n=108655\pmod{2^{20}}$. Put $H(n)=(43n-101)/64$.
The notation $H4$ means the same $H$.
The three additional originals and their synchronous auxiliary coordinates are:

| Original source | Auxiliary slope $a_0$ | Auxiliary intercept $b_0$ | Fixed cut $r$ |
| --- | --- | --- | --- |
| $(129n-239)/256=T^2H(n)$ | $43/64$ | $-5/4$ | 2 |
| $(23n-25)/32$ | $23/32$ | $-1/2$ | 0 |
| $(1377n-1295)/2048$ | $1377/1024$ | $-103/64$ | 1 |

For a fixed cut $m=T^r(y_0)$ the auxiliary clock $t\ge r$ is exactly
the original source clock $t-r$. Each $H(n)+k$ uses $a_0=43/64$,
$b_0=-5/4+k$ and $r=0$. No source is refreshed along a path.
The three displayed originals are positive and smaller than $n$ on the
guard. Their depths are respectively at least three, exactly four, and
exactly five. The first price follows from
$J(T^2H(n))/J(n)<(129/128)^9/2<1$; the latter two follow from
their depths and the size inequalities.

## The paid translate and its repeating state

Let P again be `(4,2,3,2,4)`. Its exact initial guard is

    n = 108655 modulo 2^20.

For every positive n in this class, the additional fixed original

    m_330 = H4(n)-330 = (43n-21221)/64

is positive, smaller than n, and has depth five against d(n)=4. Indeed,
at the least representative it is 72671; adding 2^20 to n adds 704512
to m_330, whose binary valuation is fourteen, so the depth-five assertion
is unchanged. It pays J_9 with its original price. Its initial carry is
`a0=43/64, b0=-1325/4`; there is no later acquisition or inverse word.

For the rational input shadow of `P 3^infinity`, this output has a
37-step transient and then the negative cycle

    -29/11, -38/11, -19/11, -23/11.

At clocks 40,41,42,43 its exact repeating carry states are

| Clock modulo four | Delta | b |
| --- | --- | --- |
| 0 | -9 | -171775/157464 |
| 1 | -9 | -171775/104976 |
| 2 | -9 | -171775/69984 |
| 3 | -10 | -101791/139968 |

Their return is literal; the input and output both take three odd steps
in each four-clock block. Therefore this translated original repairs the
long-333 finite-prefix escape of the earlier three-source bank. The
translation was selected from original paid sources, not from a source
priced at the end of P. The exact evidence reconstructs positive pd inputs in both prescribed ternary classes and retains the same original throughout.


## Completion rule

For a prefix $w$ of length $L$ and weight $O$, put
$c=\lfloor\operatorname{bitlength}((5\cdot3^O+1)^3)/2\rfloor+2$,
$M=L+c$, and

$$n=\operatorname{seed}(w0^c)+h2^M,\qquad h\in\{1,2,3\}.$$

Here $\operatorname{seed}$ is the least nonnegative integer with the
specified shortcut parity word. Exactly one of these three lifts selects
each residue modulo three. The final value is less than $5\cdot3^O$,
so $(T^Mn+1)^3<2^{2M}$. Universal ternary growth then makes every
contribution to the original $D$ from clock $M$ onward negative. If $w$
starts at depth four and has no depth exceeding four, the complete
envelope is $D(n)=12$. Unit-gap blocks of depths at least two expand at
each return; every value inside the prefix is at least $n$ and has depth
at most four. Therefore $J(T^tn)\ge J(n)$ throughout that prefix.

The exact deposit of $v=w0^c$ is
$E(v)=\sum_{s:v_s=0}2^s3^{\sum_{s<r<M}v_r}<3^O2^M$.
The parity correspondence gives
$\operatorname{seed}(v)=(-E(v)3^{-O}-1)\bmod 2^M$, with the inverse
taken modulo $2^M$. (This is the classical parity-vector residue bijection of [[../library/terras_1976_stopping_time_problem/theorem_1_2|Terras (1976), Theorem 1.2 with Corollary 1.3]], also [[../library/everett_1977_iteration/_index|Everett (1977), Theorem 1]]; attribution only.) Thus $n+1\le4\cdot2^M$ and
$T^Mn+1=(3^O(n+1)+E(v))/2^M<5\cdot3^O$.
The definition of $c$ gives $(5\cdot3^O+1)^3<2^{2c}\le2^{2M}$;
this proves the terminal bound for every member of the family.

## Full-depth obstruction and its exact scope

The translated original has a long successful 333 prefix but an unbounded full initial envelope. Let `w=P (1110)^R`, R>=8, L=20+4R and O=15+3R,
and use the exact pd completion defined here:

    c=floor(bitlength((5*3^O+1)^3)/2)+2,
    n=seed(w 0^c)+h0*2^(L+c),  h0 in {1,2,3},

with h0 selecting n=0 or 1 mod3. These have D(n)=12 and the original
m_330 is still paid. But

    D(m_330) >= 3c-2L-103 >= 10R-20 -> infinity.

This is a full-envelope failure, not an assertion based on current depth.
Here is its exact witness. Put s=L-6. The final six input bits before the
zero tail are 101110. Pulling the zero fixed point back through them gives
`q_x=-103/81`. The already proved repeating carry state at phase s gives

    a_s=(43/64)3^(-9),  b_s=-171775/69984,
    q_y=a_s(q_x+1)+b_s-1=-5507587/1594323.

This last rational shadow has the literal 23-letter transient

    11110111111000110010100

and then reaches -1, whose remaining letters are all odd. The ordinary
original output agrees with it for the next c letters. At original-output
clock `s+23=L+17`, its depth is therefore at least c-23. This proves
the displayed lower bound for the complete D. The elementary bound
`c>=6R+41`, obtainable directly from 27>16 and the definition of c,
gives `3c-2L-103>=10R-20`.

For R=8,16,48,128 and both prescribed ternary classes, the full source
D values are respectively 87/90,194/194,622/622,1707/1695. All original
prices, exact witness depths and input full D checks pass. In particular,
the constant-three source's successful finite prefix must **not** be
reported as an exit with a bounded complete D.

The best immediate minimum-based repair has a precise scope. In this
zero-shadow phase the carry is exactly b=-a, so

    y_u+1=a_u x_u,
    d(y_u)=v2(x_u)-6.

The entire output odd run is contained in an input even run. If the
original n really were the J_9 minimum, write g=v2(x_u). The input at
u+g-1 is even and must still have J at least J(n). Since d(n)=4,

    x_u >= 2^(g-2) (n+1)/2^(32/9),
    x_u < (3/2)^u(n+1),

where the first bound uses `(n+1)/2^(32/9)>=2`, true on this cylinder.
Consequently

    3d(y_u)-2u
       < (3log2(3/2)-2)u - 4/3 < 0.

So this particular growing *initial-D* obstruction is excluded by the
**global** forward minimum condition. The fixtures in fact cross below
the original price later in their zero tail. Their first floor failures
are clocks 66,104,256,636 for R=8,16,48,128. At R>=16 the large output
depth is already visible before that failure, but its forced odd run
extends beyond it; this does not evade the global condition.

All members of the family fail the global floor, independently of those
sampled first-failure clocks. At $M=L+c$ the completion inequality gives
$J(T^Mn)\le(T^Mn+1)^9<2^{6M}$, whereas
$J(n)=(n+1)^9/2^{32}>2^{9M-32}$. Here $3M>32$, so the price at $M$
is strictly below the original one.

This repair proves only the stated zero-shadow estimate. It does not
supply cofinal bounded D(y_t), negative-annulus returns, or return-gap
control. A slower contracting-shadow test replaces the terminal zero by
each phase 1 and 2 of the positive shortcut cycle. The corresponding
output shadows reach the positive 1,2 cycle in 26 and 28 steps, rather
than -1. Hence this attempted stronger full-D counterexample was not
obtained; no claim about every positive rational shadow follows.
