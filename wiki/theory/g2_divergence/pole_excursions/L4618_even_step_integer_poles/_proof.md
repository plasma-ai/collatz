---
name: theory/g2_divergence/pole_excursions/L4618_even_step_integer_poles/_proof
title: "Integer poles can clear at paid output-even cuts — argument"
desc: "Exact argument, original guards, controls and scope."
tags: []
sources: []
created: "2026-10-27T08:24:35Z"
updated: 2026-10-27T08:24:40Z
---

# Integer poles can clear at paid output-even cuts — argument

***

Use the original prefix W0, the original companion A, and the pole
convention of L4617. For positive integers x,y,

    c=x-206*(y+1)/3^J.

Since 206 is a ternary unit, the reduced denominator at 3 is exactly
3^max(0,J-v3(y+1)) for J>0. For J<=0 both terms are integral.
During an uninterrupted output odd run, y'+1=3(y+1)/2 and J'=J+1-e;
the denominator exponent drops by e until zero. An output even step instead
gives y'+1=(y+2)/2, where cancellation can increase its ternary valuation.
Thus the odd-run calculation cannot be extended across even steps.

## Literal counterexamples and the original source

At J=12,c=-5-103/3^12, one even/even step already lowers the denominator
to3^11 while J stays12. A complete local example is

    X=9837010, Y=25377636352,
    input  =01011110100010110,
    output =00000000000000000.

After17 steps X'=1477219,Y'=193616, J'=3 and c'=-7. The preceding pole
is-172/27, and the final input/output bits are0/0. There has been no output
odd step in this segment.

To embed this in the original paid setting, let

    tail=00101111010001011011000,      W=W0 tail,
    b=-C(W)*3^(-O(W)) modulo 2^|W|,    q=2^|W|,
    k=(6-b)*q^(-1) modulo 103,         n=b+(k if k>0 else103)*q,
    m=A(T^36(n)).

These formulas specify exact ordinary integers. Replay checks the original
residue, 0<m<n, every literal bit of W and the first22 corresponding output
zeros. At input/output times 1050/1014 the pole is-7 and exponent3.
All original input multipliers through time 1050 are at least one.
The exact full price is computed from the same trajectories and is
K_m(1014)/K_n(953)<1/10 (approximately0.059852776789200805).

The input reaches 1 in 6376 steps and its unchanged companion in 5998.
Full depths are computed backwards from the exact1,2 cycle:
D(1)=3 and D_i=max(3*v2(x_i+1),D_(i+1)-2). This gives D_n(953)=3 and
D_m(1014)=0, including the entire remaining future. The input has 1062 bits.
The owned evidence rebuilds these integers from W; no cached success or
unheld integer is a premise. This is one paid exit, not a supply theorem.

For the all-J local family, J>=5 makes c=-20+206/3^J negative and nonintegral.
For odd v>=1, x=412v-20 and y=2*3^J*v-2 are positive even integers and
satisfy y+1=(3^J/206)(x-c). Their even images are

    x'=206v-10,      y'=3^J*v-1,
    y'+1=(3^J/206)(x'+10).

The new pole is exactly-10, with unchanged J and even y'. The local identity
uses even branches only, so it has cousin analogues; it is not a special
3x+1 source-contraction argument. No original acquisition of this family
for arbitrary J is included.

## Exact replacement for a clearing heuristic

If z consecutive output zeros start at z0=y+1, then

    y_after+1=(z0+2^z-1)/2^z.

Let h(z)=v3(2^z-1). Then h(z)=0 for odd z, and h(z)=1+v3(z) for even z.
For z=2r, factor4^r-1 and successively remove factors of 3 from r; each
cubing raises valuation exactly one. The remaining geometric sum is a
ternary unit. If v3(z0) differs from h(z), the final valuation is their
minimum. Equality permits extra cancellation and requires the actual unit.
For the L4617 residual, z further zeros give exactly

    y_after+1=(3^(12+3h+e)*v+2^(z+1)-1)/2^(z+1).

This retains v fixed by the original integer equality. It does not replace
v by a favorable representative at each zero run.

For a negative own-itinerary pole c=-p/3^k<=-1 in lowest terms, k>0,
the reduced positive numerator changes to p/2 on an even branch, and to
(p-3^(k-1))/2 on an odd branch, lowering k by one in the latter case.
While the pole stays at most-1 before clearing, the numerator at least
halves. A first crossing or negative-integer landing therefore occurs in
at most floor(log2(p))+1 steps. A landing after ell steps has 2^ell<=p.
There is no ensuing classification of all negative integer orbits.

A bounded first test allows two extra jumps1^R0 from
J=12..120 and c=c*-103/3^J, c* in{-5,-7,-10}, with R from zero through
the first crossing or integer-clearing time and only poles<=-1 retained.
At jump depths0,1,2, the numbers of tested branch histories are327,3772,39897;
negative-integer landings are3,49,391; and original roots with a landing
are3,26,66. These are not distinct-state or probability counts. The test
omits unbounded coasting after integer landings and paths that first cross
above-1. It disproves closure of a three-exception list under more jumps;
it does not establish an asymptotic scarcity or coverage theorem.
