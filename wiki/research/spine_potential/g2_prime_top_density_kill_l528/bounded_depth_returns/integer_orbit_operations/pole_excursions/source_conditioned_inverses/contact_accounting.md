---
name: research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/integer_orbit_operations/pole_excursions/source_conditioned_inverses/contact_accounting
title: "Complete original payment for negative-cycle contacts"
desc: "The exact bridge exclusion, primitive-cofactor bounds, paid refill, and limits of fixed integer shadows."
tags: []
sources: []
created: 2026-10-28T00:20:00Z
updated: 2026-10-28T00:20:00Z
---

# Complete original payment for negative-cycle contacts

***

These are author-recorded arguments. They prove
[[theory/g2_divergence/pole_excursions/L8395_known_cycle_bridge_exclusion/_index|L8395's all-length exclusion from the known cycle phases]] and
[[theory/g2_divergence/pole_excursions/L8396_paid_original_carry_refill/_index|L8396's ordinary paid refill]].
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/integer_orbit_operations/pole_excursions/ancestor_bridges/_index|The ancestor-bridge definitions specify the inherited word recipes and original-source witnesses]].
Write F_W(x)=(3^a x+C_W)/2^L for a word of length L and weight a,
and P_n(t)=3^O_n(t)/2^t for the actual original prefix.

## Complete endpoint decision

Let w=N/2^2251 be exactly the reduced dyadic target defined in
[[theory/g2_divergence/pole_excursions/L8392_conditional_negative_cycle_bridge/_proof|L8392's shortening construction]].
Its numerator and denominator are retained in
`../ancestor_bridges/evidence/assets/shadow.json` and reconstructed
from the inherited word by that owner's evidence. For a word of
length K with odd positions i_0<...<i_(a-1), its carry is

    C_W=sum_j 3^(a-1-j)*2^i_j.                            (1)

For fixed a and carry, this representation is unique: i_0 is the
binary valuation of the carry, and subtraction of its term leaves
the same problem with a-1 positions. Equivalently decode one bit at
a time. An even carry forces a first zero; an odd carry forces a
first one and subtraction of 3^(a-1). Divide the remainder by two
and continue. Reject a positive required weight with nonpositive
remainder, a weight exceeding the remaining length, or a nonzero
final remainder. These conditions are also sufficient by reversing
the recurrence. The zero-weight case accepts just the zero carry.

For each of the fifteen phases

    -1; -5,-7,-10;
    -17,-25,-37,-55,-82,-41,-61,-91,-136,-68,-34,

the owned checker tries every a=0,...,2251 with target carry
N-3^a c. All 33780 cases are rejected. It separately reconstructs
all words through length 12 and checks every absent carry in the
full numerical carry range through length 7.

This excludes every word length. If a word from an integer c ends
with reduced denominator 2^K, its length is at least K. Its first
L-K steps must be native integer steps: the first nonnative parity
creates denominator two, and every later forward branch doubles
that exact denominator. A native prefix on any of the listed cycles
merely changes the starting phase. Removing it reduces the problem
to the exhausted K-step cases. This is the mathematical reduction
from the finite computation to the all-length assertion. The
conditional implication in L8392 remains valid, but its stated
endpoint hypothesis is false.

Allowing arbitrary negative integer centers is a different question.
At length 2251, the full shortened price of the retained original
requires at least 1430 odd bits. Every center -1,...,-2048 and odd
count 1430,...,2251 is rejected (1683456 pairs). This additional
test has only its stated finite center scope.

## Exact contact and its primitive cofactor

At actual original time s suppose x_s follows q native repetitions
of U=11110111000, the length-11, weight-7 cycle based at -17.
The binary cylinder and actual ternary valuation give

    x_s+17=2^(11q)*3^e*b,
    e=v3(x_s+17), b a positive integer not divisible by three.

After the q repetitions, x+17=3^(7q+e)b. Let H have length ell
and weight A, and suppose F_V(c)=F_H(-17), where V has length k
and weight a and c is a negative integer cycle phase of period L
and weight o. Define

    delta=a-A, d=ell-k, E=7q+e-delta>=0,
    j=floor(E/o), r=E-o*j, 0<=r<o.

Inverse V and then j native cycle laps are paid by the actual
ternary contact. They produce

    a1=c+2^(L*j-d)*3^r*b,                                (2)
    R=P_n(s)*3^(r-e)*2^(L*j-11q-d).                       (3)

Here R is the full original multiplier ratio and, on divergent
orbits, kappa(a1)/kappa(n). These are literal positive inverses:
an admissible odd inverse of a positive integer is positive, and an
even inverse doubles it. Thus even a negative power of two in (2)
is justified by the actual construction, not an assumed division.

For the three cycle types the exact simplifications are

    -1:  R/P_n(s)=2^(-4q-d-delta)*(2/3)^e;
    -5:  (R/P_n(s))^2=2^(-q-3delta-2d)*(9/8)^(r-e);
    -17: R/P_n(s)=3^(7m-delta)*2^(-11m-d),
         m=ceil((delta-e)/7), with negative m permitted.

The remainder r in the -5 identity cannot be omitted. The retained
ell=348,c=-5,delta=-30,d=2 example has e=16,j=3834,r=1;
its squared ratio is P_n(s)^2*2^-1003*(9/8)^-15.

If n diverges and R<1, then kappa(a1)>=a1+1 and (2) imply

    b<2^d*(kappa(n)-c-1).                                (4)

The bounded quantity is b, not 3^e b. Fixed b caps and bounded d
therefore leave O((log X)^2) possible entries below X, accounting
for both q and e. A bound with only one logarithm does not follow.

Put beta=(o/L)*log_2(3)>1 for these cycle types. Since 2^11<3^7,

    x_s+17 <= 3^(7q+e)*b
            =3^delta*3^(o*j+r)*b
            <=3^delta*[2^d*(a1-c)]^beta
            <3^delta*[2^d*(kappa(n)-c-1)]^beta.            (5)

The middle inequality uses 3^r b>=1. Thus bounded delta,d and a
finite phase list restrict profitable entries to a bounded range on
one divergent source. This says nothing about whether one such
entry occurs. Unbounded collision parameters and rational reference
centers are outside its hypotheses.

## One useful merge suffices

If T^L(a)=T^t(n), appending any length h of their common actual
future multiplies both prefix multipliers by the same number:

    P_n(t+h)/P_a(L+h)=P_n(t)/P_a(L).                       (6)

Thus one strict original ratio persists at every later clock. Literal
merging already transfers divergence and H2; it requires no separate
later depth-exit theorem and no cofinal fresh acquisitions.

There is also an exact stabilization statement. On a divergent grand
orbit, choose a positive source a_* with least kappa. It exists since
kappa(a)>=a+1 leaves finitely many sources below any comparison cap.
It merges with n at some time t_*. Define G_inf(x) as the supremum
of multipliers of all ordinary positive ancestors of x, including
the empty word. For t>=t_*, (6) and minimum completion give

    G_inf(T^t(n))/P_n(t)=kappa(n)/kappa(a_*).

The supremum is attained by that same a_* for every such t. On a
minimum-completion source the ratio is one. Sparse eligibility or
bounded contact times alone cannot disprove the one occurrence
needed for a contradiction.

## A paid refill from the complete original carry

Let

    B=111111111111010010101001001110111000,
    U=11110111000.

Define H here to be the first 348 bits of the inherited post-padding
history: the suffix of whole(0) after B U^65, then E(-208,134) and
E(-44,200), truncated at length 348. Its weight is 212. This is a
prefix of, and is not the full 2239-bit suffix in L8392. The exact
three words V_delta in `evidence/assets/refill_words.json` satisfy

    F_V_delta(-1)=F_H(-17), |V_delta|=346,
    O(V_delta)=212+delta, delta=-9,-7,-5.                 (7)

The checker reconstructs their carries and full words and verifies
(7) exactly. These three finite identities are the only word
certificate inputs to the following all-q argument.

Fix one positive ordinary n with actual prefix B U^q H, q>=0.
Direct composition gives C_B=160147658827 and

    C_B+17*2^36=3^16*30859,
    b=(2187n+30859)/2^(36+11q), b>0, 3 does not divide b. (8)

The B-entry has e=16 exactly. Choose delta=-5,-9,-7 for
q=0,1,2 modulo three and put j=7q+16-delta. Reversing V_delta
and j native -1 steps consumes exactly the 7q+16+212 available
odd guards, giving a_delta=-1+2^(j-2)b. The original carry adds
one further fact:

    b=7*2^q mod9,
    2a_delta+1=7*2^(8q+15-delta)-1=0 mod9.

The last equality uses delta=2q+1 mod6. Hence a_delta=4 mod9
and m=(8a_delta-5)/9 is a positive integer with literal word 110
ending at a_delta. Consequently

    T^(3+j+346)(m)=T^(36+11q+348)(n),
    P_n(36+11q+348)/P_m(3+j+346)
      =3^5/2^(19+delta+4q)<=243/16384<1.                 (9)

This includes the whole original prefix. It also proves m<n directly.
The first twelve B bits are odd, so n>=4095. Moreover

    a_delta+1=[3^7/2^(22+delta+4q)]*(n+30859/2187),
    3^7/2^(22+delta+4q)<=2187/131072, 30859/2187<15.

These bounds give 0<a_delta<n, and 0<m<a_delta. If n diverged
with H2, the literal merge would transfer both properties to m.
No occurrence of this history on an arbitrary source is inferred.

The negative reference after the added inverse 110 is -13/9, since
F_110(-13/9)=-1. Thus the refill crosses the old integer-shadow
contact limit using original-source arithmetic. B has 23 odd bits
and contact e=16, however, so its first seven extra odd guards are
already fixed by B's constant. Only further guards can read new
ternary digits of n. The two-odd refill alone is not unlimited.

The same fixed m,a_delta have endpoint residual -10 for 3x-1,
since 9m-5-8a_delta=-10, and 16m+2>0 for 5x+1, since
25m+7-8a_delta=16m+2. These exact positive-source identities fail
unchanged in both controls. Sign conjugation changes the source and
does not exclude the signed map's positive cycles.

## Actual ternary digits and branch costs

The retained 175 selected contacts are all reconstructed on the same
17346-bit original in `ancestor_bridges/evidence/assets/fixtures.json`.
They give 57 strict full ratios. For an ancestor x, an inverse block
of h even steps and k=v3(2^h x+1) odd steps ends at

    x'=2^k*(2^h*x+1)/3^k-1,
    gain=3^k/2^(h+k).

Every profitable such block has h<bit_length(x). Indeed if
B=bit_length(x), then 3^k<=2^h x+1<=2^(h+B). Since 3^2>2^3,
k<=(2/3)(h+B), and

    gain^3<=(9/32)^h*(9/4)^B<1 when h>=B.

The complete block test gives 58 strict contacts after refill. At
ell=348,c=-1,delta=-29 the original contact ancestor has 13008
bits. Greedy actual inverses achieve gain 6561/2048 after eight
extra odd divisions and three even inverses, and 177147/32768
after eleven odds and four evens, with forward word
111011011011110. This goes beyond the seven prefix-determined
odd guards on the unchanged n. Every one of the 175 tested greedy
paths eventually reaches a positive multiple of three, whose only
predecessors are losing even inverses. Indefinite greedy gain is
therefore false on these fixtures.

A unit-preserving detour remains integral: for x=1,2,4,5,7,8
modulo nine, the least h making (2^(h+1)x-1)/3 a positive
ternary unit is respectively 1,0,1,2,3,0. Avoiding a zero residue
costs two extra even inverses, a factor four in multiplier. On the
same ancestor a 4096-odd detour walk uses 5496 even inverses and
ends at 16108 bits. Its best prefix has ten odds, four evens and
gain 59049/16384. After its first detour the fifteen-odd,
seven-even prefix has gain 14348907/4194304>1. These are finite
positive tests, not an indefinite-growth theorem.

The gain 177147/32768 is the exact optimum among all ordinary
inverse words at that ancestor with at most 64 extra odd divisions,
without an imposed even or length cutoff. For a prospective gain
greater than one and odd cap A, its even count satisfies
e<=floor(log2(3^A))-A. Enumerating blocks E^h O is therefore
complete. An even-only last block cannot improve gain; a positive
multiple of three has no future odd inverse. A branch is pruned
only if even granting all remaining odd divisions at no even cost
cannot beat the current best. The checker compares this compressed
search to an uncompressed binary-tree search on 800 small cases and
visits 6124456 nodes at cap 64. No unrestricted optimum is claimed.

An infinite inverse walk into one fixed endpoint cannot have
unbounded profitable gain: x=P*a+C with C>=0 gives P<=x/a.
A nonrepeating walk has a tending to infinity; a repeated state is
a positive cycle with multiplier below one. Useful unbounded
suppliers must choose finite branches at moving actual endpoints.

## Nonrepeating negative-integer prefixes

Let w<0 have reduced denominator 2^K. For any formal word from a
negative integer to w, suppose its native integer prefix has no
repeated state. Then

    P_word <= (3/2)^512*(|w|+(3/2)^K-1).                 (10)

For completeness, the reciprocal estimate in
[[theory/g2_divergence/pole_excursions/L4603_finite_bank_reset_rigidity/_proof|L4603's ordinary residue census]] applies to a nonrepeating positive
3x-1 segment as follows. Its length-k parity words are still a
bijection modulo 2^k. Inputs at most 2^k with more than 3k/5 odd
steps number at most (5/2)^k*(3/2)^(-3k/5)<2^(39k/40).
For the others, the k-step endpoints are distinct positive integers
at most 3^(3k/5)<2^(39k/40), apart from at most k terminal
exceptions. The inequalities 5^40<2^55*3^24 and 3^24<2^39
justify both comparisons. Thus the visited count below 2^k is at
most 4*2^(39k/40). Dyadic summation gives sum_i 1/u_i<512;
the last constant follows from 2*63^40>64^40.

Changing signs on the native prefix gives exactly that signed
positive segment. Its product identity and Bernoulli's inequality
(1-1/(3u))^u>=2/3 give

    u_end=P_native*u_start*product_odd(1-1/(3u_i)),
    P_native<(3/2)^512*u_end/u_start.

For the last K steps Q, its injection satisfies
0<=B_Q<=(3/2)^K-1, since an all-odd word maximizes injection
from zero. If p is the last negative integer, then
|p|P_Q=|w|+B_Q. Multiplication proves (10). Every intermediate
point is negative, because once either forward branch reaches a
nonnegative value it cannot return below zero.

For the exact bridge target, the shortened full original price is

    R_q=[3^(23+1365)/2^(36+2239+14)]*(2187/2048)^q.

Exact rational comparison puts its first value above (10) at
q=18001. For larger q a profitable negative-integer repair would
therefore have a repeated native state. Removing its earlier prefix
exhibits a negative integer cycle bridging to w; the fifteen known
phases are excluded above. Another negative integer cycle would be
necessary. This is an alternative, not a classification of negative
cycles, and does not cover rational reference centers or changing w.

Nonrepetition is essential: 4096 native -17 laps have multiplier
(2187/2048)^4096>(3/2)^512 and unchanged endpoints. Their signed
conjugate is an actual positive control. The multiplier-five analogue
of the compression comparison fails, since 5^24>2^39.

## Verification and remaining scope

The owned `evidence/main.py` rebuilds every stated finite comparison,
word and selected ordinary merge. No cached success is an input.
Fifteen refill fixtures use q=0,...,12,65,1089; the final one uses
the unchanged retained original and gives a 12984-bit m and ratio
243/2^4370. Varying q changes the original. All full-source formulas
and the universal limits above have author standing, with no claim
of independent review or of actual-source coverage.
