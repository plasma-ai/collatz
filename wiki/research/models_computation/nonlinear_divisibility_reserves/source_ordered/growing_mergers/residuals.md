---
name: research/models_computation/nonlinear_divisibility_reserves/source_ordered/growing_mergers/residuals
title: "The actual residual pair and its unpaid credit"
desc: "Qualitative transfer for w and 6w+1 is equivalent to C; bounded additive credit and immediate loop payment fail."
tags: []
sources: []
created: "2026-10-29T00:00:00Z"
updated: "2026-10-29T00:00:00Z"
---

# The actual residual pair and its unpaid credit

***

For a positive ternary unit n=2^J u-1, u odd, J>=2, let E=3^J u-1 and a=(3n-1)/4. The [[theory/models_computation/moving_scale_hubs/L5286_signed_exit_cancellation/_coalescence|first-turn switch]] gives T^(J+2)(n)=T^J(a)=E/4 when 4 divides E. Its literal words are 1^J00 and 1^(J-2)01; both sources are units and 1<a<n. Define A and B as in L12012, and w(n)=2bitlen(n)^2+9*1_{n=27}. In what follows (4.1) means this first-turn identity.

## What the successful switch does not pay

If E=2 mod 4, set w=(3^(J-1)u-1)/4. The remaining paths are instead

    T^J(a)=w, T^(J+1)(n)=6w+1, w=2 mod 3.                  (5.1)

The smaller source a<n has a certified future under induction. It does
NOT follow that the different future from 6w+1 is certified or coalesces
with that from w.

Qualitative termination transfer, for every positive w,

    w=2 mod 3 and w reaches 1 => 6w+1 reaches 1,             (5.2)

is equivalent to C. One direction is immediate. Conversely any nonterminating ordinary orbit reaches a nonterminating ternary unit by the finite nonunit-exit clock. The least nonterminating unit n is neither even nor 1 mod 4, since each case has a smaller unit forward iterate. Thus J>=2, and a=(3n-1)/4<n terminates. Either (4.1)
terminates n directly, or (5.1) and (5.2) do, a contradiction.

The first-turn coalescence page linked above proves the analogous bounded-orbit transfer; the
paragraph above supplies the termination version. Neither is a weaker
keystone. A uniform constructive payment at this actual pair is missing.

## The growing head reproduces the source on the hard family

For n=2*3^D+1, D=1 mod 4, the initial odd run has J=3 and

    v=T^4(n)=(3^(D+3)+23)/8=6w+1,
    w=(3^(D+2)+5)/16.

Here v>n, v3(v-1)=1, and B's loop expansion is

    z=1+4(v-1)/3=(3^(D+2)+7)/2.

Its incoming odd depth is exactly 2 and A(z)=n. Hence B(v)=n: this rule
retraces the original word 1110 and gives equality, not a smaller head.
At n itself its loop expansion is divisible by 3, offering no unit head;
its first three odd endpoints strip back to n. At the next endpoint T(v)
the odd root is v. Thus this particular B has no smaller meeting during
j=0,...,5 on the whole family. Twelve tests through D=257 replay the
formulas and all guards.

Immediate payment by this rule at the pair is false. Later-window coverage,
other incoming words and C are not refuted. Earlier finite templates for
D=5 mod 64,13 mod 2048,45 mod 256 remain valid. The general D=1 mod 4
branch is still open.

## The next odd-run length can be created arbitrarily

For any J>=2,K>=1, choose positive odd u with

    3^J u = 2^(K+1)-1 mod 2^(K+2),

and shift within this progression so n=2^J u-1 is a unit. Then v2(E)=1,
z=E/2>n and v2(z+1)=K. Thus the unpaid branch permits arbitrarily large
next odd-run length from a single actual source family. A bound or decrease
of that parameter alone is false. Twenty-four tests use J=2,3,7,31 and
K=1,2,3,8,31,127. They do not realize an arbitrary infinite sequence of
such choices at one ordinary integer.

## Bounded additive credit is false; growing seed splicing remains open

A uniform additive stopping-time allowance from w to 6w+1 cannot repair
(5.2). For h=6t+5 put w=(2^(h-1)-1)/3 and v=6w+1=2^h-1. Then w=2 mod 3
has stopping time h-1, while h odd steps from v reach 3^h-1. Every further
step is at least a halving, so any finite stopping time from v is at least

    h+ceil(log2(3^h-1)).

The difference is at least 1+ceil(log2(3^h-1)), unbounded. This is a
finite-prefix obstruction without assuming v terminates. Eight tests
through h=257 replay these paths. General nonlinear credit or natural F
is not excluded.

The more general repair of L12011 splices an actual certificate of a
seed c into the incoming shadow word. It must satisfy D=o(c)+ell and
a=lambda(y-1)+b at the ORIGINAL comparison a<n. First tests used 22
specified seeds with their terminating words, prefixes 1^e or 1^i01^(e-i)
for e<=12, and all permissible 10 loops. Inputs were the retained exponent
family plus 31,187,211. The successes reduced to seed 1 and simpler
available heads; this small catalogue did not repair the residual family.
No completeness or all-depth exclusion is asserted. Growing e and growing
actual seed certificates remain outside the fixed-surplus bound, without a cover proof here.

The remaining full-C link is a compatible growing earlier-unit meeting
within the certification window, OR a different total natural F paying
every root transition, through arbitrary repetitions of (5.1) and the other
residual domains. The general constructions are not refuted. No natural
floor is inferred from signed payment alone.

The seed-splicing test is a specified finite search, not an exclusion. Its exact input set and finite parameters are retained by the evidence entry point. The cycle controls through 5,17 for 3x-1 and 13,17 for 5x+1 have costs 3,11,7,7. A strict global natural reserve would contradict their summed payments. The paired signed example 82 and 491 reaching 34 by 011100 and 1000001 demonstrates that partial affine coalescence alone does not separate the controls.
