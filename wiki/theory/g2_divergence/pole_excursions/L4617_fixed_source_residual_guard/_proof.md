---
name: theory/g2_divergence/pole_excursions/L4617_fixed_source_residual_guard/_proof
title: "The full original residual unit and pole identities — argument"
desc: "Exact argument, original guards, controls and scope."
tags: []
sources: []
created: "2026-10-27T08:24:35Z"
updated: 2026-10-31T21:28:12Z
---

# The full original residual unit and pole identities — argument

***

Let $T$ be the shortcut map, $P_n(t)=3^{O_n(t)}/2^t$,
$K_n(t)=(T^t(n)+1)/P_n(t)$, and $d(x)=v_2(x+1)$.
For a word W, write $T_W(x)=(3^{O(W)}x+C(W))/2^{|W|}$.
The carry is computed by starting at zero and replacing C by
3C+2^i at each one in position i. All words below use zero-based positions.

## Original prefix and its residual

The exact input words are

    B = 111111111111010010101001001110111000
    U = 11110111000
    E_i = 1100011111010101111111111011010101000101001110110001001010011110011000
    I = 1011010110110110110110110110110110110110110110110110111111001111100110110110100
    W0 = B U^65 E_i U^12 I.

L4614 supplies the literal paired prefix and the original map
A(x)=-17+9(x+17)/206. Its output clock is always 36 behind the input.
The carry recursion gives (|W0|,O(W0))=(1032,654), and
Q=C(W0)+10*2^1032 has v3(Q)=1. This last fact is a finite integer calculation,
replayed from the displayed word by the evidence; reducing the recursion
modulo 9 already suffices. At its endpoint

    X0+10=(3^654*n+Q)/2^1032,
    Y0+1=(3^12/206)(X0+10).

The original guard supplies the division by 206. Thus u0=(X0+10)/206 is
positive integral and v3(u0)=1. In particular v2(X0+10)>=1. Write

    v2(X0+10)=3h+e,       1<=e<=3,
    u0=3*2^(3h+e-1)*v,    gcd(v,6)=1.

The block 011 on input and 111 on output multiplies X+10 by 9/8 and
raises the slope exponent by one. Its binary guard is v2(X+10)>=4.
It therefore repeats exactly h times before the residual. At that point
X+10=206*2^(e-1)*w, with w=3^(2h+1)*v and slope 3^(12+h)/206.
An explicit e-step check, including the first even output step after its
initial e-1 ones, gives

    x_tau=c_e+103*3^(2h+e)*v,
    y_(tau-36)+1=(3^(12+3h+e)*v+1)/2,
    c_tau=c_e-103/3^(12+h),     (c_1,c_2,c_3)=(-5,-7,-10).

Every division has its actual finite binary guard. The length of the next
odd output run is v2(y+1), giving the claimed formula.
Dividing the original X0 equation by three yields the integer equality

    3^653*n+Q/3=206*2^(1031+3h+e)*v.

Consequently v=(Q/3)/(206*2^(1031+3h+e)) modulo 3^653. The denominator is a
ternary unit. Fixing n fixes the equality, not merely its residue class.
CRT can combine this odd modulus with a new finite binary word, but doing
so generally changes n. It is not continuation of the original pair.
The congruence x=-10 mod 103 holds at the full blocks; after the residual
it is x=c_e mod 103 instead.

The retained q=32,64,128,256 fixtures use the complete word
W0 (011)^q 11111. Their h=q-1, e=3, J=12+h and v3(w)=2h+1 are checked,
including the entire unit modulo 3^653. All four pairs converge. These tests
provide no infinite source or universal later exit.

## Pole algebra and cost matching

Write y_s+1=a_t(x_t-c_t), s=t-36, a_t=3^J/206. For actual bits e,f,
coefficient comparison gives

    J'=J+f-e,
    c'=(3^e*c+e)/2-103*[f=0]*3^(e-J).

Since x is integral and 206/3^J has positive binary valuation, c is a
2-adic integer whose parity is e. Thus a chosen finite output word forces
an input word. It does not permit a fixed ordinary output to choose its
next bit. The invariant gamma=a_t*P_n(t)/P_m(s) has the stated original
value, and substitution gives exactly

    c_t+1=P_n(t)*(K_n(t)-K_m(s)/gamma).

If both ordinary orbits diverge, L4676 supplies finite completions and
P_n(t)->infinity. Therefore c_t/P_n(t) tends to
Delta=kappa(n)-kappa(m)/gamma. Cofinal bounded c implies Delta=0.
With sigma_n=P_n*(kappa(n)-K_n) and similarly for m, the stronger exact
identity is

    c+1=P_n*Delta-sigma_n+sigma_m/a.

It gives no bound on sigma_m at a future cut. In a matched pairing with
Delta<=0, a pole in (-1,infinity) stays there under an uninterrupted output
odd run; after its next input-even branch c+1>1/2. Thus such a point
requires a<2*sigma_m. A lower bound on the actual a compared to this future
quantity would obstruct that crossing, but is not proved here.

## Pulling an integer landing back to the original source

Write the actual input prefix as x_t=P_n(t)*n+H_n(t). The pullback of its
current pole is exactly

    (c_t-H_n(t))/P_n(t)=n-K_m(s)/gamma.

It is nonincreasing because K_m is nondecreasing, and drops at output even
steps. In the initial phi(x)=(49x+1)/64 phase it starts at -65/49, so it
remains negative. Thus a later positive integer landing of the current
rational shadow does not create a positive ordinary original companion:
its original pullback is still negative. Restarting at that integer loses
the prefix payment and supplies neither divergence nor H2 transfer.
This rules out the simple landing-as-new-source repair, not a separately
proved paid inverse construction.

## Why matching does not bound every pole

Prescribe input period110 and output period11110111000, with respective
negative centers -5 and -17. Set a0=3^12/206 and

    y0=a0*(x0+5)-17,       c0=-5+3296/3^12.

Both period multipliers exceed one. Positive real prescribed branch
histories have kappa_x=x0+5 and kappa_y=y0+17=a0*kappa_x, so Delta=0.
Every 33 steps the input and output have 22 and 21 ones. Direct iteration gives

    J_(33k)=12-k,          c_(33k)=-5+3296*3^k/3^12.

Hence these poles are unbounded. Every finite prefix has positive ordinary
realizers x0=206*2^N*w-5, y0=3^12*2^N*w-17 for sufficiently large N and
positive w. The infinite literal sources are the negative centers; no
infinite positive ordinary pair is asserted. This refutes a deduction from
matching and real completion alone, not one with an extra cofinal-tie or
ordinary-realization premise.

## Joint past guards and controls

At every actual aligned cut J=25+O_m(s)-O_n(t). On a hypothetical
minimum-completion divergent source, P_n(t)>=1 and hence
O_n(t)>=t*log_3(2). Since O_m(s)<=t-36,

    J<=t-O_n(t)-11<O_n(t).

Once O_n(t)>=25, also J<=O_m(s). At positive J, both terminal residues
modulo 3^J are therefore determined by their actual past words: the original
3^O*n term vanishes modulo 3^J. This is a joint-history constraint, not an
independent new random residue at each jump.

The transport identities have analogues for cousin maps and are not an
exclusion theorem. The specified residual relies on the 3x+1 words and carries;
L4619 evaluates the unchanged closed identity for 3x-1 and 5x+1 and finds
nonzero residuals. Negation mirrors the 3x-1 algebra but changes positivity.
In particular the claim that c>1 is branch-invariant for 3x-1 is false:
its even branch sends3/2 to3/4. No universal classification of negative
integer shadow orbits is used.
