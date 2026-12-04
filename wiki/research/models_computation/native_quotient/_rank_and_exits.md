---
name: research/models_computation/native_quotient/_rank_and_exits
desc: "Rank stopping, the complete unpaid re-entry witness at 27, and a proper late power-donor guard with unchanged original price."
tags: []
sources: []
created: 2026-10-28T22:03:39Z
updated: 2026-10-28T22:03:39Z
---

# research/models_computation/native_quotient/_rank_and_exits

The canonical rank is computed from the full odd-part divisor:
if u is the odd part of n and u+1=2^a*3^b*w with gcd(w,6)=1, then
rho(n)=2^(a+b)*w. The same-rank head rho(n)-1 reaches u in b odd
steps. Under termination below rank R>2,
[[theory/models_computation/source_elimination/L10062_unpaid_ge_reentries/_index|L10062 proves the equivalence of eventual payment, rank decrease and termination]].
The equivalence does not prohibit constructing a donor under an assumed
failure of termination; it identifies the scope of the complete induction
step, not an impossibility theorem for suppliers.

The same claim gives the complete counterexample to payment before the
next full GE entry. Original27 has rank28, has full entries at clocks11
and26 with ten matching letters each, and is unpaid through56 against
every eligible positive donor at every donor clock. Thus fixed original
rank together with the current run length is not a decreasing exit measure.
Allowing several unpaid exits and changing later donors remains outside
that counterexample. Original bit length is not a native-time budget:
27 has five bits but is unpaid at clock26.

Rank stopping is not ordinary size descent. The path
79,119,179,269,404,202,101 never goes below79, yet its last rank68
is below the original rank80. The full ternary discount matters.

## A proper late power-donor calibration

Let D=3^23, C0=452462283127, N0=181549864782, P=188286357654,
N=N0+P*j, A=2N/3+2 and

    n=(2^(N+36)-C0)/D,    R=n+1.

For every ordinary j>=0 with j=1 mod2^176 there is a positive
canonical donor of rank Q=2^(A-9)<R, meeting this same original
at head clocks N+216 and A+171. This is an author-recorded guarded
payment, not a general supplier or a proof that its donor terminates.
The finite endpoint serves as a calibration; the full binary guard,
original-price comparison and physical clocks are the assertions used here.

The original is integral and divisible by3: P=2*3^23 is a period of
2 modulo3^24, and 2^(N0+36)=C0 modulo3^24. It is odd. Thus its
canonical rank is exactly n+1. Composing W0=(OOE)^10 EOOO, of
length34, gives (D*n+b)/2^34 with b-C0=-5*2^34, hence endpoint
4*2^N-5. Its native letters are checked on the fixed residue modulo
2^34. Here O=(3x+1)/2 and E=x/2.

Each OOE maps a value y-5 to9y/8-5. The leading term's binary
valuation remains positive through all N/3 repetitions; the native
letters shadow the negative cycle -5,-7,-10. The final two odd
letters give endpoint3^A-10. The source endpoint clock is N+36.
The donor head2^(A-9)-1 has A-9 native odd letters to endpoint
3^(A-9)-1.

The two full terminal words are retained as the mathematical input
`evidence/assets/late_power_words.json`. They have length180, odd
counts87 and96, and the independently recomposed affine maps are

    (3^87*3^A+B)/2^180,
    (3^96*3^(A-9)+B)/2^180,
    B=3792770616670715854967185967248872729455724912587481533.

The initial constants-10 and-1 are included in B. The symbolic
endpoints agree exactly and are positive. The exact decoder starts
at(e,c)=(-9,10-3^9)=(-9,-19673) and first absorbs at180 through
(-1,-1,0), with every companion letter source-determined.

For j=1 the complete words are verified by powers of3 modulo2^180.
The exponent increment DA=2P/3=4*3^22 satisfies
v2(3^DA-1)=4. Raising this unit to an odd power preserves that
valuation; each squaring increases it by1, because the intervening
unit plus1 has valuation1. Hence

    v2(3^(DA*m)-1)=4+v2(m).

The stated j guard fixes both powers modulo2^180 and therefore all180
letters. The half-guard j=1+2^175 changes the180th letter on each
side while preserving the first179; it does not invalidate some
other later payment of that adjacent original.

The original-price comparison is

    R>2^(N-1)-4>2^(N-3)>2^(A-9)=Q,

using2^37>D, C0/D<5 and A-9=2N/3-7. All exponents are positive.
Adding the entrance and terminal lengths gives the claimed physical
head clocks. No current endpoint rank replaces R.

In particular every j=1 mod2^222 is covered, independently of any
extra ternary condition n=27+3^K mod3^(K+1), K>=6. Seven exact
CRT witnesses K=6,8,16,32,64,128,256 are retained and replayed;
the all-K conclusion uses the binary guard inclusion, not extrapolation.

The first entrance has n=3 mod4 and begins OO. For3x-1 and5x+1
that same residue has an even first odd image, so the entrance fails.
The decoder still retains all four full control cycles. Under H(R)
this calibration pays precisely its guarded sources. It confirms the
utility of later cuts and changed offsets, while its complement,
general entries and the three infinite block exclusions remain open.
