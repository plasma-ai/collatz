---
name: research/models_computation/finite_binary_carry_surgery/terminal_placements
title: "Distributed terminal placements and the remaining unit divisor"
desc: "Automatic complete height for 01 insertions, safe mixed clusters, exact centered arithmetic, and witnesses separating power cancellation from unit integrality."
tags: []
sources: []
created: 2026-10-27T08:30:00Z
updated: 2026-10-27T08:30:00Z
---

# Distributed terminal placements and the remaining unit divisor

The source is one complete cycle of the literal shortcut map, with
displayed word w=e_0...e_(p-1). Put A=3^k, Q=2^p and D=Q-A,
where k counts odd letters. Its affine map is (Az+B)/Q. For a
positive source B,D>0. All word orders below are temporal, so

    H=10, H(z)=(3z+1)/4;    J=01, J(z)=(3z+2)/4.

Both are words of the unchanged map. The 2 in J is the composite
numerator of an even step followed by an odd step; every odd step
still adds exactly 1.

## Height is closed for J

[[theory/models_computation/L5203_safe_terminal_placements/_index|L5203 proves strict complete maximum descent]]
for every nonzero distribution of J pairs on a source with all labels
above 2. Its proof also permits arbitrary strings of H and J, provided
every seam carrying H is preceded by an original 0 or followed by an
original 1. These comparisons bound every new internal phase, even
when the edited rational orbit falls below 2.

A hypothetical nonterminal unit integer source has minimum at least 3.
Consequently no height-selection obligation remains for its pure-J
placements. If the output is integral, positivity, literal parity,
unchanged unit injection, nonterminality and the finite zero high
boundary all follow. Integrality itself is still open.

This differs from arbitrary H placement. The
[[research/models_computation/finite_binary_carry_surgery/selection_limits|unsafe-H example]]
lowers every retained phase while creating a larger internal peak.
Restricting H to the stated seams repairs that failure; reversing it
to J removes the seam restriction altogether.

## Exact arithmetic, with all source correlations kept

Insert r_i copies of one orientation before original letter i. Put
R=sum_i r_i, rho_i=sum_(j<=i)r_j, and k_>i=count of later original
odd letters. For H use c=1; for J use c=2. Centering at c gives

    g_i^(c)=[e_i+(a_i-2)c]2^i 3^(k_>i),   a_i=1+2e_i,
    D_R=4^R Q-3^R A,
    N_c(r)=sum_i g_i^(c)3^(R-rho_i)4^rho_i,
    z_0=c+N_c(r)/D_R.

Here z_0 is immediately before the insertions at seam 0. The centered
constant at an original letter has exactly R-rho_i inserted pairs
after it, which proves the formula by composition. With no insertion,
sum_i g_i^(c)=B-cD=D(n_0-c). Thus the coefficients, labels and legal
seams are correlated functions of the same closed word.

For a unit integer source, the pure-J problem is exactly

    D divides B  ==>  some nonzero r satisfies D_R divides N_2(r).

[[theory/models_computation/L5207_terminal_placement_supplier/_index|L5207 records this open supplier]].
It is equivalent to cycle exclusion by minimal maximum and vacuity,
not a certified weaker intermediate statement. A mixed-cluster supplier
is a wider alternative, not a proof of this pure-J assertion.

At a single seam of source value X, the pre-pair and post-pair states
for r copies are

    c+4^r D(X-c)/D_r,    c+3^r D(X-c)/D_r.

Integer closure is exactly D_r dividing D(X-c). For r=1 it reduces
to D_1 dividing X-c, since gcd(D,D_1)=1. Merely changing the fixed
point from 1 to 2 does not remove the arithmetic obstruction.

For two H seams, write the source as U followed by V, with
U(z)=(az+b)/q and V(z)=(cz+d)/t. Insert H^r after U and H^ell
after V. The composite H^ell V H^r U has denominator 4^(r+ell)qt,
multiplier 3^(r+ell)ca and constant

    3^ell[c3^r b+cq(4^r-3^r)+q4^r d]
    +qt4^r(4^ell-3^ell).

Put beta_U=a+b-q and beta_V=c+d-t. Its centered numerator is
3^ell[3^r c beta_U+4^r q beta_V]. If U sends source X to Y,
substitute x=X-1, y=Y-1, beta_U=qy-ax and beta_V=tx-cy.
After cancelling powers of 2 and 3, integer closure is equivalently

    D_(r+ell) divides
    4^r t(4^ell-3^ell)x + 3^ell c(4^r-3^r)y.

This is simultaneous arithmetic at both seams, not separate divisibility
of their two contributions.

## A pure-J witness with its offset exposed

At the fixed offset 29441=499*59, take the primitive source
w=0011101101011011. Its unit-normalized data are

    (p,k)=(16,10), D=6487, B=459524.

Insert J before original positions 4 and 9. The result is

    v=00110110110011011011=(0011011011)^2,
    D_v=517135, B_v=7608020.

The source maximum is 2095090 and the target maximum is 433132.
The target's primitive integer labels are

    (433132,216566,108283,177145,280438,
     140219,225049,352294,176147,278941).

All target labels differ from all source labels. At this offset all
one-pair H or J placements fail integrality, all two-pair H placements
fail, and exactly one two-pair J placement succeeds. These are complete
tests over original seams, including two pairs at one seam.

The primitive target has D_u=295, B_u=4340 and

    D_v=295*1753, B_v=4340*1753, gcd(B_v,D_v)=8765.

Its reduced unit denominator is 59. The source's minimal offset is
499, so the chosen common offset explicitly pays the additional 59.
This is a valid local integer replacement at that offset, not a unit
integer replacement. Describing the same edit as H at seam 3 and J
at seam 9 gives no new construction: the word identity H1=1J moves
that isolated H to the next seam. Similarly 0H=J0.

## A mixed cluster that escapes both pure families

At offset 32435=5*6487 take

    w=0011100111001111, (p,k)=(16,10), D=6487, B=629444.

Insert HJ=1001 at seam 14, followed by an original 1. This is a safe
mixed seam. The output is

    v=00111001110011100111=(00111)^4,
    (p_v,k_v)=(20,12), D_v=517135, B_v=7860452.

The complete source labels are

    (3147220,1573610,786805,1196425,
     1810855,2732500,1366250,683125,
     1040905,1577575,2382580,1191290,
     595645,909685,1380745,2087335).

The target consists of four copies of

    (493012,246506,123253,201097,317863).

The maximum drops 3147220 to 493012 and no source label survives.
Every pure H placement of one or two blocks fails integrality at
this offset, as does every pure J placement of one or two blocks.
There are 16 one-block and 136 two-block vectors for each orientation.
Thus comparison with repositioned pure edits does not erase this repair.

Its extra cancellation is explicit:

    D_v=5*103427, B_v=76*103427,
    103427=32^3+32^2*27+32*27^2+27^3.

The factor 103427 cancels because the output is a fourth power; the
common offset pays the remaining primitive denominator 5. At unit
offset the target is the specified rational cycle through 19/5,
beginning here at 76/5. Its infinite binary tail is precisely the
unpaid integer-boundary condition, not a valid unit output.

Both normalized minima exceed 3. They pass the elementary necessary
minimum-three test below; that test is only a necessary inequality,
not an integer-realizability certificate.

## The next arithmetic link and its range

For a power v=u^q with primitive affine data (A_u,B_u,Q_u), put

    S_q=sum_(h=0)^(q-1) Q_u^(q-1-h) A_u^h.

Affine composition gives D_v=D_u S_q and B_v=B_u S_q. Repetition
cancels the displayed factor S_q but leaves exactly D_u dividing B_u.
Forcing this last condition from source D dividing B is the open link
of the cluster construction. Arranging a power alone is insufficient.

For a nonterminal unit integer cycle let E=2k-p>0. Since every odd
label is at least 3,

    1 < Q/A = product_(odd n)(1+1/(3n)) <= (10/9)^k.

Equivalently (4/3)^k>2^E and (6/5)^k<=2^E. A candidate with R
inserted pairs must satisfy the latter with k+R. This gives a finite
admissible R range; indefinitely adding pairs cannot force integrality.
For a repeated output E_v=qE_u. When the displayed source has E=1,
this blocks a nontrivial power with positive integral E_u. Repeating
the source is allowed but changes the bookkeeping, not the primitive
divisibility obligation.

There is also a trap in offset testing. A source's minimal offset
s=D/gcd(B,D) divides D. If its output is integral at that same offset,
the unit-normalized output denominator divides

    gcd(D,D_R)=gcd(D,4^R-3^R).

When this gcd is 1, an upper nonterminal output at that minimal offset
would already give a unit integer counterexample. Failure to find such
an example is not independent evidence against the surgery class.

## Controls and verification

For 3x-1 the corresponding J is (3z-2)/4 and positive source cycles
have D<0. The source-contraction hypothesis fails. The 19 and 363
placements with R=1,2,3 for the cycles through 5 and 17 give no positive
output: the edited denominators are positive while the injection
numerators are negative.

For 5x+1 the literal terminal word starting at its maximum is
K=00011, K(z)=(25z+56)/32, fixing 8. Every prefix is below an
input x>8. The same height comparison applies to the control cycles
through 13 and 17: all 119 placements per source with R=1,2,3 are
positive rational descents, and none is integral. Height therefore
supplies no plus-three discriminator. A universal unit divisor
supplier still needs arithmetic distinguishing these maps.

For the unit rational source through 19/5 all 55 J placements with
R=1,2,3 are positive maximum descents and none is integral. For the
source through 5/7 the hypothesis min>2 fails: only 3 of the 34
positive candidates lower the maximum, and none is integral.

Run the shared [evidence entry point](evidence/main.py). It reconstructs
every retained word, exact formula, finite pure-placement exclusion,
control count and integer diagram. All universal results here remain
author-recorded; no full-cycle exclusion or independent review is claimed.
