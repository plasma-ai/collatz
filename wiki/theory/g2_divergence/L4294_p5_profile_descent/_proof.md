---
name: theory/g2_divergence/L4294_p5_profile_descent/_proof
title: "A smaller H2 orbit from every infinite positive P5 history \u2014 proof"
desc: "Exact argument, hypotheses, computational reduction and remaining scope."
tags: []
sources: []
created: 2026-10-26T14:43:13Z
updated: 2026-10-26T14:43:13Z
---

# A smaller H2 orbit from every infinite positive P5 history — proof

For T(x)=(3x+1)/2 on odd positive integers and x/2 on even ones,
a pd time t satisfies d_(t+s)<=d_t+floor(2s/3) for all s>=0,
where d_t=v_2(T^t(n)+1). H2 means cofinally many pd times with
one common finite depth bound. A P5 history here means an infinite
concatenation of literal words 1^d0 with d in {2,3}.

Let x_j be the anchors of an infinite positive P5 orbit, whose literal
shortcut words are 1^d_j 0 with d_j in {2,3}. Then

    x_(j+1)=(3^d_j x_j+3^d_j-2^d_j)/2^(d_j+1).

For every j>=1, x_j=4 mod 9 because the preceding block has at least two
odd steps: both 5/8 and 19/16 equal 4 modulo 9. Also x_j=3 mod 4 because its
next odd-run depth is at least two. Hence x_j=31 mod 36. Put

    v_j=(x_j+5)/36 in Z_(>0),
    y_j=17v_j-5=(17x_j-95)/36,                 j>=1.

The two input maps and output words are

    d=2:  8v'=9v,           8y'=9y+5,       word 110;
    d=3: 16v'=27v-1,       16y'=27y+38,      word 0111.

These words have the same lengths and odd counts as their input blocks.
Each affine identity together with integer endpoints determines the source
modulo 2^(d+1), and hence determines its literal parity word. Equivalently
the words replay directly. Every y_j is positive: x_j>=31 gives y_j>=12.
Thus the concatenation 110/0111 is one ordinary positive shortcut orbit.

Both input anchor maps expand with multiplier at least 9/8 and positive
additive term, so x_j and y_j tend to infinity. Every output block contains
an even step, and the longest odd run across a block boundary has length
five (0111 followed by 110). All output depths are bounded by five. A
bounded-depth infinite tape has cofinally many pd times: the integer
function 3d_t-2t tends to minus infinity and takes a future maximum after
every time. The output is therefore H2.

The output's initial source is y_1, not y_0. Paying the first input block
gives the exact formulas

    d_0=2: y_1=(17x_0-75)/32,     L(y_1)/L(x_0)=17/32;
    d_0=3: y_1=(51x_0-133)/64,    L(y_1)/L(x_0)=51/64.

In both cases 0<y_1<x_0. Here O_t counts odd states in the first t shortcut
steps. The completion L(n)=lim T^t(n)/(3^O_t/2^t) is finite and
positive for these particular orbits: the input block multipliers are
uniformly greater than one, and output block clocks match them. At
corresponding anchors y_j/x_j tends to 17/36; the first clock multiplies
that ratio by 9/8 or 27/16, yielding the displayed original-source ratios.
No general theorem about completions of divergent orbits is needed here.

Both ratios have a factor 17 outside 2^Z3^Z. If two positive orbits with these
finite completions had a common future, their completion ratio would be
2^a3^b for integers a,b, by comparing the two finite prefix clocks.
Therefore this output is in a disjoint orbit component. It is not a
smaller-ancestor JOIN.

The output may have depth five and consecutive even steps. The conclusion
therefore excludes P5 as the entire future of a least positive divergent
H2 source, but does not exclude every positive P5 orbit. An arbitrary
later entrance still pays its complete preceding source clock.
