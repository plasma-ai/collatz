---
name: research/g0_cycles/integral_return_folding/defect_transport
desc: "Complete guarded Q exits, mixed literal recovery windows and the unresolved cyclic recovery of the unbounded j=1 carry family."
tags: []
sources: []
created: 2026-10-27T18:19:39Z
updated: 2026-10-27T23:37:28Z
---

# research/g0_cycles/integral_return_folding/defect_transport

[[research/g0_cycles/integral_return_folding/_index|..]]

[[research/g0_cycles/integral_return_folding/defect_transport/evidence/_index|evidence/]]: Exact finite transport identities, ordinary guarded paths, mixed recovery windows and bounded carry or bridge searches.

[[research/g0_cycles/integral_return_folding/defect_transport/ternary_returns|ternary_returns]]: Expanding ternary returns and the missing source-conditioned cyclic entrance and exit.

***

The target is L526. All derivations here are author-recorded. The
ordinary-source descent supplier remains open. Use P=12, J=21, Q=122,
O=1, u=x+5 and H(x)=(9x-11)/8, as in [[research/g0_cycles/integral_return_folding/coupled_cycles|the coupled-cycle construction]]. These Q and J
are physical exponent words. Q is not the short-return word 113.

## The exact reparse and its fractional correction

For a single J defect, PJP^r=QOP^r, but QJP^r=T OP^r with T=1222.
Consequently the O/P/Q alphabet does not cover a defect preceded by Q.
Its missing symbol T cannot be discarded. A defect followed by P has
one of the segments QOP^rQ or TOP^rQ, r>=1.

Put a=9/8. In u coordinates P(u)=au and O(u)=3u/2-2, so

    f_(P^r O)(u)-f_(O P^r)(u)=2(a^r-1).

For a prefix with exponent sum S and a suffix of m odd steps,

    N(prefix P^r O suffix)-N(prefix O P^r suffix)
      =2^(S+2)3^m(9^r-8^r).

This follows by composing the two maps, whose common denominator is
2^(3r+1), and then transporting their numerator difference through
the prefix and suffix. Thus, conditional on one word being ordinary
closed, the other is ordinary closed exactly when its conductor divides
9^r-8^r. This is a divisibility condition, not a contradiction for every
ordinary source. No comparison between that conductor and 9^r is supplied.

For multiplier q the correct factor is

    2^(S+2) q^m sum_(i=0)^(r-1) q^(2(r-1-i))8^i,

or 2^(S+2)q^m(q^(2r)-8^r)/(q^2-8). Replacing only 3^m by q^m
is wrong. For q=5,r=2 and empty context the difference is132,
whereas for q=3 it is68. The forcing sign multiplies the difference.

The unique endpoint translation that preserves this particular
transposition is C_r(u)=u+2(a^r-1). It is fractional on every integer
u for r>=1. In shifted coordinates H_u(u)=au-2, and the proposed
pullback has the explicit form

    H_u P^(-r) C_r(u)=a^(1-r)(u-2)+1/4.             (1)

For even u, the first term has 2-adic valuation at least1. Therefore
(1) has valuation exactly-2 for every r>=1, independently of every
3-adic residue. Directly applying H after C_r also fails: its correction
term has valuation -3r-2, below the valuation of H_u(u), so it cannot
be integral. A correction selected by a residue but preserving these
same two maps is still C_r; a different correction must change an
incident map or the target word.

For the literal QOP^rQ path the source start permits every odd-modulus
residue by CRT. At the cut immediately before the final Q, however,
u=9^r(-1)^r modulo 3^(2r+1), and v2(u)=4. The guard failure above
covers that complete cut residue too. For r1 a literal source begins
54507, reaches u=77616 before the final Q, and (1)=310457/4.

## A complete Q exit after every j>=2 defect run

The parameter j below counts P blocks immediately after J. It is
different from the r in L_r: that r counts P blocks after the first Q
following a j1 defect. Those two parameters cannot be identified.

The held guarded transport has, for j>=2,

    H_j f_(P J P^j)=f_(1125,1^(2j-1)) H,
    H_j(x)=3*2^(j-5)(x+5)-1.

Assume the next source blocks are Q and then P or Q. At the Q input
write u=16t. Literal Q followed by a block beginning12 gives
t=7 modulo32; t=7 modulo8 already suffices below. At that input

    H_j(x)+1=3*2^(j-1)t.

There are exactly j-2 further target ones before the first target
exponent greater than one. The resulting value is
2*3^(j-1)t-1, so the next exponent is

    b_j=1+v2(3^j t-1)
       =2 if j is even, and 3 if j is odd.

This keeps the exact valuation; emitting another one there would
produce an even endpoint. The source Q endpoint is x'=(27t-7)/2.
The complete new state is

    M_j(x)=[3^(j-3)(2x+7)-1]/2^(b_j-1),
    M_j f_(P J P^j Q)=f_(1125,1^(3j-3),b_j) H.       (2)

Every inserted vertex is positive odd on the stated ordinary source
domain. For j2 the endpoint is (x+2)/3, whose division by three is
supplied by the source's Q endpoint. For higher j integrality is also
immediate from the displayed t formula. The proof uses no height bound
or finite run cutoff.

The source totals in (2) are (2j+7,3j+11); the target totals are
(3j+2,3j+6+b_j). The target saves j+1 exits locally, but these are
not equal-total complete windows. A compatible recovery is still needed.

Examples of states are M2=(x+2)/3, M3=(x+3)/2, M4=3x+10,
M5=(9x+31)/2 and M6=27x+94. The identities

    f_1 M_(2h)=M_(2h+1),
    M_(t+3) f_(P^t Q)=f_(1^(3t+2),c_t) M3,          (3)
    c_t=3 for even t, and 2 for odd t,

hold for every h>=1 and t>=0, with the same following-P/Q ordinary
guard. For the second identity write the source input u=16*8^t z;
the P-run endpoint is16*9^t z and z=7 modulo8. Since M3+1=u/2,
the displayed all-one run and its final valuation follow exactly.
For the first identity the endpoints are odd because the source cut
begins12. These are actual compatible state transitions, not a
finite list of guessed affine maps.

## Complete mixed windows with ordinary closure transfer

Put V=P^3 Q^2 P Q^2 P Q^2 and

    R=(2,1,1,2,1,2,2,1,2,1,4,1,1,2,1,2,1,8,1).

Exact affine composition gives

    H f_V=f_(1^12 R) M2=f_(1^11 R) M3.              (4)

Together with (2), this supplies complete same-total windows

    B2=P J P^2 Q V -> (1125,1^3,2,1^12,R),
    B3=P J P^3 Q V -> (1125,1^6,3,1^11,R).

B2 has totals K39,A62 and saves11 exits. B3 has totals K41,A65
and saves12. Both have positive conductor and coprime totals. These
are complete affine identities, not assertions of ordinary cycles
with these words. Their positive rational fixed points are permitted.

They can be used with P->21 and Q->113 in any complete cyclic parsing
by P,Q,B2,B3. All boundary states are H. If at least one Q, B2 or B3
is present, at least one exit is saved. Composing gives

    8N(target)=9N(source)-11Delta.

For an ordinary positive primitive source, coprimality of Delta with
six transfers divisibility to the target and all its rotations. All
target exponents are positive, so every target vertex is positive odd
with the exact valuation. The source and target have A<2K; hence the
target cannot be the fixed odd state1. Its primitive root has no more
exits than its presented word, so it is a valid least-exit descent.
This precise descent is filed as
[[theory/g0_cycles/L2449_mixed_recovery_literal_descent/_index|L2449]].
The cyclic parsing is a hypothesis; neither these windows nor their
overlaps give a parsing of every source. This construction handles
multiple separated j2/j3 defects on its stated grammar. It is not
restricted to equal-total charge partitions.

## The complete next Q row at a j1 L_r state

For the distinct held entry

    L_r f_(P J P Q P^r)=f_(1,1,2,5,3,3r+3) H,
    L_r(x)=(x+5)/(16*3^(2r+1)),

assume the next Q is followed by P or Q. At this Q input u=16t,
t=7 modulo32, and ordinary integrality gives 3^(2r+1) dividing t.
The next target valuation and endpoint are exactly

    b=v2(t+9^r),
    C_(r,b)(x)=[2x+7+3^(2r+3)]/[3^(2r+3)2^b],
    C_(r,b) f_Q=f_b L_r.                            (5)

Here b=3 for even r, b=4 for r=1 modulo4, and b>=5 for r=3
modulo4. The exceptional carry is unbounded on ordinary open paths.
Fix any r=3 modulo4 and a cylinder for
P J P Q P^r Q P. Varying its starting integer by one full cylinder
modulus changes t by32*3^k, where k is the length of P J P Q P^r.
This increment is32 times an odd integer. Since 9^r=25 modulo32,
every prescribed b>=5 occurs in a suitable positive lift; all original
valuations stay exact. Thus a bounded b list is not a complete grammar.

For r0, (5) is C_(0,3)(x)=(x+17)/108. A direct bridge
M_j f_(P^t Q)=f_T C_(0,3) with positive target word T is impossible
for every t>=0,j>=2: evaluate at x=-5. Its right input is1/9>0,
whereas P fixes-5, Q(-5)=-7/2, and M_j(-7/2)=-1/2^(b_j-1)<0.
A longer bridge with another Q or a changed endpoint state is not
excluded by this argument. Ordinary closed-source recovery from (5)
remains unknown.

## Integral offset alternative and exact remaining gap

Allow H_z(x)=H(x)+2z, z integral at each normal cut. All positive
same-total P and Q targets give the complete normal rows

    P: z'=(9z-e)/8, e in {0,1}, z=e modulo8;
    Q: z'=(27z+d)/32, d in {0,2,6,5,9,15},
       z=-19d modulo32.

Their target numerators are7-2e and19+2d respectively. For any
complete macro w, totals K,A and H-conjugate numerator
N_H=(9N(w)-11Delta)/8, the row to a positive same-total target t is

    2^(A+1)z'=2*3^K z+N(t)-N_H.                    (6)

For w=PJPQ, all1287 positive compositions of14 into9 parts give
1287 distinct allowed residues z modulo16384; (6) gives the complete
target and outgoing carry for each. No bound on z is part of this
representation. Normal rows have no nonzero predecessor of0.
The common fixed z1 is H+2=f_P, an ordinary rotation with zero saving.
This excludes treating its closure as strict descent.

A rank claiming that every nonconstant integer carry cycle is impossible
is false without the positive-source-conductor condition: the source
PJPQ^2 has K12,A19 and Delta=-7153 and admits z=-248 -> -294 -> -248
with target (1,1,6,1,1,1,1,1,1,1,2,2), saving4 presented exits.
It is a negative rational control, not a positive ordinary countercycle.

The live gap is a cyclic, ordinary-source selector for the full variable
states in (2),(5),(6), with every carry kept and a strict primitive
exit saving. Known finite reset windows do not supply that selector;
the unbounded j1 branch still survives. Nor do these rows cover T-entry
defects, adjacent J defects, nonbinary sources, W returns of all depths,
or arbitrary old suffixes. All remain in the whole-target sketch.

The positive 3x-1 cycles through5 and17 and 5x+1 cycles through13 and17
remain literal controls. The numerator-transport identity is sign covariant;
the displayed M and C states use the multiplier3, forcing+1 and their
specific ordinary residues. No all-map exclusion follows from the
formal identities. No path-order, alias-free normalization or bounded
post-cut termination is assumed, so H19 nesting, the normalized11/5
alias and L2918's arbitrarily long continuations remain intact.


## Finite repairs and the remaining cyclic problem

The [reproducible evidence](evidence/_index.md) retains the exact finite
first tests. The complete j>=2 rows led to 8623 resets in 122865 tested
mixed continuations, including negative-conductor instances. The positive
j2/j3 windows above and a j4 window with totals (46,73) and saving12
are separately replayed on ordinary open source and target paths. These
windows provide no universal parsing theorem.

For j1, the reset from L_r to H through a word W of data (k,a,n) would
need a positive target with

    k'=k+2r+3,   a'=a-1,
    n'=(9n-11*2^a-45*3^k)/16.

The exact positive-word decoder finds no reset on the complete Q-starting
P/Q domain through twelve blocks at r=0 through 8. Pure Q runs through
500 and the fixed-seed longer mixed sample give none either. For all
twelve affine maps simultaneously admitting positive same-total P and Q
targets, the complete PJPQ continuation domain through twelve blocks has
no exit-saving target. The C_(0,3)-to-M_j test through P^t Q^s has no
positive target in 0<=t<=64, 2<=s<=64, 2<=j<=64. These are finite
failures at exactly those scopes; they do not establish an unbounded
mixed-bridge obstruction.

The successful long-defect windows and the exceptional j1 carry family
therefore require different recovery constructions. A credible extension
must carry the actual ordinary residues around a complete primitive
source, allow every b in (5), and prove a strict primitive exit saving.
A fixed-state reset, a locally legal path, or another finite search bound
cannot substitute for that cyclic implication. The integer-offset rows
(6) retain an alternative full-conductor formulation but no selector.
The [[research/g0_cycles/integral_return_folding/_index|whole-target
sketch]] additionally retains the nonbinary and unbounded-return coverage
gaps. All statements here remain author-recorded.
