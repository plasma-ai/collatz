---
name: research/models_computation/finite_binary_carry_surgery/selection_limits
title: "Exact limits on proposed seam selectors"
desc: "Unsafe internal peaks, lost congruences, correlated residues, finite-modulus scope, and full-copy obstruction, with the specific repairs they leave open."
tags: []
sources: []
created: 2026-10-27T08:30:00Z
updated: 2026-10-27T08:30:00Z
---

# Exact limits on proposed seam selectors

These failures constrain specified surgery steps. They do not refute
the unit integer target or an arbitrary selector using the complete
source word. All witnesses are reconstructed by
[the shared evidence entry point](evidence/main.py).

## A lower retained orbit can have a higher inserted peak

The source word 101011100 has unit rational labels

    (493,874,437,790,395,727,1225,1972,986)/269.

Insert H=10 before position 7. The output word 10101111000 has
labels

    (1607,3070,1535,2962,1481,2881,4981,8131,12856,6428,3214)/1319.

Every retained phase is lower, but 12856/1319>1972/269. At the
unchanged common offset 354811=269*1319 both are integer cycles,
and the maximum rises 2601068 to 3458264. A height proof that checks
only retained phases is false on this upper rational and offset class.

The repair is precise: H is safe when the source seam is preceded
by 0 or followed by 1. J=01 is safe at every seam, as proved by
[[theory/models_computation/L5203_safe_terminal_placements/_index|the full-phase comparison theorem]].
Moving an integral H insertion across one original letter is not an
arithmetic repair: in centered coordinates its numerator changes by
a nonzero signed power of 2 times a power of 3. Since D_R>1 is
coprime to 6, two adjacent placements cannot both be integral.

There is also a conditional quantitative H bound. Suppose both source
and edited rational cycles have every label above 1. Remove all H
blocks except a specified one. Removing a contraction raises its
fixed orbit, by positive affine comparison, so its old pre-block
value v_j is bounded by the single-insertion value

    v_j <= 1+4D(n_j-1)/(4Q-3A).

Every H internal phase is consequently at most
2+6D(M-1)/(4Q-3A). Thus 3DM<Q(M-2) is a sufficient condition
for strict full height for every placement in this class. It is not
proved for all hypothetical sources, and the output-lower-bound
hypothesis must not be dropped.

## Balancing and primitive filtering can lose valid arithmetic

At offset 59, source 0011011011 has B=4340, D=295 and maximum
868. The more balanced 0101011011 has B'=3854 and maximum
3854/5<868, but every phase has denominator 5. Sharing D does not
preserve the source's cancellation of its factors. The
[[research/models_computation/finite_binary_carry_surgery/coupled_exchanges|coupled-edit construction]]
repairs this defect in some examples by making several defects cancel.

Repeated target words cannot be discarded. At offset 295, source
0101011011 has maximum 3854, while 0101101011=(01011)^2 has
maximum 3422. Both are integer cycles of displayed type (10,6).
Deduplicating actual cycles is legitimate; excluding their repeated
presentations from a fixed-type surgery is not.

A local same-type rewrite has a useful, limited obstruction. If its
window has length L and kappa ones, the local numerator difference
must be divisible by D, after cancelling the outside powers of 2
and 3. Distinct words of this type have distinct affine constants:
otherwise their unique odd-denominator fixed points would have two
different prescribed parity words. Moving all ones to the end
maximizes the constant, giving

    0 < abs(B_new-B_old) < 2^(L-kappa)3^kappa.

Thus D at least this upper bound rules out the rewrite. A universal
bounded-window ban would additionally need a uniform lower bound on D.
The inequality does not prohibit nonlocal surgery.

## Common factors do not imply independent residues

For R inserted terminal pairs,

    g_R=gcd(D,D_R)=gcd(D,4^R-3^R),
    D_R=3^R D+Q(4^R-3^R)>Q g_R.

This exhibits a factor not automatically paid by the old denominator.
It does not establish statistical or algebraic independence from the
source word. A small ratio of placement count to modulus is not an
exclusion theorem, since one algebraically selected candidate could
still vanish.

Termwise transport modulo g_R is sufficient, not necessary. For
w=0011011011, R=4, D=295, D_R=203095 and g_R=5, take

    r=(3,0,0,0,0,0,1,0,0,0).

The H-centered numerator is 940480, divisible by 5. The first six
rho_i equal 3, although (4/3)^3 is not 1 modulo 5. Thus cancellation
can occur between terms without every term transporting separately.

Conversely, separate prime solutions need not meet. For
w=101011100, R=4, D_R=111389=23*29*167, there are 108 vectors
supported on exactly two seams. The H-centered numerator vanishes
on 4 vectors modulo 23, on 3 modulo 29, and on 2 modulo 167, but
on none modulo their product. Each set is nonempty; their intersection
is empty. An actual simultaneous construction is required.

## Finite precision and a phase-scale escape are insufficient

A proposed rule that reads the entire word w and labels modulo a
fixed modulus still has access to the entire exact orbit: w itself
determines B/D and every phase. A barrier against all such rules
would not be a finite-information theorem. No such barrier is proved.

A narrower low-bit example is exact. For the rational cycle
q=(19,31,49,76,38)/5 choose the offsets

    (h,s)=(2,5),(4,65),(8,1025),(16,262145),(32,17179869185).

Each s is divisible by 5, congruent to 1 modulo 2^h, and not
divisible by 47. The integer cycle s*q agrees with q in all low h
bits at every phase. No single H insertion is integral, since its
new reduced denominator is 47. Low-bit agreement and offset congruence
do not pay exact closure. This does not defeat a rule using literal
offset 1 and the complete finite high boundary.

Nor does raising one output phase remove all minimum-scale bounds.
For an output with R inserted pairs and minimum m'>0,

    (4/3)^R < Q'/A' <= (1+1/(3m'))^(k+R).

Taking logarithms and using log(1+u)<=u gives
m'<(k+R)/(3R log(4/3)). The left strict inequality uses source
Q/A>1. This bounds the minimum, not every phase, and supplies no
integer placement. For a prospective unit nonterminal output the
stronger elementary constraint m'>=3 bounds admissible R as described
in [[research/models_computation/finite_binary_carry_surgery/terminal_placements|the terminal-placement range]].

## Complete rotated source copies cannot descend

[[theory/models_computation/L5206_full_copy_height_obstruction/_index|L5206 proves the full-copy obstruction]].
Each complete rotated source block has slope lambda=A/Q<1 and fixes
its source entry n_j. Complete maximum below M would force every
block entry y_j<n_j, so every block would strictly raise its entry.
This is impossible around a closed concatenation.

The finite replay covers all 1502 pairs and triples of rotations of
11100, 11010, 1000111 and 101011100. The universal proof, not the
finite count, warrants the claim. Terminal contractions and changed
block interiors escape its precise hypothesis; no assertion about
arbitrary proper-arc recombination follows.

## Remaining construction

The failures above leave two concrete repairs: coupled edit sets with
exact full-modulus cancellation, and safe terminal clusters with
automatic height. Both have actual replacement witnesses. The latter
can arrange power outputs and cancel a large displayed denominator
factor, but still lacks the implication from source unit closure to
primitive output unit closure. That is an open arithmetic link, not
a high-boundary transfer already supplied by rational examples.
