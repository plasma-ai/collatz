---
name: theory/models_computation/source_elimination/L13047_guarded_original_merger/_proof
title: "A guarded later merger with an originally smaller integer: proof"
desc: "An exact pair of native words pays an unchanged large ordinary original and a full binary congruence family, retaining the two complete clocks and the original price."
tags: []
sources: []
created: "2026-10-30T01:15:49Z"
updated: 2026-10-30T01:27:00Z
---

# A guarded later merger with an originally smaller integer: proof

***

Use E(x)=x/2 and O(x)=(3x+1)/2 only at their native parities.
Every E/O word of length L and odd count o has the form
(3^o*x+B)/2^L, where B begins at zero and at position j is unchanged
by E and replaced by 3B+2^j by O. If the final value is integral at an
integer input, all its letters are native: the first wrong parity would
introduce a binary denominator, which subsequent odd multipliers cannot
cancel. Thus its exact native input residue is -B/3^o modulo 2^L.

## Original integers and complete clocks

The stated congruence makes t positive and odd. N=41 modulo 486;
2^486=1 modulo 729 and 512*2^41=1129 modulo 729 give n integral.
Both n and p are positive odd integers, and

    n-p=(295*2^(N-1)-400)/729>0.

The word U=OOOOEOOOEE has affine data (2187,2363,1024). Substitution
gives U(n)=3*2^(N-1)-1. The preceding integrality criterion proves
nativity. Its next N-1 O letters end at S_N=3^N-1, at source clock
N+9. The donor's N-1 O letters end at S_(N-1)=3^(N-1)-1, at donor
clock N-1. These are finite paths of these same original integers.

Let F be the native path from 3^527-1 to 8 and G that from 3^526-1
to 8. The retained exact computation reconstructs both from the displayed
inputs, rather than assuming convergence of a general family. It gives

    length(F)=3877, odd(F)=1921,
    length(G)=3939, odd(G)=1961.

The words F EEE (OE)^31 and G EEE both have length 3942 and send
their base anchors to 1. Their odd counts are 1952 and 1961. Elementary
binary lifting gives v2(3^Delta-1)=3942. Hence the same whole words
are native on the lifted anchors S_N and S_(N-1), respectively, and end
at

    X=1+v, Y=1+6561v,
    v=3^2479*(3^Delta-1)/2^3942.

Their full clocks are N+3951 and N+3941. The exact positive v is an
ordinary integer, not a replacement 2-adic source.

## A finite, retained native certificate

The exact words W_s and W_p are retained in the research evidence asset
`guarded_mergers/evidence/assets/merger_words.json`. The entry point
reconstructs them from v(t*) modulo 2^3418, checks every native branch,
compares them with that witness, and compiles their affine maps. It finds
length 3417 on each side, odd counts 1692 and 1684, and constants B_s,B_p
satisfying

    3^1692=6561*3^1684,
    3^1692+B_s=3^1684+B_p.

The complete integer constants and words are in the asset; the equations
are checked exactly. Thus W_s(1+z)=W_p(1+6561z) as affine functions.
Their native cylinders in the z variable are the same residue modulo
2^3417, and direct modular powering verifies that v(t*) lies in it.
The checker evaluates the exponent both as a single modular power and
as an iterated power of 3^(243*2^3940).

For transparency, the last four letters are EOEO and OOEE. At their
entrance the actual pair is (x,x+1) with x=16h+2. The two native paths
are

    16h+2 -> 8h+1 -> 12h+2 -> 6h+1 -> 9h+2,
    16h+3 -> 24h+5 -> 36h+8 -> 18h+4 -> 9h+2.

The retained prefix checks this cell at relative clock 3413. The local
identity is specific to 3x+1: for general odd multiplier a and constant
b, EOEO(x)-OOEE(x+1)=[b*(a+6)-a^2]/16, which is nonzero at both
(3,-1) and (5,1). Their native guards also require separate checking.

## From the certificate to the full congruence family

Put A=3^(243*2^3940). For distinct positive integers t,s, factor
A^min(t,s) from A^t-A^s. The binary lifting identity gives

    v2(A^|t-s|-1)=3942+v2(t-s),
    v2(v(t)-v(s))=v2(t-s).

Multiplication by 3^2479 does not change the valuation. Therefore every
positive t=t* modulo 2^3417 has the same two complete native words.
Their affine identity gives equality after an additional 3417 letters.
Adding the complete entrance clocks proves exactly

    T^(N+7368)(n)=T^(N+7358)(p),   p<n.

This is an unconditional co-orbit identity. It pays n under strong
induction on the original integer; it does not independently prove that
the enormous p reaches 1. Nor does one binary cylinder cover all positive
t. The scoped early-cut exclusions remain compatible with this later
merger. The [[research/models_computation/exact_invariants_and_burst_ranks/source_elimination/numerical_carry/calibration|original-price calibration explains why replacing the source or ignoring its full divisibility is inadmissible]].
