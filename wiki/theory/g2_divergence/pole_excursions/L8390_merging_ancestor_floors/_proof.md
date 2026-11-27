---
name: theory/g2_divergence/pole_excursions/L8390_merging_ancestor_floors/_proof
title: "Ordinary merging-ancestor floors and inherited shortening: proof"
desc: "Exact argument with ordinary guards, controls, and limitations."
tags: []
sources: []
created: 2026-10-27T21:49:07Z
updated: 2026-10-31T21:28:12Z
---

# Ordinary merging-ancestor floors and inherited shortening: proof

***

For the shortcut map T, put P_n(t)=3^{O_n(t)}/2^t and
K_n(t)=(T^t(n)+1)/P_n(t). On a divergent positive ordinary orbit, L3924
gives a finite limit kappa(n)>=n+1. H2 means a bounded-depth pd
subsequence, equivalently finite liminf of the full depth envelope D.
Both divergence and H2 are unchanged by a finite ordinary prefix.

If T^ell(a)=T^t(n) along a literal word V, then exact affine scaling and
vanishing normalized constant terms give

    kappa(a)=P_n(t)*kappa(n)/P_V.

A least-completion divergent H2 source therefore has P_n(t)>=P_V.
Such a minimum exists if any divergent H2 source exists: kappa(n)>=n+1,
so a finite comparison value leaves only finitely many possible n.
Taking a=T^t(n) gives P_n(t)>=1. The full ancestor condition is stronger.

## Inherited shortening and its endpoint

Let the ordinary negative shadow of p reach -1 at time r with z zeros.
When 2^r divides x-p, x follows the same first r parities. Its endpoint is

    T^r(x)=-1+3^{r-z}(x-p)/2^r.

The positive integer u=(x-p)/2^z-1 has u+1 divisible by 2^{r-z}, hence
its first r-z steps are odd and reach that same value. Comparing the two
prefix multipliers proves kappa(u)=kappa(x)/2^z whenever these limits apply.
Positivity is a stated hypothesis; the construction is an ordinary finite
merge, not a count-only transfer claim.

For the paired pole relation y+1=(x-p)/206 at J=0, consider an output
odd run of length h>=r followed by zeros until J returns to zero. The
input shadow reaches -1 after r steps; the relative state then freezes
during remaining odd steps. Its zero clearing therefore has a fixed
length N and endpoint e. The exact cases are:

| p | r | z | N | e |
|---|---:|---:|---:|---:|
| -44 | 7 | 6 | 9 | -203 |
| -202 | 25 | 14 | 31 | -203 |
| -205 | 14 | 10 | 20 | -205 |
| -260 | 27 | 15 | 31 | -203 |

For y+1=2^h q with odd q, the terminal guard is
q=3^{-h} mod 2^N and

    y_end=(3^h q-1)/2^N,
    x_end=e+206+206(3^h q-1)/2^N.

Thus the rational center is b=e+206-206/2^N and
x_end-b=206*3^h*q/2^N. At p=-202, v3(x_end+203)=0; at p=-205,
v3(x_end+205)=1. Divisibility by 3^h around the terminal integer pole
is false. The binary and corrected ternary identities are the same affine
equation with an unrestricted cofactor q, not independent S-unit inputs.

At input time r, the exact odd depth is h-r+1, giving the entry bound
D_n>=3h-5r+3. More generally, if every sufficiently long actual output
odd run has an integer pole whose shadow reaches -1 in at most R steps,
the same computation, using v2(206/3^J)=1, gives
D_m<=D_n+max(5R-3,3H), where H bounds the remaining short runs.
This transfers H2 conditionally. Non-inherited shadows such as -5 and -17
are outside that sufficient condition; no occurrence theorem is asserted.

## Complete inverse family with two even steps

An odd predecessor is (2x-1)/3, available exactly when x=2 mod3;
an even predecessor is 2x. Both are positive whenever integral.
An odd strip applies all k=v3(x+1) available odd predecessors, producing
o(x)=2^k(x+1)/3^k-1 with multiplier (3/2)^k.

The maximum G2(x) is attained among these at most four candidates:

1. Strip x completely: k odds, zero evens.
2. If that result is 1 mod3, take one even and strip: k+l odds, one even.
3. If the second strip ends at 1 mod3, take one more even and strip:
   k+l+l' odds, two evens.
4. When k>=1, take k-1 odds, two consecutive evens, and strip:
   k-1+j odds, two evens.

Here a candidate with a odds and e evens has multiplier 3^a/2^{a+e}.
To prove completeness, a first even taken before the initial odd strip
finishes lands at residue 1 mod3, forcing a second even before another
odd can occur. If it is taken after a<=k-2 odds and x+1=3^k v,

    4(2^a*3^{k-a}v-1)+1
      =3(2^{a+2}*3^{k-a-1}v-1).

The remaining odd strip has length exactly one; its multiplier
(3/2)^{a+1}/4 is inferior to the initial full strip. The sole remaining
early deviation is a=k-1, candidate 4. If the first even follows a full
strip, only one even remains and the same residue argument forces the
next strip to finish before it can help. These give candidates 2 and 3.
A residue-zero endpoint has only a losing all-even ray. Stopping partway
through an available strip cannot improve the multiplier. This proves the
formula for every positive integer, with no bound on its ternary depth.
The evidence also compares it with exhaustive inverse trees for x=1,...,10000.

## Controls and standing

Ancestor comparison and the fixed-word affine calculation have cousins;
neither alone distinguishes 3x+1. The particular -202 shortening does.
At denominator 2^25, the difference between its native 25-step word and
the eleven-odd shortcut after u=(x+202)/2^14-1 has constant residual
0 for 3x+1, 5733185508 for 3x-1, and 523522820500 for 5x+1.
Its slope agrees but its constant does not in the controls.
The signed cycle 5,7,10 has multiplier 9/8 and normalized completion zero,
so it does not contradict an inequality obtained by canceling positive
minimum completion. All conclusions here are author-recorded.
