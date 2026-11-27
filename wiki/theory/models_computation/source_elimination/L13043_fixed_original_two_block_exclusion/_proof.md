---
name: theory/models_computation/source_elimination/L13043_fixed_original_two_block_exclusion/_proof
title: "All-length two-block exclusion through first length four: proof"
desc: "One fixed ordinary original admits no smaller donor in a complete genuinely separated two-even-block language with first even length at most four, without bounds on the later block or odd counts."
tags: []
sources: []
created: "2026-10-29T22:45:00Z"
updated: 2026-10-29T22:47:47Z
---

# All-length two-block exclusion through first length four: proof

***

[[theory/models_computation/source_elimination/L13043_fixed_original_two_block_exclusion/_index|The claim card fixes the exact statement and its dependency roles]].

This is an author-recorded proof with an exact computational certificate.
It excludes a specified inverse language for one ordinary original,
not the full bank of smaller originals or the Collatz conjecture.

Fix

    t*=7429+2^2048,
    N=527+243*2^3940*t*,
    n=(512*2^N-1129)/729.

L12887 supplies the positive ordinary original and distinguishes it
from t0=7429. Here N=41 modulo486, so integrality is also checked
directly modulo 729. The native word U=OOOOEOOOEE has affine data
(2187,2363,1024) and reaches3*2^(N-1)-1 from n. After ell further
odd steps its actual source is

    X_ell=3^(ell+1)*2^(N-ell-1)-1, 0<=ell<=N-1.

These are source clocks10+ell, ending at S_N=3^N-1. Throughout,
n+1=(512*2^N-400)/729<2^N is the unchanged price.

Consider a native inverse word O^j E^r O^u E^s O^v from X_ell,
with 0<=j<=ell+1,1<=r<=4,u>=1,s>=1,v>=0. Its first shifted
state is 3^m*2^(N-m), where m=ell+1-j. The two-block normal form
supplies every possible paying m,u. We show that each eligible
intermediate y after E^r O^u has no affordable terminal E^s O^v.

## First block lengths at most three

For r=1,3 the valuation a=v3(2^r-1) is 0, so only the
post-crossing regime occurs. Its additional valuation z is 2 for
r=1 and1 for r=3. For r=2, a=1,z=2; the pre-crossing u=1 has
B=3*2^s-1, so d=0 and m=1 for every s. These valuations use
N=5 modulo18 and are checked by exact modular powers. The complete
list of genuinely separated first-block states is therefore:

| r | m | u | y |
|---|---|---|---|
| 1 | 0 | 1 | (4*2^N-5)/3 |
| 1 | 0 | 2 | (8*2^N-13)/9 |
| 2 | 1 | 1 | 4*2^N-3 |
| 2 | 1 | 2 | (8*2^N-7)/3 |
| 2 | 1 | 3 | (16*2^N-17)/9 |
| 3 | 0 | 1 | (16*2^N-17)/3 |

Every entry is an ordinary integer and exceeds n+1. Multiplying
y-(n+1) by729 gives respectively the coefficient/constant pairs
(460,-815),(136,-653),(2404,-1787),(1432,-1301),(784,-977),
(3376,-3731) in A*2^N+B; each is positive for N>=3.

The second and sixth states are divisible by 3, so no terminal O
can follow any E block. At the other states, the terminal closure
criterion is applied to the least positive exponent a_v solving
2^a_v*y=-1 modulo 3^v. Exact successive lifting gives:

| (r,m,u) | closing precision V with a_V>=N | lower price candidates |
|---|---|---|
| (1,0,1) | 3785 | none |
| (2,1,1) | 3785 | none |
| (2,1,2) | 3785 | (s,v)=(2,3),(2,4),(2,5) |
| (2,1,3) | 3784 | (s,v)=(1,2),(1,3),(1,4) |

The three shifted prices in the penultimate row are
(256*2^N-200)/81, (512*2^N-400)/243 and
(1024*2^N-800)/729, all above n+1. The last row's prices are
(128*2^N-100)/81, (256*2^N-200)/243 and
(512*2^N-400)/729. Only the last reaches n+1, exactly, and none
is strictly smaller. These are exact rational coefficient comparisons.
The word at equality is the inverse of U, not a new affordable donor.

Every later v is excluded by the proved monotone stopping condition,
not by the displayed precision as an arbitrary cutoff. All smaller
precisions are checked. The implementation derives the actual six
states directly from (r,m,u) and replays selected and final guards
by separate modular powers.

## The moving reserve at first block length four

Now R=15 and a=1. The post-crossing valuation
v3(2^(N+3)-5) is 0. The only genuine first O run is pre-crossing
u=1, for which the normal form gives

    Q=11, d=v3(11*2^s-1), m=1+d,
    y_d=3^d*2^(N+4-d)-11.                              (1)

For every eligible d<=N-1, y_d>=16*2^N-11>n+1. An affordable
terminal word therefore requires 1<=s<v<N. The least positive
exponent solving 11*2^s=1 modulo 3^d is nondecreasing in d.
The exact reserve lifting reaches an exponent at least N at d=3786,
with a separate full modular replay there. Hence every possible payer
has0<=d<=3785. At d=0, y_0 is divisible by 3 and cannot pay.

It remains to check all 3,785 positive reserves. They are different
actual integers; a certificate for one must not substitute for another.
Use the common precision P=3794 and M=2*3^(P-1). Let b be the
least positive exponent with11*2^b=1 modulo 3^P. Put

    U_d=2^(N+4-d)/11 modulo 3^P,
    y_d=-11*(1-3^d*U_d) modulo 3^P.

The least positive exponent A_d solving 2^A_d*y_d=-1 modulo 3^P
is the representative in{1,...,M} of

    b-2*log(1-3^d*U_d)/log4 modulo M.                   (2)

This is a finite residue calculation, not a real logarithmic estimate.
To justify it, the logarithm series converges on 1+3Z_3, obeys the
multiplication identity, and preserves the valuation of a principal
unit minus1. The first series term has strictly smaller valuation than
the remainder. Write A_d-b=2h to preserve parity. The guard is
4^h*(1-3^d*U_d)=1 modulo 3^P, equivalent to
h*log4+log(1-3^d*U_d)=0 modulo 3^P. Since log4/3 is a ternary
unit, divide numerator and denominator by 3 and invert that unit
modulo 3^(P-1), proving (2) and its uniqueness.

The exact implemented series is

    log(1-3^d*U)/3
      =-sum_(k>=1) 3^(dk-1-v3(k))*U^k/(k/3^v3(k)).     (3)

Every remaining denominator is a ternary unit. Terms of valuation
at least P-1 vanish. The entire omitted tail vanishes once
d*k-floor(log_3(k))>=P, because this integer expression is
nondecreasing in k; its increments are d or d-1. Integer powers
compute the floor exactly. The same series with U=-1,d=1 computes
log4/3 at the required precision. No factor of 3 is lost in division.

The complete calculation evaluates 35,630 nonzero-precision terms
and covers every 1<=d<=3785. Every A_d is at least N; their minimum
bit length is 6,004, whereas N has 5,996 bits. To check lower precisions,
project each A_d to its least positive representative a_v modulo
2*3^(v-1). If a_v>=v, monotonicity permits jumping to a_v+1;
if a_v>=P, all remaining v<P are excluded. The calculation finds
no a_v<v<P at any of these reserves. Thus no terminal word pays
below P, while A_d>=N excludes every later precision. This also
excludes terminal words whose s would not reproduce the selected d,
a harmless enlargement of the tested set for this negative conclusion.

The portable entry point recomputes b, the reserve bound, every
finite logarithm and every lower-precision jump. It retains no cached
success as an input. It checks 1,224 small modular cases, including
exhaustive least-exponent checks at the smallest precisions, and 42
separate direct modular powers at P=3794. A reserve failing the
closing condition prevents a complete verdict. The proof of the
finite reduction, rather than a finite-box extrapolation, gives the
all-length conclusion.

## Boundaries and controls

All eligible first intermediates are at least n+1, so v=0 cannot
pay either. The restriction u>=1 is essential to the statement:
u=0 merges the E blocks into one block of unrestricted length r+s.
No exclusion for that degeneration, for r>=5, for a third E block,
or for another source segment follows from this claim.

Ordinary positivity and integrality supply the original-height bound
v<N. The modular logarithm merely computes residues of those fixed
integers. It replaces neither the original with a 3-adic point nor the
full price with a leading coefficient. The terminal-closure theorem's
5x+1 counterexample to s<v and the four retained native control cycles
keep the sign and multiplier dependence explicit. No universal payer
or convergence conclusion is asserted.
