---
name: theory/models_computation/source_elimination/L5482_integral_cut_relay/_proof
desc: "Literal words at an integral cut and a repeated -5 cycle prove the local relay without consuming an original ternary guard."
tags: []
sources: []
created: 2026-10-26T21:00:00Z
updated: 2026-10-26T21:00:00Z
---

# theory/models_computation/source_elimination/L5482_integral_cut_relay/_proof

***

This is an author-recorded proof of
[[theory/models_computation/source_elimination/L5482_integral_cut_relay/_index|L5482]].
Forward letters are E(x)=x/2 and O(x)=(3x+1)/2; inverse letters are
E(x)=2x and O(x)=(2x-1)/3, read in their written order. An odd inverse
of a positive integer x is legal exactly when x=2 mod3.

## The changing meeting

The guard gives X=2^(h+1)A-2. Its first even step is
y=2^h A-1. The next h steps are odd, ending at 3^h A-1. Since
A=3^(-h) mod4, that endpoint is divisible by four. Thus the literal
word w=E O^h EE ends at

    Z=(3^h A-1)/4.

Start instead at X-2=2^(h+1)A-4. Two even steps and h-1 odd steps
give D=3^(h-1)A-1. The same guard says D=2 mod4, so the next two
steps are E and O, ending at Z. This proves the literal merger with
inverse word u0=OE O^(h-1) EE, including h=1 when the middle odd
run is empty. All starts and values are positive: X>=6 and X-2>=4.

In the affine coordinate X+3, this transition takes the integral shadow
-3 to -5. It does not decrease s: the resulting value is still
3^s C-5. A proposed strict decrease of s at every transition is therefore
not supported by this identity.

## Paying the repeated cycle

For any a>=2 and positive K, the inverse word EOO takes

    3^a K-5 -> 2*3^a K-10 -> 4*3^(a-1)K-7
             -> 8*3^(a-2)K-5.

Each odd inverse has its input equal to two modulo three. All displayed
values are positive. Repeating this b times, with 1<=b<=floor(s/2),
therefore gives the claimed literal inverse word and endpoint

    m_b=3^(s-2b)8^b C-5=(X+3)(8/9)^b-5.

In particular m_b>=8^b-5>=3. The values decrease with b, and

    m_1=(8X-21)/9 < (8/9)X.

The forward and inverse lengths are h+3 and h+3+3b. This proves every
assertion on the card. There are no finite exceptional positive parameters
under its guards. Equivalently, for fixed s,h the allowed C form the single
odd binary class

    C=(1+2^(h+1)a_h)3^(-s) mod2^(h+3),
    a_h=3^(-h) mod4 in {1,3}.

## Original labels and controls

If X is an intermediate value reached from an original source n, a
reassignment may be accepted only after the resulting canonical rank is
compared with the original rank threshold. The inequality m<X does not
pay arbitrary previous growth. Indeed X is even, and the local inequality
alone need not even decrease the canonical rank of its odd part. At
s=2,C=1,h=2 the values are X=6,m=3, with the same odd part.

For any retained original weight a>0, the difference of the two finite
occupation sums has boundary a(delta_X-delta_m). It carries that same a;
it does not substitute a source profile evaluated at m. If an earlier
merger connects n to X, its signed occupation difference must also be kept.
This identity alone removes no mass at the absorber.

The proof uses the literal +1 carry in (2x-1)/3. For 3x-1, the odd
inverse guard is x=1 mod3; for 5x+1 it is x=3 mod5. At X=42,m=35,
the proposed clocks give respectively 23 versus 7 for 3x-1 and 333
versus 7 for 5x+1. Thus the asserted rule does not transfer universally.
The complete native cycles through 5 and 17, and through 13 and 17,
respectively, stay away from 1 and retain positive mass.
