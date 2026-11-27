---
name: theory/models_computation/source_elimination/L5262_paired_packet_reset/_proof
desc: "A guarded paired-packet identity merges two actual words of logarithmic cost and pays the unchanged original rank."
tags: []
sources: []
created: 2026-10-26T22:00:00Z
updated: 2026-10-26T22:00:00Z
---

# theory/models_computation/source_elimination/L5262_paired_packet_reset/_proof

***

Author-recorded proof.

## Definitions

Use the shortcut T and let O,E denote its odd and even branches. For odd
x write x+1=2^i*3^b*v with gcd(v,6)=1; define pi(x)=(i+b,v), extend pi
by taking odd part on even inputs, and put rho(j,v)=2^j*v and
Q(j,v)=pi(3^j*v-1). These are the faithful positive-core fibers of
[[theory/models_computation/sparse_transport/L5150_positive_core_reduction/_index|L5150]].

## Word identities with their guards

The initial words (OOE)^l OE and O^(2l+2) E reach respectively

    Y=(3U-7)/2, V=(9U-1)/2.

The original packet word is legal from n=2^(3l+1)*C-5. The head has
exact v2(p+1)=2l+2. Since U+1 has valuation 3r+2>=5, the subsequent
E leaves an odd V. Moreover

    Y+5=3*2^(3r+1)*w, V+5=9*2^(3r+1)*w.

On its exact parity domain T_OOE(x)+5=(9/8)(x+5). The displayed
valuation therefore permits r complete OOE blocks on both sides,
ending at Z=2A-5 and Zp=6A-5. The final tails have affine formulas
and exact binary domains

    OEEOEOOEO: (243x+1033)/512, x=493 mod512,
    OEOEEOOEE: (81x+223)/512,   x=465 mod512.

These domains follow by the nine successive parity tests. A=249 mod256
puts Z and Zp in their respective domains; both affine values equal
(243A-91)/256. Every guarded positive T step preserves positivity.
The word lengths are 3l+3r+11 and 2l+3r+12; each has 2l+2r+6 odds.
This proves the literal meeting without a termination assumption.

## Rank and cochain cost

Divisibility of n by three forces C to be a ternary unit. Thus p is
canonical and

    rho(pi(p))=2^(2l+2)*C=2^(1-l)*(n+5)<8(n+1)/9.

For l>=2 the first equality bounds the rank by (n+5)/2; n>=123 makes
the strict inequality immediate. Passing to complete quotient bursts
uses at most the number of literal steps in each word; any remaining
common even tail adds no new odd burst. Hence the unequal-time cochain
from [[theory/models_computation/source_elimination/L5250_finite_source_stages/_index|L5250]]
has norm at most 5l+6r+23. Since 3l+1<=log2(n+5) and
3r+2<=log2(U+1), with log2 U=2l*log2 3+log2 C, this cost is O(log(n+5)).
No uniform catalogue coverage is inferred from that cost bound.

## Nonempty guards and an unchanged source

For fixed l,r impose

    w=249*3^(-(2r+1)) mod256,
    w=(1+3^(2l)*(-1)^l)*2^(-(3r+2)) mod3^(2l+1).

The moduli are coprime. Infinitely many positive odd w satisfy both.
Then C=(2^(3r+2)*w-1)/9^l is a positive odd integer with
C=(-1)^l mod3, so n is divisible by three and all hypotheses hold.
This constructs compatible originals; it does not replace a prescribed C.

The unchanged example l=3,r=67,w=11 has

    C=193978803696558496910415177127602618685807768796825472574103,
    n=198634294985275900836265141378665081534267155247949283915881467,
    p=49658573746318975209066285344666270383566788811987320978970367.

The common value is

    269233055874834664733665883350629818962006402011395773529123353745.

The clocks are 221/219. Exact replay finds no smaller canonical rank at
an actual odd original value through this meeting; the first later odd
rank decrease is clock 273. This is a finite certificate on that fixed
source, separate from the uniform proof.

## Controls and standing

Every original is 3 mod8, so its plus-three word begins OO. Under native
3x-1 or 5x+1 the first odd step is even and the second O is illegal.
The same word certificate therefore fails on the control maps. Actual
integer guards, both clocks and the original rank are essential.
This is an author-recorded intermediate result, not a proof of C or
an independently reviewed claim.
