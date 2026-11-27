---
name: theory/models_computation/relational_induction/L8261_unpaid_return_direct_merger/_proof
desc: "An explicit odd-run merger composes with the unpaid native return without invoking its oversized induction parameter."
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T00:00:00Z
---

# theory/models_computation/relational_induction/L8261_unpaid_return_direct_merger/_proof

***

Use the shortcut map, with E(x)=x/2 on even x and O(x)=(3x+1)/2
on odd x. Words act from left to right.

## A direct local merger

Let k=2^s w-1, with s>=2 and w positive odd, and put

    p=3^(s-1)w-1.

The two actual paths are

    k --O^s--> 3p+2,
    3k-1 --EE O^(s-2)--> p.                         (1)

For the second identity, 3k-1=4(3*2^(s-2)w-1); after the two
halvings the displayed odd run is native, including the empty run when
s=2. Both p and 3p+2 are positive even integers.

If p=2 modulo 4, the native words EE on 3p+2 and EO on p meet at
(3p+2)/4. This is precisely the guard

    w=3^s modulo 4,

and the common endpoint is (3^s w-1)/4. Thus the respective full local
words are O^s EE and EE O^(s-2) EO, both of length s+2. This proves
the local merger for every permitted s,w. It uses no assertion about
any smaller or larger A parameter.

## Composition at the original price

[[theory/models_computation/relational_induction/L8258_even_departure_run_mergers/_index|L8258 proves the full native provenance]]
of the following family. Write V=OOOOEOOOEEE, B=EO V^5 and let R be
the seven-block head word retained in the paired-refill word certificate.
It has length 399. For each r>=37,t>=1, the source and original head
follow

    n --OOE V^r B^(7t)--> 3Y-17,
    h --OOEO V^r R^t--> 4Y-17,
    h=(8n+27)/9, 0<h<n.

On Y=4804 modulo 65536, append

    P=OOEOOEEEOOEOEEEO,
    Q=OOOOOOOOEOEEEEEOEE.

Their endpoints are k and 3k-1, where

    k=(19683Y-54220)/65536.                          (2)

The source prefix W=OOE V^r B^(7t) P has length and odd count

    L=11r+399t+19,  K=7r+252t+10.

Its coefficient is 3^K/2^L. At r=37,t=1 this is 3^521/2^825>1;
increasing r multiplies it by 3^7/2^11>1, and increasing t multiplies
it by (3^36/2^57)^7>1. Its carry is positive. Therefore k>n on the
whole family. This confirms that substituting A(k) would be unpaid.

Instead append the two literal words in (1) and the final two-letter
merger. Their guards are exactly the condition in the statement. The
meeting joins n to the unchanged h<n, regardless of the size of k.
The earlier head prefix has length L+3; equal local lengths leave this
three-clock difference unchanged. This is a direct co-orbit certificate.

## Complete guards and relative density

For fixed r,t the complete source progression is the simultaneous native
guard of W and n=0 modulo 9. Its increment in n is 9*2^L. Equation
(2), or direct composition of W, shows that the corresponding increment
in k is 9*3^K, an odd integer. Consequently k is uniformly distributed
modulo every power of two within this one arithmetic progression.

For each s>=2 the merger guard is one class

    k=2^s*(3^s modulo 4)-1 modulo 2^(s+2).

It has relative density 2^(-s-2). The classes are disjoint because
v2(k+1)=s. The tail after s>=S lies inside k=-1 modulo 2^S, whose
relative density is 2^(-S). Summing the finite portions and letting this
tail bound vanish proves relative natural density

    sum_(s>=2) 2^(-s-2)=1/8.

This is the density of these certified guards, not a claim about all
possible mergers in their complement.

## No physical descent when r>=38

A physical word with coefficient at least one and positive carry sends
every positive input above itself. The retained exact finite check gives
3^a>2^b for every nonempty prefix, with odd count a and length b, of

    OOE V^38 B^7 P OOEE.                            (3)

It also checks the finite prefix coefficients of V and B. Every prefix
of V has coefficient greater than one, V itself has coefficient
3^7/2^11>1, and B has coefficient 3^36/2^57>1. Extra V copies before
the first B raise the starting coefficient of every subsequent prefix.
Extra B copies also raise it; their internal prefix coefficients have
already been checked at the smaller starting coefficient in (3).
The shortest tail in (1) is OOEE. Extra leading O letters raise the
coefficient of both final halving prefixes. These monotonic comparisons
extend (3) to every r>=38,t>=1,s>=2. All these words have positive
carry, proving the stated absence of source descent through the merger.
No such assertion is made for every r=37 tail.

## Complementary return and limits

The other odd-run exit is p=0 modulo 4. With u=p/4, the same prefixes
in (1) followed instead by EO and EE give

    k --O^s EO--> 9u+2,
    3k-1 --EE O^(s-2) EE--> u.                      (4)

Thus the original source is now on the 9u+2 side of a mixed pair,
and the original head is on its u side. This orientation is part of
the state; it cannot be discarded.

If u=4^j v, further native words (EO)^j and E^(2j) give

    source endpoint=3^(j+2)v+2, head endpoint=v.     (5)

The unchanged source price n is paid by physical descent exactly when
3^(j+2)v+2<n, or by the one-odd incoming head when
2*3^(j+1)v+1<n. Finite j is not a guarantee of either inequality.
The exit v=1,2,3 modulo 4 and the other k guards require further rules.
These identities do not provide universal coverage or a global trace.

The proof consumes the +1 carry in (1). For the required controls the
relations at m=3 still connect disjoint cycles: (3,7) for 3x-1 and
(3,13) for 5x+1. The evidence replays those cycles. This result neither
closes their branches nor asserts convergence of all positive integers.

Verification is author-recorded. The local algebra, full progression
and monotonic coefficient comparison carry the infinite quantifiers;
the finite replays calibrate them.
