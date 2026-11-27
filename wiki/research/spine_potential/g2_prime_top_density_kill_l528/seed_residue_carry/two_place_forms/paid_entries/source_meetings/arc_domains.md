---
name: research/spine_potential/g2_prime_top_density_kill_l528/seed_residue_carry/two_place_forms/paid_entries/source_meetings/arc_domains
title: Arc dictionaries and the minimum-domain quantifier
desc: The three block alphabets have exact rational-arc dictionaries; residue density applies to their full merger class and cannot be transferred to the potential-minimum domain.
tags: []
sources: []
created: 2026-10-29T01:18:23Z
updated: 2026-10-29T01:18:23Z
---

# Arc dictionaries and the minimum-domain quantifier

***

## Exact arithmetic dictionary

[[theory/g2_divergence/L4734_rational_arc_integer_dictionary/_index|L4734]]
proves the equivalence between positive real eta satisfying
||eta*(p/q)^j||<=1/p for all j and positive integer trajectories

    q*y_(j+1)=p*y_j+(p-q)*epsilon_j, epsilon_j in {0,1}.

The residue y modulo p-q is constant. The exact language coordinates are:

| Language | p/q | Head coordinate | Integral y and residue |
| --- | --- | --- | --- |
| GE: 1110110,1101110 | 243/128 | x=36v+31 | y=115v+106=(115x+251)/36; 106 mod 115 |
| E1: 110,101 | 9/8 | x=2v+1 | y=v+3=(x+5)/2; no extra residue |
| E2: 11110111000,11110110100 | 2187/2048 | x=128v+111 | y=139(v+1)=139(x+17)/128; 0 mod 139 |

The GE nearest-integer coordinate M has residues 17 and 79 modulo 115,
according to epsilon=0 or 1; 106 is the residue of y, not M. For the
native 5x+1 GE words, p/q=3125/128, x=100v+29 and y=2997v+880.
The checker replays every six-block word in each of these four
languages: 64 words and 384 literal blocks per language.

Emptiness of the bare symmetric arc A(243,128) implies GE exclusion;
its specified residue slice is equivalent. E1 exclusion is equivalent
to emptiness of A(9,8); E2 requires its residue slice. No implication
with Mahler's specifically posed 3/2 problem is proved here. No outside
nonexistence theorem is a premise, and these identities make no novelty
or comprehensive literature claim.

## What real confinement alone omits

With delta_i=epsilon_(i+1)-epsilon_i, the nonzero digits alternate and

    e_j=(1/p)*sum_(i>=j) delta_i*(p/q)^(j-i)

has the required nonzero strict bound for every binary epsilon sequence
that changes infinitely often. Thus those real identities alone do not
force a low-complexity tape. Integral nearest integers are additional
arithmetic. For q=2 and odd p>=3, every positive integer y has a forced
legal branch and grows, furnishing actual confined arcs. The finite
control checks 56160 such steps. This does not rule out arguments
coupling the real bounds to the original integer and its ancestors.

A base-q multiplication row also has only p carry states. For a legal
input y, start carry=(p-q)*epsilon and at each base-q digit d replace

    carry by floor((p*d+carry)/q).

The range 0<=carry<=p-1 is invariant; the low output digit is zero and
is dropped. For GE this is 243 carry states, checked on 4095 legal
inputs. The entire digit string can grow without bound. A bounded row
carry is neither a global finite-state reduction nor a theorem that
such a reduction is impossible.

For p/q=4/3, a proposed nonnegative sum of base-three digit weights
cannot strictly descend on every legal transition. The legal transitions
3->4 and 6->8 read 10->11 and 20->22, forcing respectively w_1<=0
and w_2<=0 for nonincrease. Both weights would be zero. This only rules
out that particular digit potential; no bridge from A(4,3) to GE is
supplied.

## Density of the full eventual class

Let C be a nonempty eventual-GE class, closed under ordinary inverse
prefixes. Choose an actual x in C immediately after an odd shortcut
step, so x=2 modulo 3. Fix prescribed residues rho modulo 2^a and
sigma modulo 3^b. Let u be the actual length-a parity word of rho and
append one odd bit and e even bits, W=u*1*0^e. If k counts its odd bits,
its affine deposit B=3*B_u+2^a is a unit modulo three, independent of e.
Choose e to solve

    2^(a+1+e)*x = B+3^k*sigma modulo 3^(k+b).

Both sides are units. The order of two modulo 3^t is 2*3^(t-1): it has
order two modulo three, and induction on j in the factorization of
(4^(3^j))^3-1 gives v3(4^(3^j)-1)=j+1. Thus such an e exists and can
be increased by the full period. Then

    m=(2^(a+1+e)*x-B)/3^k

is positive for sufficiently large e, has the literal word W, and has
both specified residues. Increasing e gives infinitely many members of
C in every residue class modulo 2^a*3^b. The direct finite check uses
x=18569, a=4,b=2 and replays two ancestors in each of all 144 classes.
No hypothetical divergent original is replaced by these test fixtures.

This theorem does not apply to the subset C_min of potential minima.
An even source has the smaller-potential forward source n/2. A source
n=2 modulo 3 has ancestor (2n-1)/3 with gain 3/2. Consequently C_min
contains neither even integers nor integers 2 modulo 3. If C exists,
the density theorem supplies infinitely many even members of C while
every even integer is excluded from C_min. Transferring the theorem to
minima is therefore an invalid quantifier change.

A fixed finite list of complete word pairs at uniformly bounded anchors
has an eventually periodic acceptance set modulo some 2^a*3^b. Density
constrains a requirement to cover all of C. A proper residue union may
still cover C_min, so this does not prohibit a finite rule at minima.
Similarly, the cofinally-late obstructions
[[theory/g2_divergence/L4731_bounded_non_one_entry_height/_index|L4731]] and
[[theory/g2_divergence/L4732_bounded_inverse_power_banks/_index|L4732]]
do not exclude one early witness. Their specified complexity classes
remain obstructed at cofinally late anchors; early or adaptive-anchor
constructions lie outside that conclusion.

For example, the rule that selects the first GE head after the actual
source entry and tests P_entry<9/8 has a finite local predecessor but
an unbounded source-dependent anchor. Bounded-time periodicity does not
apply. The rule is precisely defined; its coverage of minima is open.
