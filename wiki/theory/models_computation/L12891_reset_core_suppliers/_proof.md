---
name: theory/models_computation/L12891_reset_core_suppliers/_proof
title: "Proof of L12891"
desc: "Reset identities, ordinary recovery and exact whole-height certificates."
tags: []
sources: []
created: 2026-10-30T00:29:22Z
updated: 2026-10-30T00:29:22Z
---

# Proof of L12891

***

**Verification record.** This is an author-recorded proof. Its exact finite arithmetic is checked by the adjacent evidence entry point. No independent review, external theorem or formal verification is asserted.

## Core identity and ordinary recovery

Write u=x+1. An odd-step exponent a acts by

    L_a(u)=(3u+2^a-2)/2^a.

For a positive exponent word w of length m and sum E, define N(w) by

    L_w(u)=(3^m u+N(w))/2^E,
    N(PQ)=3^|Q| N(P)+2^sum(P) N(Q),
    N(a)=2^a-2.

Thus N(1w)=2N(w), N(w1)=3N(w), and N(w)=c(w)+2^E-3^m.
In particular N(5)=30, N(55)=1050 and N(555)=33870.

A reset is y+1=kappa(x+1). A source block w and target block b, with
length difference l and exponent-sum difference delta, connect reset slopes
kappa and kappa' identically in the source input precisely when

    kappa'=kappa*3^l/2^delta,
    N(b)=kappa*3^l*N(w).

For a cyclic concatenation of such blocks, equality of the initial and final
reset slope forces sum(l)=sum(delta)=0. The target has the source's type
(n,E). If all reset slopes belong to Z[1/6], every target label does too.
Its cyclic equation also gives denominator dividing D=2^E-3^n. Since
D is coprime to 6, every target label is an integer. The equations with
positive exponents force odd labels and exact native valuations. Positivity
is a separate hypothesis; for a common kappa>1/2 and source x>=1 it follows
at resets and then through every positive target map. E<2n excludes even
repeated terminal presentations.

## A common slope for isolated and triple fives

Set kappa=2029/3888. The following two same-type block identities hold:

| Source w | Target b | N(w) | N(b) |
| --- | --- | --- | --- |
| 1^4 5 1^7 | 2,1,1,1,1,1,1,1,4,1,1,1 | 1049760 | 547830 |
| 1^4 555 1^4 | 2,1,1,1,3,7,1,3,1,1,2 | 43895520 | 22907410 |

The first row has type (12,16), the second (11,23). Direct division gives
N(b)/N(w)=2029/3888 in both rows. Extra low letters are unchanged at
resets because L_1(kappa*u)=kappa*L_1(u).

Consequently the identities supply every ordinary cyclic source whose
maximal five-runs have lengths 1 or 3, and whose following low-run has at
least 11 letters after an isolated five and at least 8 letters after a
triple five. Put the cut four lows before each high run, consume seven or
four lows after it, and leave any remaining lows at resets. This gives a
recurring cyclic construction for arbitrarily many runs and arbitrary extra
low padding, rather than a transient path or a bounded word census.

Assume the source has E<2n. The common reset recovery above proves a
positive ordinary same-type nonterminal target. The following inequalities
prove strict complete-height decrease.

For the isolated-five core let x be its source input. Its source endpoint is

    x_12=(531441*x+1515665)/65536.

The only non-reset target peak is the input to its exponent 4, at index 8:

    y_8=(54783*x+116575)/8192,
    x_12-y_8=(93177*x+583065)/65536>0.

The other candidates are its initial and final reset labels, both strictly
less than the corresponding source labels because kappa<1. Between these
candidates target letters are 1 and increase a positive label; letters at
least 2 do not increase a positive integer label. Thus every target label
in this core is strictly below some source label in the core, including its
endpoint, and hence below the global source maximum X.

For the triple-five core its first source high label is H=(81*x+65)/16.
Besides the initial reset, the inputs to target exponents at least 2 are:

| Target index | Target label | H minus target label |
| --- | --- | --- |
| 4 | (2029*x+3085)/1536 | (5747*x+3155)/1536 |
| 5 | (2029*x+3597)/4096 | (18707*x+13043)/4096 |
| 7 | (18261*x+568949)/1048576 | (5290155*x+3690891)/1048576 |
| 10 | (493047*x+66741847)/33554432 | (169376265*x+69573033)/33554432 |

Every displayed gap is positive for x>=1. The final reset is below its
source endpoint. The same monotonicity on intervening target low runs
charges every phase. At extra reset lows y<x. It follows that all unhalved
productions obey 3y+1<3X+1. A globally least-maximum ordinary nonterminal
cycle therefore cannot belong to this language.

The following other exact loop witnesses remain available:

| kappa | Source | Target |
| --- | --- | --- |
| 379/648 | 111 555 111 | 6,2,1,1,1,4,3,1,2 |
| 49/72 | 111 55 11 | 2,3,1,3,2,1,3 |
| 49/72 | 111 555 1 | 2,3,1,3,3,1,6 |

Their N pairs are (7315920,4278910), (75600,51450) and
(812880,553210). Every target label is strictly below the first source high
label for every source input x>=1; this follows by direct affine comparison.
The first supplies triple-five sources with every low gap at least 6; the
other two supply arbitrary mixtures of double and triple fives with every
low gap at least 5. These separate loops alone do not supply every mixture of isolated, double
and triple fives. The joint cores below give an additional restricted
language.

## Joint cores can include all three run lengths

At kappa=49/72 keep the double- and triple-five loops above. The following
five additional same-type loops have source 111 5 1^g 555 11:

| g | Target word |
| --- | --- |
| 2 | 2,3,7,1,2,1,1,2,4,1,3 |
| 3 | 2,3,3,3,4,1,1,1,2,4,1,3 |
| 4 | 2,3,3,1,2,5,1,1,1,2,4,1,3 |
| 6 | 2,3,3,1,1,4,2,1,1,1,1,1,6,1,3 |
| 7 | 2,3,3,1,1,2,1,4,1,1,1,1,1,6,1,3 |

For every row N(target)=(49/72)N(source), with both counts unchanged.
For g=2,3,4 charge the first source high label (index 3); for g=6,7
charge the first high of the triple (index g+4). Writing each difference
between that charge and a target phase as a*x+b gives these lower bounds
over all target phases:

| g | Minimum a | Minimum a+b |
| --- | --- | --- |
| 2 | 97/36 | 1601685/524288 |
| 3 | 97/36 | 3173823/1048576 |
| 4 | 97/36 | 6259005/2097152 |
| 6 | 431089/147456 | 51295599/8388608 |
| 7 | 1393619/294912 | 245456973/16777216 |

They are positive, proving every-phase decrease for x>=1. The core words
and the formula for L_w reconstruct the whole table. The ordinary recovery
proof applies to every cyclic concatenation of these joint cores, the
separate double/triple cores, and arbitrary extra reset lows. Thus this
is an infinite source language that may contain all three run lengths,
not only a collection of successful rational examples.


## Scope and controls

The kernels are recurring and restore both counts. Ordinary source
integrality is used only after the reset identities have supplied a closed
target in Z[1/6]. The coprime denominator argument then forces ordinary
labels; rational success alone is not recovery. No theorem here forces an
arbitrary source into the displayed languages.

The signed 3x-1 cycles through 5 and 17 have source exponents outside these
languages. Coefficient-five cycle denominators can contain 3, so they do not
inherit the coprime-to-6 recovery. Terminal positive repetitions have E=2n.
The evidence retains both signed cycles, both coefficient-five cycles,
terminal repetitions and the 1319/6005 height controls.

[[theory/models_computation/L12892_reset_padding_bound/_index|The exact padding bound]]
separately classifies failures at fixed slopes and cores; it supplies no
universal source selection. The
[[research/models_computation/native_offset_descent/closed_decoders/ordinary_constructors/cut_packing/kernel_smoothing|source-selector sketch]]
keeps the missing cyclic grouping and alphabet coverage explicit.

## Scope of low gaps and letter identities

A pure-low block has N=0, so a same-type target is the same low word.
With changed counts this is false: source 1, target 11 and reset ratio
kappa_next/kappa=3/2 satisfy the identity. For example the native path
7 ->11 can be paired with 7 ->11 ->17 at the two resets. Count shifts
must then be restored elsewhere.

For fixed P,Q,P',Q', an identity between P 1^g Q and
P'1^(g+e)Q' at two distinct g values separates the coefficients of
3^g and 2^g, because

    N(P 1^g Q)=3^(g+len(Q))*N(P)+2^(sum(P)+g)*N(Q).

It yields two reset identities when the resulting pieces are positive
words. A single actual gap, g-dependent target shapes, or unbounded
source-dependent offsets are outside that argument.

Writing M_s(u)=s*u, the exact letter identity L_q L_2=L_(q+2)M_3
holds for q>=1. For unequal letters a,a'>=2 an intertwiner
L_a M_s=M_(s') L_(a') with s a six-unit forces

    s=(2^(a-1)-1)/(2^(a'-1)-1), s'=s*2^(a'-a).

Both numerator and denominator are odd, so s is a power of 3. Above one
the only possibilities are (a,a',s)=(3,2,3),(7,4,9); their inverses
give the cases below one. To see completeness, put m=a-1>n=a'-1.
Divisibility forces n|m. If n is even, the triadic valuation of the
geometric quotient is v3(m/n), but that quotient exceeds m/n and thus
cannot be a power of 3. If n is odd, m/n must be even, so 2^n+1 is a
power of 3. For n>=3, reduction modulo 8 makes that power even; factoring
the two consecutive even integers 3^(h/2)-1 and 3^(h/2)+1 leaves
n=3. The other case is n=1. Applying the same valuation argument to the
remaining quotient in powers of 2^(2n) forces m/n=2. The valuation
identity used here is v3((z^r-1)/(z-1))=v3(r) for z=1 modulo 3,
which follows by factoring r and the binomial expansion at powers of 3.

These identities do not classify all word-level reset coincidences or
establish a universal ordinary supplier.
