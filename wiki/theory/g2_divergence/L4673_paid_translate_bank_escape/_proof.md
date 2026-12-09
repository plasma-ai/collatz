---
name: theory/g2_divergence/L4673_paid_translate_bank_escape/_proof
title: Proof and exact certificates for the paid-bank escape
desc: Original prices, a complete rational-cycle census, and ordinary positive pd completions
  with a finite forward floor.
tags: []
sources: []
created: '2026-10-27T18:00:00Z'
updated: 2026-12-09T08:21:53Z
---

# Proof and exact certificates for the paid-bank escape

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

## The original bank and clocks

Write a depth block $j$ for $1^j0$, and let
$P=(4,2,3,2,4)=11110110111011011110$. Its guard is
$n=108655\pmod{2^{20}}$. Put $H(n)=(43n-101)/64$.
The notation $H4$ below means this same $H$; $C4$ and the acquired
$B2$ refer to the second and third source constructions in the table.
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

## Positive full-envelope completions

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

For completeness, if $v=w0^c$ then its exact deposit is
$E(v)=\sum_{s:v_s=0}2^s3^{\sum_{s<r<M}v_r}<3^O2^M$.
The binary parity correspondence gives
$\operatorname{seed}(v)=(-E(v)3^{-O}-1)\bmod 2^M$; the inverse
$3^{-O}$ here is taken modulo $2^M$. (This is the classical parity-vector residue bijection of [[../library/terras_1976_stopping_time_problem/theorem_1_2|Terras (1976), Theorem 1.2 with Corollary 1.3]], also [[../library/everett_1977_iteration/_index|Everett (1977), Theorem 1]]; attribution only.) Since $n+1\le4\cdot2^M$,
the identity $T^Mn+1=(3^O(n+1)+E(v))/2^M$ proves the asserted
terminal bound. The definition of $c$ implies
$(5\cdot3^O+1)^3<2^{2c}\le2^{2M}$, which certifies the whole
remaining future without assuming convergence.

## The shared escape

On this original guard P, **all** 1,024 sources

    m_k=H4(n)+k,
    -8192<=k<=8192,  k=6 modulo 16,

are positive, less than n and of depth at least four, hence J_9-paid.
At n=108655 the values range from 64815 to 81183. On adding 2^20 to n,
each m_k increases by 704512, preserving the divisibility and improving
the comparison m_k<n. This is an exact classwise original-price bank.

An exact orbit census of the corresponding rational shadows finds paid
negative-cycle survivors for each of the tails 2,3,4,23,24,223,34,2223,233.
For example the 223 and 34 tests each have only one such translate in
this range, k=-1322 and k=-7354. This tests the repair beyond the first
successful translate. It is still only a finite census of specified tails.

The tail **224** breaks the whole displayed bank, including the earlier
three source constructions. Its repeating word has length eleven and
weight eight, and its input fixed point and pullback through P are

    x*=-11045/4513,
    n*=-16896923/9869931.

All 1,024 translated output shadows enter the same positive rational
cycle, of length 190 and weight 104. Every one has become strictly
positive by clock 218; the last one is k=-1914. The exact finite census
has no unresolved orbit. The earlier H4 auxiliary output joins this
positive cycle too. C4's output has a positive cycle of length 168 and
weight 88, and the acquired B2 output has a positive cycle of length
113 and weight 48. Their respective count-defect rates are

    all translates and H4:  52/95 - 8/11 = -188/1045,
    C4:                     11/21 - 8/11 = -47/231,
    acquired B2:            48/113 - 8/11 = -376/1243.

After the original input's finite prefix, its rational shadow always has
x*<-1. Once an output shadow is positive, the carry identity gives

    b_t=(y*_t+1)-a_t(x*_t+1)>1.

Thus, from clock 218 onward, **every** displayed source misses every
negative annulus. All its count defects also tend to minus infinity.
This refutes both proposed bounded-state coverage and negative-annulus
coverage for this fixed bank on arbitrarily long finite input prefixes.

The computation was replayed on ordinary positives, rather than inferred
solely from those rational shadows. For R=24,48,96 and n prescribed zero
or one modulo three, the completed input `P (224)^R 0^c` has full D=12.
Every bank member retains its original price. All input values throughout
the displayed P(224)^R prefix are at least n and their depths are at most
four, so the entire displayed prefix obeys the original forward J floor.
The actual original pairs have b>1 from clock 218 through L-10. After the next step beyond
retained clocks 274,538,1066, their count-defect ranges over the
1,027 source constructions are respectively [-80,-39],[-160,-90],
and [-318,-184]. The cutoff L-10 retains the full binary lookahead for
every auxiliary source, including the original fixed output cuts.

The claim is scoped to these source formulas and these synchronous
couplings. A bigger bank, source-dependent translates outside this range,
other slopes, or another valid clock choice are not refuted. Nor is this
a divergent positive integer counterexample: each rational calculation
is realized only on its stated finite prefix. It proves that the tested
finite guards, whole initial input D and finite forward floor do not
force this bank's required recurrence. The actual global minimum remains
a stronger, unprovided premise.

For the unbounded-$R$ conclusion, the input and its odd-denominator
shadow agree modulo $2^L$. The affine auxiliary formulas have binary
denominator at most $2^{10}$, so all output parities agree through
$L-10$ clocks. Equal actual parities give exactly equal carry states,
not an approximation to them. This proves the asserted interval for
every $R\ge24$. The positive-rational cycles and their complete
transients are recomputed by the finite exact census; every source is
resolved, and the bound 218 is checked over the entire finite bank.
Their unequal odd densities prove linear negative count defects on the
infinite rational shadows. Extending the ordinary prefixes preserves
arbitrarily long portions of these deficits. This reasoning does not
produce one ordinary positive orbit with that infinite itinerary.
