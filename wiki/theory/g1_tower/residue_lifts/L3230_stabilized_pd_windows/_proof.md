---
name: theory/g1_tower/residue_lifts/L3230_stabilized_pd_windows/_proof
title: "Proof of L3230"
desc: "Complete author-recorded argument for L3230, with its scope limitations."
tags: []
sources: []
created: 2026-10-26T11:02:09Z
updated: 2026-10-26T11:02:09Z
---

# Proof of L3230

***

Use the shortcut map T(x)=(3x+1)/2 for odd x and x/2 for even x. A reset word
lists an odd run of depth d followed by a positive even gap g; its depth
profile on that block is d,d-1,...,1 followed by g zeros.

For each observed time choose a time attaining its future maximum. Extend
the finite parity prefix through all these witnesses and through the end of
a subsequent complete odd run. Let its length be N, its number of odd letters
be O, and its affine carry be C, so

    2^N x_N = 3^O x_0+C.

The prefix starts with an odd letter. Its first odd contribution proves C
odd. Its last odd contribution proves 3 does not divide C: all preceding
contributions acquire a further factor of 3. Also C>0.

The integer 2 generates the units modulo 3^O. Indeed
v3(2^(2*3^h)-1)=h+1: it holds for h=0, and cubing 1+3^(h+1)u raises the
valuation by exactly one. The order is therefore 2*3^(O-1), the number of
units. Choose arbitrarily large k>=1 with

    2^(N+k)=C modulo 3^O,
    x=(2^(N+k)-C)/3^O>0.

The congruence makes x realize the prescribed parity prefix. This can be
seen inductively: the affine congruence modulo 2^N determines the first
parity bit and then, after the indicated branch, the remaining congruence.
At time N the value is 2^k, so the orbit reaches 1 after k even steps.

Let d be the last complete odd run's depth. Its anchor at N-d has score
5d-2N. Every appended even score is at most -2N; the first cycle anchor
has score 3-2(N+k)<5d-2N, and subsequent cycle scores are smaller. The tail
adds no score above that last anchor. Each observed maximum therefore
agrees with its selected prefix witness. All the observed depths, pd
flags, and D3 values are exact.

We can arrange 3 not dividing x. Vary k through the three lifts of its
class modulo 2*3^O. The valuation calculation above shows that the three
quotients (2^(N+k)-C)/3^O run through all classes modulo 3. Choose a
nonzero class, then increase k by a full period if necessary for positivity.

Now prepend inverse blocks. Given positive odd x not divisible by 3, choose
g in {1,...,6} such that

    x'=(2^(g+1)x-1)/3

is integral and not divisible by 3. Parity of g selects three candidates;
among their values modulo 9, exactly one gives a quotient divisible by 3.
The quotient x' is 1 modulo 4, hence its depth is exactly 1, and
T(x')=2^g x. Thus one odd step and exactly g even steps return to x.

After n such inverse blocks, let L be their total length and x_n their
new initial value. Iterating the strict inequality at each inverse step gives

    x_n < 2^L x/3^n.

The new initial bank M=(x_n+1)/2 is at most x_n. At the embedded original
anchor of depth d, the bank precision is T=L+d-1. Consequently

    T-bitlen(M) > n log2(3)+d-2-log2(x),

which tends to infinity. Choose n large enough for the desired A. The
resulting orbit still reaches 1. Shifting a time window by L subtracts 2L
from every score and adds 2L back in the definition of D3, preserving both
the pd predicate and D3.

For completeness, reset coordinates obey

    m_j=(3^S_j M+E_j)/2^T_j,
    r_j=(-E_j*3^(-S_j)) mod 2^T_j.

An actual integer orbit gives M congruent to r_j at every cut. Since
2^T>M at the embedded window and precision increases, its least residues
are exactly M there and thereafter. This is stabilization for one constructed
integer, not a change of the bank within that orbit.

**Scope.** Different observed windows can require different integers M.
The proposition rejects any universal forced-lift test based only on a
finite relative depth/pd/D3 window, even with arbitrarily large prior
precision excess. It does not bound the residues along one infinite H1 tape.
